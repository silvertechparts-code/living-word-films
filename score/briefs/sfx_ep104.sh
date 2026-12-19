# Ep104 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep104_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a rite of water and birds and a welcome: footsteps on gravel (the priest goes out of the camp), fresh water poured, something dipped into water (the two dips of the bundle), a small drip (the seven sprinklings), a small bird chirping (the living bird is let go),
# wind over open land (the bird flies into the open country), a small splash (he bathes), a lamb bleating (the lambs of the eighth day), a small fire (the altar on the eighth day).
mkdir -p sfx/raw
earshot make "footsteps on gravel, 4 seconds" --sound step/pebbles --seed 104 -o sfx/raw/pebbles.wav
earshot make "fresh water poured" --sound water/pour --seed 104 -o sfx/raw/pour.wav
earshot make "something dipped into water" --sound water/plop --seed 104 -o sfx/raw/plop.wav
earshot make "a single drop of water" --sound drip/plink --seed 104 -o sfx/raw/drip.wav
earshot make "a small bird chirping" --sound chirp/robin --seed 104 -o sfx/raw/chirp.wav
earshot make "wind blowing over open land" --sound wind/open --seed 104 -o sfx/raw/wind.wav
earshot make "a small splash in water" --sound splash/small --seed 104 -o sfx/raw/splash.wav
earshot make "a lamb bleating" --sound sheep/bleat --seed 104 -o sfx/raw/bleat.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None):
    x, sr = sf.read(f'sfx/raw/{name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
for n in ('pebbles', 'pour', 'plop', 'drip', 'chirp', 'splash', 'bleat'): cut(n)           # the whole takes
cut('fire', 0.8, 6.3)                                                                    # fire = 0.8 - 6.3 s (5.5 s)
cut('wind', 2.0, 8.0)                                                                    # wind = 2.0 - 8.0 s (6.0 s)
PY
