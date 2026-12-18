# Ep96 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep96_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 1 -o sfx/raw/fire2.wav
earshot make "a few slow footsteps on pebbles" --sound step/pebbles -o sfx/raw/steps.wav
python3 - <<'PY'
import soundfile as sf, shutil
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(8.6*sr)], sr)    # fire_a = the night fire from 2.0 s to 8.6 s of the raw take (6.6 s)
x, sr = sf.read('sfx/raw/fire2.wav'); sf.write('sfx/fire_b.wav', x[int(3.0*sr):int(7.2*sr)], sr)   # fire_b = the morning fire (a second take) from 3.0 s to 7.2 s (4.2 s)
shutil.copy('sfx/raw/steps.wav', 'sfx/steps.wav')
PY
