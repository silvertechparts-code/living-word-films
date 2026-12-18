"""MIX BRIEF - Episode 100, Leviticus 10 'When Words Fail'.  Run: python3 mix_ep100.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs100.py PLACE).  Effects are earshot designs (ep100_audio/sfx_commands.sh, the Ep99 designs with new takes, --seed 100), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): the coals in the two censers (fire/small, 4.3 s, faded in over 0.8 s and out over 1.2 s, under 'each took a censer ... a fire he had not commanded'); the fire from the LORD (a whoosh of flame whose peak lands in the pause before 'fire', 10.55 s); the fire that consumed them (a big fire burning, 3.5 s, faded in over 0.5 s and out over 1.6 s, under 'consumed them').
Nothing under Moses and Aaron's silence, the carrying, the words to Aaron, the laws, the reflection or the question: the score (which itself falls silent under 'and Aaron was silent') carries them.
The times are the forced-alignment times of the real clips (vo/align/ep100_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 10.6, 'b1': 16.4, 'b2': 24.0, 'c1': 28.2, 'c2': 37.4, 'd1': 48.9, 'd2': 54.1, 'h1': 62.5, 'h2': 70.3, 'h3': 76.3, 'h4': 80.4, 'i': 85.4}
CUES = [
    dict(name='the coals in the censers (4.3 s)', file='fire_a', at=4.60, gain=8.0, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='the fire from the LORD, whoosh (2.26 s; peak 0.73 s in)', file='whoosh', at=9.82, gain=1.0, pan=.0, kind='sfx', fade_in=.02, fade_out=.6),
    dict(name='the fire that consumed them, big fire burning (3.5 s)', file='fire_b', at=11.20, gain=2.4, pan=.0, kind='amb', fade_in=.5, fade_out=1.6),
]
def cfg(out): return dict(ep=100, vo_dir='/home/claude/vo/out_ep100/', asr_json='/home/claude/ep100_audio/asr.json', music='/home/claude/score/out/ep100/music.wav',
                          sfx_dir='/home/claude/ep100_audio/sfx/', out_dir=out, final='ep100_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep100_mix/'))
