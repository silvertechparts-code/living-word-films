# Ep106 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep106_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a day of atonement at the dwelling and a goat led far away: water poured (Aaron bathes), a small fire (the coals for the incense), single water drops (the blood sprinkled before the cover),
# footsteps on gravel (the man leading the goat), a goat bleating (the live goat), wind over open land (the wilderness, the isolated place).
mkdir -p sfx/raw
earshot make "fresh water poured" --sound water/pour --seed 106 -o sfx/raw/pour.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
earshot make "a single drop of water falling" --sound water/drop --seed 106 -o sfx/raw/drop.wav
earshot make "footsteps on gravel, 4 seconds" --sound step/pebbles --seed 106 -o sfx/raw/pebbles.wav
earshot make "a goat bleating" --sound goat/bleat --seed 106 -o sfx/raw/bleat.wav
earshot make "wind blowing over open land" --sound wind/open --seed 106 -o sfx/raw/wind.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
for n in ('pour', 'drop', 'bleat'): cut(n)                                                # the whole takes
cut('fire2', 0.8, 4.0, 'fire')                                                           # fire2 = 0.8 - 4.0 s (3.2 s), the coals taken for the incense
cut('pebbles2', 0.0, 2.7, 'pebbles')                                                     # pebbles2 = the first 2.7 s of the take, one short walk
cut('wind', 2.0, 8.0)                                                                    # wind = 2.0 - 8.0 s (6.0 s)
PY
