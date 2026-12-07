# Ep89 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep89_audio/ ; raw takes go to sfx/raw/, the cues to sfx/.
mkdir -p sfx/raw
earshot make "a soft knock on a wooden block" --sound knock/desk -o sfx/raw/loom.wav
earshot make "clothing rustling as someone moves" --sound cloth/rustle -o sfx/raw/cloth.wav
earshot make "a hard knock on a wooden crate" --sound hit/wood -o sfx/raw/crate.wav
