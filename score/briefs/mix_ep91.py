"""MIX BRIEF - Episode 91, Leviticus 1 'A Gift for the LORD'.  Run: python3 mix_ep91.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs91.py PLACE).  Effects are earshot designs (ep91_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a few soft steps as the one who brings the gift walks to the entrance (b1), a wooden knock as the wood is laid on the altar ('wood'), a whoosh as the fire is set ('fire') and a small fire that stays under the voice
through the offerings and is faded out before the reflection (two cuts of one seamless loop, crossfaded at 52.5 - 55.4).  The times are the forced-alignment times of the real clips (vo/align/ep91_words.json) + PLACE.  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 6.2, 'b1': 14.4, 'b2': 22.0, 'c1': 28.2, 'c2': 37.2, 'd1': 47.0, 'd2': 53.0, 'h1': 62.5, 'h2': 67.6, 'h3': 74.0, 'h4': 78.5, 'i': 85.4}
CUES = [
    dict(name='soft steps: the bull is led to the entrance, from "bring"', file='steps', at=14.95, gain=.22, pan=-.1, fade_out=.5),
    dict(name='a wooden knock: the wood on the altar, on "wood"', file='crate', at=34.43, gain=.36, pan=.0),
    dict(name='a whoosh of flame: the fire is set, on "fire"', file='whoosh', at=34.88, gain=.34, pan=.0, fade_out=.4),
    dict(name='a small fire under the offerings (first cut: 20 s)', file='fire', at=35.50, gain=.50, pan=.0, kind='amb', fade_in=1.2, fade_out=3.0),
    dict(name='a small fire, second cut (8 s), faded out before the reflection', file='fire_end', at=52.50, gain=.50, pan=.0, kind='amb', fade_in=2.5, fade_out=2.5),
]
def cfg(out): return dict(ep=91, vo_dir='/home/claude/vo/out_ep91/', asr_json='/home/claude/ep91_audio/asr.json', music='/home/claude/score/out/ep91/music.wav',
                          sfx_dir='/home/claude/ep91_audio/sfx/', out_dir=out, final='ep91_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep91_mix/'))
