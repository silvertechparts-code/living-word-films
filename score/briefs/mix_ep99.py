"""MIX BRIEF - Episode 99, Leviticus 9 'The Glory Appeared'.  Run: python3 mix_ep99.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs99.py PLACE).  Effects are earshot designs (ep99_audio/sfx_commands.sh), each answer line said "clean" (reworded where a word was not understood: 'a big fire burning', 'a cheer and whoop').
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): the dawn fire on the altar (fire/small, 0.0 - 4.3 s, faded in over 0.6 s and out over 1.2 s); the fire from the LORD (a whoosh of flame whose peak lands in the pause before 'fire', then the big fire burning under 'consumed ... on the altar', faded in over 0.6 s and out over 1.4 s); the shout for joy (a cheer and whoop, 3.0 s, swelling under 'shouted for joy', faded in over 0.6 s and out over 1.2 s; very quiet so that the voice stays 9 dB above the bed).
Nothing under the animals, the standing community, the offerings, the blessing, the tent, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep99_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 6.5, 'b1': 15.0, 'b2': 21.3, 'c1': 30.0, 'c2': 36.4, 'd1': 46.5, 'd2': 56.6, 'h1': 62.5, 'h2': 69.6, 'h3': 74.2, 'h4': 81.4, 'i': 85.4}
CUES = [
    dict(name='the dawn fire on the altar (4.3 s)', file='fire_a', at=0.0, gain=10.0, pan=-.1, kind='amb', fade_in=.6, fade_out=1.2),
    dict(name='the fire from the LORD, whoosh (1.7 s; peak 0.26 s in)', file='whoosh', at=49.30, gain=1.1, pan=.0, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='the fire on the altar, big fire burning (5.0 s)', file='fire_b', at=50.50, gain=2.9, pan=.0, kind='amb', fade_in=.6, fade_out=1.4),
    dict(name='the shout for joy, cheer and whoop (3.0 s)', file='cheer', at=58.30, gain=1.6, pan=.0, kind='amb', fade_in=.6, fade_out=1.2),
]
def cfg(out): return dict(ep=99, vo_dir='/home/claude/vo/out_ep99/', asr_json='/home/claude/ep99_audio/asr.json', music='/home/claude/score/out/ep99/music.wav',
                          sfx_dir='/home/claude/ep99_audio/sfx/', out_dir=out, final='ep99_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep99_mix/'))
