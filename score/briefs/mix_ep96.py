"""MIX BRIEF - Episode 96, Leviticus 6 'Make It Right'.  Run: python3 mix_ep96.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs96.py PLACE).  Effects are earshot designs (ep96_audio/sfx_commands.sh), each answer line said "clean" (fire/small 12 s, cut to 2.0-8.6 s and, from a second take, 3.0-7.2 s; step/pebbles 1.67 s, peak .10 s in).
Rare and quiet by design: the altar fire through the night ('the burnt offering stays on the altar all night ... the fire is kept burning', 29.9 - 36.5, faded in over 1.4 s and out over 2.0 s), the priest walking the ashes out ('carries them to a clean place outside the camp', 41.9 and 43.2),
and the morning fire ('every morning he adds wood. The altar fire shall be kept burning', 48.4 - 52.6, faded in over 1.0 s and out over 1.8 s).
Nothing under the wrong, the restitution, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep96_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 9.2, 'b1': 14.3, 'b2': 20.4, 'c1': 29.2, 'c2': 37.0, 'd1': 46.3, 'd2': 53.2, 'h1': 62.5, 'h2': 70.3, 'h3': 75.6, 'h4': 82.0, 'i': 85.4}
CUES = [
    dict(name='the altar fire through the night (6.6 s)', file='fire_a', at=29.9, gain=3.0, pan=.0, kind='amb', fade_in=1.4, fade_out=2.0),
    dict(name='the priest walks the ashes out, first steps (1.67 s)', file='steps', at=41.9, gain=.45, pan=.0, fade_out=.5),
    dict(name='the priest walks the ashes out, further steps (1.67 s)', file='steps', at=43.2, gain=.40, pan=.0, fade_out=.5),
    dict(name='the morning fire, wood added (4.2 s)', file='fire_b', at=48.4, gain=4.5, pan=.0, kind='amb', fade_in=1.0, fade_out=1.8),
]
def cfg(out): return dict(ep=96, vo_dir='/home/claude/vo/out_ep96/', asr_json='/home/claude/ep96_audio/asr.json', music='/home/claude/score/out/ep96/music.wav',
                          sfx_dir='/home/claude/ep96_audio/sfx/', out_dir=out, final='ep96_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep96_mix/'))
