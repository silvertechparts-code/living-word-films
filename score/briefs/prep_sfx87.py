"""Ep87: copy the raw earshot takes (sfx/raw/*.wav) to the lengths the mix uses -> sfx/*.wav.  No sound is changed except its length (the fire take is a seamless loop: two copies joined, cut to its first 16 s; the others are whole files)."""
import soundfile as sf, numpy as np, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'sfx', 'raw'); O = os.path.join(D, 'sfx')
for k in ('hammer', 'ting', 'knock'):
    x, sr = sf.read(os.path.join(R, k + '.wav'), dtype='float32'); sf.write(os.path.join(O, k + '.wav'), x, sr); print(k, round(len(x) / sr, 2), 's')
x, sr = sf.read(os.path.join(R, 'fire.wav'), dtype='float32'); y = np.concatenate([x, x])[:int(16 * sr)]; sf.write(os.path.join(O, 'fire.wav'), y, sr); print('fire', round(len(y) / sr, 2), 's')
