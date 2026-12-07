"""MIX BRIEF - Episode 81, Exodus 31 'Hands That Make'.  Run: python3 mix_ep81.py [OUTDIR]
PLACE = the narration windows of the shot plan (g11/tools_ep81/data81.py).  Effects are earshot designs (ep81_audio/sfx_commands.sh); no chisel / stone-slab sound exists in earshot, so none is used."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 8.3, 'b1': 15.6, 'b2': 22.0, 'c1': 29.6, 'c2': 37.8, 'd1': 45.2, 'd2': 51.4, 'h1': 62.4, 'h2': 67.0, 'h3': 71.5, 'h4': 79.0, 'i': 85.4}
CUES = [
    dict(name='wind over open land (mount, the call)', file='wind', kind='amb', at=0.0, gain=.5, fade_in=1.2, fade_out=2.5),
    dict(name='hammer on wood at "gold"', file='hammer', at=('b1', 'gold', 0, -.12), gain=.5, pan=-.2),
    dict(name='hammer on wood at "carve"', file='hammer', at=('b1', 'carve', 0, -.1), gain=.42, pan=.2),
    dict(name='night crickets (the Sabbath, the seventh day)', file='night', kind='amb', at=37.7, gain=.6, fade_in=1.6, fade_out=2.0),
    dict(name='distant thunder, peak on "Sinai"', file='rumble', at=('d2', 'sinai', 0, -3.22), gain=.4, fade_in=1.2),
    dict(name='low impact on "tablets"', file='impact', at=('d2', 'tablets', 0, -.13), gain=.75),
    dict(name='low impact at the story/reflection hinge', file='thud', at=59.3, gain=.95),
    dict(name='breath rise into the question', file='breath', at=('i', 'what', 0, -1.47), gain=.55),
]
def cfg(out): return dict(ep=81, vo_dir='/home/claude/vo/out_ep81/', asr_json='/home/claude/ep81_audio/asr.json', music='/home/claude/score/out/ep81/music.wav',
                          sfx_dir='/home/claude/ep81_audio/sfx/', out_dir=out, final='ep81_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.55)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep81_mix/'))
