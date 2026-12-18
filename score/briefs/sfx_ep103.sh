# Ep103 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep103_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a camp and its edge: a small fire (the altar at the start), cloth torn (the torn clothes), something dipped in water (he washes his clothes), wind over open land (alone outside the camp), footsteps on gravel (he walks to the shelter).  --seed 103
mkdir -p sfx/raw
# the fire is seed 5, not 103: the seed-103 take of fire/small was almost silent between its crackles (about -48 dB per second, one loud crackle), so the altar fire could not be heard in the first mix; the seed-5 take is steady (about -38 dB per second)
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
earshot make "a piece of cloth torn apart" --sound cloth/tear --seed 103 -o sfx/raw/tear.wav
earshot make "something dipped into water" --sound water/plop --seed 103 -o sfx/raw/plop.wav
earshot make "wind blowing over open land" --sound wind/open --seed 103 -o sfx/raw/wind.wav
earshot make "footsteps on gravel, 4 seconds" --sound step/pebbles --seed 103 -o sfx/raw/pebbles.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None):
    x, sr = sf.read(f'sfx/raw/{name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('tear'); cut('plop'); cut('pebbles')                                                 # the whole takes
cut('fire', 0.8, 6.3)                                                                    # fire = 0.8 - 6.3 s (5.5 s)
cut('wind', 2.0, 10.0)                                                                   # wind = 2.0 - 10.0 s (8.0 s)
PY
