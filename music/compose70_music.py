"""Episode 70 (Exodus 20, the Ten Commandments) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): God speaks from the thunder and fire of Sinai: a deep D-minor hush with timpani at the first flash, brass fifths and a swelling choir for "I am the LORD your God",
the pad opening into F major for "who brought you out of Egypt, out of slavery"; a grave D minor for "no other gods", a tense Bb for the idols, a solemn Bb sus for the LORD's name, a calm, warm F sus2 for the sabbath,
a warm F major for father and mother that lifts at "the land God gives you"; a darker Bb/D minor with a timpani stroke on each "do not" (kill, adultery, steal, false witness), a hushed unease for coveting;
then the people at the foot of the mountain: thunder in D minor, a trembling Bb minor for the people standing far off, afraid, a thin D-minor hush as they speak to Moses, the pad turning to F major for "do not be afraid",
a full F-major peak with brass at "God has come to test you", and a warm release -> the reflection and question as before.
Outputs: out70/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out70', exist_ok=True)
_nn0 = nn
nn = lambda n: _nn0(n) - 2     # everything below is written in F and sounds a whole tone lower, in Eb
FQ = lambda n: mf(nn(n))
T = 91.0
B = {k: Bus(T) for k in ('str', 'choir', 'brass', 'piano', 'harp', 'bell', 'sub', 'timp', 'dry')}
M = lambda n: mf(nn(n)) if isinstance(n, str) else mf(n)
def trem(x, rate=6.5, depth=.55, ph=0.0):
    t = np.arange(len(x)) / SR; return (x * (1 - depth * (.5 + .5 * np.sin(2 * np.pi * rate * t + ph)))).astype(np.float32)
def pad(a, b, notes, g, att=1.2, bright=1400, rel=1.4, pan0=-.4, tr=None):
    for k, m in enumerate(notes):
        x = strings_note(M(m), (b - a) + .3, att=att, rel=rel, bright=bright)
        if tr: x = trem(x, tr[0], tr[1], k)
        B['str'].add(x, a, g * (1.0 if k < 3 else .8), pan=pan0 + .18 * k)
def choir(a, b, notes, g, vowel='oo', att=1.4, rel=1.3):
    for k, m in enumerate(notes):
        v = vowel + ('_f' if M(m) > 330 else '_m')
        B['choir'].add(choir_note(M(m), (b - a) + .3, v, att=att, rel=rel, voices=3), a, g * (.9 if M(m) < 330 else .7), pan=-.3 + .12 * (k % 5))
def drone(a, b, f, g, att=3.0, rel=2.0):
    n = int((b - a + rel) * SR); t = np.arange(n) / SR; x = (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)).astype(np.float32) * env_pad(n, att, rel, b - a)
    B['sub'].add(x, a, g)
def pno(t, name, d=2.4, g=.5, vel=.8, pan=.1): B['piano'].add(piano(M(name), d, vel), t, g, pan=pan)
def bell(t, name, g=.4, d=3.6, pan=0.0): B['bell'].add(S.bell(M(name), d, 1.0), t, g, pan=pan)
def solo(t, name, d, g=.3, att=.4, bright=2200, pan=-.1): B['str'].add(solo_string(M(name), d, att=att, bright=bright), t, g, pan=pan)
BEAT = 60 / 72.0
def arp(a, b, root, third, g, vel=.55, top=1.0):
    """a rolling piano figure on a chord root (MIDI), 8th notes at 72 bpm"""
    t_ = a; n_ = 0
    while t_ < b - .05:
        pat = [root + 24, root + 24 + third, root + 31, root + 36, root + 31, root + 24 + third]
        B['piano'].add(piano(mf(pat[n_ % 6] - 3), 2.2, vel), t_, g * (1.0 if n_ % 6 == 0 else .72), pan=-.4 + .8 * ((n_ % 6) / 5)); t_ += BEAT / 2; n_ += 1


trem_pad = lambda a, b, ns, g, tr: [B['str'].add(trem(strings_note(M(m), (b - a) + .3, att=1.0, rel=1.2, bright=1100), tr, .6, k), a, g, pan=-.4 + .15 * k) for k, m in enumerate(ns)]






# ================================================================== 0 - 3.1  the hook (20:1): Sinai in storm, a deep D-minor hush, timpani and a sub boom at the first flash 0.55, a tremolo; "I am the LORD your God" (1.6): brass fifths and a rising choir
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 5.0, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 0.55, .12); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 0.57, .10)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 1.78, .07)
trem_pad(0.6, 3.4, ['D3', 'F3', 'A3'], .05, 6.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1400), 1.7, .07, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.6, 4.4, ['D4', 'F4', 'A4'], .13, 'ah', att=.9)
# ================================================================== 3.0 - 6.9  who brought you out of Egypt, out of slavery (20:2): the pad opens to F major, a warm choir, bells for freedom
pad(3.0, 7.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.9, bright=1500)
drone(3.0, 7.5, FQ('F1'), .13, att=.8, rel=1.0)
choir(3.2, 7.2, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('F1'), 1.8, .8), 3.5, .06); B['timp'].add(S.timpani(FQ('F1'), 1.8, .8), 5.2, .05)
bell(3.6, 'C6', .05, d=4.6); bell(4.1, 'F6', .05, d=4.6); bell(4.8, 'A6', .06, d=4.6); bell(5.5, 'C7', .05, d=4.6); solo(4.6, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 6.9 - 9.4  you shall have no other gods besides me (20:3): a grave D minor, a low brass fifth, a timpani stroke at the flash 7.2
pad(6.9, 9.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.5, bright=1000)
drone(6.9, 10.0, FQ('D1'), .14, att=.5, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1200), 7.1, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 7.2, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 7.22, .07)
solo(7.7, 'A4', 1.8, .07, att=.5, bright=1000)
# ================================================================== 9.4 - 12.7  make no idols; do not bow to them (20:4-5): a tense Bb minor, a stroke at 9.6, a lone string falling
pad(9.4, 13.1, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.5, bright=900)
drone(9.4, 13.2, FQ('Bb1'), .13, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, 1.0), 9.6, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 9.62, .06)
solo(10.2, 'F5', 1.8, .07, att=.5, bright=900); solo(11.1, 'Db5', 1.8, .06, att=.5, bright=900)
# ================================================================== 12.7 - 16.0  do not invoke the LORD's name in vain (20:7): a solemn Bb sus, a soft choir, a bell for the name, a stroke at 13.7
pad(12.7, 16.4, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .28, att=.7, bright=1100)
drone(12.7, 16.5, FQ('Bb1'), .12, att=.7, rel=1.0)
choir(13.0, 16.2, ['D4', 'F4', 'Bb4'], .10, 'oo', att=.9)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 13.7, .07)
bell(14.3, 'D6', .045, d=4.6); solo(14.8, 'F4', 1.6, .06, att=.5, bright=1000)
# ================================================================== 16.0 - 20.8  keep the sabbath holy: six days for work, the seventh for the LORD (20:8-10): a calm, warm F sus2, a piano figure, drops of bells, a lamp-lit peace
pad(16.0, 21.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=1.0, bright=1500)
drone(16.0, 21.3, FQ('F1'), .10, att=1.0, rel=1.0)
choir(16.3, 21.0, ['F3', 'A3', 'C4'], .09, 'oo', att=1.2)
arp(16.4, 20.4, 41, 4, .055, .44)
bell(16.6, 'C6', .045, d=4.6); bell(17.1, 'A6', .04, d=4.6); bell(17.9, 'F6', .04, d=4.6); bell(18.6, 'C7', .04, d=4.6); bell(19.4, 'A6', .04, d=4.6)
solo(17.2, 'C5', 2.0, .06, att=.6, bright=1100); pno(18.4, 'F5', 2.4, .045, .42)
# ================================================================== 20.8 - 23.8  honor your father and your mother (20:12): a warm F major, a soft choir, a gentle figure
pad(20.8, 24.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.8, bright=1600)
drone(20.8, 24.3, FQ('F1'), .12, att=.8, rel=1.0)
choir(21.0, 24.0, ['F3', 'A3', 'C4'], .12, 'ah', att=.9)
arp(21.0, 23.8, 41, 4, .06, .46); bell(22.3, 'F6', .045, d=4.6); solo(22.6, 'A4', 1.8, .06, att=.5, bright=1200)
# ================================================================== 23.8 - 27.7  that you may live long in the land God gives you (20:12): the chord lifts, a rising choir, a brass chord at "the land" 25.3, bells, the swell fades into the commands
pad(23.8, 28.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .35, att=.9, bright=1900)
drone(23.8, 28.3, FQ('F1'), .14, att=.9, rel=1.0)
choir(24.0, 27.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1700), 25.3, .06, pan=-.2 + .1 * (nn(m_) % 4))
arp(24.0, 27.4, 41, 4, .07, .5)
bell(25.3, 'C6', .05, d=4.6); bell(25.8, 'A6', .06, d=4.6); bell(26.4, 'C7', .05, d=4.6)
# ================================================================== 27.7 - 30.7  do not kill; do not commit adultery (20:13-14): a darker Bb minor, a timpani stroke on each "do not" (28.3, 29.8), a tremolo, a lone string
pad(27.7, 31.1, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.5, bright=800)
drone(27.7, 31.2, FQ('Bb1'), .14, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, 1.0), 28.3, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 28.32, .08)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 29.8, .07)
trem_pad(28.6, 30.6, ['Db3', 'F3', 'Bb3'], .05, 6.5); solo(29.6, 'F5', 1.8, .06, att=.5, bright=900)
# ================================================================== 30.7 - 35.4  do not steal; do not bear false witness (20:15-16): D minor, strokes at 31.0 and 32.3, a falling lone string, a tremolo
pad(30.7, 35.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.5, bright=900)
drone(30.7, 35.9, FQ('D1'), .13, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 31.0, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 31.02, .07)
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 32.3, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 32.32, .07)
trem_pad(32.4, 35.2, ['D3', 'F3', 'A3'], .05, 6.5)
solo(31.8, 'A4', 1.8, .06, att=.5, bright=900); solo(33.4, 'F4', 1.8, .06, att=.5, bright=900)
# ================================================================== 35.4 - 38.7  do not covet your neighbor's house or wife (20:17): a hushed unease, Bb sus, a stroke at 36.4, a high lone string
pad(35.4, 39.1, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.9, bright=900)
drone(35.4, 39.2, FQ('Bb1'), .11, att=.9, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 36.4, .08)
solo(36.7, 'C5', 1.8, .06, att=.5, bright=900); solo(37.6, 'Db5', 1.6, .06, att=.5, bright=900)
# ================================================================== 38.7 - 41.8  or anything that is his (20:17): D minor, a stroke at 38.95, a lone string, a held hush before the third scene
pad(38.7, 42.2, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(38.7, 42.3, FQ('D1'), .12, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 38.95, .07)
solo(39.5, 'A4', 1.8, .06, att=.5, bright=900)
trem_pad(40.6, 42.2, ['D3', 'F3', 'A3'], .04, 6.0)
# ================================================================== 41.8 - 45.4  the people saw thunder, lightning and a smoking mountain (20:18): a D-minor storm, a deep boom at "thunder" 42.7, strokes at 43.75 and 44.55, brass for the lightning, a rising tremolo
pad(41.8, 45.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.4, bright=1100)
drone(41.8, 45.9, FQ('D1'), .16, att=.4, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 42.7, .14); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 42.72, .11)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 43.75, .09); B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 44.55, .09)
trem_pad(42.0, 45.3, ['D3', 'F3', 'A3'], .07, 7.5)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1500), 43.5, .07, pan=-.2 + .1 * (nn(m_) % 4))
choir(43.0, 45.6, ['D4', 'F4', 'A4'], .12, 'oo', att=.9)
# ================================================================== 45.4 - 48.8  they stood far off, afraid (20:18): a trembling Bb minor, fast tremolo strings, rolling timpani, booms at 46.0 and 47.3
pad(45.4, 49.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.4, bright=1000)
drone(45.4, 49.3, FQ('Bb1'), .15, att=.4, rel=1.0)
trem_pad(45.5, 48.7, ['Db3', 'F3', 'Bb3'], .07, 8.5)
for k_, t_ in enumerate(np.arange(45.6, 48.6, .35)): B['timp'].add(S.timpani(FQ('Bb1'), 1.0, .8), float(t_), .03 + .004 * k_)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 46.0, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 47.3, .10)
solo(46.6, 'F5', 1.8, .06, att=.4, bright=900); solo(47.6, 'Db5', 1.4, .06, att=.4, bright=900)
# ================================================================== 48.8 - 52.9  they told Moses: you speak to us, not God, or we will die (20:19): the tremble thins to a D-minor hush, lone strings, a stroke at 50.2, a low boom at "die" 52.2
pad(48.8, 53.3, ['D2', 'A2', 'D3', 'F3'], .28, att=1.0, bright=900)
drone(48.8, 53.4, FQ('D1'), .12, att=1.0, rel=1.0)
solo(49.6, 'A4', 1.8, .06, att=.5, bright=900); solo(50.4, 'F5', 1.8, .06, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 50.2, .06)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 52.2, .08); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 52.22, .07)
# ================================================================== 52.9 - 55.8  Moses said: do not be afraid (20:20): the pad turns to F major, a warm choir at "do not be afraid" 54.4, bells, a rolling figure
pad(52.9, 56.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.8, bright=1400)
drone(52.9, 56.3, FQ('F1'), .12, att=.8, rel=1.0)
choir(53.2, 54.5, ['F3', 'A3', 'C4'], .10, 'oo', att=.6); choir(54.4, 56.4, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=.5)
solo(53.7, 'C5', 1.8, .07, att=.5, bright=1200); arp(54.0, 55.8, 41, 4, .06, .48)
bell(54.6, 'C6', .05, d=4.6); bell(55.0, 'F6', .05, d=4.6); bell(55.4, 'A6', .05, d=4.6)
# ================================================================== 55.8 - 58.6  God has come to test you, so that you will not sin (20:20): a full F-major peak with brass, timpani and a sub boom at the last flash 56.5, bells
pad(55.8, 59.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1700)
drone(55.8, 59.1, FQ('F1'), .14, att=.5, rel=1.0)
choir(56.0, 59.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .21, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.6, peak=1900), 56.4, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 56.5, .12); B['sub'].add(S.sub_boom(FQ('F1'), 3.0), 56.52, .10)
bell(56.9, 'C6', .06, d=4.6); bell(57.5, 'F6', .06, d=4.6); bell(58.0, 'A6', .06, d=4.6)
# ================================================================== 58.6 - 60.6  the voice fades: a warm release into the reflection, choir and bells, a long F chord
pad(58.6, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(58.6, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(58.8, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(58.9, 'A6', .06, d=4.6); bell(59.6, 'C7', .06, d=4.6); bell(60.2, 'F6', .05, d=4.4)
solo(59.0, 'C5', 2.0, .08, att=.7, bright=1300); pno(59.2, 'F5', 2.2, .05, .42)

# ================================================================== 60 - 85  the reflection: a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.0, .2)
CH = [(60.2, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
      (74.2, 77.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (77.6, 80.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (80.6, 83.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (83.0, 85.4, ['C2', 'G2', 'Bb2', 'E3', 'G3'], 36, 4)]
IKs = [(60.0, .12), (67.0, .28), (74.2, .6), (80.6, .86), (85.4, .96)]
for a, b, ns, r, ti in CH:
    i = float(np.interp(a + .3, [x for x, y in IKs], [y for x, y in IKs])); pad(a, b, ns, .24 + .5 * i, att=1.0, bright=1100 + 3400 * i)
    arp(a, b, r, ti, .09 + .09 * i, .46 + .2 * i); B['piano'].add(piano(M(ns[0]), min(4.5, b - a + .5), .85), a, .4, pan=-.15)
choir(63.6, 67.0, ['D4', 'F4', 'Bb4'], .2, 'oo', att=1.2); choir(67.0, 74.2, ['A3', 'C4', 'F4', 'A4'], .3, 'ah', att=1.2)
choir(74.2, 80.6, ['A3', 'C4', 'F4', 'A4', 'C5'], .5, 'ah', att=.9); choir(80.6, 85.4, ['F4', 'A4', 'D5', 'F5'], .56, 'ah', att=.8)
THEME = [(61.4, 'C5', 1.6), (63.2, 'A4', 1.4), (65.0, 'D5', 1.6), (66.8, 'F5', 1.4), (68.6, 'D5', 1.2), (70.0, 'F5', 1.2), (71.4, 'G5', 1.8), (73.4, 'E5', 1.2), (74.8, 'F5', 1.6),
         (76.2, 'A5', 1.2), (77.6, 'Bb5', 1.6), (79.2, 'D6', 1.2), (80.4, 'F6', 1.2), (81.6, 'D6', 1.0), (82.5, 'E6', 1.0)]
for t_, nm, d in THEME:
    pno(t_, nm, d + .9, .56, .8)
    if t_ >= 66.0: solo(t_, nm, d, .3, att=.3, bright=2400)
    if t_ >= 76.0: B['brass'].add(horn(M(nm) / 2, d, att=.3, rel=.6, peak=2200), t_, .38, pan=.15)
bell(61.2, 'D6', .24); bell(65.7, 'F6', .26); bell(71.7, 'C6', .3); bell(78.6, 'F6', .3); bell(79.4, 'D6', .26); bell(80.6, 'F6', .3)
for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), t_, g_ * .6)

# ================================================================== 85 - 90  the question: a warm sustained F-major chord that settles
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, 1.0), 85.0, .6); B['sub'].add(S.sub_boom(FQ('F1'), 3.6), 85.0, .45)
for m in ('F3', 'C4', 'F4', 'A4', 'C5'): B['brass'].add(horn(M(m), 4.6, att=.5, rel=1.8, peak=2600), 85.0, .38, pan=-.2 + .1 * (nn(m) % 4))
pad(85.0, 89.0, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .7, att=.5, bright=3800)
choir(85.0, 89.0, ['F3', 'C4', 'F4', 'A4', 'C5', 'F5'], .7, 'ah', att=.6)
n_ = int(SR * 5.8); B['sub'].add(np.sin(2 * np.pi * FQ('F1') * np.arange(n_) / SR).astype(np.float32) * env_pad(n_, .4, 2.4, 3.4), 85.0, .5)
for t_, nm, g_ in ((85.4, 'F6', .42), (86.8, 'A6', .34), (87.6, 'C7', .28)): bell(t_, nm, g_)
for k_, m in enumerate(('F5', 'C6', 'F6', 'A6', 'C7')): pno(87.4 + .22 * k_, m, 3.2, .28, .6, pan=-.4 + .2 * k_)

# ================================================================== reverb + bus mix
ir = make_ir(4.2, 9)
wet = {'str': .36, 'choir': .55, 'brass': .3, 'piano': .32, 'harp': .42, 'bell': .6, 'sub': 0, 'timp': .2, 'dry': 0}
lvl = {'str': 1.0, 'choir': .85, 'brass': .75, 'piano': 1.0, 'harp': .8, 'bell': .8, 'sub': .95, 'timp': .9, 'dry': 1.0}
ML = np.zeros(B['str'].N, np.float32); MR = np.zeros(B['str'].N, np.float32)
for k, b in B.items():
    L, R = b.L * lvl[k], b.R * lvl[k]
    if wet[k] > 0: wl, wr = reverb(L, R, ir, wet[k]); L = L + wl; R = R + wr
    ML += L; MR += R
    sf.write(f'/home/claude/music/out70/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out70/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

