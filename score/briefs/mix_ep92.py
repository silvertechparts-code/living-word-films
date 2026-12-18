"""MIX BRIEF - Episode 92, Leviticus 2 'A Gift from the Harvest'.  Run: python3 mix_ep92.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs92.py PLACE).  Effects are earshot designs (ep92_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a soft whoosh as the handful is set on the altar (placed so its peak (.26 s into the file) falls on 'altar', 17.88), a small fire under the altar through the hush ('most holy', 'offerings by fire'), the same small fire under the oven and the pan (b2) and again under the priest's burning
of the token (d2) with a whoosh on 'burns' (54.59); every fire is faded out before the next voice section.  The times are the forced-alignment times of the real clips (vo/align/ep92_words.json) + PLACE.  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 9.16, 'b1': 20.18, 'b2': 27.67, 'c1': 34.16, 'c2': 39.5, 'd1': 46.3, 'd2': 54.05, 'h1': 62.5, 'h2': 69.36, 'h3': 73.27, 'h4': 80.53, 'i': 85.4}
CUES = [
    dict(name='a soft whoosh: the handful is set on the altar, peak on "altar" (17.88)', file='whoosh', at=17.62, gain=.55, pan=.0, fade_out=.4),
    dict(name='a small fire on the altar through the hush (first cut: 8.6 s)', file='fire_a', at=18.40, gain=1.5, pan=.0, kind='amb', fade_in=1.5, fade_out=2.5),
    dict(name='a small fire in the oven and the pan (second cut: 7 s)', file='fire_b', at=27.40, gain=1.5, pan=.0, kind='amb', fade_in=1.5, fade_out=2.2),
    dict(name='a whoosh of flame: the token is burned, peak on "burns" (54.59)', file='whoosh', at=54.33, gain=.75, pan=.0, fade_out=.4),
    dict(name='a small fire under the burning of the token (third cut: 7 s), faded out before the reflection', file='fire_c', at=54.20, gain=1.5, pan=.0, kind='amb', fade_in=1.5, fade_out=2.8),
]
def cfg(out): return dict(ep=92, vo_dir='/home/claude/vo/out_ep92/', asr_json='/home/claude/ep92_audio/asr.json', music='/home/claude/score/out/ep92/music.wav',
                          sfx_dir='/home/claude/ep92_audio/sfx/', out_dir=out, final='ep92_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep92_mix/'))
