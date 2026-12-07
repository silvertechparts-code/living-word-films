"""Ep90: copy the raw earshot takes (sfx/raw/*.wav) to the files the mix uses -> sfx/*.wav.  crate and pour are whole files; fire_short is the first 6.0 s of the fire loop (a cut, so the fire stays under 'by night fire' only)."""
import soundfile as sf, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'sfx', 'raw'); O = os.path.join(D, 'sfx')
for k in ('crate', 'pour'):
    x, sr = sf.read(os.path.join(R, k + '.wav'), dtype='float32'); sf.write(os.path.join(O, k + '.wav'), x, sr); print(k, round(len(x) / sr, 2), 's')
x, sr = sf.read(os.path.join(R, 'fire.wav'), dtype='float32'); x = x[:int(6.0 * sr)]; sf.write(os.path.join(O, 'fire_short.wav'), x, sr); print('fire_short', round(len(x) / sr, 2), 's')
