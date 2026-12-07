"""Ep91: copy the raw earshot takes (sfx/raw/*.wav) to the files the mix uses -> sfx/*.wav.  crate, whoosh, steps and fire are whole files; fire_end is the first 8.0 s of the fire loop (the second half of the fire bed, faded out before the reflection)."""
import soundfile as sf, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, 'sfx', 'raw'); O = os.path.join(D, 'sfx')
for k in ('crate', 'whoosh', 'steps', 'fire'):
    x, sr = sf.read(os.path.join(R, k + '.wav'), dtype='float32'); sf.write(os.path.join(O, k + '.wav'), x, sr); print(k, round(len(x) / sr, 2), 's')
x, sr = sf.read(os.path.join(R, 'fire.wav'), dtype='float32'); x = x[:int(8.0 * sr)]; sf.write(os.path.join(O, 'fire_end.wav'), x, sr); print('fire_end', round(len(x) / sr, 2), 's')
