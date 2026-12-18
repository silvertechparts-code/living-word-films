# Ep102 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep102_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for the courtyard of a new mother: a robin at dawn (the eighth day), wind in the trees (the days of waiting), cloth rustling (she rises), a sheep (the yearling lamb), a wing flap (the doves), footsteps on gravel (she walks to the tent), a small fire (the altar).  --seed 102
mkdir -p sfx/raw
earshot make "a robin chirping and twittering" --sound chirp/robin --seed 102 -o sfx/raw/robin.wav
earshot make "wind in the trees" --sound wind/trees --seed 102 -o sfx/raw/trees.wav
earshot make "clothing rustling as someone moves" --sound cloth/rustle --seed 102 -o sfx/raw/cloth.wav
earshot make "a sheep bleating" --sound sheep/bleat --seed 102 -o sfx/raw/sheep.wav
earshot make "a bird flapping its wings as it flies off" --sound wings/flap --seed 102 -o sfx/raw/wings.wav
earshot make "footsteps on gravel" --sound step/pebbles --seed 102 -o sfx/raw/pebbles.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 102 -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None):
    x, sr = sf.read(f'sfx/raw/{name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('robin'); cut('cloth'); cut('sheep'); cut('wings'); cut('pebbles')                  # the whole takes
cut('trees', 2.0, 10.0)                                                                  # trees = 2.0 - 10.0 s (8.0 s)
cut('fire', 3.0, 8.5)                                                                    # fire = 3.0 - 8.5 s (5.5 s)
PY
