# Ep109 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep109_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a barley field and the town around it: wind over open land at the harvest (the field's edge), a handful of coins for the worker's wages,
# a few footsteps on gravel for the one who does not stand by.
mkdir -p sfx/raw
earshot make "wind blowing softly over open land" --sound wind/open --seed 109 -o sfx/raw/wind.wav
earshot make "a handful of coins poured onto a table" --sound coins/handful --seed 109 -o sfx/raw/coins.wav
earshot make "footsteps on gravel" --sound step/pebbles --seed 109 -o sfx/raw/steps.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('wind2', 2.0, 7.0, 'wind')                                                           # wind2 = 2.0 - 7.0 s (5.0 s), the open field under the harvest
cut('coins2', None, None, 'coins')                                                       # coins2 = the whole handful (1.0 s), the wages
cut('steps2', None, 1.7, 'steps')                                                       # steps2 = the first 1.7 s (two steps on gravel, quiet tail), the runner
PY
