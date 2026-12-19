# Ep108 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep108_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
# Designs for a family under its awning at dusk and the open land around it: wind over open land (Egypt behind, Canaan ahead), the small fire of the family's lamp,
# the same small fire again as the torches at the town gate (the nations that lived there).
mkdir -p sfx/raw
earshot make "wind blowing softly over open land" --sound wind/open --seed 108 -o sfx/raw/wind.wav
earshot make "a small fire crackling quietly" --sound fire/small --seed 5 -o sfx/raw/fire.wav
python3 - <<'PY'
import soundfile as sf
def cut(name, a=None, b=None, src=None):
    x, sr = sf.read(f'sfx/raw/{src or name}.wav'); i = 0 if a is None else int(a * sr); j = len(x) if b is None else int(b * sr); sf.write(f'sfx/{name}.wav', x[i:j], sr)
cut('wind2', 2.0, 7.0, 'wind')                                                           # wind2 = 2.0 - 7.0 s (5.0 s), the open land around the camp
cut('fire2', 0.8, 4.0, 'fire')                                                           # fire2 = 0.8 - 4.0 s (3.2 s), the family's lamp
cut('fire3', 7.0, 10.0, 'fire')                                                          # fire3 = 7.0 - 10.0 s (3.0 s), the torches at the town gate (past the one loud log crack at 5.5 - 7.0 s)
PY
