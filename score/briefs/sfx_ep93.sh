# Ep93 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep93_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
earshot make "a small splash of liquid" --sound splash/small -o sfx/raw/splash.wav
