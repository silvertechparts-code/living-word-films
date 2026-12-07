"""MIX BRIEF - Episode 84, Exodus 34 'Gracious and Merciful'.  Run: python3 mix_ep84.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs84.py PLACE).  Effects are earshot designs (ep84_audio/sfx_commands.sh), whole files, each answer line said "clean".
Rare and quiet by design: wind over open land on the climb (it ends before the name is spoken), a rush of air as the LORD comes down in the cloud, one shimmer sweep that lands on "radiant".  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 8.1, 'b1': 13.9, 'b2': 23.0, 'c1': 29.8, 'c2': 38.4, 'd1': 45.6, 'd2': 53.1, 'h1': 62.4, 'h2': 67.4, 'h3': 73.0, 'h4': 78.0, 'i': 85.4}
CUES = [
    dict(name='wind over open land (the hook, the climb)', file='wind', kind='amb', at=0.0, gain=.9, fade_in=1.2, fade_out=3.5),
    dict(name='rush of air at "down" (the LORD came down in a cloud)', file='fall', at=('a2', 'down', 0, -.3), gain=.6, pan=.1),
    dict(name='shimmer sweep that lands on "radiant"', file='shine', at=('d2', 'radiant', 0, -.68), gain=.9, pan=.2),
]
def cfg(out): return dict(ep=84, vo_dir='/home/claude/vo/out_ep84/', asr_json='/home/claude/ep84_audio/asr.json', music='/home/claude/score/out/ep84/music.wav',
                          sfx_dir='/home/claude/ep84_audio/sfx/', out_dir=out, final='ep84_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.47)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep84_mix/'))
