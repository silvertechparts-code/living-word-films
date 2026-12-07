# Ep88 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep88_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "a hammer driving a nail into wood, a few hard knocks" --sound hammer/nail -o sfx/raw/hammer.wav
earshot make "a flag of cloth flapping once in the wind" --sound whoosh/cloth -o sfx/raw/cloth.wav
earshot make "a coin falling into a cup" --sound coin/cup -o sfx/raw/coin.wav
earshot make "water poured into a glass, the pitch rising as it fills" --sound water/pour -o sfx/raw/water.wav
