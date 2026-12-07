# Ep90 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep90_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a hard knock on a wooden crate" --sound hit/wood -o sfx/raw/crate.wav
earshot make "water poured into a glass" --sound water/pour -o sfx/raw/pour.wav
earshot make "a small fire crackling quietly" --sound fire/small -o sfx/raw/fire.wav
