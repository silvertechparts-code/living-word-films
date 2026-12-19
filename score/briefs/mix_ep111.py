"""MIX BRIEF - Episode 111, Leviticus 21 'Those Who Serve'.  Run: python3 mix_ep111.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs111.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep111.sh, --seed 111), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): a small pour of water at the basin as the priest washes under 'they shall be holy' (water/pour, 2.2 s); two footsteps on gravel as the priest carries the offerings, under 'bring the LORD's offerings' (step/pebbles, cut 1.7 s); one drop of water for the anointing oil under each 'oil' (water/drop, 0.3 s), the only sound the oil makes.
Nothing under the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep111_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 7.5, 'b1': 18.8, 'b2': 25.4, 'c1': 34.5, 'c2': 41.4, 'd1': 47.2, 'd2': 53.6, 'h1': 62.0, 'h2': 68.0, 'h3': 74.0, 'h4': 80.0, 'i': 85.2}
CUES = [
    dict(name='a small pour of water at the basin under "they shall be holy" (2.2 s)', file='pour2', at=25.55, gain=.24, pan=.1, kind='sfx', fade_in=.02, fade_out=.3),
    dict(name='two footsteps on gravel as the priest carries the offerings (1.7 s)', file='steps2', at=29.70, gain=.30, pan=-.1, kind='sfx', fade_in=.02, fade_out=.25),
    dict(name='one drop of water for the oil at "oil" (0.3 s)', file='drop2', at=37.30, gain=.30, pan=.05, kind='sfx', fade_in=.005, fade_out=.1),
    dict(name='one drop of water for the oil at "oil" (0.3 s)', file='drop2', at=50.15, gain=.30, pan=.05, kind='sfx', fade_in=.005, fade_out=.1),
]
def cfg(out): return dict(ep=111, vo_dir='/home/claude/vo/out_ep111/', asr_json='/home/claude/ep111_audio/asr.json', music='/home/claude/score/out/ep111/music.wav',
                          sfx_dir='/home/claude/ep111_audio/sfx/', out_dir=out, final='ep111_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep111_mix/'))
