"""MIX BRIEF - Episode 104, Leviticus 14 'Welcomed Back'.  Run: python3 mix_ep104.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs104.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep104.sh, --seed 104; the fire seed 5), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): footsteps on gravel as the priest goes out of the camp (step/pebbles, 4.0 s); fresh water poured (water/pour, 2.19 s) as the bird is killed over it (nothing else is heard of the killing); a dip in water at the two dips of the bundle (water/plop, 1.3 s, peak 0.14 s in);
seven small drops, one with each sprinkling (drip/plink, 0.24 s); a small bird chirping as the living bird is let go (chirp/robin, 1.8 s) and wind over open land as it flies (wind/open, 6.0 s); the clothes washed (water/plop) and the bath (splash/small, 0.56 s);
a lamb bleating on 'lambs' and on 'one lamb' (sheep/bleat, 0.85 s); a small fire under the priest at the altar on the eighth day (fire/small, 5.5 s).
Nothing under the seven days, the three marks, the atonement, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep104_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 8.9, 'b1': 16.1, 'b2': 27.0, 'c1': 32.9, 'c2': 40.8, 'd1': 49.8, 'd2': 55.9, 'h1': 62.0, 'h2': 67.5, 'h3': 72.0, 'h4': 78.4, 'i': 85.4}
CUES = [
    dict(name='footsteps on gravel as the priest goes out (4.0 s)', file='pebbles', at=4.75, gain=1.0, pan=-.1, kind='sfx', fade_in=.3, fade_out=1.0),
    dict(name='fresh water poured (2.19 s; peak 1.06 s in)', file='pour', at=16.60, gain=.6, pan=.1, kind='sfx', fade_in=.05, fade_out=.5),
    dict(name='the bundle dipped in the water, first dip (1.3 s; peak 0.14 s in)', file='plop', at=19.25, gain=.6, pan=.1, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='the bundle dipped in the water, second dip (1.3 s)', file='plop', at=23.15, gain=.55, pan=.1, kind='sfx', fade_in=.02, fade_out=.5),
] + [dict(name='drop %d of the seven sprinklings (0.24 s)' % (k + 1), file='drip', at=round(24.40 + .42 * k, 2), gain=.75, pan=round(-.15 + .05 * k, 2), kind='sfx', fade_in=.005, fade_out=.1) for k in range(7)] + [
    dict(name='a small bird as the living bird is let go (1.8 s)', file='chirp', at=30.10, gain=.7, pan=.1, kind='sfx', fade_in=.05, fade_out=.5),
    dict(name='wind over open land as it flies (6.0 s)', file='wind', at=29.90, gain=3.0, pan=.0, kind='amb', fade_in=1.0, fade_out=2.4),
    dict(name='the clothes washed in the pond (1.3 s)', file='plop', at=33.05, gain=.9, pan=.15, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='a small splash as he bathes (0.56 s)', file='splash', at=34.65, gain=1.0, pan=.15, kind='sfx', fade_in=.01, fade_out=.3),
    dict(name='a lamb bleating on lambs (0.85 s)', file='bleat', at=42.05, gain=.9, pan=-.1, kind='sfx', fade_in=.02, fade_out=.3),
    dict(name='a small fire under the priest at the altar (5.5 s)', file='fire', at=44.40, gain=5.5, pan=-.1, kind='amb', fade_in=1.0, fade_out=1.6),
    dict(name='a lamb bleating on one lamb (0.85 s)', file='bleat', at=51.80, gain=.8, pan=.1, kind='sfx', fade_in=.02, fade_out=.3),
]
def cfg(out): return dict(ep=104, vo_dir='/home/claude/vo/out_ep104/', asr_json='/home/claude/ep104_audio/asr.json', music='/home/claude/score/out/ep104/music.wav',
                          sfx_dir='/home/claude/ep104_audio/sfx/', out_dir=out, final='ep104_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep104_mix/'))
