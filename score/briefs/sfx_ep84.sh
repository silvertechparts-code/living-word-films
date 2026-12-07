# Ep84 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep84_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "wind blowing over open land, 12 seconds" --sound wind/open -o sfx/raw/wind.wav
earshot make "a rush of air falling away and fading out" --sound fall/air -o sfx/raw/fall.wav
earshot make "a shimmer sweeping across from one side to the other" --sound shine/sweep -o sfx/raw/shine.wav
