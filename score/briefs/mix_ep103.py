"""MIX BRIEF - Episode 103, Leviticus 13 'Outside the Camp'.  Run: python3 mix_ep103.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs103.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep103.sh, --seed 103), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): a small fire under the priest at the altar (fire/small, 5.5 s); a dip in water as the clothes are washed (water/plop, 1.21 s, its peak 0.03 s in);
cloth torn on 'torn clothes' (cloth/tear, 1.13 s, its peak 0.77 s in lands on 'torn'); footsteps on gravel as the man walks to his shelter (step/pebbles, 4.0 s); wind over open land under 'lives alone, outside the camp' (wind/open, 8.0 s).
Nothing under the three lonely things (74-77), the answer or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep103_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 11.0, 'b1': 17.2, 'b2': 24.1, 'c1': 32.6, 'c2': 36.3, 'd1': 43.2, 'd2': 53.1, 'h1': 62.0, 'h2': 67.9, 'h3': 72.4, 'h4': 78.6, 'i': 85.4}
CUES = [
    dict(name='a small fire under the priest at the altar (5.5 s)', file='fire', at=11.20, gain=5.5, pan=-.1, kind='amb', fade_in=1.0, fade_out=1.6),
    dict(name='a dip in water as he washes his clothes (1.21 s; peak 0.03 s in)', file='plop', at=30.55, gain=1.0, pan=.15, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='cloth torn on the torn clothes (1.13 s; peak 0.77 s in)', file='tear', at=44.37, gain=1.2, pan=-.1, kind='sfx', fade_in=.05, fade_out=.4),
    dict(name='footsteps on gravel to the shelter (4.0 s)', file='pebbles', at=53.40, gain=1.0, pan=.1, kind='sfx', fade_in=.3, fade_out=1.0),
    dict(name='wind over open land, alone outside the camp (8.0 s)', file='wind', at=55.60, gain=3.8, pan=.0, kind='amb', fade_in=1.4, fade_out=1.8),
]
def cfg(out): return dict(ep=103, vo_dir='/home/claude/vo/out_ep103/', asr_json='/home/claude/ep103_audio/asr.json', music='/home/claude/score/out/ep103/music.wav',
                          sfx_dir='/home/claude/ep103_audio/sfx/', out_dir=out, final='ep103_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep103_mix/'))
