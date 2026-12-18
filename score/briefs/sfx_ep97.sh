# Ep97 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep97_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "crickets chirping at night in the countryside" --sound night/crickets -o sfx/raw/crickets.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 1 -o sfx/raw/fire2.wav
python3 - <<'PY'
import soundfile as sf
x, sr = sf.read('sfx/raw/crickets.wav'); sf.write('sfx/crickets.wav', x[int(2.0*sr):int(4.6*sr)], sr)   # crickets = the dusk, 2.0 - 4.6 s of the raw take (2.6 s)
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(5.4*sr)], sr)          # fire_a = the third-day fire, 2.0 - 5.4 s (3.4 s)
PY
