"""Episode 75 (Exodus 25, the gifts, the sanctuary, the ark with its cover and cherubim, the table with the bread, the lampstand: a home among them) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD", a soft choir); a rising F-major call for the gifts, a bell for each gift (gold, silver, bronze, the yarns, the linen, the wood, the oil, the spices, the stones);
a warm hopeful F major for the sanctuary and "dwell in their midst"; a reverent D minor with a soft timpani step for the ark, golden bells for the gold, a steady step for the poles that carry it and a brass fifth at "covenant";
a bright F major for the cover and a rising choir with brass and bells for the cherubim and their wings; a luminous hush with a brass fifth at "meet" and high bells for the voice above the cover; a warm homely F with a piano figure for the table and the bread;
a rising F major for the lampstand, a bell for each branch and the climax at the seven lamps (brass, choir, timpani, seven rising bells); a luminous plateau for the pattern shown on the mountain and a rising choir into the reflection, which is re-timed to the Ep75 narration.
Outputs: out75/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out75', exist_ok=True)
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






brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
# ================================================================== 0 - 2.2  The LORD told Moses (25:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir, a timpani stroke
pad(0.0, 2.5, ['D2', 'A2', 'D3', 'F3'], .27, att=1.0, bright=800)
drone(0.0, 2.6, FQ('D1'), .13, att=.9, rel=1.0)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.5, .06)
choir(0.7, 2.6, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(1.14, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.2 - 4.4  ask the Israelites for gifts (25:2): the call: a rising F major, lone strings at "ask" 2.29 and "gifts" 3.64, a bell at "gifts"
pad(2.2, 4.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.8, bright=1100)
drone(2.2, 4.8, FQ('F1'), .11, att=.8, rel=1.0)
solo(2.29, 'C5', 1.6, .05, att=.5, bright=1000); solo(3.64, 'F5', 1.8, .05, att=.5, bright=1100)
bell(3.64, 'C6', .045, d=4.6)
choir(2.6, 4.7, ['F3', 'A3', 'C4'], .08, 'oo', att=1.0)
# ================================================================== 4.4 - 8.1  from everyone whose heart prompts them to give (25:2): a warm F major, a choir, brass at "heart" 5.43, bells at "prompts" 5.77 and "give" 6.44
pad(4.4, 8.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.7, bright=1500)
drone(4.4, 8.5, FQ('F1'), .12, att=.7, rel=1.0)
choir(4.6, 8.3, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.8)
brs(5.43, ['F3', 'A3', 'C4'], 2.8, .05, att=.6, rel=1.3, peak=1300)
bell(5.77, 'F6', .045, d=4.6); bell(6.44, 'A6', .05, d=4.6); bell(6.9, 'C7', .04, d=4.4); solo(5.43, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 8.1 - 16.4  the gifts (25:3-7): a pastoral F sus2 under a piano figure, one bell for each gift: gold 8.20, silver 8.70, bronze 9.27, yarns 9.96, linen 11.29, acacia 11.63, oil 12.70, spices 13.39, stones 14.22 and 14.60
pad(8.1, 16.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=.8, bright=1300)
drone(8.1, 16.8, FQ('F1'), .10, att=.8, rel=1.0)
arp(8.3, 15.0, 41, 4, .045, .40)
choir(10.0, 16.4, ['F3', 'A3', 'C4'], .07, 'oo', att=1.2)
for t_, nm in ((8.20, 'F6'), (8.70, 'A6'), (9.27, 'C7'), (9.96, 'C6'), (11.29, 'F6'), (11.63, 'A6'), (12.70, 'C6'), (13.39, 'F6'), (14.22, 'A6'), (14.60, 'C7')):
    bell(t_, nm, .05, d=4.6)
solo(10.34, 'A4', 1.8, .05, att=.5, bright=1000); solo(14.6, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 16.4 - 22.4  let them make me a sanctuary, that I may dwell in their midst (25:8): a warm hopeful F major, brass at "sanctuary" 17.38, a rising choir, bells at "dwell" 20.07 and "midst" 20.71
pad(16.3, 22.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(16.3, 22.8, FQ('F1'), .12, att=.7, rel=1.0)
brs(17.38, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1300)
solo(17.38, 'C5', 2.0, .06, att=.5, bright=1200)
choir(18.4, 22.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.8)
bell(20.07, 'C6', .05, d=4.6); bell(20.71, 'F6', .055, d=4.6); bell(21.1, 'A6', .045, d=4.6)
# ================================================================== 22.4 - 24.8  an ark of acacia wood (25:10): a reverent D minor, a soft timpani step at "ark" 22.83, a lone string at "acacia" 23.27
pad(22.4, 25.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.8, bright=800)
drone(22.4, 25.1, FQ('D1'), .12, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 22.83, .07)
choir(22.7, 24.9, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(23.27, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 24.8 - 28.8  covered in gold inside and out, rings and poles to carry it (25:11-15): a warm F major, golden bells at "gold" 25.05, "inside" 25.57, "rings" 26.93, "poles" 27.56, a steady soft step for the carrying (28.15, 28.53)
pad(24.6, 29.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1400)
drone(24.6, 29.1, FQ('F1'), .12, att=.6, rel=1.0)
choir(25.0, 28.9, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.8)
for t_, nm in ((25.05, 'C6'), (25.57, 'F6'), (26.93, 'A6'), (27.56, 'C7')): bell(t_, nm, .05, d=4.6)
for t_ in (27.9, 28.15, 28.4): B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .035)
solo(25.05, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 28.8 - 32.0  place the covenant inside (25:16): a reverent D minor, a brass fifth and a timpani stroke at "covenant" 29.53, a soft bell at "inside" 30.06
pad(28.8, 32.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.7, bright=800)
drone(28.8, 32.4, FQ('D1'), .13, att=.7, rel=1.0)
choir(29.0, 32.2, ['D4', 'F4', 'A4'], .09, 'oo', att=.9)
brs(29.53, ['D3', 'A3'], 2.6, .055, att=.6, rel=1.2, peak=1200)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 29.53, .07)
solo(29.53, 'D5', 1.8, .05, att=.5, bright=900); bell(30.06, 'A6', .04, d=4.6)
# ================================================================== 32.0 - 34.0  a cover of pure gold (25:17): a bright F major, bells at "cover" 32.40, "pure" 32.84, "gold" 33.16
pad(32.0, 34.3, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.5, bright=1700)
drone(32.0, 34.4, FQ('F1'), .12, att=.5, rel=1.0)
bell(32.40, 'F6', .05, d=4.6); bell(32.84, 'A6', .05, d=4.6); bell(33.16, 'C7', .055, d=4.6)
choir(32.3, 34.3, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.6)
# ================================================================== 34.0 - 38.4  two golden cherubim facing each other, their wings spread over it (25:18-20): a rising choir, a brass swell at "cherubim" 35.00, bells at "cherubim", "facing" 35.51, "wings" 36.92, "spread" 37.40
pad(34.0, 38.7, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .32, att=.6, bright=1800)
drone(34.0, 38.8, FQ('F1'), .13, att=.6, rel=1.0)
choir(34.2, 38.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
brs(35.0, ['F3', 'A3', 'C4', 'F4'], 3.2, .06, att=.5, rel=1.5, peak=1500)
for t_, nm in ((35.0, 'C6'), (35.51, 'F6'), (36.92, 'A6'), (37.40, 'C7'), (37.74, 'A6')): bell(t_, nm, .05, d=4.6)
solo(35.0, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 38.4 - 42.0  there I will meet you (25:22): a luminous hush, a brass fifth at "meet" 40.07, a high choir, a lone string
pad(38.3, 45.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .28, att=.8, bright=1700)
drone(38.3, 45.8, FQ('F1'), .11, att=.8, rel=1.0)
choir(38.6, 45.5, ['A3', 'C4', 'F4', 'A4', 'C5'], .14, 'ah', att=.8)
brs(40.07, ['F3', 'C4'], 2.6, .045, att=.6, rel=1.3, peak=1200)
bell(40.07, 'C6', .05, d=4.6); solo(40.07, 'C5', 2.0, .055, att=.5, bright=1300)
# ================================================================== 42.0 - 45.4  from above the cover I will speak to you (25:22): luminous bells at "above" 42.19, "cover" 42.55, "speak" 43.32, "you" 43.88, a piano note
for t_, nm in ((42.19, 'F6'), (42.55, 'A6'), (43.32, 'C7'), (43.88, 'A6')): bell(t_, nm, .055, d=4.6)
pno(42.2, 'F5', 2.2, .05, .42)
# ================================================================== 45.4 - 52.2  a table of acacia overlaid with gold, the bread always before me (25:23-30): a warm homely F, a piano figure, a soft choir, bells at "table" 45.81, "gold" 47.81, "bread" 49.15, "always" 49.75
pad(45.4, 52.5, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=.8, bright=1200)
drone(45.4, 52.6, FQ('F1'), .11, att=.8, rel=1.0)
arp(45.6, 51.9, 41, 4, .045, .42)
choir(45.8, 52.0, ['F3', 'A3', 'C4'], .08, 'oo', att=.8)
for t_, nm in ((45.81, 'F6'), (47.81, 'A6'), (49.15, 'C6'), (49.75, 'F6')): bell(t_, nm, .045, d=4.6)
solo(47.04, 'C5', 1.8, .05, att=.5, bright=1000)
# ================================================================== 52.2 - 55.9  a lampstand of beaten gold with six branches (25:31-32): a rising F major, bells at "lampstand" 52.59, "beaten" 53.49, "gold" 53.85, then one per branch: "six" 54.88, "branches" 55.18
pad(52.2, 56.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(52.2, 56.2, FQ('F1'), .12, att=.6, rel=1.0)
choir(52.5, 56.0, ['F3', 'A3', 'C4', 'F4'], .10, 'ah', att=.8)
for t_, nm in ((52.59, 'C6'), (53.49, 'F6'), (53.85, 'A6'), (54.88, 'C6'), (55.18, 'F6'), (55.45, 'A6')): bell(t_, nm, .05, d=4.6)
solo(52.59, 'C5', 2.0, .055, att=.5, bright=1200)
for t_ in (54.88, 55.18): B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .035)
# ================================================================== 55.9 - 57.3  and seven lamps (25:37): the climax: brass, choir, timpani, seven rising bells as the flames are lit (the page lights them at 55.94-56.78)
pad(55.8, 58.6, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .34, att=.4, bright=1900)
drone(55.8, 58.7, FQ('F1'), .15, att=.4, rel=1.0)
brs(55.94, ['F3', 'A3', 'C4', 'F4'], 3.4, .07, att=.4, rel=1.7, peak=1800)
choir(56.0, 58.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .9), 55.94, .08); B['timp'].add(S.timpani(FQ('F1'), 2.4, 1.0), 56.78, .10)
for t_, nm in zip([55.94, 56.04, 56.2, 56.34, 56.48, 56.62, 56.78], ['C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'A6']): bell(t_, nm, .055, d=4.6)
# ================================================================== 57.3 - 60.6  build it all by the pattern shown you on the mountain (25:40): a luminous plateau, a timpani stroke and a lone string at "pattern" 58.29, slow bells at "shown" 58.79 and "mountain" 59.59, a fading choir
pad(57.3, 60.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.8, bright=1500)
drone(57.3, 61.0, FQ('F1'), .12, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 58.29, .06); solo(58.29, 'C5', 2.0, .055, att=.5, bright=1200)
bell(58.79, 'A6', .05, d=4.6); bell(59.59, 'C6', .05, d=4.6); bell(60.1, 'F6', .045, d=4.6)
choir(57.6, 60.8, ['F3', 'A3', 'C4'], .10, 'oo', att=.9)
# ================================================================== 60.6 - 63.3  the release into the reflection chord: a rising choir, bells
choir(60.6, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(61.1, 'C6', .05, d=4.6); bell(61.8, 'F6', .045, d=4.6); bell(62.5, 'A6', .05, d=4.6); solo(60.9, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep75 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep75 narration (h1 63.3, h2 70.2, h3 74.4, h4 81.0)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.6, .2)
CH = [(60.6, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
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
    sf.write(f'/home/claude/music/out75/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out75/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

