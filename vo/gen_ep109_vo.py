"""Episode 109 narration in Voice 4 (Kokoro am_michael), same treatment chain as Episode 8.
Usage: python3 gen_ep109_vo.py            -> writes out_ep109/*.wav and out_ep109/meta.json
       python3 gen_ep109_vo.py --measure  -> only prints durations (no files), for fitting the script to the timeline
"""
import sys, re, json, numpy as np, soundfile as sf, scipy.signal as ss
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
k = Kokoro('model/kokoro-v1.0.int8.onnx', 'model/voices-v1.0.bin'); tok = Tokenizer()
VOICE = 'am_michael'
FIX = {'Azazel': 'ˈæzəzɛl', 'Molech': 'mˈoʊlɛk', 'hyssop': 'ˈhɪsəp', 'Hyssop': 'ˈhɪsəp', 'ephah': 'ˈifə', 'Ephah': 'ˈifə', 'Eleazar': 'ˌɛliˈeɪzɑɹ', 'Ithamar': 'ˈɪθəmɑɹ', 'ephod': 'ˈifɑd', 'Ephod': 'ˈifɑd', 'onyx': 'ˈɑnɪks', 'cherubim': 'tʃˈɛɹəbɪm', 'acacia': 'əkˈeɪʃə', 'Nadab': 'nˈeɪdæb', 'Abihu': 'əbˈaɪhju', 'Amalek': 'ˈæməlˌɛk', 'Rephidim': 'ɹˈɛfɪdˌɪm', 'Hur': 'hˈɜɹ', 'Joshua': 'dʒˈɑʃuə', 'Massah': 'mˈæsɑ', 'Meribah': 'mˈɛɹɪbɑ', 'Goshen': 'ɡˈoʊʃən', 'Tamar': 'tˈeɪmɑɹ', 'Er': 'ˈɜɹ', 'Onan': 'ˈoʊnən', 'Shelah': 'ʃˈilə', 'Perez': 'pˈɛɹɛz', 'Zerah': 'zˈiɹə', 'Dothan': 'dˈoʊθən', 'Ishmaelites': 'ˈɪʃmeɪəlaɪts', 'Midianites': 'mˈɪdiənaɪts', 'Potiphar': 'pˈɑtɪfɑɹ', 'Naphtali': 'nˈæftəlaɪ', 'Asher': 'ˈæʃɚ', 'Issachar': 'ˈɪsəkɑɹ', 'Zebulun': 'zˈɛbjʊlən', 'Dinah': 'dˈaɪnə', 'Joseph': 'dʒˈoʊzɪf', 'Gad': 'ɡˈæd', 'Bilhah': 'bˈɪlhɑ', 'Zilpah': 'zˈɪlpɑ', 'Noah': 'nˈoʊə', 'Shem': 'ʃˈɛm', 'Ham': 'hˈæm', 'Japheth': 'dʒˈeɪfɛθ', 'Canaan': 'kˈeɪnən', 'Cush': 'kˈʌʃ', 'Nimrod': 'nˈɪmɹɑd', 'Babel': 'bˈeɪbəl',
       'Assyria': 'əsˈɪɹiə', 'Nineveh': 'nˈɪnɪvə', 'Elam': 'ˈiləm', 'Asshur': 'ˈæʃɚ', 'Arpachshad': 'ɑɹpˈækʃæd', 'Lud': 'lˈʌd', 'Aram': 'ˈɛɹəm', 'Eber': 'ˈibɚ',
       'Peleg': 'pˈilɛɡ', 'Joktan': 'dʒˈɑktæn', 'Put': 'pˈʊt', 'Shinar': 'ʃˈaɪnɑɹ', 'Terah': 'tˈɛɹə', 'Abram': 'ˈeɪbɹəm', 'Sarai': 'sˈɛɹaɪ', 'Ur': 'ˈɜɹ', 'Haran': 'hˈɛɹən', 'Terah’s': 'tˈɛɹəz', 'Abram’s': 'ˈeɪbɹəmz', 'Shem’s': 'ʃˈɛmz', 'Shechem': 'ʃˈɛkəm', 'Bethel': 'bˈɛθɛl', 'Pharaoh': 'fˈɛɹoʊ', 'Lot': 'lˈɑt', 'Egypt': 'ˈidʒɪpt', 'Sodom': 'sˈɑdəm', 'Mamre': 'mˈæmɹi', 'Hebron': 'hˈibɹən', 'Melchizedek': 'mɛlkˈɪzədɛk', 'Salem': 'sˈeɪləm', 'Dan': 'dˈæn', 'Hagar': 'hˈeɪɡɑɹ', 'Ishmael': 'ˈɪʃmeɪəl', 'Shur': 'ʃˈʊɹ', 'Abraham': 'ˈeɪbɹəhæm', 'Sarah': 'sˈɛɹə', 'Isaac': 'ˈaɪzɪk', 'Gomorrah': 'ɡəmˈɔɹə', 'Zoar': 'zˈoʊɑɹ', 'Gerar': 'dʒˈiɹɑɹ', 'Abimelech': 'əbˈɪməlɛk', 'Kiriath-arba': 'kˈɪɹiæθ ˈɑɹbə', 'Hittites': 'hˈɪtaɪts', 'Hittite': 'hˈɪtaɪt', 'Machpelah': 'mækpˈilə', 'Ephron': 'ˈɛfɹɑn', 'shekels': 'ʃˈɛkəlz', 'Rebekah': 'ɹɪbˈɛkə', 'Rebekah’s': 'ɹɪbˈɛkəz', 'Esau': 'ˈisɔ', 'Jacob': 'dʒˈeɪkəb', 'Philistines': 'fɪlˈɪstinz', 'Rehoboth': 'ɹɪhˈoʊbɑθ', 'Beersheba': 'bˌiɚʃˈibə', 'Laban': 'lˈeɪbæn', 'Paddan-aram': 'pˈædən ˈɛɹəm', 'Canaanites': 'kˈeɪnənaɪts', 'stairway': 'stˈɛɹweɪ', 'Bethuel': 'bɪθˈuəl', 'Rachel': 'ɹˈeɪtʃəl', 'Leah': 'lˈiə', 'Reuben': 'ɹˈubən', 'Simeon': 'sˈɪmiən', 'Levi': 'lˈivaɪ', 'Judah': 'dʒˈudə', 'Jabbok': 'dʒˈæbək', 'Peniel': 'pɛnɪˈɛl', 'Israel': 'ˈɪzɹiəl', 'Esau’s': 'ˈisɔz', 'Seir': 'sˈiɪɹ', 'Hamor': 'hˈeɪmɔɹ', 'Ephrath': 'ˈɛfɹæθ', 'Ben-oni': 'bɛnˈoʊnaɪ', 'Bethlehem': 'bˈɛθlɪhɛm', 'Benjamin': 'bˈɛndʒəmɪn', 'Edom': 'ˈidəm', 'Basemath': 'bˈæsəmæθ', 'Canaanite': 'kˈeɪnənaɪt', 'Ephraim': 'ˈifɹeɪɪm', 'Manasseh': 'mənˈæsə', 'Zaphenath': 'zˈæfɪnæθ', 'Shiphrah': 'ʃˈɪfɹə', 'Puah': 'pjˈuɑ', 'Pithom': 'pˈaɪθɑm', 'Raamses': 'ɹˈæmsiz', 'Rameses': 'ɹˈæmɪsiz', 'Etham': 'ˈiθæm', 'Philistine': 'fˈɪlɪstin', 'Etham': 'ˈiθæm', 'Philistine': 'fˈɪlɪstin', 'Succoth': 'sˈʌkɑθ', 'Israelites': 'ˈɪzɹiəlaɪts', 'Hebrew': 'hˈibɹu', 'Egyptians': 'ɪdʒˈɪpʃənz', 'Egyptian': 'ɪdʒˈɪpʃən', 'Levites': 'lˈivaɪts', 'Levite': 'lˈivaɪt', 'Moses': 'mˈoʊzɪz', 'Midian': 'mˈɪdiən', 'papyrus': 'pəpˈaɪɹəs', 'Hebrews': 'hˈibɹuz', 'Jethro': 'dʒˈɛθɹoʊ', 'Horeb': 'hˈɔɹɛb', 'Sinai': 'sˈaɪnaɪ', 'Aaron': 'ˈɛɹən', 'Nile': 'nˈaɪl', 'Marah': 'mˈɛɹɑ', 'storax': 'stˈɔɹæks', 'onycha': 'ˈɑnɪkɑ', 'galbanum': 'ɡˈælbənəm', 'cassia': 'kˈæʃə', 'myrrh': 'mˈɜɹ', 'shekel': 'ʃˈɛkəl', 'frankincense': 'fɹˈæŋkɪnsɛns', 'Bezalel': 'ˈbɛzəlɛl', 'Oholiab': 'oʊˈhoʊliæb', 'Elim': 'ˈilɪm', 'Miriam': 'mˈɪɹiəm', 'tambourine': 'tˌæmbɚɹˈin', 'Sin': 'sˈɪn', 'manna': 'mˈænə', 'sabbath': 'sˈæbəθ', 'Sabbath': 'sˈæbəθ', 'quail': 'kwˈeɪl'}
