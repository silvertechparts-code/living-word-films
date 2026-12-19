"""MIX BRIEF - Episode 107, Leviticus 17 'Life Is a Gift'.  Run: python3 mix_ep107.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs107.py PLACE).  Effects are earshot designs (score/briefs/sfx_ep107.sh, --seed 107; the fire seed 5), each answer line said "clean".
Rare and quiet by design (a cue's gain is a LINEAR multiplier in mixkit): a sheep bleats as the animals come to the tent (sheep/bleat, 0.79 s, peak 0.23 s in); one goat bleat in the pause before 'the priest splashes' (goat/bleat, 1.0 s, peak 0.41 s in);
a small splash as the blood is splashed on the altar (splash/small, 0.54 s); a small fire as the fat burns (fire/small, 3.2 s); a second small fire in the quiet after 'cut off', when the music has only the drone (fire/small, 2.6 s);
two soft footsteps in dry grass as the hunter walks up (step/grass, 0.3 s each); a bird's wings as the dove is let go (wings/flap, 1.99 s, peak 0.26 s in).
Nothing under the lasting law, the reflection or the question: the score carries them.
The times are the forced-alignment times of the real clips (vo/align/ep107_words.json) + PLACE."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.45, 'a2': 6.4, 'b1': 14.6, 'b2': 22.1, 'c1': 30.1, 'c2': 36.7, 'd1': 44.2, 'd2': 52.7, 'h1': 62.0, 'h2': 67.4, 'h3': 73.6, 'h4': 81.3, 'i': 85.4}
CUES = [
    dict(name='a sheep bleats as the animals come to the tent (0.79 s; peak 0.23 s in)', file='sheep', at=5.30, gain=.5, pan=-.25, kind='sfx', fade_in=.02, fade_out=.4),
    dict(name='one goat bleat in the pause before the priest (1.0 s; peak 0.41 s in)', file='goat', at=13.30, gain=.45, pan=.25, kind='sfx', fade_in=.02, fade_out=.5),
    dict(name='a small splash as the blood is splashed on the altar (0.54 s)', file='splash', at=15.14, gain=.45, pan=.1, kind='sfx', fade_in=.005, fade_out=.3),
    dict(name='a small fire as the fat burns (3.2 s)', file='fire2', at=17.40, gain=5.5, pan=-.1, kind='amb', fade_in=.8, fade_out=1.2),
    dict(name='a small fire in the quiet after cut off (2.6 s)', file='fire3', at=34.20, gain=5.5, pan=.1, kind='amb', fade_in=.9, fade_out=1.2),
    dict(name='a soft footstep in dry grass as the hunter comes (0.3 s)', file='grass', at=44.55, gain=.5, pan=-.05, kind='sfx', fade_in=.005, fade_out=.1),
    dict(name='a second footstep (0.3 s)', file='grass', at=44.95, gain=.45, pan=-.02, kind='sfx', fade_in=.005, fade_out=.1),
    dict(name='a bird flaps its wings as the dove is let go (1.99 s; peak 0.26 s in)', file='wings', at=53.95, gain=.45, pan=.2, kind='sfx', fade_in=.02, fade_out=.7),
]
def cfg(out): return dict(ep=107, vo_dir='/home/claude/vo/out_ep107/', asr_json='/home/claude/ep107_audio/asr.json', music='/home/claude/score/out/ep107/music.wav',
                          sfx_dir='/home/claude/ep107_audio/sfx/', out_dir=out, final='ep107_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.38, tp=-1.8)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep107_mix/'))
