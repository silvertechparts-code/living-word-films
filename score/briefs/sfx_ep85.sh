# Ep85 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep85_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "wind in the trees at dawn, 20 seconds" --sound wind/trees -o sfx/raw/trees.wav
earshot make "a handful of coins poured onto a table, jingling" --sound coins/handful -o sfx/raw/coins.wav
earshot make "clothing rustling as someone moves" --sound cloth/rustle -o sfx/raw/cloth.wav
