"""MIX BRIEF - Episode 109, Leviticus 19 'Love Your Neighbor'.  Run: python3 mix_ep109.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs109.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep109.sh, --seed 109), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): wind over open land under 'when you harvest ... the edge of your field' (wind/open, cut 5.0 s); a handful of coins at 'a worker's wages' (coins/handful, 0.64 s); two footsteps on gravel in the pause after 'at stake', before 'do not hate' (step/pebbles, cut 1.7 s).
Nothing under the commandment, the foreigner, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep109_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 8.35, 'b1': 14.1, 'b2': 21.5, 'c1': 28.2, 'c2': 33.3, 'd1': 43.0, 'd2': 51.5, 'h1': 62.0, 'h2': 70.0, 'h3': 74.7, 'h4': 81.2, 'i': 85.2}
CUES = [
    dict(name='wind over open land under the harvest (5.0 s)', file='wind2', at=14.30, gain=1.6, pan=-.05, kind='amb', fade_in=1.0, fade_out=1.4),
    dict(name='a handful of coins at the worker\'s wages (0.64 s)', file='coins2', at=26.00, gain=.30, pan=.1, kind='sfx', fade_in=.01, fade_out=.15),
    dict(name='two footsteps on gravel after "at stake" (1.7 s)', file='steps2', at=41.90, gain=.30, pan=-.1, kind='sfx', fade_in=.02, fade_out=.25),
]
def cfg(out): return dict(ep=109, vo_dir='/home/claude/vo/out_ep109/', asr_json='/home/claude/ep109_audio/asr.json', music='/home/claude/score/out/ep109/music.wav',
                          sfx_dir='/home/claude/ep109_audio/sfx/', out_dir=out, final='ep109_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep109_mix/'))
