"""Episode 76 (Exodus 26, the tent: ten sheets of fine linen with cherubim, goat hair and rams' skins, frames of acacia wood on silver bases, the veil, the ark, the table, the lampstand and the screen on five columns) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a bright F major with a bell for each of the fine linen and the violet, purple and scarlet yarns, a rising choir and a brass swell at the cherubim;
a darker D minor with a soft timpani step for the goat hair and a brass fifth at the rams' skins; a steady, warm F major with a piano figure for the frames, golden bells for the gold and the silver bases and a soft step for each bar;
a rising F major for the setting up of the tent and a brass fifth at "mountain"; a hushed D minor at "the LORD said"; a luminous hush for the veil with a bell for each colour and four bells for the four columns;
a rising choir and brass at the cherubim in the veil; a reverent hush at "divide" and "holy of holies"; a D-minor timpani step for the ark and a brass fifth at "covenant", a bright F major at the cover; a warm homely F for the table and a rising F for the lampstand;
a gentle F for the screen, a bell for each colour, and the climax at the five gold-covered columns (brass, choir, timpani, five rising bells); a rising choir into the reflection, which is re-timed to the Ep76 narration.
Outputs: out76/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out76', exist_ok=True)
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
# ================================================================== 0 - 2.9  Then the LORD described the tent itself (26:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.65, a soft choir, a timpani stroke, a lone string at "tent" 1.69
pad(0.0, 3.0, ['D2', 'A2', 'D3', 'F3'], .27, att=1.0, bright=800)
drone(0.0, 3.1, FQ('D1'), .13, att=.9, rel=1.0)
brs(0.65, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.7, .06)
choir(0.8, 3.0, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(1.69, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.9 - 5.0  ten sheets of fine linen (26:1): a bright, warm F major, bells at "ten" 3.12, "fine" 3.80 and "linen" 4.29
pad(2.8, 5.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(2.8, 5.3, FQ('F1'), .12, att=.6, rel=1.0)
choir(3.0, 5.2, ['F3', 'A3', 'C4', 'F4'], .10, 'ah', att=.8)
bell(3.12, 'F6', .05, d=4.6); bell(3.80, 'A6', .045, d=4.6); bell(4.29, 'C7', .05, d=4.6)
solo(3.12, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 5.0 - 7.9  with violet, purple and scarlet yarn (26:1): a pastoral F sus2 under a piano figure, one bell for each colour: violet 5.13, purple 6.03, scarlet 6.63
pad(5.0, 8.0, ['F2', 'C3', 'F3', 'G3', 'C4'], .28, att=.7, bright=1400)
drone(5.0, 8.1, FQ('F1'), .11, att=.7, rel=1.0)
arp(5.1, 7.9, 41, 4, .045, .40)
bell(5.13, 'F6', .05, d=4.6); bell(6.03, 'A6', .05, d=4.6); bell(6.63, 'C7', .055, d=4.6)
choir(5.3, 7.9, ['F3', 'A3', 'C4'], .08, 'oo', att=1.0)
# ================================================================== 7.9 - 10.2  and cherubim woven into them (26:1): a rising choir, a brass swell at "cherubim" 8.02, bells at "cherubim", "woven" 8.62 and "them" 9.18
pad(7.9, 10.4, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .32, att=.5, bright=1800)
drone(7.9, 10.5, FQ('F1'), .13, att=.5, rel=1.0)
choir(8.0, 10.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .14, 'ah', att=.5)
brs(8.02, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500)
bell(8.02, 'C6', .05, d=4.6); bell(8.62, 'F6', .05, d=4.6); bell(9.18, 'A6', .045, d=4.6)
solo(8.02, 'F5', 2.0, .06, att=.5, bright=1400)
# ================================================================== 10.2 - 14.8  a tent of eleven sheets of goat hair (26:7): a darker D minor, a soft timpani step at "eleven" 11.46 and "goat" 12.34, a lone low string at "goat"
pad(10.2, 15.1, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.8, bright=800)
drone(10.2, 15.2, FQ('D1'), .13, att=.8, rel=1.0)
choir(10.4, 15.0, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 11.46, .06); B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 12.34, .06)
solo(12.34, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 14.8 - 17.7  and over that coverings of red-dyed rams' skins (26:14): a deepening D minor, a brass fifth at "coverings" 14.50, a timpani stroke at "red-dyed" 15.19, a bell at "skins" 16.32
pad(14.5, 17.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.7, bright=900)
drone(14.5, 18.0, FQ('D1'), .13, att=.7, rel=1.0)
brs(14.5, ['D3', 'A3'], 2.6, .055, att=.6, rel=1.2, peak=1200)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 15.19, .07)
choir(14.8, 17.8, ['D4', 'F4', 'A4'], .09, 'oo', att=.9)
bell(16.32, 'A6', .045, d=4.6)
# ================================================================== 17.7 - 25.6  frames of acacia wood overlaid with gold, on silver bases, held together by bars (26:15-29): a steady, warm F major, a piano figure, bells at "gold" 20.80, "silver" 22.13 and "bases" 22.54, a soft step for the bars (24.34 on)
pad(17.7, 25.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.8, bright=1300)
drone(17.7, 25.9, FQ('F1'), .11, att=.8, rel=1.0)
arp(17.9, 25.0, 41, 4, .045, .42)
choir(18.5, 25.6, ['F3', 'A3', 'C4'], .08, 'oo', att=1.0)
for t_, nm in ((20.80, 'F6'), (22.13, 'C7'), (22.54, 'A6')): bell(t_, nm, .05, d=4.6)
for t_ in (24.34, 24.62, 24.9): B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .035)
solo(20.80, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 25.6 - 29.4  set up the tent exactly as it was shown you on the mountain (26:30): a rising F major as the tent is raised, a brass fifth and a timpani stroke at "mountain" 28.64
pad(25.6, 29.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.6, bright=1500)
drone(25.6, 29.5, FQ('F1'), .12, att=.6, rel=1.0)
choir(26.0, 29.3, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.7)
brs(28.64, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1300)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 28.64, .06)
bell(28.64, 'C6', .05, d=4.6)
# ================================================================== 29.4 - 31.4  the LORD said: a hushed D minor, a low brass fifth and a timpani stroke at "LORD" 29.60
pad(29.3, 31.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.7, bright=800)
drone(29.3, 31.7, FQ('D1'), .12, att=.7, rel=1.0)
brs(29.60, ['D3', 'A3'], 2.4, .05, att=.6, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 29.60, .06)
choir(29.5, 31.6, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
# ================================================================== 31.4 - 35.0  inside hang a veil of violet, purple and scarlet (26:31): a luminous F sus2 hush, a lone string at "veil" 32.29, a bell for each colour: violet 32.84, purple 33.71, scarlet 34.22
pad(31.3, 35.3, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=.8, bright=1300)
drone(31.3, 35.4, FQ('F1'), .11, att=.8, rel=1.0)
solo(32.29, 'C5', 2.0, .05, att=.5, bright=1100)
for t_, nm in ((32.84, 'F6'), (33.71, 'A6'), (34.22, 'C7')): bell(t_, nm, .05, d=4.6)
choir(31.6, 35.2, ['F3', 'A3', 'C4'], .08, 'oo', att=1.0)
# ================================================================== 35.0 - 39.3  with cherubim woven in, on four gold-covered columns (26:31-32): a rising choir, a brass swell at "cherubim" 35.17, bells at "cherubim" and "woven" 35.75, then one bell for each of the four columns: 36.90, 37.30, 37.72, 38.13
pad(35.0, 39.5, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .32, att=.6, bright=1800)
drone(35.0, 39.6, FQ('F1'), .13, att=.6, rel=1.0)
choir(35.2, 39.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
brs(35.17, ['F3', 'A3', 'C4', 'F4'], 3.0, .06, att=.5, rel=1.5, peak=1500)
bell(35.17, 'C6', .05, d=4.6); bell(35.75, 'F6', .05, d=4.6)
for t_, nm in ((36.90, 'F6'), (37.30, 'A6'), (37.72, 'C7'), (38.13, 'A6')): bell(t_, nm, .05, d=4.6)
solo(35.17, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 39.3 - 45.4  the veil will divide the holy place from the holy of holies, the innermost room (26:33): a luminous hush, a soft timpani step at "divide" 40.46, a bell at "holy" 41.05, a brass fifth and a bell at "holies" 42.63, a lone string at "innermost" 43.73
pad(39.3, 45.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .28, att=.8, bright=1700)
drone(39.3, 45.8, FQ('F1'), .11, att=.8, rel=1.0)
choir(39.6, 45.5, ['A3', 'C4', 'F4', 'A4', 'C5'], .14, 'ah', att=.8)
B['timp'].add(S.timpani(FQ('F1'), 1.8, .8), 40.46, .05)
bell(41.05, 'F6', .045, d=4.6)
brs(42.63, ['F3', 'C4'], 2.6, .045, att=.6, rel=1.3, peak=1200)
bell(42.63, 'C6', .05, d=4.6); solo(42.63, 'C5', 2.0, .055, att=.5, bright=1300)
solo(43.73, 'A4', 1.8, .05, att=.5, bright=1000)
# ================================================================== 45.5 - 47.7  behind it place the ark of the covenant (26:34): a reverent D minor, a soft timpani step at "ark" 46.55, a brass fifth at "covenant" 47.05
pad(45.4, 47.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.8, bright=800)
drone(45.4, 47.8, FQ('D1'), .12, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 46.55, .07)
choir(45.7, 47.7, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
brs(47.05, ['D3', 'A3'], 2.4, .05, att=.6, rel=1.2, peak=1100)
# ================================================================== 47.7 - 48.8  with its cover (26:34): a bright F major, bells at "cover" 47.88 and 48.30
pad(47.7, 49.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.4, bright=1700)
drone(47.7, 49.1, FQ('F1'), .12, att=.4, rel=1.0)
bell(47.88, 'F6', .05, d=4.6); bell(48.30, 'A6', .05, d=4.6)
choir(47.9, 49.0, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.5)
# ================================================================== 48.8 - 51.7  outside it, the table on the north side (26:35): a warm homely F, a piano figure, a soft choir, bells at "table" 50.15 and the bread 50.95
pad(48.8, 52.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=.8, bright=1200)
drone(48.8, 52.1, FQ('F1'), .11, att=.8, rel=1.0)
arp(49.0, 51.7, 41, 4, .045, .42)
choir(49.0, 51.7, ['F3', 'A3', 'C4'], .08, 'oo', att=.8)
bell(50.15, 'F6', .045, d=4.6); bell(50.95, 'A6', .04, d=4.6)
# ================================================================== 51.7 - 54.3  and the lampstand on the south (26:35): a rising F, bells at "lampstand" 51.82, "south" 52.76 and one for each branch as the stem rises (53.20, 53.60)
pad(51.7, 54.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(51.7, 54.7, FQ('F1'), .12, att=.6, rel=1.0)
choir(51.9, 54.5, ['F3', 'A3', 'C4', 'F4'], .10, 'ah', att=.8)
for t_, nm in ((51.82, 'C6'), (52.76, 'F6'), (53.20, 'A6'), (53.60, 'C7')): bell(t_, nm, .05, d=4.6)
solo(51.82, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 54.3 - 58.9  at the entrance hang a screen of violet, purple, scarlet and fine linen (26:36): a gentle F, bells at "entrance" 54.59, "screen" 55.50, violet 56.07, purple 56.80, scarlet 57.37, "fine" 58.07, "linen" 58.47
pad(54.3, 59.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(54.3, 59.2, FQ('F1'), .12, att=.7, rel=1.0)
choir(54.6, 59.0, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.8)
for t_, nm in ((54.59, 'C6'), (55.50, 'F6'), (56.07, 'A6'), (56.80, 'C7'), (57.37, 'A6'), (58.07, 'F6'), (58.47, 'C7')): bell(t_, nm, .045, d=4.6)
solo(55.50, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 58.9 - 61.6  on five gold-covered columns (26:37): the climax: brass, choir, timpani at "five" 59.30 and "columns" 60.56, five rising bells for the five columns
pad(58.8, 61.9, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .34, att=.4, bright=1900)
drone(58.8, 62.0, FQ('F1'), .15, att=.4, rel=1.0)
brs(59.30, ['F3', 'A3', 'C4', 'F4'], 3.4, .07, att=.4, rel=1.7, peak=1800)
choir(59.3, 62.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .9), 59.30, .08); B['timp'].add(S.timpani(FQ('F1'), 2.4, 1.0), 60.56, .10)
for t_, nm in zip([59.30, 59.78, 60.0, 60.28, 60.56], ['C6', 'F6', 'A6', 'C7', 'A6']): bell(t_, nm, .055, d=4.6)
# ================================================================== 61.6 - 63.3  the release into the reflection chord (the last words, "columns", end at 61.25): a rising choir, bells
choir(61.6, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(61.9, 'C6', .05, d=4.6); bell(62.5, 'F6', .045, d=4.6); bell(63.0, 'A6', .05, d=4.6); solo(61.7, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep76 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 68.3, 75.3, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep76 narration (h1 63.3, h2 68.3, h3 75.3, h4 81.0)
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
    sf.write(f'/home/claude/music/out76/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out76/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

