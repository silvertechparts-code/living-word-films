"""Ep85: copy the raw earshot takes (sfx/raw/*.wav) to the lengths the mix uses -> sfx/*.wav.  No sound is changed except its length (the wind take is cut to its first 12 s; the others are whole files)."""
import soundfile as sf, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'sfx', 'raw'); O = os.path.join(D, 'sfx')
CUT = {'trees': (0, 12), 'coins': (0, None), 'cloth': (0, None)}
for k, (a, b) in CUT.items():
    x, sr = sf.read(os.path.join(R, k + '.wav'), dtype='float32'); i = int(a * sr); j = len(x) if b is None else int(b * sr)
    sf.write(os.path.join(O, k + '.wav'), x[i:j], sr); print(k, round((j - i) / sr, 2), 's')
