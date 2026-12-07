# Ep91 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep91_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a hard knock on a wooden crate" --sound hit/wood -o sfx/raw/crate.wav
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a crackling campfire of branches" --sound fire/camp -o sfx/raw/fire.wav
earshot make "footsteps on gravel" --sound step/pebbles -o sfx/raw/steps.wav
