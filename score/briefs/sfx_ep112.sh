# Ep112 sound effects: water poured as the priest bathes, two steps on gravel as the lamb is brought.
mkdir -p sfx/raw
earshot make "water poured into a glass" --sound water/pour --seed 112 -o sfx/raw/pour.wav
earshot make "footsteps on gravel" --sound step/pebbles --seed 112 -o sfx/raw/steps.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('pour2', None, None, 'pour')                                                        # pour2 = the whole pour, the basin
cut('steps2', None, 1.7, 'steps')                                                       # steps2 = the first 1.7 s (two steps on gravel, quiet tail), the carrier
PY
