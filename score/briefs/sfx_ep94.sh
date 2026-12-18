# Ep94 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep94_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf, shutil
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(6.2*sr)], sr)   # fire_a = the small fire from 2.0 s to 6.2 s of the raw take (4.2 s)
shutil.copy('sfx/raw/whoosh.wav', 'sfx/whoosh.wav')
PY
