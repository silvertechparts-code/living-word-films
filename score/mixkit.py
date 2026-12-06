"""mixkit: the reusable mix of the NEW audio pattern (rule 25).  An episode supplies a config (briefs/mix_epNN.py): where each voice line sits, the word-timed
sound-effect cues, the room per line role, and the levels.  The kit does the rest:
  voice lines -> level-matched per role (target RMS), 85 Hz high-pass, a little presence, a short per-role room;
  sound effects and ambience -> placed on times measured from the ASR word times of the actual voice clips (never from the script);
  slow-release sidechain duck of music / ambience / effects keyed from the narration;
  two-pass loudnorm to -14 LUFS, true peak -1.5 dB, then alimiter;
  per-line voice-vs-bed gap table; ASR of the finished mix against the approved text.
Nothing here can hear.  It reports measurements; a person has to listen once.
"""
import os, sys, json, re, difflib, subprocess, numpy as np, soundfile as sf, scipy.signal as ss
from scipy.signal import fftconvolve
sys.path.insert(0, '/home/claude/music')
from synth import SR, make_ir

WHISPER_DIR = '/home/claude/whisper_models'
DEFAULT_ROOM = {'s': (1.1, 5, .16, .095), 'r': (1.9, 6, .22, .090), 'q': (2.2, 7, .26, .095)}   # (reverb s, seed, wet gain, target RMS)
def default_role(k): return 'q' if k == 'i' else 'r' if k.startswith('h') else 's'

# ------------------------------------------------------------------ ASR
_model = None
def _wm():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel('base.en', device='cpu', compute_type='int8', download_root=WHISPER_DIR)
    return _model
def transcribe(x, sr, words=True):
    """x: mono float array at sr.  Returns (text, [[word, start, end], ...]).  Whisper needs 16 kHz float32."""
    x = ss.resample_poly(x, 16000, sr).astype(np.float32) if sr != 16000 else x.astype(np.float32)
    segs, _ = _wm().transcribe(x, word_timestamps=words, language='en', beam_size=5)
    text, ws = [], []
    for s in segs:
        text.append(s.text.strip())
        for w in (s.words or []): ws.append([w.word.strip(), round(w.start, 2), round(w.end, 2)])
    return ' '.join(text), ws
