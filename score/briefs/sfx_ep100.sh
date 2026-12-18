# Ep100 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep100_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Same designs as Ep99 (small fire, flame whoosh, large fire), new takes (--seed 100).
mkdir -p sfx/raw
earshot make "a small fire crackling quietly" --sound fire/small --seed 100 -o sfx/raw/fire.wav
earshot make "a burst of flame whooshing up" --sound fire/whoosh --seed 100 -o sfx/raw/whoosh.wav
earshot make "a big fire burning" --sound fire/large --seed 100 -o sfx/raw/large.wav
python3 - <<'PY'
import soundfile as sf
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(6.3*sr)], sr)           # fire_a = the coals in the censers, 2.0 - 6.3 s (4.3 s)
x, sr = sf.read('sfx/raw/whoosh.wav'); sf.write('sfx/whoosh.wav', x[:int(2.26*sr)], sr)                   # whoosh = the fire from the LORD, the whole 2.26 s take (peak at 0.73 s)
x, sr = sf.read('sfx/raw/large.wav'); sf.write('sfx/fire_b.wav', x[int(3.0*sr):int(6.5*sr)], sr)          # fire_b = the fire that consumed them, 3.0 - 6.5 s (3.5 s)
PY
