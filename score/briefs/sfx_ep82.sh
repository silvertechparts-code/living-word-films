# Ep82 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep82_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "wind blowing over open land, 12 seconds" --sound wind/open -o sfx/raw/wind.wav
earshot make "a handful of coins poured onto a table, jingling" --sound coins/handful -o sfx/raw/coins.wav
earshot make "a crowd cheering and whooping" --sound crowd/cheer -o sfx/raw/crowd.wav
earshot make "a long low roll of distant thunder" --sound thunder/roll -o sfx/raw/thunder.wav
earshot make "a rock cracking and crumbling" --sound break/rock -o sfx/raw/rock.wav
earshot make "a big open bass drum booming" --sound kick/deep -o sfx/raw/boom.wav
earshot make "a crackling campfire of branches" --sound fire/camp -o sfx/raw/fire.wav
earshot make "a burst of flame whooshing up" --sound fire/whoosh -o sfx/raw/whoosh.wav
earshot make "a soft low impact thud" -o sfx/raw/thud.wav
earshot make "a breath rising" -o sfx/raw/breath.wav
python3 prep_sfx82.py   # cut the raw takes to the mix lengths
