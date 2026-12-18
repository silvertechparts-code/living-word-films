# Ep99 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep99_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Rewordings: "a large roaring fire" -> "a big fire burning" (roaring was not understood); "a crowd cheering and whooping" -> "a cheer and whoop" (crowd, people, group were not understood).
mkdir -p sfx/raw
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a big fire burning" --sound fire/large -o sfx/raw/large.wav
earshot make "a cheer and whoop" --sound crowd/cheer -o sfx/raw/cheer.wav
python3 - <<'PY'
import soundfile as sf
x, sr = sf.read('sfx/raw/fire.wav'); sf.write('sfx/fire_a.wav', x[int(2.0*sr):int(6.3*sr)], sr)           # fire_a = the dawn altar fire, 2.0 - 6.3 s (4.3 s)
x, sr = sf.read('sfx/raw/whoosh.wav'); sf.write('sfx/whoosh.wav', x[:int(1.73*sr)], sr)                   # whoosh = the fire from the LORD, the whole 1.73 s take (peak at 0.26 s)
x, sr = sf.read('sfx/raw/large.wav'); sf.write('sfx/fire_b.wav', x[int(3.0*sr):int(8.0*sr)], sr)          # fire_b = the fire on the altar, 3.0 - 8.0 s (5.0 s)
x, sr = sf.read('sfx/raw/cheer.wav'); sf.write('sfx/cheer.wav', x[:int(3.0*sr)], sr)                      # cheer = the shout for joy, the first 3.0 s of the take (peak at 1.62 s)
PY
