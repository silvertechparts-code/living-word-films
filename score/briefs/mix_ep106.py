"""MIX BRIEF - Episode 106, Leviticus 16 'Carried Far Away'.  Run: python3 mix_ep106.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs106.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep106.sh, --seed 106; the fire seed 5), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): water poured as Aaron bathes (water/pour, 2.30 s, peak 1.17 s in); a small fire for the coals of the incense (fire/small, 3.2 s); three single water drops as the blood is sprinkled before the cover (water/drop, 0.29 s);
footsteps on gravel as the man leads the goat (step/pebbles, the first 2.7 s); one bleat of the live goat in the pause before 'and it carries their sins' (goat/bleat, 1.52 s, peak 0.14 s in); wind over open land as the goat goes far away (wind/open, 6.0 s).
Nothing under the lots, the lasting law, the cleansing, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep106_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 9.5, 'b1': 17.0, 'b2': 24.0, 'c1': 30.3, 'c2': 35.5, 'd1': 41.8, 'd2': 48.8, 'h1': 62.0, 'h2': 69.0, 'h3': 73.6, 'h4': 78.4, 'i': 85.4}
CUES = [
    dict(name='water poured as Aaron bathes (2.30 s; peak 1.17 s in)', file='pour', at=10.60, gain=.5, pan=.15, kind='sfx', fade_in=.05, fade_out=.5),
    dict(name='a small fire for the coals (3.2 s)', file='fire2', at=25.20, gain=5.5, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='a drop as the blood is sprinkled (0.29 s)', file='drop', at=28.72, gain=.6, pan=.05, kind='sfx', fade_in=.005, fade_out=.2),
    dict(name='a second drop (0.29 s)', file='drop', at=28.95, gain=.55, pan=.1, kind='sfx', fade_in=.005, fade_out=.2),
    dict(name='a third drop (0.29 s)', file='drop', at=29.22, gain=.5, pan=.0, kind='sfx', fade_in=.005, fade_out=.2),
    dict(name='footsteps on gravel as the man leads the goat (2.7 s)', file='pebbles2', at=41.85, gain=.9, pan=-.1, kind='sfx', fade_in=.3, fade_out=.9),
    dict(name='one bleat of the live goat in the pause (1.52 s; peak 0.14 s in)', file='bleat', at=44.05, gain=.55, pan=-.3, kind='sfx', fade_in=.02, fade_out=.8),
    dict(name='wind over open land as the goat goes far away (6.0 s)', file='wind', at=45.20, gain=3.0, pan=.0, kind='amb', fade_in=1.4, fade_out=2.6),
]
def cfg(out): return dict(ep=106, vo_dir='/home/claude/vo/out_ep106/', asr_json='/home/claude/ep106_audio/asr.json', music='/home/claude/score/out/ep106/music.wav',
                          sfx_dir='/home/claude/ep106_audio/sfx/', out_dir=out, final='ep106_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep106_mix/'))
