"""MIX BRIEF - Episode 88, Exodus 38 'Mirrors into a Basin'.  Run: python3 mix_ep88.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs88.py PLACE).  Effects are earshot designs (ep88_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a few hammer knocks on wood under "acacia wood" (the altar), one flap of cloth on "hangings" (the court's linen), one coin falling into a cup on "half-shekel" (the census), and a little water poured into a glass as the priests' basin is named in the reflection ("washed").
Nothing under the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 9.6, 'b1': 17.6, 'b2': 25.6, 'c1': 32.6, 'c2': 44.0, 'd1': 47.2, 'd2': 53.3, 'h1': 62.5, 'h2': 68.0, 'h3': 72.6, 'h4': 79.8, 'i': 85.4}
CUES = [
    dict(name='hammer knocks on wood ("acacia wood": the knock lands on "wood")', file='hammer', at=('a1', 'wood', 0, -1.7), gain=.5, pan=.2),
    dict(name='a flap of linen on "hangings"', file='cloth', at=('b1', 'hangings', 0, -.2), gain=.45, pan=-.2),
    dict(name='a coin falling into a cup on "half-shekel"', file='coin', at=('d1', 'half', 0, -.08), gain=.5, pan=.15),
    dict(name='a little water poured into a glass ("where the priests washed")', file='water', at=('h2', 'washed', 0, -1.2), gain=.4, pan=-.1),
]
def cfg(out): return dict(ep=88, vo_dir='/home/claude/vo/out_ep88/', asr_json='/home/claude/ep88_audio/asr.json', music='/home/claude/score/out/ep88/music.wav',
                          sfx_dir='/home/claude/ep88_audio/sfx/', out_dir=out, final='ep88_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep88_mix/'))
