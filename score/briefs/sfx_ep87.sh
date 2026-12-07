# Ep87 sound effects (earshot skill, real designs by id; each answer line must say "clean").  Run from ep87_audio/ ; raw takes go to sfx/raw/, the trimmed cues to sfx/.
mkdir -p sfx/raw
earshot make "a hammer driving a nail into wood, a few hard knocks" --sound hammer/nail -o sfx/raw/hammer.wav
earshot make "a small metallic tick, a tiny gold ring struck" --sound tick/metal -o sfx/raw/ting.wav
earshot make "a hard knock on a wooden crate" --sound hit/wood -o sfx/raw/knock.wav
earshot make "a small fire crackling quietly, 12 seconds" --sound fire/small -o sfx/raw/fire.wav
