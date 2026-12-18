"""Forced alignment of the narration clips to their written English lines (word start/end seconds).

Replaces the earlier align_ep.py, which was lost with the old workspace (it was never committed).  Method for Ep92 onward:
  wav2vec2-base-960h (Xenova ONNX export, onnxruntime, CPU) -> per-frame character log-probabilities (20 ms frames)
  -> numpy CTC Viterbi forced alignment of the known line text (letters + '|' between words, blank = <pad>)
  -> a word starts at its first character frame; it ends at the next word's start, unless the gap is longer than
     SIL_GAP (0.30 s): then it ends at its own last character frame and a '<sil>' entry fills the gap.
Output format is the same as the earlier files: {line_id: [[word, start, end], ...]} with a leading ['<s>', 0.0, 0.01].
The model folder vo/align/w2v/ (onnx/model.onnx, 378 MB, sha256 e46614273f03ff4b..., and vocab.json) is NOT committed because of its size;
it is the Xenova/wav2vec2-base-960h ONNX export from Hugging Face and has to be fetched into that folder on a new machine.
Method change (stated in the Ep92 record): Ep92 and later alignments come from this script; Ep91 and earlier files were made by the earlier script, which was lost.
Usage:  python3 align_ep.py 92          (reads vo/out_ep92/*.wav and vo/ep92_lines.json, writes vo/align/ep92_words.json)
"""
import json, os, re, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
import onnxruntime as ort

HERE = os.path.dirname(os.path.abspath(__file__))
VOC = json.load(open(os.path.join(HERE, 'w2v', 'vocab.json')))
SIL_GAP = 0.30
FRAME = 0.02

def load16k(path):
    x, sr = sf.read(path, dtype='float32')
    if x.ndim > 1: x = x.mean(1)
    if sr != 16000:
        from math import gcd
        g = gcd(sr, 16000); x = resample_poly(x, 16000 // g, sr // g).astype('float32')
    x = (x - x.mean()) / np.sqrt(x.var() + 1e-7)   # preprocessor_config: do_normalize
    return x

def words_of(text):
    t = text.upper().replace('-', ' ').replace('\u2019', "'")
    t = re.sub(r"[^A-Z' ]", ' ', t)
    return [w for w in t.split() if w]

def ctc_align(logp, tokens):
    """Viterbi forced alignment; blank id 0. Returns the frame index of every token (first frame it is emitted)."""
    T, S = logp.shape[0], len(tokens)
    L = 2 * S + 1
    ext = [0] * L
    for i, tk in enumerate(tokens): ext[2 * i + 1] = tk
    NEG = -1e30
    dp = np.full((T, L), NEG, dtype=np.float64); bp = np.zeros((T, L), dtype=np.int8)
    dp[0, 0] = logp[0, 0]
    if L > 1: dp[0, 1] = logp[0, ext[1]]
    for t in range(1, T):
        for s_off in (0,):
            pass
        prev = dp[t - 1]
        cand0 = prev                                           # stay
        cand1 = np.concatenate([[NEG], prev[:-1]])             # advance by one
        cand2 = np.full(L, NEG); 
        for s in range(2, L):                                  # skip a blank between different tokens
            if ext[s] != 0 and ext[s] != ext[s - 2]: cand2[s] = prev[s - 2]
        stack = np.stack([cand0, cand1, cand2]); arg = stack.argmax(0)
        em = logp[t, ext]
        dp[t] = stack[arg, np.arange(L)] + em; bp[t] = arg
    s = L - 1 if dp[T - 1, L - 1] >= dp[T - 1, L - 2] else L - 2
    path = np.zeros(T, dtype=np.int64)
    for t in range(T - 1, -1, -1):
        path[t] = s; s -= int(bp[t, s])
    first = {}
    last = {}
    for t, s in enumerate(path):
        if s % 2 == 1:
            i = s // 2
            if i not in first: first[i] = t
            last[i] = t
    return [first[i] for i in range(S)], [last[i] for i in range(S)]

def align_clip(sess, wav, text):
    x = load16k(wav)
    lg = sess.run(None, {'input_values': x[None, :]})[0][0]
    lg = lg - lg.max(1, keepdims=True); logp = lg - np.log(np.exp(lg).sum(1, keepdims=True))
    ws = words_of(text); toks = []; owner = []
    for wi, w in enumerate(ws):
        for ch in w: toks.append(VOC[ch]); owner.append(wi)
        if wi < len(ws) - 1: toks.append(VOC['|']); owner.append(-1)
    first, last = ctc_align(logp, toks)
    dur = len(x) / 16000.0
    wf = {}; wl = {}
    for ti, ow in enumerate(owner):
        if ow < 0: continue
        wf.setdefault(ow, first[ti]); wl[ow] = last[ti]
    out = [['<s>', 0.0, 0.01]]
    starts = [round(wf[i] * FRAME, 2) for i in range(len(ws))]
    ends_own = [round((wl[i] + 1) * FRAME, 2) for i in range(len(ws))]
    starts[0] = 0.0   # the clip starts with the first word
    for i, w in enumerate(ws):
        nxt = starts[i + 1] if i + 1 < len(ws) else round(dur, 2)
        if nxt - ends_own[i] > SIL_GAP and i + 1 < len(ws):
            out.append([w.lower(), starts[i], ends_own[i]]); out.append(['<sil>', ends_own[i], nxt])
        else:
            out.append([w.lower(), starts[i], nxt])
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]); root = os.path.dirname(HERE)
    lines = json.load(open(os.path.join(root, f'ep{n}_lines.json')))
    sess = ort.InferenceSession(os.path.join(HERE, 'w2v', 'onnx', 'model.onnx'), providers=['CPUExecutionProvider'])
    res = {}
    for lid, _speed, text in lines:
        res[lid] = align_clip(sess, os.path.join(root, f'out_ep{n}', f'{lid}.wav'), text)
        print(lid, ' '.join(f'{w}@{a:.2f}' for w, a, b in res[lid][1:]))
    json.dump(res, open(os.path.join(HERE, f'ep{n}_words.json'), 'w'))
    print('wrote', os.path.join(HERE, f'ep{n}_words.json'))
