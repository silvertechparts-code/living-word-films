# Ep83 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep83_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "high wind on a mountain, 12 seconds" --sound wind/mountain -o sfx/raw/wind.wav
earshot make "a cloth flapping once in the wind" --sound whoosh/cloth -o sfx/raw/cloth.wav
earshot make "a soft short whoosh" --sound whoosh/soft -o sfx/raw/soft.wav
earshot make "a shimmer sweeping across from one side to the other" --sound shine/sweep -o sfx/raw/sweep.wav
earshot make "a breath of air rising" --sound rise/breath -o sfx/raw/breath.wav
