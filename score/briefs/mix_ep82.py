"""MIX BRIEF - Episode 82, Exodus 32 'The Golden Calf'.  Run: python3 mix_ep82.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs82.py PLACE).  Effects are earshot designs (ep82_audio/sfx_commands.sh); no footsteps / descent sound is used (none was made)."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 7.4, 'b1': 15.35, 'b2': 22.05, 'c1': 30.8, 'c2': 37.9, 'd1': 44.6, 'd2': 51.4, 'h1': 62.4, 'h2': 67.0, 'h3': 71.5, 'h4': 78.0, 'i': 85.4}
CUES = [
    dict(name='wind over open land (the mountain, the wait)', file='wind', kind='amb', at=0.0, gain=.5, fade_in=1.2, fade_out=2.5),
    dict(name='coins poured at "gold"', file='coins', at=('a2', 'gold', 0, -.06), gain=.5, pan=-.15),
    dict(name='crowd cheer, the revel (cut with the score at 15.0)', file='crowd', at=('a2', 'rose', 0, -.25), gain=.5, fade_in=.5, fade_out=.25),
    dict(name='thunder roll, peak on "burn" (the LORD\'s anger)', file='thunder', at=('b1', 'burn', 0, -1.67), gain=.55, fade_out=2.5),
    dict(name='rock breaking at "broke" (the tablets)', file='rock', at=('c1', 'broke', 0, -.02), gain=.65),
    dict(name='flame whoosh at "burned" (the calf)', file='whoosh', at=('c2', 'burned', 0, -.2), gain=.5, pan=.1),
    dict(name='fire crackle under burned / ground / powder', file='fire', kind='amb', at=38.0, gain=.5, fade_in=.4, fade_out=1.2),
    dict(name='low impact at the story/reflection hinge', file='thud', at=59.3, gain=.9),
    dict(name='breath rise into the question', file='breath', at=('i', 'what', 0, -1.47), gain=.55),
]
def cfg(out): return dict(ep=82, vo_dir='/home/claude/vo/out_ep82/', asr_json='/home/claude/ep82_audio/asr.json', music='/home/claude/score/out/ep82/music.wav',
                          sfx_dir='/home/claude/ep82_audio/sfx/', out_dir=out, final='ep82_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.55)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep82_mix/'))
