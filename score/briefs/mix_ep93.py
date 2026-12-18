"""MIX BRIEF - Episode 93, Leviticus 3 'A Way to Come Near'.  Run: python3 mix_ep93.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs93.py PLACE).  Effects are earshot designs (ep93_audio/sfx_commands.sh), each answer line said "clean" (the first splash take, splash/plunge, did not - it had two separate attacks - so splash/small was used).
Rare and quiet by design: a small splash as the blood is splashed against the altar ('splash', 20.78, the file peaks at 0.00 s), then a whoosh of flame as the fat is burned ('burned', 28.94, peak .26 s into the file) with a small fire under it through 'altar ... LORD';
the same for the sheep and lamb's fat ('fat burned', 40.1: whoosh peak at 40.5, small fire to 44.9) and for the goat's ('the fat is the LORD's', 45.9: whoosh peak 46.1, small fire to 52.0); every fire is faded out before the next voice section.  The times are the forced-alignment times of the real clips (vo/align/ep93_words.json) + PLACE.  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 11.7, 'b1': 18.6, 'b2': 25.4, 'c1': 34.2, 'c2': 42.6, 'd1': 48.6, 'd2': 56.2, 'h1': 62.5, 'h2': 71.65, 'h3': 76.1, 'h4': 81.65, 'i': 85.4}
CUES = [
    dict(name='a small splash: the blood is splashed against the altar ("splash" 20.78)', file='splash', at=20.78, gain=.5, pan=.0, fade_out=.15),
    dict(name='a whoosh of flame: the fat is burned, peak on "burned" (28.94)', file='whoosh', at=28.68, gain=.6, pan=.0, fade_out=.4),
    dict(name='a small fire on the altar under the fat (first cut: 6.4 s)', file='fire_a', at=28.70, gain=1.5, pan=.0, kind='amb', fade_in=1.5, fade_out=2.6),
    dict(name='a whoosh of flame: the sheep and lamb fat, peak at 40.5', file='whoosh', at=40.24, gain=.5, pan=.0, fade_out=.4),
    dict(name='a small fire under it (second cut: 5 s)', file='fire_b', at=40.20, gain=1.5, pan=.0, kind='amb', fade_in=1.2, fade_out=2.2),
    dict(name='a whoosh of flame: the goat fat, peak at 46.1', file='whoosh', at=45.84, gain=.5, pan=.0, fade_out=.4),
    dict(name='a small fire under it (third cut: 6.6 s), faded out before the rule is spoken in full', file='fire_c', at=45.80, gain=1.5, pan=.0, kind='amb', fade_in=1.2, fade_out=2.8),
]
def cfg(out): return dict(ep=93, vo_dir='/home/claude/vo/out_ep93/', asr_json='/home/claude/ep93_audio/asr.json', music='/home/claude/score/out/ep93/music.wav',
                          sfx_dir='/home/claude/ep93_audio/sfx/', out_dir=out, final='ep93_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep93_mix/'))
