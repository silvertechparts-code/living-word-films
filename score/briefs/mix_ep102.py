"""MIX BRIEF - Episode 102, Leviticus 12 'A Way Back After Birth'.  Run: python3 mix_ep102.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs102.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep102.sh, --seed 102), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): a robin at dawn for the eighth day (chirp/robin, 2.16 s, its peak 1.17 s in lands on 'eighth'); wind in the trees under the thirty-three days of waiting (wind/trees, 8.0 s);
a cloth rustle just before 'she brings' (cloth/rustle, 0.71 s); footsteps on gravel as she walks to the tent (step/pebbles, 3.89 s); a lamb's bleat in the pause after 'tent of meeting' (sheep/bleat, 0.84 s);
a small fire under the priest at the altar (fire/small, 5.5 s); a dove's wing flap in the pause after 'clean again' (wings/flap, 1.82 s).
Nothing under the poor woman (51.6-61), the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep102_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 6.1, 'b1': 12.4, 'b2': 16.2, 'c1': 27.2, 'c2': 33.6, 'd1': 47.0, 'd2': 51.6, 'h1': 62.0, 'h2': 67.4, 'h3': 72.0, 'h4': 78.6, 'i': 85.4}
CUES = [
    dict(name='a robin at dawn for the eighth day (2.16 s; peak 1.17 s in)', file='robin', at=11.50, gain=1.6, pan=.15, kind='sfx', fade_in=.2, fade_out=.8),
    dict(name='wind in the trees under the days of waiting (8.0 s)', file='trees', at=17.20, gain=3.4, pan=.0, kind='amb', fade_in=1.2, fade_out=1.6),
    dict(name='cloth rustle before she brings the offering (0.71 s)', file='cloth', at=34.85, gain=.9, pan=-.1, kind='sfx', fade_in=.05, fade_out=.3),
    dict(name='footsteps on gravel to the tent (3.89 s)', file='pebbles', at=40.60, gain=1.0, pan=.1, kind='sfx', fade_in=.3, fade_out=1.0),
    dict(name='a lamb bleats after the tent of meeting (0.84 s)', file='sheep', at=45.75, gain=1.1, pan=.2, kind='sfx', fade_in=.05, fade_out=.3),
    dict(name='a small fire under the priest at the altar (5.5 s)', file='fire', at=46.40, gain=5.0, pan=.0, kind='amb', fade_in=1.0, fade_out=1.6),
    dict(name='a dove flaps its wings after clean again (1.82 s; peak 0.17 s in)', file='wings', at=50.45, gain=1.6, pan=.15, kind='sfx', fade_in=.05, fade_out=.6),
]
def cfg(out): return dict(ep=102, vo_dir='/home/claude/vo/out_ep102/', asr_json='/home/claude/ep102_audio/asr.json', music='/home/claude/score/out/ep102/music.wav',
                          sfx_dir='/home/claude/ep102_audio/sfx/', out_dir=out, final='ep102_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep102_mix/'))
