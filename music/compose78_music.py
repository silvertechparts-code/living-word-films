"""Episode 78 (Exodus 28, the priestly garments: Aaron and his sons called to serve; the ephod with two onyx stones, the breastpiece of twelve gems, the robe with golden bells and pomegranates on its hem, the turban plate "Sacred to the LORD", the sons' tunics, sashes and caps, the anointing) score -- original, synthesised with the shared instrument library.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a warm F sus2 with a piano figure and a bell for each of the four names, a rising F and a brass swell at "priests";
a calm F major for the workers, a luminous F sus2 with a bell for each colour of the yarn and a brass swell at "fine linen"; a warm F for the ephod, bells at "onyx" and "stones", a rising F with a bell for each engraved name and a brass fifth at "Israel";
a luminous F sus2 for the breastpiece, a rising F with a bell for each gem and row, a bell for each tribe and for each engraved name; a reverent D minor for Aaron entering the sanctuary, a warm F for the names over his heart, a rising F and a brass fifth and a timpani step at "LORD";
a shimmering F with a bell at "golden bells" and "pomegranates", a bell for each step of the sound heard when he enters and leaves; a luminous rising F for the plate of pure gold, a reverent D minor, a brass fifth and a timpani step at "Sacred to the LORD";
a gentle F for the tunics, sashes and caps, a rising F and a brass swell at "glory", the gentle peak at "anointed and installed as priests" (rising choir, brass swell, bells and a timpani step), then a quiet release into the reflection, which is re-timed to the Ep78 narration.
Outputs: out78/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out78', exist_ok=True)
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
DM = ['D2', 'A2', 'D3', 'F3', 'A3']; FM = ['F2', 'C3', 'F3', 'A3', 'C4']; FS = ['F2', 'C3', 'F3', 'G3', 'C4']; FB = ['F2', 'C3', 'F3', 'A3', 'C4', 'F4']
def seg(t0, t1, ch, g=.28, bright=1300, att=.8, vc=None, cg=.08, vow='oo', dg=.12):
    pad(t0, t1, ch, g, att=att, bright=bright); drone(t0, t1 + .1, FQ(ch[0][:-1] + '1'), dg, att=att, rel=1.0)
    if vc: choir(t0 + .2, t1, vc, cg, vow, att=att + .2)
tim = lambda t, n_='D1', d=2.0, v=.8, g=.06: B['timp'].add(S.timpani(FQ(n_), d, v), t, g)
# ================================================================== 0 - 2.4  The LORD told Moses (28:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir, a timpani stroke, a lone string at "Moses" 1.06
seg(0.0, 2.4, DM, .27, 800, 1.0, ['D4', 'F4', 'A4'], .08, dg=.13)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100); tim(0.5, 'D1', 2.2, .8, .06)
solo(1.06, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.4 - 6.1  bring Aaron and his sons, Nadab, Abihu, Eleazar and Ithamar: a warm F sus2, a piano figure, a lone string at "Aaron" 2.37, a bell for each name (3.94, 4.57, 5.29)
seg(2.4, 6.1, FS, .28, 1200, .7, ['F3', 'A3', 'C4'], .08, dg=.12)
arp(2.5, 6.0, 41, 4, .045, .42); solo(2.37, 'C5', 1.8, .05, att=.5, bright=1100)
for t_, nm in ((3.94, 'F6'), (4.57, 'A6'), (5.29, 'C7')): bell(t_, nm, .05, d=4.6)
# ================================================================== 6.1 - 8.9  and Ithamar, to serve me as priests: a rising F major, a bell at "Ithamar" 6.23, a brass swell and a bell at "priests" 7.75
seg(6.1, 8.9, FB, .31, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', dg=.13)
bell(6.23, 'F6', .05, d=4.6); brs(7.75, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500)
bell(7.75, 'C6', .05, d=4.6); bell(8.30, 'F6', .045, d=4.6); solo(7.75, 'F5', 2.0, .055, att=.5, bright=1400)
# ================================================================== 8.9 - 12.0  skilled workers were to make sacred garments for Aaron (28:2-3): a calm F major, a piano figure, a lone string at "sacred" 10.20, a bell at "garments" 10.65
seg(8.8, 12.2, FM, .28, 1300, .7, ['F3', 'A3', 'C4'], .08)
arp(8.95, 12.0, 41, 4, .045, .42); solo(10.20, 'C5', 1.8, .05, att=.5, bright=1100); bell(10.65, 'F6', .04, d=4.6)
# ================================================================== 12.0 - 16.6  in gold, violet, purple and scarlet, and fine linen (28:5): a luminous F sus2, a bell for each colour (gold 12.09, violet 13.03, purple 13.89, scarlet 14.49), a brass swell and a bell at "linen" 15.65
seg(12.0, 16.6, FS, .28, 1500, .8, ['F3', 'A3', 'C4'], .09)
arp(12.2, 15.3, 41, 4, .042, .40)
for t_, nm in ((12.09, 'F6'), (13.03, 'A6'), (13.89, 'C7'), (14.49, 'A6')): bell(t_, nm, .05, d=4.6)
brs(15.65, ['F3', 'C4'], 2.4, .045, att=.6, rel=1.2, peak=1200); bell(15.65, 'F6', .045, d=4.6); solo(15.65, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 16.4 - 18.3  on the shoulders of the ephod (28:12): a warm F major, a lone string at "shoulders" 16.67, a bell at "ephod" 17.44
seg(16.4, 18.3, FM, .28, 1300, .7, ['F3', 'A3', 'C4'], .08)
arp(16.6, 18.2, 41, 4, .045, .40); solo(16.67, 'C5', 1.8, .05, att=.5, bright=1100); bell(17.44, 'F6', .045, d=4.6)
# ================================================================== 18.3 - 20.0  two onyx stones: a luminous F sus2, a bell for "two" 18.45, "onyx" 18.70 and "stones" 19.07
seg(18.3, 20.0, FS, .28, 1500, .6, ['F3', 'A3', 'C4'], .09)
for t_, nm in ((18.45, 'C6'), (18.70, 'F6'), (19.07, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 20.0 - 23.7  each engraved with six names of the sons of Israel (28:9-12): a rising F, a piano figure, a bell for "engraved" 20.32, "six" 21.15, "names" 21.50 and "sons" 22.15, a brass fifth and a bell at "Israel" 22.69
seg(20.0, 23.7, FM, .30, 1500, .7, ['F3', 'A3', 'C4', 'F4'], .10, 'ah')
arp(20.1, 23.5, 41, 4, .045, .42)
for t_, nm in ((20.32, 'C6'), (21.15, 'F6'), (21.50, 'A6'), (22.15, 'C7')): bell(t_, nm, .05, d=4.6)
brs(22.69, ['F3', 'C4'], 2.4, .05, att=.6, rel=1.2, peak=1300); bell(22.69, 'F6', .05, d=4.6); solo(22.69, 'C5', 2.0, .055, att=.5, bright=1300)
# ================================================================== 23.6 - 24.7  on the breastpiece (28:15): a hush, a lone string at "breastpiece" 23.92
seg(23.6, 24.7, FS, .26, 1200, .6, ['F3', 'A3', 'C4'], .07)
solo(23.92, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 24.7 - 26.8  twelve gems in four rows (28:17-20): a rising F major, a bell for "twelve" 24.79, "gems" 25.16, "four" 25.73 and "rows" 26.11, a brass swell at "gems"
seg(24.7, 26.8, FB, .31, 1800, .5, ['F3', 'A3', 'C4', 'F4', 'A4'], .12, 'ah')
brs(25.16, ['F3', 'A3', 'C4', 'F4'], 2.6, .055, att=.5, rel=1.3, peak=1400)
for t_, nm in ((24.79, 'F6'), (25.16, 'A6'), (25.73, 'C7'), (26.11, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 26.8 - 28.2  one for each tribe: a warm F major, a bell for "one" 27.04, "each" 27.41 and "tribe" 27.68
seg(26.8, 28.2, FM, .29, 1400, .6, ['F3', 'A3', 'C4'], .08)
for t_, nm in ((27.04, 'F6'), (27.41, 'A6'), (27.68, 'C7')): bell(t_, nm, .045, d=4.6)
# ================================================================== 28.2 - 30.4  each engraved with its name (28:21): a luminous F sus2, a bell at "engraved" 28.54, "its" 29.31 and "name" 29.49
seg(28.2, 30.5, FS, .28, 1500, .6, ['F3', 'A3', 'C4'], .08)
arp(28.3, 30.2, 41, 4, .042, .40)
for t_, nm in ((28.54, 'F6'), (29.31, 'A6'), (29.49, 'C7')): bell(t_, nm, .05, d=4.6)
# ================================================================== 30.4 - 32.6  when Aaron enters the sanctuary (28:29): a reverent D minor, a lone string at "Aaron" 30.64, a soft timpani step at "enters" 31.11 and "sanctuary" 31.66
seg(30.4, 32.6, DM, .27, 900, .8, ['D4', 'F4', 'A4'], .08)
solo(30.64, 'A4', 2.0, .055, att=.5, bright=1000); tim(31.11, 'D1', 1.8, .8, .05); tim(31.66, 'D1', 1.8, .8, .05)
# ================================================================== 32.6 - 35.3  he shall carry the names over his heart: a warm F major, a piano figure, a bell at "names" 33.66 and "heart" 34.50
seg(32.6, 35.3, FM, .29, 1300, .8, ['F3', 'A3', 'C4'], .09)
arp(32.7, 35.2, 41, 4, .045, .42); bell(33.66, 'F6', .045, d=4.6); bell(34.50, 'A6', .05, d=4.6)
# ================================================================== 35.3 - 38.4  as a constant reminder before the LORD: a rising F, a lone string at "constant" 35.58, a bell at "reminder" 36.27, a brass fifth, a timpani stroke and a bell at "LORD" 37.30
seg(35.3, 38.4, FB, .32, 1800, .6, ['F3', 'A3', 'C4', 'F4', 'A4'], .13, 'ah')
solo(35.58, 'C5', 2.0, .055, att=.5, bright=1200); bell(36.27, 'C6', .05, d=4.6)
brs(37.30, ['D3', 'A3'], 2.4, .05, att=.5, rel=1.2, peak=1200); tim(37.30, 'D1', 2.0, .8, .06); bell(37.30, 'A6', .05, d=4.6)
# ================================================================== 38.2 - 39.6  on the hem of his robe (28:33-34): a luminous F sus2, a lone string at "robe" 38.92
seg(38.2, 39.6, FS, .27, 1300, .6, ['F3', 'A3', 'C4'], .08)
solo(38.92, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 39.6 - 42.4  golden bells alternate with pomegranates: a bright F major, a piano figure, a bell for "golden" 39.79, "bells" 40.31, "alternate" 40.72 and "pomegranates" 41.48
seg(39.6, 42.4, FM, .30, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .10, 'ah')
arp(39.7, 42.3, 41, 4, .04, .40)
for t_, nm in ((39.79, 'F6'), (40.31, 'A6'), (40.72, 'C7'), (41.48, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 42.4 - 46.4  and their sound is heard when he enters and leaves (28:35): a shimmering F sus2, a piano figure, a bell for "sound" 43.07, "heard" 43.72, "enters" 44.46, "leaves" 45.11 and 45.7
seg(42.4, 46.4, FS, .29, 1600, .6, ['F3', 'A3', 'C4', 'F4'], .11, 'ah')
arp(42.5, 46.2, 41, 4, .04, .40)
for t_, nm in ((43.07, 'F6'), (43.72, 'A6'), (44.46, 'C7'), (45.11, 'A6'), (45.7, 'F6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 46.3 - 47.3  on his turban (28:36): a hush, a lone string at "turban" 46.69
seg(46.3, 47.3, FS, .26, 1200, .6, ['F3', 'A3', 'C4'], .07)
solo(46.69, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 47.3 - 49.5  a plate of pure gold, engraved: a luminous rising F, a bell at "plate" 47.38, "gold" 48.18 and "engraved" 48.72, a brass swell at "gold"
seg(47.3, 49.5, FB, .31, 1800, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
brs(48.18, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500)
for t_, nm in ((47.38, 'C6'), (48.18, 'F6'), (48.72, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 49.5 - 51.4  Sacred to the LORD: a reverent D minor, a lone string at "sacred" 49.85, a brass fifth, a timpani stroke and a bell at "LORD" 50.57
seg(49.5, 51.5, DM, .28, 900, .7, ['D4', 'F4', 'A4'], .09)
solo(49.85, 'A4', 2.0, .055, att=.5, bright=1000)
brs(50.57, ['D3', 'A3'], 2.6, .05, att=.6, rel=1.2, peak=1200); tim(50.57, 'D1', 2.2, .9, .07); bell(50.57, 'A6', .045, d=4.6)
# ================================================================== 51.4 - 54.6  his sons receive tunics, sashes and caps (28:40): a gentle F major, a piano figure, a bell for "tunics" 52.49, "sashes" 53.23 and "caps" 53.94
seg(51.4, 54.6, FM, .29, 1300, .8, ['F3', 'A3', 'C4'], .09)
arp(51.6, 54.4, 41, 4, .045, .42)
for t_, nm in ((52.49, 'F6'), (53.23, 'A6'), (53.94, 'C7')): bell(t_, nm, .05, d=4.6)
# ================================================================== 54.6 - 56.6  for glory and splendor: a rising F major, a brass swell and a bell at "glory" 54.84, a bell at "splendor" 55.59
seg(54.6, 56.6, FB, .31, 1800, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
brs(54.84, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500)
bell(54.84, 'C6', .05, d=4.6); bell(55.59, 'F6', .05, d=4.6); solo(55.59, 'F5', 2.0, .055, att=.5, bright=1400)
# ================================================================== 56.5 - 59.9  they are to be anointed and installed as priests (28:41): the gentle peak: a rising choir, a brass swell at "anointed" 57.23, bells at "installed" 58.01 and "priests" 58.83, a timpani stroke at "priests"
pad(56.5, 60.2, FB, .33, att=.6, bright=1800)
drone(56.5, 60.3, FQ('F1'), .14, att=.6, rel=1.0)
choir(56.6, 60.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.6)
brs(57.23, ['F3', 'A3', 'C4', 'F4'], 3.0, .065, att=.5, rel=1.5, peak=1600)
for t_, nm in ((57.23, 'C6'), (58.01, 'F6'), (58.83, 'A6'), (59.30, 'C7')): bell(t_, nm, .055, d=4.6)
tim(58.83, 'F1', 2.4, 1.0, .09); solo(57.23, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 59.7 - 63.2  the release into the reflection chord (the last word, "priests", ends at about 59.46): a rising choir, bells
choir(59.7, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.9)
bell(60.4, 'C6', .05, d=4.6); bell(61.3, 'F6', .045, d=4.6); bell(62.2, 'A6', .05, d=4.6); bell(63.0, 'C7', .045, d=4.6); solo(60.2, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep78 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.2, 67.9, 73.7, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep78 narration (h1 63.2, h2 67.9, h3 73.7, h4 80.6)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 61.6, .2)
CH = [(61.6, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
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
    sf.write(f'/home/claude/music/out78/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out78/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

