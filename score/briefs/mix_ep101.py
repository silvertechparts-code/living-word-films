"""MIX BRIEF - Episode 101, Leviticus 11 'Holy, As He Is Holy'.  Run: python3 mix_ep101.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs101.py PLACE).  Effects are earshot designs (ep101_audio/sfx_commands.sh, --seed 101), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): a small stream under the water creatures (stream/brook, 6 s, faded in over 0.8 s and out over 1.2 s, under 'water creatures ... fins and scales'); a wing flap in the pause before the bird names (wings/flap, 1.97 s; its peak lands in the pause after 'unclean');
a crow caw after the owl (crow/caw, 1.46 s); crickets under 'locusts and crickets' (night/crickets, 4.5 s); open-land wind under the carcass and the evening (wind/open, 6.0 s, faded in over 1.0 s and out over 1.4 s).
Nothing under the land animals, the reason (52.8-60.9), the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep101_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 6.1, 'b1': 12.3, 'b2': 24.5, 'c1': 31.3, 'c2': 38.4, 'd1': 46.1, 'd2': 52.9, 'h1': 62.5, 'h2': 70.3, 'h3': 75.5, 'h4': 81.5, 'i': 85.4}
CUES = [
    dict(name='the stream under the water creatures (6.0 s)', file='brook', at=24.20, gain=2.8, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='a wing flap before the bird names (1.97 s; peak 0.53 s in)', file='wings', at=32.95, gain=2.0, pan=.15, kind='sfx', fade_in=.05, fade_out=.7),
    dict(name='a crow caw after the owl (1.46 s)', file='crow', at=37.10, gain=1.0, pan=.2, kind='sfx', fade_in=.3, fade_out=.5),
    dict(name='crickets under locusts and crickets (4.5 s)', file='crickets', at=42.20, gain=5.0, pan=.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='open-land wind under the carcass and the evening (6.0 s)', file='wind', at=46.30, gain=4.0, pan=.0, kind='amb', fade_in=1.0, fade_out=1.4),
]
def cfg(out): return dict(ep=101, vo_dir='/home/claude/vo/out_ep101/', asr_json='/home/claude/ep101_audio/asr.json', music='/home/claude/score/out/ep101/music.wav',
                          sfx_dir='/home/claude/ep101_audio/sfx/', out_dir=out, final='ep101_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep101_mix/'))
