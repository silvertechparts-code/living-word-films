# Ep98 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep98_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "water poured into a glass" --sound water/pour -o sfx/raw/pour.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf
x, sr = sf.read('sfx/raw/pour.wav'); sf.write('sfx/pour.wav', x[:int(1.6*sr)], sr)                     # pour = the washing, the first 1.6 s of the raw take (2.0 s)
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(3.9*sr)], sr)          # fire_a = the offerings, 2.0 - 3.9 s (1.9 s)
PY
