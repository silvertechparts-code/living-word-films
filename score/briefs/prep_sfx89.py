"""Ep89: copy the raw earshot takes (sfx/raw/*.wav) to the files the mix uses -> sfx/*.wav.  No sound is changed (whole files)."""
import soundfile as sf, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'sfx', 'raw'); O = os.path.join(D, 'sfx')
for k in ('loom', 'cloth', 'crate'):
    x, sr = sf.read(os.path.join(R, k + '.wav'), dtype='float32'); sf.write(os.path.join(O, k + '.wav'), x, sr); print(k, round(len(x) / sr, 2), 's')
