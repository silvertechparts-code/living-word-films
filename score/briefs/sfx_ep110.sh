# Ep110 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep110_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a camp and the people in it: wind over open land under 'the community must not look away', a few footsteps on gravel for the one who is cut off from his people,
# a small pour of water for the milk of the land.
mkdir -p sfx/raw
earshot make "wind blowing softly over open land" --sound wind/open --seed 110 -o sfx/raw/wind.wav
earshot make "footsteps on gravel" --sound step/pebbles --seed 110 -o sfx/raw/steps.wav
earshot make "water poured into a glass" --sound water/pour --seed 110 -o sfx/raw/pour.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('wind2', 2.0, 7.0, 'wind')                                                           # wind2 = 2.0 - 7.0 s (5.0 s), the open camp under 'the community must not look away'
cut('steps2', None, 1.7, 'steps')                                                       # steps2 = the first 1.7 s (two steps on gravel, quiet tail), the one who is cut off
cut('pour2', None, None, 'pour')                                                        # pour2 = the whole pour (2.0 s), the milk
PY
