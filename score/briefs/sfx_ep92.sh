# Ep92 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep92_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
# The cues used in the mix are plain slices of the raw takes (checked: each cue file equals the slice of the raw take to within 3e-5 per sample):
#   whoosh = the whole raw whoosh (1.73 s);  fire_a = raw fire 0-8.6 s;  fire_b = raw fire 3-10 s;  fire_c = raw fire 5-12 s
# Equivalent commands (the cue files were first made another way and then compared with these slices):
#   cp sfx/raw/whoosh.wav sfx/whoosh.wav
#   ffmpeg -y -v error -ss 0 -t 8.6 -i sfx/raw/fire.wav sfx/fire_a.wav
#   ffmpeg -y -v error -ss 3 -t 7 -i sfx/raw/fire.wav sfx/fire_b.wav
#   ffmpeg -y -v error -ss 5 -t 7 -i sfx/raw/fire.wav sfx/fire_c.wav
