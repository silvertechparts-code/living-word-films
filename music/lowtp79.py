"""Ep79 (script unchanged from Ep75, which changed from Ep52-Ep54: a gentle look-ahead limiter at -4.4 dBFS runs first): lower the true peak of the finished narrated mix before the AAC encode.
usage: python3 lowtp52.py src.wav dst.wav [tp]   (default tp -2.2 dBFS, loudness target -14.0 LUFS)
Reason: the mix is normalised to -1.5 dBFS, but the AAC encode raised the decoded true peak to -1.1 dBFS on the first Ep52 encode.
With tp -2.2 the decoded AAC measured about -1.9 dBFS and -14.1 LUFS. Two-pass loudnorm, linear mode."""
import subprocess, json, sys
src, dst = sys.argv[1], sys.argv[2]; tp = sys.argv[3] if len(sys.argv) > 3 else '-2.2'
# Ep75: the first AAC encodes overshot the source peaks by up to +3.7 dB at single narration transients (45.9 s, 75.3 s, 81.8 s; the overshoot moves with the AAC frame grid), giving a decoded true peak of +0.9 / -0.5 dBFS.
# The narration is peaky (crest about 15 dB), so the loudest transients are limited a little (look-ahead 5 ms, release 50 ms, ceiling 0.6 = -4.4 dBFS) before the loudness step; the AAC overshoot then still lands below -2 dBFS.
import os
lim = dst + '.lim.wav'
subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', src, '-af', 'alimiter=limit=0.6:attack=5:release=50:level=false', '-c:a', 'pcm_f32le', lim], check=True, capture_output=True)
src = lim
f = f'loudnorm=I=-14.0:TP={tp}:LRA=9:print_format=json'
r = subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', src, '-af', f, '-f', 'null', '-'], capture_output=True, text=True)
js = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
f2 = f"loudnorm=I=-14.0:TP={tp}:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', src, '-af', f2, '-ar', '48000', '-c:a', 'pcm_s16le', dst], check=True, capture_output=True)
print('measured before', js['input_i'], js['input_tp'])
os.remove(lim)
