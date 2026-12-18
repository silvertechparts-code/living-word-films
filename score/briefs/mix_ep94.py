"""MIX BRIEF - Episode 94, Leviticus 4 'Forgiven After a Mistake'.  Run: python3 mix_ep94.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs94.py PLACE).  Effects are earshot designs (ep94_audio/sfx_commands.sh), each answer line said "clean" (fire/whoosh 1.73 s peak at .26 s; fire/small 12 s, cut to its 2.0-6.2 s).
Rare and quiet by design: ONE moment of fire, where the fat is burned on the altar: a whoosh of flame ('burned', 20.71 = PLACE 17.35 + the forced-alignment start of "burned", 3.36; the file peaks .26 s in, so it starts at 20.45)
and a small fire under it ('burned on the altar ... the whole community', 20.45 - 24.65, faded in over 1.0 s and out over 1.8 s, so it is almost gone when the next voice section is well under way).  Nothing under the rest of the story, the reflection or the question: the score carries the forgiveness.
The times are the forced-alignment times of the real clips (vo/align/ep94_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 9.1, 'b1': 17.35, 'b2': 23.0, 'c1': 31.1, 'c2': 36.2, 'd1': 44.6, 'd2': 52.5, 'h1': 62.5, 'h2': 69.0, 'h3': 74.2, 'h4': 81.3, 'i': 85.4}
CUES = [
    dict(name='a whoosh of flame: the fat is burned, peak on "burned" (20.71)', file='whoosh', at=20.45, gain=.55, pan=.0, fade_out=.4),
    dict(name='a small fire on the altar under the fat (4.2 s)', file='fire_a', at=20.45, gain=1.5, pan=.0, kind='amb', fade_in=1.0, fade_out=1.8),
]
def cfg(out): return dict(ep=94, vo_dir='/home/claude/vo/out_ep94/', asr_json='/home/claude/ep94_audio/asr.json', music='/home/claude/score/out/ep94/music.wav',
                          sfx_dir='/home/claude/ep94_audio/sfx/', out_dir=out, final='ep94_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep94_mix/'))
