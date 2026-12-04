"""Episode 71 (Exodus 21, laws for slaves and for injuries) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet, grave dawn for the laws given to Moses (D minor hush, a low brass fifth at "the LORD gave Moses laws", a soft choir); a plodding Bb pulse for the slave's six years of service,
the pad opening into F major with bells at "went free in the seventh, owing nothing"; a grave D minor for the daughter who did not go free like men, a Bb tension with a soft stroke on each of food, clothing and marriage rights,
and a lift to F for "she could leave"; a low D minor with one deep stroke at "was to die" for the killer, the pad softening through Bb sus into a warm F at "a place of refuge"; a tense D minor for the quarrel, then a gentle F sus2 with a piano figure for recovery and full healing;
the darkest passage at "a slave died under his master's rod" (Bb minor, a low note and a held hush, no impact), a firm D-minor brass fifth for "the act was to be avenged", a cold hush for "he was not punished" and a bare D drone for "the slave was his property";
a tense amber Bb for the pregnant woman and the fighting men, a calmer F sus for what her husband demanded, a rising D minor with a stroke on each of "life for life, eye for eye";
then the release at "the slave went free" (F major, a rising choir, bells) and the reflection and question as before.
Outputs: out71/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out71', exist_ok=True)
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






# ================================================================== 0 - 5.3  After the commandments, the LORD gave Moses laws to set before the people (21:1): a quiet D-minor dawn, a low brass fifth at "the LORD gave" 1.9, a soft choir, a lone string
pad(0.0, 5.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 5.7, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=1100), 1.8, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.7, 5.4, ['D4', 'F4', 'A4'], .09, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.3, .06)
solo(3.2, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 5.3 - 8.0  a Hebrew slave served six years (21:2): a plodding Bb pulse, a lone string, no bells
pad(5.3, 8.4, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=800)
drone(5.3, 8.5, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (5.9, 6.8, 7.7): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .045)
solo(6.3, 'D5', 1.8, .06, att=.6, bright=900)
# ================================================================== 8.0 - 11.0  then went free in the seventh, owing nothing (21:2): the pad opens to F major, a warm choir, bells for freedom
pad(8.0, 11.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1500)
drone(8.0, 11.5, FQ('F1'), .12, att=.8, rel=1.0)
choir(8.2, 11.2, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=1.0)
bell(8.6, 'C6', .05, d=4.6); bell(9.2, 'F6', .05, d=4.6); bell(9.9, 'A6', .06, d=4.6); solo(8.8, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 11.0 - 14.4  a daughter sold as a slave did not go free like men (21:7): a grave D minor, a lone falling string, one soft stroke at "did not go free" 12.6
pad(11.0, 14.6, ['D2', 'A2', 'D3', 'F3'], .27, att=.6, bright=800)
drone(11.0, 14.7, FQ('D1'), .12, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 12.6, .06)
solo(12.2, 'A4', 1.8, .06, att=.5, bright=900); solo(13.3, 'F4', 1.8, .05, att=.5, bright=900)
# ================================================================== 14.4 - 18.3  but if her master withheld food, clothing or marriage rights (21:10): a Bb-minor tension, a trembling pad, a soft stroke on each: food 15.75, clothing 16.49, marriage rights 17.14
pad(14.4, 18.5, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.6, bright=800)
drone(14.4, 18.6, FQ('Bb1'), .12, att=.6, rel=1.0)
trem_pad(15.0, 18.2, ['Db3', 'F3', 'Bb3'], .045, 6.5)
for t_ in (15.75, 16.49, 17.14): B['timp'].add(S.timpani(FQ('Bb1'), 1.6, .8), t_, .06)
solo(16.1, 'F5', 1.6, .05, att=.5, bright=900)
# ================================================================== 18.3 - 20.2  she could leave (21:11): the pad lifts to F, a soft choir, bells
pad(18.3, 20.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.5, bright=1400)
drone(18.3, 20.7, FQ('F1'), .11, att=.5, rel=1.0)
choir(18.5, 20.4, ['F3', 'A3', 'C4'], .11, 'ah', att=.5)
bell(18.6, 'C6', .05, d=4.6); bell(19.1, 'A6', .05, d=4.6); solo(18.7, 'C5', 1.6, .06, att=.5, bright=1200)
# ================================================================== 20.1 - 22.7  whoever killed on purpose was to die (21:12): a low D minor, a brass fifth, one deep stroke at "die" 21.93
pad(20.1, 23.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.5, bright=800)
drone(20.1, 23.1, FQ('D1'), .13, att=.5, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.5, rel=1.2, peak=1100), 20.4, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 21.93, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 21.95, .08)
solo(20.9, 'A4', 1.6, .05, att=.5, bright=900)
# ================================================================== 22.7 - 27.3  whoever killed by accident could flee to a place of refuge (21:13): Bb sus softening to a warm F, a hurried string, a bell and a choir at "refuge" 25.85
pad(22.7, 25.4, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.7, bright=1000)
drone(22.7, 25.5, FQ('Bb1'), .11, att=.7, rel=1.0)
solo(23.6, 'D5', 1.4, .05, att=.4, bright=900); solo(24.7, 'F5', 1.4, .06, att=.4, bright=1000)
pad(25.2, 27.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(25.2, 27.9, FQ('F1'), .11, att=.7, rel=1.0)
choir(25.4, 27.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.7)
bell(25.9, 'C6', .06, d=4.6); bell(26.5, 'F6', .05, d=4.6)
# ================================================================== 27.3 - 29.4  if a quarrel left a man hurt (21:18): a tense D minor, a tremolo, one soft stroke at "hurt" 28.7
pad(27.3, 29.8, ['D2', 'A2', 'D3', 'F3'], .27, att=.5, bright=800)
drone(27.3, 29.9, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(27.6, 29.6, ['D3', 'F3', 'A3'], .045, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 28.7, .07)
# ================================================================== 29.4 - 33.4  the attacker paid for recovery time and full healing (21:19): a gentle F sus2, a piano figure, bells, a warm choir at "full healing" 31.7
pad(29.4, 33.8, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1400)
drone(29.4, 33.9, FQ('F1'), .10, att=1.0, rel=1.0)
choir(31.3, 33.6, ['F3', 'A3', 'C4'], .11, 'ah', att=.9)
arp(29.8, 33.2, 41, 4, .055, .44)
bell(30.6, 'C6', .045, d=4.6); bell(31.7, 'A6', .05, d=4.6); bell(32.3, 'F6', .045, d=4.6)
solo(30.4, 'C5', 2.0, .06, att=.6, bright=1100); pno(31.8, 'F5', 2.4, .045, .42)
# ================================================================== 33.4 - 36.0  if a slave died under his master's rod (21:20): the darkest passage, Bb minor, a low note and a held hush, a deep stroke at "died" 34.06 and a softer one at "rod" 35.36 (no impact)
pad(33.4, 36.4, ['Bb1', 'F2', 'Bb2', 'Db3'], .30, att=.6, bright=700)
drone(33.4, 36.5, FQ('Bb1'), .14, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, 1.0), 34.06, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 34.08, .07)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 35.36, .06)
trem_pad(34.4, 36.2, ['Db3', 'F3', 'Bb3'], .04, 6.0); solo(34.8, 'F5', 1.8, .05, att=.5, bright=800)
# ================================================================== 36.0 - 38.3  the act was to be avenged (21:20): a firm D-minor brass fifth at "the act" 36.25, a stroke at "avenged" 37.05
pad(36.0, 38.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.4, bright=1000)
drone(36.0, 38.7, FQ('D1'), .14, att=.4, rel=1.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1300), 36.25, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, 1.0), 37.05, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 37.07, .07)
# ================================================================== 38.3 - 42.3  if the slave lived a day or two, the master was not punished (21:21): a cold Bb sus hush, lone strings, a soft stroke at "not punished" 41.0
pad(38.3, 42.6, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(38.3, 42.7, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(39.1, 'C5', 1.8, .05, att=.5, bright=800); solo(40.2, 'Db5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 41.0, .06)
# ================================================================== 42.3 - 44.8  the slave was his property (21:21): the coldest: a bare D drone and a single low string, a deep note at "property" 43.3
pad(42.3, 45.2, ['D2', 'A2', 'D3'], .24, att=.8, bright=600)
drone(42.3, 45.3, FQ('D1'), .14, att=.8, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, 1.0), 43.3, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 43.32, .07)
solo(43.7, 'D4', 1.8, .05, att=.6, bright=700)
# ================================================================== 44.8 - 48.2  if men fighting struck a pregnant woman and she miscarried (21:22): a tense amber Bb, a tremolo, a soft stroke at "struck" 45.83, a hush at "miscarried" 47.4
pad(44.8, 48.6, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.6, bright=900)
drone(44.8, 48.7, FQ('Bb1'), .11, att=.6, rel=1.0)
trem_pad(45.2, 48.0, ['D3', 'F3', 'Bb3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 45.83, .07)
solo(46.4, 'F5', 1.6, .05, att=.5, bright=900); solo(47.5, 'D5', 1.6, .05, att=.5, bright=800)
# ================================================================== 48.2 - 52.8  but no further injury followed, the offender paid what her husband demanded (21:22): a calmer F sus, a piano figure, a warm lone string
pad(48.2, 53.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=.9, bright=1200)
drone(48.2, 53.3, FQ('F1'), .10, att=.9, rel=1.0)
arp(48.6, 52.6, 41, 4, .05, .42)
solo(49.6, 'C5', 1.8, .06, att=.5, bright=1000); solo(51.4, 'A4', 1.8, .05, att=.5, bright=1000)
choir(50.3, 52.9, ['F3', 'A3', 'C4'], .08, 'oo', att=.9)
# ================================================================== 52.8 - 56.8  if injury followed: life for life, eye for eye (21:23-24): a rising D minor, a stroke on each: life 54.67, life 55.10, eye 55.82, eye 56.21; a brass fifth swells
pad(52.8, 57.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.5, bright=1000)
drone(52.8, 57.3, FQ('D1'), .13, att=.5, rel=1.0)
trem_pad(53.2, 56.8, ['D3', 'F3', 'A3'], .05, 7.0)
for t_, g_ in ((54.67, .09), (55.10, .08), (55.82, .09), (56.21, .09)): B['timp'].add(S.timpani(FQ('D1'), 1.8, .9), t_, g_)
B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 54.69, .07)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=1.2, rel=1.0, peak=1300), 54.4, .05, pan=-.2 + .1 * (nn(m_) % 4))
solo(53.6, 'A4', 1.6, .05, att=.5, bright=900)
# ================================================================== 56.8 - 60.3  if a master knocked out a slave's eye or tooth (21:26): a held Bb sus hush, a lone string, a soft stroke at "eye" 59.28 -- nothing violent is sounded
pad(56.8, 60.6, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.9, bright=800)
drone(56.8, 60.7, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(58.1, 'F5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 59.28, .06)
# ================================================================== 60.3 - 63.3  the slave went free (21:26-27): the release into F major with the reflection chord (60.2), a rising choir, brass at "free" 61.25, bells
choir(60.3, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .20, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1700), 61.1, .07, pan=-.2 + .1 * (nn(m_) % 4))
bell(60.9, 'C6', .06, d=4.6); bell(61.3, 'F6', .07, d=4.6); bell(61.8, 'A6', .06, d=4.6); bell(62.4, 'C7', .05, d=4.4)
solo(60.6, 'C5', 2.0, .08, att=.7, bright=1300); pno(61.2, 'F5', 2.2, .05, .42)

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
    sf.write(f'/home/claude/music/out71/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out71/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

