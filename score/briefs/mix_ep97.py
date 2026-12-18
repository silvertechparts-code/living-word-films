"""MIX BRIEF - Episode 97, Leviticus 7 'Say Thank You Today'.  Run: python3 mix_ep97.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs97.py PLACE).  Effects are earshot designs (ep97_audio/sfx_commands.sh), each answer line said "clean" (night/crickets 20 s, cut to 2.0-6.0 s; fire/small 12 s, cut to 2.0-6.4 s).
Rare and quiet by design: the dusk when 'none may be left until morning' (crickets, 22.4 - 25.0, faded in over 0.9 s and out over 1.2 s) and the fire of the third day when what is left 'must be burned, not eaten' (fire, 34.1 - 37.5, faded in over 1.0 s and out over 1.4 s).
Nothing under the thanksgiving table, the priests' share, the laws, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep97_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 8.9, 'b1': 17.3, 'b2': 25.1, 'c1': 32.6, 'c2': 37.5, 'd1': 42.6, 'd2': 51.0, 'h1': 62.5, 'h2': 67.4, 'h3': 73.0, 'h4': 82.0, 'i': 85.4}
CUES = [
    dict(name='the dusk, crickets (4.0 s cut to 2.6 s)', file='crickets', at=22.4, gain=4.5, pan=.0, kind='amb', fade_in=.9, fade_out=1.2),
    dict(name='the third-day fire (4.4 s)', file='fire_a', at=34.1, gain=5.0, pan=.0, kind='amb', fade_in=1.0, fade_out=1.4),
]
def cfg(out): return dict(ep=97, vo_dir='/home/claude/vo/out_ep97/', asr_json='/home/claude/ep97_audio/asr.json', music='/home/claude/score/out/ep97/music.wav',
                          sfx_dir='/home/claude/ep97_audio/sfx/', out_dir=out, final='ep97_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep97_mix/'))
