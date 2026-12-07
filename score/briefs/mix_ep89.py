"""MIX BRIEF - Episode 89, Exodus 39 'Just as the LORD Commanded'.  Run: python3 mix_ep89.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs89.py PLACE).  Effects are earshot designs (ep89_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a knock on a wooden block as the loom's beam falls on "woven" (the ephod, and again the robe), a rustle of cloth on "tunics" (the garments), and a wooden crate set down as "everything" is brought "to Moses".
Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 7.49, 'b1': 18.37, 'b2': 25.23, 'c1': 31.1, 'c2': 37.85, 'd1': 46.16, 'd2': 53.77, 'h1': 62.5, 'h2': 69.2, 'h3': 72.6, 'h4': 77.4, 'i': 85.4}
CUES = [
    dict(name='a knock on a wooden block: the loom, on "woven" (the ephod)', file='loom', at=('a2', 'woven', 0, -.03), gain=.4, pan=-.2),
    dict(name='a knock on a wooden block: the loom, on "woven" (the robe)', file='loom', at=('b2', 'woven', 0, -.03), gain=.4, pan=.2),
    dict(name='a rustle of cloth on "tunics"', file='cloth', at=('c1', 'tunics', 0, -.1), gain=.4, pan=-.15),
    dict(name='a wooden crate set down on "Moses" (everything brought to Moses)', file='crate', at=('d1', 'moses', 0, -.02), gain=.35, pan=.1),
]
def cfg(out): return dict(ep=89, vo_dir='/home/claude/vo/out_ep89/', asr_json='/home/claude/ep89_audio/asr.json', music='/home/claude/score/out/ep89/music.wav',
                          sfx_dir='/home/claude/ep89_audio/sfx/', out_dir=out, final='ep89_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep89_mix/'))
