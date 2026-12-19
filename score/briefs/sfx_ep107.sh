# Ep107 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep107_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a day at the tent of meeting where life is brought as a gift: a sheep and a goat brought to the tent (bleats), blood splashed on the altar (a small splash), a small fire (the fat burns; the lone man's fire),
# soft footsteps in dry grass (the hunter), a bird's wings (the dove let go).
mkdir -p sfx/raw
earshot make "a sheep bleating" --sound sheep/bleat --seed 107 -o sfx/raw/sheep.wav
earshot make "a goat bleating" --sound goat/bleat --seed 107 -o sfx/raw/goat.wav
earshot make "a small splash in water" --sound splash/small --seed 107 -o sfx/raw/splash.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
earshot make "a soft footstep in dry grass" --sound step/grass --seed 107 -o sfx/raw/grass.wav
earshot make "a bird flapping its wings as it flies off" --sound wings/flap --seed 107 -o sfx/raw/wings.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
for n in ('sheep', 'goat', 'splash', 'grass', 'wings'): cut(n)                           # the whole takes
cut('fire2', 0.8, 4.0, 'fire')                                                           # fire2 = 0.8 - 4.0 s (3.2 s), the fat burning on the altar
cut('fire3', 6.0, 8.6, 'fire')                                                           # fire3 = 6.0 - 8.6 s (2.6 s), the lone man's small fire
PY