PAT = re.compile(r"\b(" + '|'.join(sorted((k for k in FIX if '’' not in k), key=len, reverse=True)) + r")('s)?\b")
def poss(ph):
    last = ph[-1]
    if last in 'ʃʒ': return 'ɪz'
    return 's' if last in 'θkptf' else 'z'
def phon(text):
    out = []; pos = 0
    for m in PAT.finditer(text):
        pre = text[pos:m.start()]
        if pre.strip(): out.append(tok.phonemize(pre, 'en-us'))
        ph = FIX[m.group(1)]; out.append(ph + (poss(ph) if m.group(2) else '')); pos = m.end()
    rest = text[pos:]
    if rest.strip(): out.append(tok.phonemize(rest, 'en-us'))
    return ' '.join(o.strip() for o in out if o.strip())
LINES = json.load(open('ep109_lines.json'))  # [[id, speed, text], ...]
def treat(x, sr, warm=0.0):
    sos = lambda *a, **kw: ss.butter(*a, **kw, output='sos')
    x = ss.sosfilt(sos(2, 70, 'hp', fs=sr), x)
    x = x + .55 * (1 + warm) * ss.sosfilt(sos(2, 220, 'lp', fs=sr), x) * 0.5
    x = x + .25 * ss.sosfilt(sos(2, [2200, 5200], 'bp', fs=sr), x)
    env = np.abs(x); r = np.exp(-1 / (.12 * sr)); e = np.zeros_like(env); c = 0.
    for i in range(len(env)):
        c = env[i] if env[i] > c else env[i] + (c - env[i]) * r; e[i] = c
    g = np.where(e > .12, (.12 + (e - .12) / 2.6) / (e + 1e-9), 1.0); g = ss.sosfiltfilt(sos(1, 40, 'lp', fs=sr), g)
    return (x * g).astype(np.float32)
