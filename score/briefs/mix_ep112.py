"""MIX BRIEF - Episode 112, Leviticus 22 'Give Your Best'.  Run: python3 mix_ep112.py [OUTDIR]
Two quiet earshot effects only (score/briefs/sfx_ep112.sh): water poured as the priest bathes, two steps on gravel as the lamb is brought."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {"a1": 0.45, "a2": 9.9, "b1": 19.2, "b2": 29.2, "c1": 36.6, "c2": 44.3, "d1": 49.6, "d2": 54.4, "h1": 62.0, "h2": 68.0, "h3": 73.4, "h4": 80.6, "i": 85.2}
CUES = [
    dict(name='water poured as the priest bathes (2.2 s)', file='pour2', at=13.45, gain=.22, pan=.1, kind='sfx', fade_in=.02, fade_out=.3),
    dict(name='two steps on gravel as the lamb is brought (1.7 s)', file='steps2', at=29.05, gain=.28, pan=-.1, kind='sfx', fade_in=.02, fade_out=.25),
]
def cfg(out): return dict(ep=112, vo_dir='/home/claude/vo/out_ep112/', asr_json='/home/claude/ep112_audio/asr.json', music='/home/claude/score/out/ep112/music.wav',
                          sfx_dir='/home/claude/ep112_audio/sfx/', out_dir=out, final='ep112_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep112_mix/'))
