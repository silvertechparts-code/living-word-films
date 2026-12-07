"""MIX BRIEF - Episode 90, Exodus 40 'The Glory Fills the Tent'.  Run: python3 mix_ep90.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs90.py PLACE).  Effects are earshot designs (ep90_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: a wooden thud as each piece of furniture is set in place (the ark, the table, the altar), a pour of water as the basin is filled ("water"), and a small fire under "by night fire" (cut to 6 s, faded out before the reflection).
The times of the three thuds, the pour and the fire are the forced-alignment times of the real clips (the ASR text of a2 reads "arc" and "burn-toughering", so word lookup would fail there).  Nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 8.1, 'b1': 17.9, 'b2': 23.8, 'c1': 31.5, 'c2': 36.7, 'd1': 45.2, 'd2': 50.8, 'h1': 62.5, 'h2': 68.2, 'h3': 72.6, 'h4': 77.9, 'i': 85.4}
CUES = [
    dict(name='a wooden thud: the ark set down, on "ark"', file='crate', at=8.47, gain=.42, pan=-.1),
    dict(name='a wooden thud: the table set down, on "table"', file='crate', at=10.34, gain=.36, pan=.1),
    dict(name='a wooden thud: the altar set down, on "altar"', file='crate', at=13.81, gain=.44, pan=-.05),
    dict(name='water poured into the basin, on "basin"', file='pour', at=15.20, gain=.34, pan=.15, fade_out=.5),
    dict(name='a small fire under "by night fire" (cut to 6 s)', file='fire_short', at=55.40, gain=.55, pan=.0, kind='amb', fade_in=.9, fade_out=2.6),
]
def cfg(out): return dict(ep=90, vo_dir='/home/claude/vo/out_ep90/', asr_json='/home/claude/ep90_audio/asr.json', music='/home/claude/score/out/ep90/music.wav',
                          sfx_dir='/home/claude/ep90_audio/sfx/', out_dir=out, final='ep90_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.43, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep90_mix/'))