measure = '--measure' in sys.argv
only = set(a for a in sys.argv[1:] if not a.startswith('--'))
meta = {}
for name, sp, text in LINES:
    if only and name not in only: continue
    s, sr = k.create(phon(text), voice=VOICE, speed=sp, lang='en-us', is_phonemes=True); s = np.asarray(s, np.float32)
    nz = np.where(np.abs(s) > 0.01)[0]; s = s[nz[0]:nz[-1] + 1]
    if not measure:
        s = treat(s, sr, .35 if name[0] in 'hi' else 0.0); sf.write(f'out_ep109/{name}.wav', s, sr)
    meta[name] = round(len(s) / sr, 2); print(name, sp, meta[name], len(text.split()), 'words', flush=True)
if not measure:
    import hashlib
    h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    cfg = {'voice': VOICE, 'model': 'kokoro-v1.0.int8.onnx', 'model_sha16': h('model/kokoro-v1.0.int8.onnx'), 'voices_sha16': h('model/voices-v1.0.bin'), 'lines': [[n, sp, hashlib.sha256(t.encode()).hexdigest()[:12]] for n, sp, t in LINES], 'treat': 'hp70 + low-shelf(220Hz, warm .35 for h/i) + presence(2.2-5.2k) + soft compressor', 'script_sha16': h(__file__)}
    cfg['fingerprint'] = hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:16]
    json.dump({'sr': 24000, 'dur': meta, 'voice': VOICE, 'config': cfg}, open('out_ep109/meta.json', 'w'), indent=1)
else: print('story total', round(sum(v for n, v in meta.items() if n[0] in 'abcde'), 2), 'refl total', round(sum(v for n, v in meta.items() if n[0] == 'h'), 2))
