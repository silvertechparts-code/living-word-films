"""Episode 72 (Exodus 22, laws of restitution and of care for the powerless) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn for the laws given to Moses (a low brass fifth at "the LORD gave Moses", a soft choir); a plodding Bb pulse for the thief who pays back; a pastoral F sus2 with a piano figure for the grazing animals;
a tense Bb-minor tremolo with a stroke at "fire" and a brass swell at "spreads", released into a warm F major with bells at "make it good"; a hush for the goods left in care, a grave D minor for the oath before God;
the pad turns tender for "those no one protects" (Bb, then a lone D-minor string for the foreigner, F sus with a soft choir for Egypt), a tender D minor with a piano figure for the widow and the orphan, a Bb tremolo for "if they cry out",
and the lift to F major with a rising choir, brass and bells at "I will surely listen" (the shaft of light); a gentle F sus2 piano figure for lending without interest, an amber Bb for the cloak, a warm F with a bell at "sunset",
a held hush for the one covering for sleeping, a rising D minor for the cry, and the largest swell at "for I am compassionate" into the reflection, which is re-timed to the Ep72 narration.
Outputs: out72/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out72', exist_ok=True)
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






# ================================================================== 0 - 4.4  At Sinai the LORD gave Moses more laws for his people (22:1): a quiet D-minor dawn, a low brass fifth at "the LORD gave Moses" 1.7, a soft choir, a lone string
pad(0.0, 4.8, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 4.9, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=1100), 1.7, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.6, 4.7, ['D4', 'F4', 'A4'], .09, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.0, .06)
solo(3.0, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 4.4 - 7.6  a thief must pay back what he took (22:1-4): a plodding Bb pulse, a lone string, a soft stroke at "pay back" 5.0
pad(4.4, 8.0, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=800)
drone(4.4, 8.1, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (5.0, 5.9, 6.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .045)
solo(5.6, 'D5', 1.8, .06, att=.6, bright=900)
# ================================================================== 7.6 - 10.9  the animals graze a neighbor's field (22:5): a pastoral F sus2, a piano figure, lone strings
pad(7.6, 11.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(7.6, 11.3, FQ('F1'), .10, att=1.0, rel=1.0)
arp(8.0, 10.8, 41, 4, .05, .42)
solo(8.4, 'C5', 1.8, .05, att=.6, bright=1000); solo(9.6, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 10.9 - 13.0  your fire spreads and burns his grain (22:6): a tense Bb minor, a tremolo, a stroke at "fire" 11.07 and "burns" 12.22, a brass swell at "spreads" 11.55
pad(10.9, 13.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.4, bright=900)
drone(10.9, 13.4, FQ('Bb1'), .13, att=.4, rel=1.0)
trem_pad(11.0, 13.2, ['Db3', 'F3', 'Bb3'], .05, 6.5)
for t_ in (11.07, 12.22): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), t_, .07)
for m_ in ('Bb2', 'F3'): B['brass'].add(horn(M(m_), 2.4, att=.9, rel=1.0, peak=1200), 11.55, .045, pan=-.2 + .1 * (nn(m_) % 4))
solo(12.0, 'F5', 1.2, .05, att=.4, bright=900)
# ================================================================== 13.0 - 15.8  you must make it good (22:5-6): the release into F major, a warm choir at "good" 14.4, bells
pad(13.0, 16.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.7, bright=1500)
drone(13.0, 16.2, FQ('F1'), .12, att=.7, rel=1.0)
choir(13.8, 16.0, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.6)
bell(14.12, 'C6', .05, d=4.6); bell(14.45, 'F6', .06, d=4.6); bell(15.0, 'A6', .05, d=4.6); solo(14.2, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 15.8 - 19.0  goods left in someone's care go missing (22:7): a hush on Bb sus, lone strings, a soft stroke at "missing" 18.47
pad(15.8, 19.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(15.8, 19.4, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(16.9, 'C5', 1.8, .05, att=.5, bright=800); solo(18.0, 'Db5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 18.47, .06)
# ================================================================== 19.0 - 23.4  he swears before God that he did not take them (22:8-10): a grave D minor, a brass fifth at "God" 19.98, a soft choir
pad(19.0, 23.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.6, bright=800)
drone(19.0, 23.8, FQ('D1'), .13, att=.6, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.6, rel=1.2, peak=1100), 19.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 19.98, .08)
choir(20.2, 23.2, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(21.0, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 23.4 - 26.9  the laws turn to those no one protects (22:21): the pad turns to a tender Bb, lone strings at "no one protects" 25.3
pad(23.4, 27.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=1.0, bright=900)
drone(23.4, 27.3, FQ('Bb1'), .11, att=1.0, rel=1.0)
solo(24.4, 'F5', 1.6, .05, att=.5, bright=900); solo(25.5, 'D5', 1.8, .06, att=.5, bright=900)
# ================================================================== 26.9 - 29.0  you shall not oppress a foreigner (22:21): a lonely D minor, a lone string
pad(26.9, 29.3, ['D2', 'A2', 'D3', 'F3'], .25, att=.8, bright=700)
drone(26.9, 29.4, FQ('D1'), .11, att=.8, rel=1.0)
solo(27.6, 'A4', 1.8, .06, att=.6, bright=800)
# ================================================================== 29.0 - 32.4  for you were foreigners in Egypt (22:21): a warmer F sus, a soft choir, one bell at "Egypt" 30.4
pad(29.0, 32.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1100)
drone(29.0, 32.8, FQ('F1'), .10, att=1.0, rel=1.0)
choir(29.6, 32.6, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(30.4, 'C6', .045, d=4.6)
# ================================================================== 32.4 - 35.6  you shall not wrong any widow or orphan (22:22): a tender D minor, a lone string, a soft piano figure
pad(32.4, 35.9, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(32.4, 36.0, FQ('D1'), .11, att=.8, rel=1.0)
arp(33.0, 35.6, 38, 3, .035, .40)
solo(33.6, 'F5', 1.8, .05, att=.5, bright=900); pno(34.6, 'D5', 2.4, .04, .42)
# ================================================================== 35.6 - 38.0  if they cry out to me, says the LORD (22:23): a rising Bb tension, a tremolo, a soft stroke at "cry" 36.06
pad(35.6, 38.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.5, bright=900)
drone(35.6, 38.4, FQ('Bb1'), .12, att=.5, rel=1.0)
trem_pad(35.9, 38.1, ['Db3', 'F3', 'Bb3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.6, .8), 36.06, .06)
solo(36.6, 'F5', 1.4, .05, att=.4, bright=900)
# ================================================================== 38.0 - 40.9  I will surely listen (22:23): the shaft of light: the pad lifts to F major at 38.0, a rising choir, brass at "listen" 38.98, bells
pad(38.0, 41.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.4, bright=1600)
drone(38.0, 41.3, FQ('F1'), .12, att=.4, rel=1.0)
choir(38.0, 41.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 38.6, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(38.25, 'C6', .06, d=4.6); bell(38.98, 'F6', .07, d=4.6); bell(39.6, 'A6', .06, d=4.6); solo(38.3, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 40.9 - 45.3  when you lend money to a poor neighbor, do not charge him interest (22:25): a gentle F sus2, a piano figure, a soft bell
pad(40.9, 45.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=1.0, bright=1200)
drone(40.9, 45.7, FQ('F1'), .10, att=1.0, rel=1.0)
arp(41.3, 45.2, 41, 4, .05, .42)
solo(42.0, 'C5', 1.8, .05, att=.5, bright=1000); pno(43.6, 'F5', 2.4, .04, .42)
bell(44.0, 'C6', .04, d=4.6)
# ================================================================== 45.3 - 48.9  if you take his cloak as a pledge (22:26): an amber Bb, a tremolo, a lone string, a soft stroke at "cloak" 47.76
pad(45.3, 49.2, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=900)
drone(45.3, 49.3, FQ('Bb1'), .11, att=.8, rel=1.0)
trem_pad(45.8, 48.8, ['D3', 'F3', 'Bb3'], .04, 6.0)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 47.76, .06)
solo(46.6, 'F5', 1.6, .05, att=.5, bright=900)
# ================================================================== 48.9 - 50.8  return it before sunset (22:26): the pad moves to a warm F, a soft choir, a bell at "sunset" 50.17
pad(48.9, 51.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.6, bright=1300)
drone(48.9, 51.2, FQ('F1'), .11, att=.6, rel=1.0)
choir(49.2, 51.0, ['F3', 'A3', 'C4'], .09, 'oo', att=.6)
bell(50.17, 'C6', .05, d=4.6)
# ================================================================== 50.8 - 54.9  it is his only covering for sleeping (22:27): a held Bb sus hush, lone strings
pad(50.8, 55.2, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(50.8, 55.3, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(51.6, 'C5', 1.8, .05, att=.5, bright=800); solo(52.8, 'Db5', 1.8, .05, att=.5, bright=800)
# ================================================================== 54.9 - 58.0  if he cries out to me, I will listen (22:27): a rising D minor, a tremolo, a soft choir, brass at "listen" 56.66
pad(54.9, 58.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.5, bright=1000)
drone(54.9, 58.4, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(55.2, 57.6, ['D3', 'F3', 'A3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 55.27, .06)
choir(55.6, 58.2, ['D4', 'F4', 'A4'], .10, 'oo', att=.8)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1200), 56.66, .05, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 58.0 - 60.3  for I am compassionate (22:27): the largest swell, F major, a rising choir, brass at "compassionate" 58.91, bells
pad(58.0, 60.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.7, bright=1600)
drone(58.0, 60.9, FQ('F1'), .12, att=.7, rel=1.0)
choir(58.1, 61.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1600), 58.9, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(58.3, 'C6', .05, d=4.6); bell(58.91, 'F6', .07, d=4.6); bell(59.5, 'A6', .06, d=4.6); bell(60.1, 'C7', .05, d=4.4)
solo(58.4, 'C5', 2.0, .07, att=.7, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)
# ================================================================== 60.3 - 63.3  the release into the reflection chord (60.2): a rising choir, bells
choir(60.3, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(60.9, 'C6', .05, d=4.6); bell(61.8, 'A6', .05, d=4.6)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep72 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 69.6, 73.5, 81.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep72 narration (h1 63.3, h2 69.6, h3 73.5, h4 81.6)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.0, .2)
CH = [(60.2, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
      (74.2, 77.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (77.6, 80.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (80.6, 83.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (83.0, 85.4, ['C2', 'G2', 'Bb2', 'E3', 'G3'], 36, 4)]
IKs = [(60.0, .12), (67.0, .28), (74.2, .6), (80.6, .86), (85.4, .96)]
for a, b, ns, r, ti in [(RW(a_), RW(b_), ns_, r_, ti_) for a_, b_, ns_, r_, ti_ in CH]:
    i = float(np.interp(a + .3, [RW(x) for x, y in IKs], [y for x, y in IKs])); pad(a, b, ns, .24 + .5 * i, att=1.0, bright=1100 + 3400 * i)
    arp(a, b, r, ti, .09 + .09 * i, .46 + .2 * i); B['piano'].add(piano(M(ns[0]), min(4.5, b - a + .5), .85), a, .4, pan=-.15)
choir(63.6, 67.0, ['D4', 'F4', 'Bb4'], .2, 'oo', att=1.2); choir(67.0, 74.2, ['A3', 'C4', 'F4', 'A4'], .3, 'ah', att=1.2)
choir(74.2, 80.6, ['A3', 'C4', 'F4', 'A4', 'C5'], .5, 'ah', att=.9); choir(80.6, 85.4, ['F4', 'A4', 'D5', 'F5'], .56, 'ah', att=.8)
THEME = [(61.4, 'C5', 1.6), (63.2, 'A4', 1.4), (65.0, 'D5', 1.6), (66.8, 'F5', 1.4), (68.6, 'D5', 1.2), (70.0, 'F5', 1.2), (71.4, 'G5', 1.8), (73.4, 'E5', 1.2), (74.8, 'F5', 1.6),
         (76.2, 'A5', 1.2), (77.6, 'Bb5', 1.6), (79.2, 'D6', 1.2), (80.4, 'F6', 1.2), (81.6, 'D6', 1.0), (82.5, 'E6', 1.0)]
for t_, nm, d in [(RW(t0_), nm_, d_) for t0_, nm_, d_ in THEME]:
    pno(t_, nm, d + .9, .56, .8)
    if t_ >= 66.0: solo(t_, nm, d, .3, att=.3, bright=2400)
    if t_ >= 76.0: B['brass'].add(horn(M(nm) / 2, d, att=.3, rel=.6, peak=2200), t_, .38, pan=.15)
bell(RW(61.2), 'D6', .24); bell(RW(65.7), 'F6', .26); bell(RW(71.7), 'C6', .3); bell(RW(78.6), 'F6', .3); bell(RW(79.4), 'D6', .26); bell(RW(80.6), 'F6', .3)
for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), RW(t_), g_ * .6)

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
    sf.write(f'/home/claude/music/out72/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out72/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

