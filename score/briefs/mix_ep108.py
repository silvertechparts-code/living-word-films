"""MIX BRIEF - Episode 108, Leviticus 18 'Protecting the Family'.  Run: python3 mix_ep108.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs108.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep108.sh, --seed 108; the fire seed 5), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): wind over open land under 'Egypt ... Canaan' (wind/open, cut 5.0 s); a small fire as the family's lamp is lit at 'protects the family' (fire/small, 3.2 s); a second small fire for the torches at the town gate while the nations are told (fire/small, 3.0 s, cut past the one loud log crack).
Nothing under the four doors, Molech, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep108_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 10.4, 'b1': 17.0, 'b2': 27.5, 'c1': 32.85, 'c2': 39.8, 'd1': 47.2, 'd2': 54.15, 'h1': 62.0, 'h2': 69.4, 'h3': 74.3, 'h4': 80.0, 'i': 85.4}
CUES = [
    dict(name='wind over open land under Egypt and Canaan (5.0 s)', file='wind2', at=4.90, gain=1.6, pan=-.05, kind='amb', fade_in=1.0, fade_out=1.4),
    dict(name='a small fire as the family lamp is lit (3.2 s)', file='fire2', at=17.40, gain=5.5, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='a small fire for the torches at the town gate (3.0 s)', file='fire3', at=48.00, gain=5.5, pan=.1, kind='amb', fade_in=.9, fade_out=1.2),
]
def cfg(out): return dict(ep=108, vo_dir='/home/claude/vo/out_ep108/', asr_json='/home/claude/ep108_audio/asr.json', music='/home/claude/score/out/ep108/music.wav',
                          sfx_dir='/home/claude/ep108_audio/sfx/', out_dir=out, final='ep108_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep108_mix/'))
