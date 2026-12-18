"""MIX BRIEF - Episode 98, Leviticus 8 'Prepared Before They Served'.  Run: python3 mix_ep98.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs98.py PLACE).  Effects are earshot designs (ep98_audio/sfx_commands.sh), each answer line said "clean" (water/pour 2.36 s, cut to the first 1.6 s; fire/small 12 s, cut to 2.0-3.9 s).
Rare and quiet by design: the washing (water, 11.75 - 13.35, gain -1.5 dB, faded in over 0.3 s and out over 0.6 s) and the fire of the offerings 'Offerings were made' (fire, 37.9 - 39.8, faded in over 0.5 s and out over 1.0 s).
Nothing under the dressing, the anointing, the three marks, the sprinkling, the seven days, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep98_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 11.4, 'b1': 19.9, 'b2': 24.9, 'c1': 33.3, 'c2': 38.0, 'd1': 47.5, 'd2': 54.8, 'h1': 62.5, 'h2': 67.4, 'h3': 72.2, 'h4': 80.5, 'i': 85.4}
CUES = [
    dict(name='the washing, water (1.6 s)', file='pour', at=11.75, gain=-1.5, pan=.0, kind='amb', fade_in=.3, fade_out=.6),
    dict(name='the offerings, fire (1.9 s)', file='fire_a', at=37.9, gain=11.0, pan=.0, kind='amb', fade_in=.5, fade_out=1.0),
]
def cfg(out): return dict(ep=98, vo_dir='/home/claude/vo/out_ep98/', asr_json='/home/claude/ep98_audio/asr.json', music='/home/claude/score/out/ep98/music.wav',
                          sfx_dir='/home/claude/ep98_audio/sfx/', out_dir=out, final='ep98_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep98_mix/'))
