"""Episode 67 (Exodus 17, Hands Held Up) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the dry D-minor waste of Rephidim, a Bb-minor quarrel, a lone string for Moses' cry, an E/F pad for "ready to stone me", a hush and a warm F-major light for the LORD's word,
one timpani stroke when the staff strikes the rock and bells running down with the water, a questioning suspended chord for Massah and Meribah, sudden E/F drums for Amalek, a firm D-minor march for Joshua's men,
a swell when the hands are raised and a fall when they drop, a weary lone string for the tired arms, a patient warm F major for Aaron and Hur holding up his hands, a measured resolve for the defeat of Amalek,
and a solemn Bb-to-F calm for the altar -> the reflection and question as before.
Outputs: out67/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out67', exist_ok=True)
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






# ================================================================== 0 - 4.3  no water at Rephidim (17:1): dry D minor, a low drone, one lone string
pad(0.0, 4.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(0.0, 5.0, FQ('D1'), .13, att=.9, rel=1.2)
solo(0.9, 'F4', 2.6, .08, att=.7, bright=800); trem_pad(1.4, 4.6, ['F3', 'A3', 'D4'], .045, 5.4); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.4, .07)
# ================================================================== 4.3 - 7.2  the people quarrel with Moses: did you bring us here to die of thirst? (17:2-3): a Bb-minor lament, a restless beat
pad(4.3, 9.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.6, bright=700)
drone(4.3, 10.0, FQ('Bb1'), .14, att=.6, rel=1.0)
trem_pad(4.6, 9.4, ['Db3', 'F3', 'Bb3'], .06, 5.8)
for tt_ in (4.6, 5.5, 6.4, 7.3): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 7.2 - 9.4  Moses cried out to the LORD (17:4): one lone string, a held note
solo(7.4, 'Db5', 2.4, .08, att=.5, bright=700); solo(8.8, 'C5', 2.2, .07, att=.5, bright=700)
# ================================================================== 9.4 - 12.3  "they are almost ready to stone me" (17:4): a dissonant E/F pad, a heavy beat
pad(9.4, 12.7, ['E2', 'B2', 'E3', 'F3'], .30, att=.4, bright=800)
drone(9.4, 12.8, FQ('E1'), .13, att=.4, rel=1.0)
trem_pad(9.6, 12.3, ['F3', 'Bb3', 'E4'], .06, 6.2)
B['timp'].add(S.timpani(FQ('E1'), 2.2, .8), 9.5, .08); B['sub'].add(S.sub_boom(FQ('E1'), 2.2), 9.52, .06)
for tt_ in (10.5, 11.3): B['timp'].add(S.timpani(FQ('E1'), 1.4, .8), tt_, .06)
solo(10.0, 'F5', 2.0, .07, att=.5, bright=850)
# ================================================================== 12.3 - 15.8  the LORD: take your staff and some elders (17:5): a hush, then a warm F major
pad(12.3, 16.2, ['F2', 'C3', 'F3', 'Bb3'], .26, att=1.2, bright=900)
drone(12.3, 17.2, FQ('F1'), .11, att=1.0, rel=1.0)
choir(12.6, 15.8, ['F3', 'Bb3', 'C4'], .11, 'oo', att=1.2)
bell(13.1, 'F6', .05, d=4.6); solo(13.5, 'C5', 2.4, .08, att=.5, bright=1000)
# ================================================================== 15.8 - 17.8  to the rock at Horeb; the staff strikes it at 17.1 (17:6): a rising tension, a single timpani stroke, then bells running down with the water
pad(15.8, 17.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
for tt_, g_ in ((16.2, .04), (16.6, .05), (16.9, .06)): B['timp'].add(S.timpani(FQ('F1'), 1.4, .8), tt_, g_)
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 17.08, .13); B['sub'].add(S.sub_boom(FQ('F1'), 2.6), 17.1, .10)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.4, peak=1400), 17.3, .06, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 17.4 - 20.6  water came out (17:6): a bright F major, rising bells, a choir, a rolling piano figure
pad(17.4, 21.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1900)
drone(17.4, 21.2, FQ('F1'), .14, att=.5, rel=1.0)
choir(17.5, 20.9, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
bell(17.5, 'F6', .07, d=4.6); bell(18.0, 'A6', .06, d=4.6); bell(18.6, 'C7', .06, d=4.6); bell(19.4, 'F6', .05, d=4.6); bell(20.0, 'A6', .05, d=4.6)
arp(18.0, 20.6, 41, 4, .08, .55)
# ================================================================== 20.6 - 23.6  the place was named Massah and Meribah, because Israel tested the LORD (17:7): a Bb suspended chord, a lone string
pad(20.6, 24.0, ['Bb1', 'F2', 'Bb2', 'Eb3', 'F3'], .26, att=.8, bright=1100)
drone(20.6, 24.2, FQ('Bb1'), .10, att=.8, rel=1.0)
solo(20.9, 'D5', 2.2, .07, att=.5, bright=1100); solo(22.4, 'C5', 2.2, .07, att=.5, bright=1100); bell(21.8, 'F6', .04, d=4.6)
# ================================================================== 23.6 - 26.1  "is the LORD among us or not?" (17:7): a suspended chord that does not resolve, a questioning lone string
pad(23.6, 26.4, ['F2', 'C3', 'G3', 'Bb3'], .26, att=.6, bright=1100)
drone(23.6, 26.4, FQ('F1'), .10, att=.6, rel=1.0)
solo(23.8, 'G4', 2.0, .08, att=.5, bright=1100); solo(24.9, 'Bb4', 1.8, .07, att=.5, bright=1100); bell(25.4, 'C6', .05, d=4.6)
# ================================================================== 26.1 - 27.6  Amalek attacked (17:8): sudden E/F drums and a low pad
pad(26.1, 28.2, ['E2', 'B2', 'E3', 'F3'], .32, att=.15, bright=900)
drone(26.1, 28.4, FQ('E1'), .15, att=.15, rel=1.0)
B['timp'].add(S.timpani(FQ('E1'), 2.4, .8), 26.15, .11); B['sub'].add(S.sub_boom(FQ('E1'), 2.4), 26.17, .08)
for tt_ in (26.7, 27.15): B['timp'].add(S.timpani(FQ('E1'), 1.4, .8), tt_, .07)
# ================================================================== 27.6 - 33.9  Moses to Joshua: choose men and fight; I will stand on the hill with the staff of God (17:9): a firm D-minor march, low brass fifths
pad(27.6, 34.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.6, bright=1200)
drone(27.6, 34.4, FQ('D1'), .13, att=.6, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.2, peak=1300), 28.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1300), 31.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
for tt_ in (28.2, 29.1, 30.0, 30.9, 31.8, 32.7, 33.4): B['timp'].add(S.timpani(FQ('D1'), 1.4, .8), tt_, .05)
solo(29.0, 'A4', 2.2, .07, att=.5, bright=1300); solo(32.2, 'F4', 2.0, .07, att=.5, bright=1300)
# ================================================================== 33.9 - 38.0  Joshua fought; Moses, Aaron and Hur went up to the top of the hill (17:10): denser drums, a climbing piano line
pad(33.9, 38.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.3, bright=1300)
drone(33.9, 38.4, FQ('D1'), .14, att=.3, rel=1.0)
for tt_ in (34.0, 34.6, 35.2, 35.8, 36.4, 37.0, 37.6): B['timp'].add(S.timpani(FQ('D1'), 1.2, .8), tt_, .05)
for tt_, n_ in ((35.3, 'D5'), (35.9, 'E5'), (36.5, 'F5'), (37.1, 'G5'), (37.7, 'A5')): pno(tt_, n_, 2.2, .05, .45)
solo(35.4, 'A4', 2.4, .08, att=.4, bright=1400)
# ================================================================== 38.0 - 41.2  Moses held up his hand and Israel prevailed (17:11): a swell, F major, brass and choir
pad(38.0, 41.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.3, bright=2000)
drone(38.0, 41.8, FQ('F1'), .15, att=.3, rel=1.0)
choir(38.1, 41.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.4, rel=1.4, peak=1900), 38.1, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 38.1, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 38.12, .08)
bell(38.4, 'F6', .06, d=4.6); bell(39.4, 'A6', .05, d=4.6); bell(40.4, 'C7', .05, d=4.6)
# ================================================================== 41.2 - 44.2  whenever he lowered his hand, Amalek prevailed (17:11): a fall to Bb minor, a dark pad, a heavy beat
pad(41.2, 44.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.3, bright=800)
drone(41.2, 44.7, FQ('Bb1'), .14, att=.3, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 41.3, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 41.32, .06)
for tt_ in (42.3, 43.1): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), tt_, .05)
solo(41.8, 'Db5', 2.2, .07, att=.4, bright=800)
# ================================================================== 44.2 - 48.0  Moses' hands grew heavy; they took a stone and put it under him (17:12): a weary lone string falling, a slow heartbeat
pad(44.2, 48.4, ['D2', 'A2', 'D3', 'F3'], .24, att=1.0, bright=700)
drone(44.2, 48.6, FQ('D1'), .11, att=1.0, rel=1.0)
trem_pad(44.6, 48.0, ['F3', 'A3', 'D4'], .045, 5.0)
solo(44.5, 'F5', 2.0, .08, att=.6, bright=800); solo(46.0, 'D5', 2.0, .07, att=.6, bright=800); solo(47.2, 'C5', 1.8, .06, att=.6, bright=800)
for tt_ in (44.8, 46.0, 47.2): B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), tt_, .045)
# ================================================================== 48.0 - 52.4  Aaron and Hur held up his hands, one on each side, until sunset (17:12): patient, warm, a steady F major, a choir and a slow piano figure
pad(48.0, 52.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.2, bright=1500)
drone(48.0, 53.0, FQ('F1'), .12, att=1.2, rel=1.2)
choir(48.4, 52.4, ['A3', 'C4', 'F4'], .14, 'oo', att=1.4)
arp(48.4, 52.4, 41, 4, .07, .48)
bell(49.0, 'A6', .05, d=4.6); bell(50.4, 'C7', .05, d=4.6); bell(51.6, 'F6', .05, d=4.6)
# ================================================================== 52.4 - 55.4  Joshua defeated Amalek with the sword (17:13): a measured resolve, brass and a timpani, no triumph
pad(52.4, 55.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1700)
drone(52.4, 56.0, FQ('F1'), .13, att=.5, rel=1.2)
choir(52.6, 55.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.7, rel=1.4, peak=1500), 52.6, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 52.6, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 52.62, .06)
bell(53.2, 'A6', .05, d=4.6); bell(54.2, 'C7', .05, d=4.6)
# ================================================================== 55.4 - 60.6  Moses built an altar and called it The LORD is my banner (17:15): solemn Bb to a calm F, a soft choir and bells, into the reflection
pad(55.4, 58.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.8, bright=1200)
pad(58.0, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1400)
drone(55.4, 58.6, FQ('Bb1'), .11, att=.8, rel=1.2); drone(58.0, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(55.6, 58.3, ['D4', 'F4', 'Bb4'], .11, 'oo', att=1.0); choir(58.2, 60.6, ['F4', 'A4', 'C5'], .12, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 56.0, .06); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 56.02, .05)
bell(56.6, 'D6', .06, d=4.6); bell(57.5, 'F6', .06, d=4.6); bell(58.4, 'A6', .06, d=4.6); bell(59.4, 'C7', .06, d=4.4)
solo(58.3, 'C5', 2.4, .08, att=.7, bright=1300); pno(58.8, 'F5', 2.2, .05, .42)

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
    sf.write(f'/home/claude/music/out67/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out67/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

