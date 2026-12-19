# Ep105 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep105_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a quiet camp at evening: wind (the open evening sky at the start), water poured (the neighbour's basin, the woman's basin), a small splash and a dip (the man bathes), cloth rustling (the cloth hung on the line),
# footsteps on gravel (the man and the woman carrying their doves), a small fire (the altar). There is no earshot design for doves: the doves are the flute in the score.
mkdir -p sfx/raw
earshot make "wind blowing over open land" --sound wind/open --seed 105 -o sfx/raw/wind.wav
earshot make "fresh water poured" --sound water/pour --seed 105 -o sfx/raw/pour.wav
earshot make "a small splash in water" --sound splash/small --seed 105 -o sfx/raw/splash.wav
earshot make "something dipped into water" --sound water/plop --seed 105 -o sfx/raw/plop.wav
earshot make "clothing rustling as someone moves" --sound cloth/rustle --seed 105 -o sfx/raw/rustle.wav
earshot make "footsteps on gravel, 4 seconds" --sound step/pebbles --seed 105 -o sfx/raw/pebbles.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
for n in ('pour', 'splash', 'plop', 'rustle', 'pebbles'): cut(n)                          # the whole takes
cut('fire', 0.8, 6.3)                                                                    # fire = 0.8 - 6.3 s (5.5 s)
cut('fire2', 0.8, 4.0, 'fire')                                                                   # fire2 = 0.8 - 4.0 s (3.2 s), the altar while the man's doves are offered
cut('pebbles2', 0.0, 2.7, 'pebbles')                                                                # pebbles2 = the first 2.7 s of the take, one short walk
cut('wind', 2.0, 8.0)                                                                    # wind = 2.0 - 8.0 s (6.0 s)
PY
