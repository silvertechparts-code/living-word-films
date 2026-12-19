# Ep111 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep111_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a sanctuary and those who serve in it: a small pour of water at the basin where the priest washes under 'they shall be holy', a few footsteps on gravel for the priest who carries
# the offerings ('bring the LORD's offerings'), one drop of water for the anointing oil under 'oil' (the drop is the only sound the oil makes).
mkdir -p sfx/raw
earshot make "water poured into a glass" --sound water/pour --seed 111 -o sfx/raw/pour.wav
earshot make "footsteps on gravel" --sound step/pebbles --seed 111 -o sfx/raw/steps.wav
earshot make "a single drop of water" --sound water/drop --seed 111 -o sfx/raw/drop.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('pour2', None, None, 'pour')                                                        # pour2 = the whole pour, the basin
cut('steps2', None, 1.7, 'steps')                                                       # steps2 = the first 1.7 s (two steps on gravel, quiet tail), the carrier
cut('drop2', None, None, 'drop')                                                        # drop2 = the whole drop, the oil
PY
