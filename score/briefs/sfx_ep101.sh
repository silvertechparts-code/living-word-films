# Ep101 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep101_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# New designs for the creatures: a small stream (the water creatures), a wing flap and a crow caw (the birds), crickets (the insects), open-land wind (the carcass and the evening).  --seed 101
mkdir -p sfx/raw
earshot make "a small stream running over stones" --sound stream/brook --seed 101 -o sfx/raw/brook.wav
earshot make "a bird flapping its wings as it flies off" --sound wings/flap --seed 101 -o sfx/raw/wings.wav
earshot make "a crow cawing" --sound crow/caw --seed 101 -o sfx/raw/crow.wav
earshot make "crickets chirping" --sound night/crickets --seed 101 -o sfx/raw/crickets.wav
earshot make "wind blowing over open land" --sound wind/open --seed 101 -o sfx/raw/wind.wav
python3 - <<'PY'
import soundfile as sf
x, sr = sf.read('sfx/raw/brook.wav'); sf.write('sfx/brook.wav', x[int(3.0*sr):int(9.0*sr)], sr)             # brook = the stream under the water creatures, 3.0 - 9.0 s (6.0 s)
x, sr = sf.read('sfx/raw/wings.wav'); sf.write('sfx/wings.wav', x, sr)                                      # wings = the whole take
x, sr = sf.read('sfx/raw/crow.wav'); sf.write('sfx/crow.wav', x, sr)                                        # crow = the whole take
x, sr = sf.read('sfx/raw/crickets.wav'); sf.write('sfx/crickets.wav', x[int(4.0*sr):int(8.5*sr)], sr)       # crickets = 4.0 - 8.5 s (4.5 s)
x, sr = sf.read('sfx/raw/wind.wav'); sf.write('sfx/wind.wav', x[int(2.0*sr):int(8.0*sr)], sr)               # wind = 2.0 - 8.0 s (6.0 s)
PY
