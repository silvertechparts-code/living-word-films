"""MIX BRIEF - Episode 80 (approved sample).  Reproduces the approved sample mix.  Run: python3 mix_ep80.py [OUTDIR]"""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 9.3, 'b1': 17.4, 'b2': 23.3, 'c1': 31.3, 'c2': 37.9, 'd1': 45.0, 'd2': 53.6, 'h1': 62.4, 'h2': 67.6, 'h3': 71.2, 'h4': 78.0, 'i': 85.4}
CUES = [
    dict(name='wind bed', file='wind', kind='amb', at=0.0, gain=.55, fade_in=1.2, fade_out=1.6),
    dict(name='coin drop on "half-shekel"', file='coin', at=('a2', 'half', 0, 0.0), gain=.6, pan=.25),
    dict(name='water pour on "fill it with water"', file='water', at=('b2', 'fill', 0, 0.0), gain=.55, pan=-.2),
    dict(name='flame ignite on "incense"', file='flame', at=('d1', 'incense', 0, -.21), gain=.5, pan=-.1),
    dict(name='fire crackle bed', file='fire', kind='amb', at=47.5, gain=1.0, fade_in=1.5, fade_out=1.4),
    dict(name='low impact at the story/reflection hinge', file='thud', at=59.3, gain=.95),
    dict(name='breath rise into "You count"', file='breath', at=('h4', 'count', 0, -1.47), gain=.55),
]
def cfg(out): return dict(ep=80, vo_dir='/home/claude/vo/out_ep80/', asr_json='/home/claude/sample80/audio/asr.json', music='/home/claude/sample80/audio/out80/music.wav',
                          sfx_dir='/home/claude/sample80/audio/sfx/', out_dir=out, final='ep80_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.55)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep80_mix/'))
