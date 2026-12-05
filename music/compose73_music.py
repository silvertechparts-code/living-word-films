"""Episode 73 (Exodus 23, justice, kindness to an enemy, rest and an angel on the way) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn for the laws that go on (a low brass fifth at "laws", a soft choir) with a thin tremolo at "false report"; a plodding Bb pulse for the crowd with timpani steps and a stroke at "wrong";
a grave D minor with a brass fifth at "justice" for the court, a tense Bb-minor tremolo with strokes at "never" and "bribe"; a pastoral F sus2 with a piano figure for the enemy's wandering ox, a warm F with a bell at "back";
a Bb hush with a stroke at "collapsed", then the lift into F major with a choir, brass and bells at "lift"; the pad turns tender for the foreigner (Bb, then a lone D-minor string), F sus with a choir and a bell at "Egypt";
a pastoral F sus2 piano figure for sowing, a hush for the fallow year, a rising F major with brass and bells at "eat"; a gentle piano figure for work and rest and bells at "animals, servants, foreigners, refreshed";
a rising D minor processional with soft timpani and a brass fifth at "pilgrim", a bright F with bells for the feasts; a D-minor hush for "the LORD said", the lift into F major with brass and bells at "angel", the largest swell at "guard you on the way",
and a rising choir at "listen to him" into the reflection, which is re-timed to the Ep73 narration.
Outputs: out73/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out73', exist_ok=True)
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






# ================================================================== 0 - 3.8  the laws go on (hall) and do not repeat a false report (23:1): a quiet D-minor dawn, a low brass fifth at "laws" 0.5, a soft choir, a thin tremolo and a soft stroke at "false report" 2.69
pad(0.0, 4.1, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 4.2, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.8, rel=1.2, peak=1100), 0.5, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(0.7, 3.8, ['D4', 'F4', 'A4'], .08, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.6, .06)
solo(1.4, 'A4', 1.8, .06, att=.6, bright=900)
trem_pad(2.3, 3.9, ['F3', 'A3', 'D4'], .035, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), 2.69, .05)
# ================================================================== 3.8 - 7.6  do not follow the crowd in doing wrong (23:2): a plodding Bb pulse, timpani steps, a lone string, a stroke at "wrong" 5.79
pad(3.8, 8.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.8, bright=800)
drone(3.8, 8.1, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (4.2, 4.9, 5.6, 6.3, 7.0): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .04)
solo(5.0, 'D5', 1.8, .06, att=.6, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 5.79, .07)
trem_pad(5.3, 7.4, ['Db3', 'F3', 'Bb3'], .035, 6.0)
# ================================================================== 7.6 - 10.9  do not twist justice against the poor in court (23:6): a grave D minor, a brass fifth and a stroke at "justice" 8.97, a soft choir
pad(7.6, 11.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.7, bright=800)
drone(7.6, 11.3, FQ('D1'), .13, att=.7, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.7, rel=1.2, peak=1100), 8.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 8.97, .08)
choir(9.0, 11.0, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(9.4, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 10.9 - 14.0  never take a bribe (23:8): a tense Bb minor, a tremolo, strokes at "never" 11.4 and "bribe" 11.98, a brass swell at "take" 11.65
pad(10.9, 14.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.4, bright=900)
drone(10.9, 14.4, FQ('Bb1'), .13, att=.4, rel=1.0)
trem_pad(11.0, 13.9, ['Db3', 'F3', 'Bb3'], .05, 6.5)
for t_ in (11.4, 11.98): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), t_, .07)
for m_ in ('Bb2', 'F3'): B['brass'].add(horn(M(m_), 2.4, att=.9, rel=1.0, peak=1200), 11.65, .045, pan=-.2 + .1 * (nn(m_) % 4))
solo(12.6, 'F5', 1.2, .05, att=.4, bright=900)
# ================================================================== 14.0 - 17.4  your enemy's ox or donkey wandering (23:4): a pastoral F sus2, a piano figure, lone strings
pad(14.0, 17.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(14.0, 17.8, FQ('F1'), .10, att=1.0, rel=1.0)
arp(14.4, 17.3, 41, 4, .05, .42)
solo(15.0, 'C5', 1.8, .05, att=.6, bright=1000); solo(16.2, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 17.4 - 19.3  bring it back (23:4): the pad moves to a warm F major, a soft choir, a bell at "back" 18.25
pad(17.4, 19.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.6, bright=1300)
drone(17.4, 19.7, FQ('F1'), .12, att=.6, rel=1.0)
choir(17.7, 19.5, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.6)
bell(18.25, 'C6', .05, d=4.6); bell(18.6, 'F6', .045, d=4.6); solo(17.9, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 19.3 - 21.0  if it has collapsed under its load (23:5): a Bb sus hush, a stroke at "collapsed" 19.51, a thin tremolo, a lone string
pad(19.3, 21.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.5, bright=800)
drone(19.3, 21.4, FQ('Bb1'), .11, att=.5, rel=.8)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 19.51, .07)
trem_pad(19.6, 21.1, ['Db3', 'F3', 'Bb3'], .035, 6.0)
solo(20.0, 'Db5', 1.4, .05, att=.4, bright=800)
# ================================================================== 21.0 - 23.6  help lift it (23:5): the lift into F major, a rising choir, brass at "lift" 21.4, bells
pad(21.0, 24.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
drone(21.0, 24.1, FQ('F1'), .12, att=.5, rel=1.0)
choir(21.1, 23.9, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.8, att=.7, rel=1.3, peak=1400), 21.4, .055, pan=-.2 + .1 * (nn(m_) % 4))
bell(21.55, 'C6', .05, d=4.6); bell(22.1, 'F6', .055, d=4.6); bell(22.7, 'A6', .05, d=4.6); solo(21.3, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 23.6 - 27.0  you shall not oppress a foreigner; you know what it is to be one (23:9): a tender Bb, then a lone D minor, lone strings
pad(23.6, 26.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .25, att=1.0, bright=900)
drone(23.6, 26.3, FQ('Bb1'), .11, att=1.0, rel=1.0)
solo(24.5, 'F5', 1.6, .05, att=.5, bright=900)
pad(25.8, 27.6, ['D2', 'A2', 'D3', 'F3'], .25, att=.8, bright=700)
drone(25.8, 27.7, FQ('D1'), .11, att=.8, rel=1.0)
solo(26.1, 'A4', 1.8, .06, att=.6, bright=800)
# ================================================================== 27.0 - 31.2  for you were foreigners in Egypt (23:9): a warmer F sus, a soft choir, a bell at "Egypt" 28.73
pad(27.4, 31.5, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1100)
drone(27.4, 31.6, FQ('F1'), .10, att=1.0, rel=1.0)
choir(27.8, 31.3, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(28.73, 'C6', .045, d=4.6); solo(29.6, 'C5', 1.8, .05, att=.5, bright=1000)
# ================================================================== 31.2 - 33.9  sow and harvest for six years (23:10): a pastoral F sus2, a piano figure, a lone string
pad(31.2, 34.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(31.2, 34.3, FQ('F1'), .10, att=1.0, rel=1.0)
arp(31.5, 33.9, 41, 4, .05, .42)
solo(32.3, 'A4', 1.8, .05, att=.5, bright=1000)
# ================================================================== 33.9 - 36.5  the seventh year, let the land lie fallow (23:11): a held Bb sus hush, lone strings
pad(33.9, 36.8, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(33.9, 36.9, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(34.5, 'C5', 1.8, .05, att=.5, bright=800); solo(35.5, 'Db5', 1.6, .05, att=.5, bright=800)
# ================================================================== 36.5 - 39.8  so the poor may eat from it (23:11): the pad lifts to a warm F major, a rising choir, brass at "poor" 36.9, bells at "eat" 37.27
pad(36.5, 40.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(36.5, 40.2, FQ('F1'), .12, att=.6, rel=1.0)
choir(36.8, 40.0, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1400), 36.9, .055, pan=-.2 + .1 * (nn(m_) % 4))
bell(37.27, 'C6', .055, d=4.6); bell(37.9, 'F6', .06, d=4.6); bell(38.6, 'A6', .05, d=4.6); solo(36.9, 'C5', 2.0, .06, att=.5, bright=1300)
# ================================================================== 39.8 - 42.4  work six days, rest on the seventh (23:12): a gentle F sus2, a piano figure, a soft choir and a bell at "seventh" 41.64
pad(39.8, 42.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=.9, bright=1200)
drone(39.8, 42.8, FQ('F1'), .10, att=.9, rel=1.0)
arp(40.0, 42.4, 41, 4, .05, .42)
choir(41.1, 42.7, ['F3', 'A3', 'C4'], .08, 'oo', att=.6)
bell(41.64, 'F6', .045, d=4.6)
# ================================================================== 42.4 - 46.3  so that animals, servants and foreigners may be refreshed (23:12): a warm F, a soft choir, a bell for each: animals 42.93, servants 43.74, foreigners 44.41, refreshed 45.31
pad(42.4, 46.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=1.0, bright=1300)
drone(42.4, 46.7, FQ('F1'), .11, att=1.0, rel=1.0)
choir(42.8, 46.5, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(42.93, 'C6', .045, d=4.6); bell(43.74, 'F6', .045, d=4.6); bell(44.41, 'A6', .045, d=4.6); bell(45.31, 'C7', .05, d=4.4)
solo(43.3, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 46.3 - 50.9  three times a year keep a pilgrim feast (23:14-17): a rising D minor processional, soft timpani steps, a brass fifth at "pilgrim" 49.5
pad(46.3, 51.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=1.0, bright=1000)
drone(46.3, 51.3, FQ('D1'), .12, att=1.0, rel=1.0)
for t_ in (46.9, 47.6, 48.3, 49.0, 49.7, 50.4): B['timp'].add(S.timpani(FQ('D1'), 1.0, .7), t_, .035)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1100), 49.5, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(48.2, 51.0, ['D4', 'F4', 'A4'], .09, 'oo', att=.8)
solo(47.5, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 50.9 - 55.4  unleavened bread, the harvest, the ingathering (23:15-16): a bright F, a rising choir, bells at 50.96, 52.19, 53.05, 53.65
pad(50.9, 55.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.7, bright=1500)
drone(50.9, 55.9, FQ('F1'), .12, att=.7, rel=1.0)
choir(51.4, 55.6, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.8)
bell(50.96, 'C6', .05, d=4.6); bell(52.19, 'F6', .055, d=4.6); bell(53.05, 'A6', .055, d=4.6); bell(53.65, 'C7', .05, d=4.4)
solo(51.4, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 55.4 - 57.4  the LORD said (23:20): a D-minor hush, a thin tremolo, a stroke at "LORD" 55.86, a brass fifth at "said" 56.1
pad(55.4, 57.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.5, bright=900)
drone(55.4, 57.8, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(55.6, 57.3, ['D3', 'F3', 'A3'], .04, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 55.86, .06)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.2, att=.6, rel=1.0, peak=1100), 56.1, .05, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 57.4 - 60.4  I am sending an angel before you, to guard you on the way (23:20): the shaft of light: F major at 57.4, a rising choir, brass at "angel" 57.74, the largest swell at "guard" 59.01, bells
pad(57.4, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.5, bright=1600)
drone(57.4, 61.1, FQ('F1'), .12, att=.5, rel=1.0)
choir(57.5, 61.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 57.74, .06, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1600), 59.01, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(57.74, 'C6', .06, d=4.6); bell(58.23, 'F6', .07, d=4.6); bell(58.9, 'A6', .06, d=4.6); bell(59.5, 'C7', .05, d=4.4)
solo(57.8, 'C5', 2.0, .07, att=.6, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)
# ================================================================== 60.4 - 63.3  listen to him (23:21), the release into the reflection chord: a rising choir, bells
choir(60.4, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(60.64, 'C6', .05, d=4.6); bell(60.9, 'F6', .045, d=4.6); bell(61.8, 'A6', .05, d=4.6); solo(60.7, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep73 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep73 narration (h1 63.3, h2 70.2, h3 74.4, h4 80.6)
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
    sf.write(f'/home/claude/music/out73/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out73/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

