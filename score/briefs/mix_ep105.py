"""MIX BRIEF - Episode 105, Leviticus 15 'Bring Your Whole Life'.  Run: python3 mix_ep105.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs105.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep105.sh, --seed 105; the fire seed 5), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): wind over open land under the first lines (wind/open, 6.0 s); water poured at the neighbour's basin as the cloth is washed (water/pour, 2.18 s, peak 0.96 s in); a small splash and a dip as the man bathes (splash/small 0.52 s; water/plop 1.25 s, peak 0.14 s in);
footsteps on gravel as the man carries his doves to the priest and as the woman carries hers (step/pebbles, the first 2.7 s); a small fire at the altar while the man's doves are offered (fire/small, 3.2 s); water poured at the woman's basin (water/pour) and cloth rustling as she hangs it (cloth/rustle, 0.70 s, peak 0.21 s in).
There is no earshot design for doves: the doves are the flute in the score. Nothing under the seven lamps, the atonement, the rays, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep105_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 6.7, 'b1': 17.7, 'b2': 23.4, 'c1': 29.8, 'c2': 37.2, 'd1': 42.6, 'd2': 50.9, 'h1': 62.0, 'h2': 69.5, 'h3': 74.3, 'h4': 78.6, 'i': 85.4}
CUES = [
    dict(name='wind over open land under the first lines (6.0 s)', file='wind', at=0.20, gain=3.0, pan=.0, kind='amb', fade_in=1.0, fade_out=2.4),
    dict(name='water poured at the neighbour\'s basin (2.18 s; peak 0.96 s in)', file='pour', at=14.45, gain=.5, pan=.15, kind='sfx', fade_in=.05, fade_out=.5),
    dict(name='a small splash as the man bathes (0.52 s)', file='splash', at=21.20, gain=1.0, pan=.15, kind='sfx', fade_in=.01, fade_out=.3),
    dict(name='a dip in the water as he bathes (1.25 s; peak 0.14 s in)', file='plop', at=21.95, gain=.8, pan=.1, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='footsteps on gravel as the man carries his doves (2.7 s)', file='pebbles2', at=24.35, gain=.9, pan=-.1, kind='sfx', fade_in=.3, fade_out=.9),
    dict(name='a small fire at the altar (3.2 s)', file='fire2', at=26.70, gain=5.5, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='water poured at the woman\'s basin (2.18 s)', file='pour', at=29.70, gain=.5, pan=-.15, kind='sfx', fade_in=.05, fade_out=.5),
    dict(name='cloth rustling as she hangs it (0.70 s; peak 0.21 s in)', file='rustle', at=31.20, gain=1.0, pan=.1, kind='sfx', fade_in=.02, fade_out=.3),
    dict(name='footsteps on gravel as the woman carries her doves (2.7 s)', file='pebbles2', at=45.40, gain=.9, pan=.1, kind='sfx', fade_in=.3, fade_out=.9),
]
def cfg(out): return dict(ep=105, vo_dir='/home/claude/vo/out_ep105/', asr_json='/home/claude/ep105_audio/asr.json', music='/home/claude/score/out/ep105/music.wav',
                          sfx_dir='/home/claude/ep105_audio/sfx/', out_dir=out, final='ep105_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep105_mix/'))
