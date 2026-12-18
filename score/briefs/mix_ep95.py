"""MIX BRIEF - Episode 95, Leviticus 5 'Say It, and Be Forgiven'.  Run: python3 mix_ep95.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs95.py PLACE).  Effects are earshot designs (ep95_audio/sfx_commands.sh), each answer line said "clean" (fire/small 12 s, cut to its 2.0-6.2 s; step/pebbles 1.67 s, peak .10 s in).
Rare and quiet by design: a small fire on the altar under the lamb ('sin offering ... atonement', 35.3 - 39.5, faded in over 1.0 s and out over 1.8 s), and two short walks: the old man with the doves arrives (41.7, 'he may bring two turtledoves') and the child with the flour arrives (48.3, 'a tenth of an ephah').
Nothing under the rest of the story, the reflection or the question: the score carries the confession and the forgiveness.
The times are the forced-alignment times of the real clips (vo/align/ep95_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 11.0, 'b1': 19.5, 'b2': 27.2, 'c1': 32.3, 'c2': 40.2, 'd1': 46.2, 'd2': 55.3, 'h1': 62.5, 'h2': 67.0, 'h3': 73.6, 'h4': 80.2, 'i': 85.4}
CUES = [
    dict(name='a small fire on the altar under the lamb (4.2 s)', file='fire_a', at=35.3, gain=1.3, pan=.0, kind='amb', fade_in=1.0, fade_out=1.8),
    dict(name='the old man with the doves walks in (1.67 s)', file='steps', at=41.7, gain=.45, pan=.0, fade_out=.5),
    dict(name='the child with the flour walks in (1.67 s)', file='steps', at=48.3, gain=.45, pan=.0, fade_out=.5),
]
def cfg(out): return dict(ep=95, vo_dir='/home/claude/vo/out_ep95/', asr_json='/home/claude/ep95_audio/asr.json', music='/home/claude/score/out/ep95/music.wav',
                          sfx_dir='/home/claude/ep95_audio/sfx/', out_dir=out, final='ep95_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep95_mix/'))
