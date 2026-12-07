"""MIX BRIEF - Episode 87, Exodus 37 'Made by Hand'.  Run: python3 mix_ep87.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs87.py PLACE).  Effects are earshot designs (ep87_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a few hammer knocks on wood under "Bezalel made the ark of acacia wood", one tiny metal tick on "cast" (the gold rings), one wooden knock on "table", and a small fire crackling quietly from the lampstand to the perfumer (the lamps, the altar, the incense).
Nothing under the cherubim (the hush), nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 9.0, 'b1': 15.9, 'b2': 23.4, 'c1': 30.2, 'c2': 38.3, 'd1': 46.2, 'd2': 54.5, 'h1': 62.4, 'h2': 67.4, 'h3': 72.9, 'h4': 78.1, 'i': 85.4}
CUES = [
    dict(name='hammer knocks on wood ("acacia wood": the knock lands on "wood")', file='hammer', at=('a1', 'wood', 0, -1.7), gain=.55, pan=.2),
    dict(name='tiny metal tick on "cast" (the gold rings)', file='ting', at=('a2', 'cast', 0, -.02), gain=.6, pan=.15),
    dict(name='wooden knock on "table"', file='knock', at=('c1', 'table', 0, -.02), gain=.55, pan=-.15),
    dict(name='small fire crackling quietly (the lamps, the altar, the incense: 44 - 60 s)', file='fire', kind='amb', at=44.0, gain=5.0, fade_in=2.5, fade_out=3.0),
]
def cfg(out): return dict(ep=87, vo_dir='/home/claude/vo/out_ep87/', asr_json='/home/claude/ep87_audio/asr.json', music='/home/claude/score/out/ep87/music.wav',
                          sfx_dir='/home/claude/ep87_audio/sfx/', out_dir=out, final='ep87_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep87_mix/'))