def asr_lines(vo_dir, out_json, verbose=True):
    out = {}
    for f in sorted(os.listdir(vo_dir)):
        if not f.endswith('.wav'): continue
        k = f[:-4]; x, sr = sf.read(os.path.join(vo_dir, f), dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
        t, w = transcribe(x, sr); out[k] = {'text': t, 'words': w}
        if verbose: print(k, '|', t)
    json.dump(out, open(out_json, 'w'), indent=0); return out
def word_time(asr, place, line, w, nth=0):
    hits = [x for x in asr[line]['words'] if w in x[0].lower()]
    if len(hits) <= nth: raise KeyError(f'word {w!r} (#{nth}) not found in ASR of line {line}: {[x[0] for x in asr[line]["words"]]}')
    return place[line] + hits[nth][1]
def _norm_words(s): return re.findall(r"[a-z0-9']+", s.lower().replace('-', ' '))

# ------------------------------------------------------------------ mix
def _load(path, g, pan):
    x, sr = sf.read(path, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = ss.resample_poly(x, SR, sr).astype(np.float32)
    a = (pan + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * g
def _put(buf, sig, t0, N, fin=0., fout=0.):
    sig = sig.copy()
    if fin: k = int(fin * SR); sig[:k] *= np.linspace(0, 1, k)[:, None]
    if fout: k = int(fout * SR); sig[-k:] *= np.linspace(1, 0, k)[:, None]
    i = int(round(t0 * SR)); m = min(len(sig), N - i); buf[i:i + m] += sig[:m]
def _rms(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def norm_two_pass(src, dst, target=-14.0, tp=-1.5, limit=0.84):
    f = f'loudnorm=I={target}:TP={tp}:LRA=9:print_format=json'
    r = subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', src, '-af', f, '-f', 'null', '-'], capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    f2 = (f"loudnorm=I={target}:TP={tp}:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
          f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,alimiter=limit={limit}:level=false")
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', src, '-af', f2, '-ar', str(SR), '-c:a', 'pcm_s16le', dst], check=True, capture_output=True); return js
def measure(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    g = lambda key: re.findall(key + r':\s+(-?[\d.]+)', r.stderr)[-1]
    return {'I_LUFS': float(g('I')), 'LRA_LU': float(g('LRA')), 'TP_dBFS': float(g('Peak'))}

def build_mix(cfg):
    """cfg keys: ep, vo_dir, asr_json, music, sfx_dir, out_dir, final, place{line:start s}, cues[...], T=90, role=fn, room=dict,
    duck_db=8, amb_duck=5, sfx_duck=3, music_gain=.55, amb_gain=.5, sfx_gain=.6, vo_gain=1, lufs=-14, tp=-1.5, tail=2.0, score_only=False.
    A cue: {name, file, at (seconds | (line, word, nth, offset)), gain, pan, kind: 'sfx'|'amb', fade_in, fade_out}."""
    T = cfg.get('T', 90.0); N = int(T * SR); tt = np.arange(N) / SR; PLACE = cfg['place']; role = cfg.get('role', default_role); ROOM = cfg.get('room', DEFAULT_ROOM)
    O = cfg['out_dir']; os.makedirs(O, exist_ok=True); ASR = json.load(open(cfg['asr_json']))
    def fit(x): y = np.zeros((N, 2), np.float32); n = min(N, len(x)); y[:n] = x[:n]; return y
    music = fit(sf.read(cfg['music'], dtype='float32')[0])
    # ---- narration
    vo = np.zeros(N, np.float32); lines = {}
    for k, t0 in PLACE.items():
        rt, sd, wetg, tgt = ROOM[role(k)]; ir = make_ir(rt, sd)[0][:int(min(rt, 1.6) * SR)]
        x, sr = sf.read(os.path.join(cfg['vo_dir'], k + '.wav')); x = ss.resample_poly(x, SR, sr).astype(np.float32)
        x = ss.sosfilt(ss.butter(2, 85, 'hp', fs=SR, output='sos'), x); x = x * (tgt / (np.sqrt(np.mean(x ** 2)) + 1e-12))
        x = x + .22 * ss.sosfilt(ss.butter(2, [2200, 5200], 'bp', fs=SR, output='sos'), x)
        wet = fftconvolve(x, ir)[:len(x)].astype(np.float32); wet *= (np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(wet ** 2)) + 1e-9)) * wetg
        x = x * .94 + wet; fi = int(.03 * SR); x[:fi] *= np.linspace(0, 1, fi); x[-fi:] *= np.linspace(1, 0, fi)
        i = int(t0 * SR); n = min(len(x), N - i); vo[i:i + n] += x[:n]; lines[k] = (t0, round(len(x) / SR, 2))
    # ---- effects and ambience on measured word times
    sfx = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32); record = []
    for c in cfg['cues']:
        at = c['at']
        if isinstance(at, (tuple, list)): ln, w, nth, off = at; tw = word_time(ASR, PLACE, ln, w, nth); t_place = tw + off; t_ref = tw
        else: t_place = t_ref = float(at)
        sig = _load(os.path.join(cfg['sfx_dir'], c['file'] + '.wav'), c.get('gain', 1.0), c.get('pan', 0.0))
        _put(amb if c.get('kind', 'sfx') == 'amb' else sfx, sig, t_place, N, c.get('fade_in', 0.), c.get('fade_out', 0.))
        record.append({'name': c['name'], 'file': c['file'], 'kind': c.get('kind', 'sfx'), 'at_ref_s': round(t_ref, 2), 'placed_s': round(t_place, 2), 'len_s': round(len(sig) / SR, 2)})
    # ---- sidechain duck keyed from the narration (slow release)
    env = np.abs(vo); dec = 48; m = len(env) // dec * dec; e_ds = env[:m].reshape(-1, dec).max(1)
    rel = np.exp(-1 / (.55 * (SR / dec))); e = np.zeros_like(e_ds); cc = 0.
    for i in range(len(e_ds)):
        cc = e_ds[i] if e_ds[i] > cc else e_ds[i] + (cc - e_ds[i]) * rel; e[i] = cc
    k_ = np.clip(e / (.55 * np.percentile(e_ds[e_ds > .01], 90)), 0, 1)
    k_ = np.clip(ss.sosfiltfilt(ss.butter(2, 6, 'lp', fs=SR / dec, output='sos'), k_), 0, 1)
    kk = np.interp(np.arange(N), np.arange(len(k_)) * dec + dec / 2, k_)
    DEPTH = cfg.get('duck_db', 8.0); dmus = 10 ** (-(DEPTH * kk) / 20); damb = 10 ** (-(cfg.get('amb_duck', 5.0) * kk) / 20); dsfx = 10 ** (-(cfg.get('sfx_duck', 3.0) * kk) / 20)
    tail = cfg.get('tail', 2.0); fo = np.clip((T - tt) / tail, 0, 1); fo = np.where(tt < T - tail, 1.0, fo * fo * (3 - 2 * fo)); bed = fo * np.clip(tt / .5, 0, 1)
    GM = cfg.get('music_gain', .55)
    m_ = music * (GM * dmus * bed)[:, None]; a_ = amb * (cfg.get('amb_gain', .5) * damb * bed)[:, None]
    s_ = sfx * (cfg.get('sfx_gain', .6) * dsfx * bed)[:, None]; v_ = np.stack([vo, vo], 1) * cfg.get('vo_gain', 1.0)
    # ---- per-line voice vs bed
    gaps = {}; print('line  voice  bed  gap  (dB, per narrated line)')
    for kx, (t0_, d_) in lines.items():
        i0, i1 = int(t0_ * SR), int((t0_ + d_) * SR); vv = _rms(v_[i0:i1, 0]); bb = _rms((m_ + a_ + s_)[i0:i1]); gaps[kx] = vv - bb
        print('%-4s %6.1f %6.1f %5.1f  music %.1f amb %.1f sfx %.1f' % (kx, vv, bb, vv - bb, _rms(m_[i0:i1]), _rms(a_[i0:i1]), _rms(s_[i0:i1])))
    # ---- master
    pre = os.path.join(O, '_pre_full.wav'); sf.write(pre, (m_ + a_ + s_ + v_).astype(np.float32), SR)
    final = os.path.join(O, cfg['final']); js = norm_two_pass(pre, final, cfg.get('lufs', -14.0), cfg.get('tp', -1.5)); os.remove(pre)
    if cfg.get('score_only'):
        pre2 = os.path.join(O, '_pre_mus.wav'); sf.write(pre2, (music * (GM * bed)[:, None] * 1.35).astype(np.float32), SR)
        norm_two_pass(pre2, os.path.join(O, cfg['final'].replace('.wav', '_score_only.wav')), -16.0); os.remove(pre2)
    meas = measure(final)
    rec = {'ep': cfg.get('ep'), 'place': PLACE, 'lines': lines, 'cues': record, 'duck_db': DEPTH, 'music_gain': GM, 'gap_db': {a: round(b, 1) for a, b in gaps.items()},
           'measured_before_norm': {'I': js['input_i'], 'TP': js['input_tp'], 'LRA': js['input_lra']}, 'measured_final': meas, 'final': final}
    json.dump(rec, open(os.path.join(O, 'mix_record.json'), 'w'), indent=1, ensure_ascii=False)
    low = [a for a, b in gaps.items() if b < 9.0]
    print('final', meas, '| lines with voice-vs-bed gap < 9 dB:', low or 'none'); [print('  cue %-45s placed %6.2f s' % (c['name'], c['placed_s'])) for c in record]
    return rec

def check_mix_asr(final_wav, lines_text, place, lines_dur, out_json=None, pad=.35):
    """ASR of the finished mix, line by line: the words heard in each line's window vs the approved text (difflib ratio on normalised words).
    This is a machine intelligibility check only; it does not replace a person listening."""
    x, sr = sf.read(final_wav, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
    full, ws = transcribe(x, sr); res = {}
    for k, t0 in place.items():
        d = lines_dur[k]; heard = [w[0] for w in ws if t0 - pad <= w[1] < t0 + d + pad]
        a = _norm_words(' '.join(heard)); b = _norm_words(lines_text[k]); r = difflib.SequenceMatcher(None, a, b).ratio()
        res[k] = {'ratio': round(r, 3), 'heard': ' '.join(heard)}
    if out_json: json.dump({'full': full, 'lines': res}, open(out_json, 'w'), indent=1, ensure_ascii=False)
    return full, res
