"""MIX BRIEF - Episode 85, Exodus 35 'Gifts from the Heart'.  Run: python3 mix_ep85.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs85.py PLACE).  Effects are earshot designs (ep85_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: wind in the trees under the hook and the first words of the Sabbath (it is gone before "a sabbath of complete rest", which is left to the score alone), a small jingle of gold on "rings" (the jewellery),
a rustle of cloth on the first "spun" (the women spinning).  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 8.2, 'b1': 14.4, 'b2': 20.1, 'c1': 27.5, 'c2': 33.1, 'd1': 41.0, 'd2': 51.3, 'h1': 62.4, 'h2': 67.6, 'h3': 72.6, 'h4': 81.0, 'i': 85.4}
CUES = [
    dict(name='wind in the trees (the hook, the gathering)', file='trees', kind='amb', at=0.0, gain=3.0, fade_in=1.5, fade_out=3.5),
    dict(name='small jingle of gold on "rings" (the jewellery)', file='coins', at=('d1', 'rings', 1, -.06), gain=.5, pan=.15),
    dict(name='rustle of cloth on "spun" (the spinning women)', file='cloth', at=('d1', 'spun', 0, -.32), gain=.5, pan=-.15),
]
def cfg(out): return dict(ep=85, vo_dir='/home/claude/vo/out_ep85/', asr_json='/home/claude/ep85_audio/asr.json', music='/home/claude/score/out/ep85/music.wav',
                          sfx_dir='/home/claude/ep85_audio/sfx/', out_dir=out, final='ep85_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.47)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep85_mix/'))
