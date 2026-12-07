"""MIX BRIEF - Episode 83, Exodus 33 'Face to Face'.  Run: python3 mix_ep83.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs83.py PLACE).  Effects are earshot designs (ep83_audio/sfx_commands.sh), whole files, each answer line said "clean".
Rare and quiet by design: a mountain wind in the hook, a cloth flap at the tent, a soft whoosh as the cloud comes down, a shimmer sweep as the light goes by, a breath into the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 9.2, 'b1': 15.5, 'b2': 24.7, 'c1': 30.8, 'c2': 39.0, 'd1': 45.2, 'd2': 52.5, 'h1': 62.4, 'h2': 67.2, 'h3': 72.4, 'h4': 78.0, 'i': 85.4}
CUES = [
    dict(name='wind on the mountain (the hook, the mourning)', file='wind', kind='amb', at=0.0, gain=.45, fade_in=1.2, fade_out=3.5),
    dict(name='cloth flap at "tent" (the tent is pitched)', file='cloth', at=('b1', 'tent', 0, -.24), gain=.55, pan=-.15),
    dict(name='soft whoosh at "down" (the cloud comes down)', file='soft', at=('b1', 'down', 0, -.24), gain=.5, pan=.1),
    dict(name='shimmer sweep at "back" (the light goes by)', file='sweep', at=('d2', 'back', 0, -.68), gain=.4, pan=.2),
    dict(name='breath rise into the question', file='breath', at=('i', 'what', 0, -1.47), gain=.55),
]
def cfg(out): return dict(ep=83, vo_dir='/home/claude/vo/out_ep83/', asr_json='/home/claude/ep83_audio/asr.json', music='/home/claude/score/out/ep83/music.wav',
                          sfx_dir='/home/claude/ep83_audio/sfx/', out_dir=out, final='ep83_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.47)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep83_mix/'))
