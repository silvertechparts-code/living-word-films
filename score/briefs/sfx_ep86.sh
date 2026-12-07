# Ep86 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep86_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "birds singing in a forest at dawn, 20 seconds" --sound forest/morning -o sfx/raw/birds.wav
earshot make "a soft cloth curtain rustling as it is hung" --sound cloth/rustle -o sfx/raw/cloth.wav
earshot make "a hammer driving a nail into wood, a few knocks" --sound hammer/nail -o sfx/raw/hammer.wav
earshot make "a small metallic coin clink" --sound tick/metal -o sfx/raw/clink.wav
