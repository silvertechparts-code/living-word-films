"""MIX BRIEF - Episode 110, Leviticus 20 'You Are My Own'.  Run: python3 mix_ep110.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs110.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep110.sh, --seed 110), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): wind over open land under 'the community must not look away' (wind/open, cut 5.0 s); two footsteps on gravel in the pause after 'from his people', before 'he would turn' (step/pebbles, cut 1.7 s), the one who is cut off; a small pour of water at 'milk' (water/pour, 2.2 s).
Nothing under 'be holy', 'I have set you apart', the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep110_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 9.14, 'b1': 15.67, 'b2': 21.0, 'c1': 32.0, 'c2': 41.05, 'd1': 47.1, 'd2': 52.25, 'h1': 62.0, 'h2': 69.0, 'h3': 75.5, 'h4': 80.5, 'i': 85.2}
CUES = [
    dict(name='wind over open land under "the community must not look away" (5.0 s)', file='wind2', at=6.00, gain=1.6, pan=-.05, kind='amb', fade_in=1.0, fade_out=1.4),
    dict(name='two footsteps on gravel after "from his people" (1.7 s)', file='steps2', at=14.00, gain=.30, pan=-.1, kind='sfx', fade_in=.02, fade_out=.25),
    dict(name='a small pour of water at "milk" (2.2 s)', file='pour2', at=49.90, gain=.24, pan=.1, kind='sfx', fade_in=.02, fade_out=.3),
]
def cfg(out): return dict(ep=110, vo_dir='/home/claude/vo/out_ep110/', asr_json='/home/claude/ep110_audio/asr.json', music='/home/claude/score/out/ep110/music.wav',
                          sfx_dir='/home/claude/ep110_audio/sfx/', out_dir=out, final='ep110_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep110_mix/'))
