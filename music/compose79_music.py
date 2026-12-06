"""Episode 79 (Exodus 29, the consecration of the priests and the daily offering: Aaron and his sons washed at the entrance of the tent, Aaron dressed in the sacred garments and anointed with oil, his sons in tunics, sashes and caps; seven days of consecration; two yearling lambs each day, one in the morning and one at twilight, with fine flour, oil and wine; "there I will meet you ... my glory will make the place holy ... I will dwell among the Israelites and be their God").
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a warm F sus2 with a piano figure and a bell for "sons"; a rising F and a brass swell at "priests"; a calm F major for the washing; a luminous F sus2 with a bell for each garment; a warm F for the anointing with a swell at "head"; a gentle F for the tunics, sashes and caps; a calm F then a rising F with a brass swell and a timpani step at "statute";
a luminous F sus2 with a bell for each of the seven sparks; a rising F and a swell at "consecrated"; a pastoral F sus2 for the lambs; a bright F for the morning, a reverent D minor for twilight; a gentle F for the flour and the oil, a luminous F for the wine; a reverent D minor and a brass fifth at "the LORD said", a rising F at "I will meet you", the first peak at "my glory ... holy" (rising choir, brass swell, bells and a timpani step);
a warm F for "I will dwell among the Israelites and be their God", a reverent D minor for "they shall know", a rising F for "I brought them out of Egypt", the gentle peak at "to dwell among them" (rising choir, brass swell, bells and a timpani step), then a quiet release into the reflection, which keeps the shared reflection arc (re-timed to the Ep79 narration).
Outputs: out79/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out79', exist_ok=True)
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
# ================================================================== 0 - 2.3  The LORD gave Moses the rite (29:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir, a timpani stroke, a lone string at "Moses" 1.19
seg(0.0, 2.4, DM, .27, 800, 1.0, ['D4', 'F4', 'A4'], .08, dg=.13)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100); tim(0.5, 'D1', 2.2, .8, .06)
solo(1.19, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.3 - 3.9  for making Aaron and his sons: a warm F sus2, a piano figure, a lone string at "Aaron" 2.74, a bell at "sons" 3.53
seg(2.3, 3.95, FS, .28, 1200, .7, ['F3', 'A3', 'C4'], .08, dg=.12)
arp(2.4, 3.9, 41, 4, .045, .42); solo(2.74, 'C5', 1.8, .05, att=.5, bright=1100); bell(3.53, 'F6', .05, d=4.6)
# ================================================================== 3.9 - 5.05  priests: a rising F major, a brass swell and a bell at "priests" 3.95, a bell at 4.5
seg(3.9, 5.05, FB, .31, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', dg=.13)
brs(3.95, ['F3', 'A3', 'C4', 'F4'], 2.6, .06, att=.5, rel=1.4, peak=1500); bell(3.95, 'C6', .05, d=4.6); bell(4.5, 'F6', .045, d=4.6); solo(3.95, 'F5', 2.0, .055, att=.5, bright=1400)
# ================================================================== 5.0 - 8.55  they were washed at the tent entrance (29:4): a calm F major, a harp figure, a bell at "washed" 5.30, a lone string at "tent" 6.11, a bell at "entrance" 6.45 (the water is poured 5.45-7.2)
seg(5.0, 8.65, FM, .28, 1300, .8, ['F3', 'A3', 'C4'], .08)
arp(5.1, 8.5, 41, 4, .045, .42); bell(5.30, 'F6', .045, d=4.6); solo(6.11, 'C5', 1.8, .05, att=.5, bright=1100); bell(6.45, 'A6', .045, d=4.6)
# ================================================================== 8.55 - 11.2  Aaron was dressed in the sacred garments (29:5-6): a luminous F sus2, a bell for each garment (robe 9.05, ephod 9.55, breastpiece 10.1, turban 10.6), a lone string at "sacred" 9.72, a soft brass at "garments" 10.23
seg(8.5, 11.3, FS, .29, 1500, .8, ['F3', 'A3', 'C4'], .09)
arp(8.65, 11.1, 41, 4, .042, .40); solo(9.72, 'C5', 1.8, .05, att=.5, bright=1100)
for t_, nm in ((9.05, 'F6'), (9.55, 'A6'), (10.1, 'C7'), (10.6, 'A6')): bell(t_, nm, .05, d=4.6)
brs(10.23, ['F3', 'C4'], 2.4, .045, att=.6, rel=1.2, peak=1200)
# ================================================================== 11.2 - 14.2  and the anointing oil was poured on his head (29:7): a warm F major, a piano figure, a lone string at "anointing" 11.54, a bell at "oil" 12.24 and "poured" 12.73, a brass swell and a bell at "head" 13.44
seg(11.2, 14.3, FM, .29, 1400, .8, ['F3', 'A3', 'C4'], .09)
arp(11.3, 14.1, 41, 4, .045, .42); solo(11.54, 'C5', 1.8, .05, att=.5, bright=1100); bell(12.24, 'F6', .045, d=4.6); bell(12.73, 'A6', .05, d=4.6)
brs(13.44, ['F3', 'A3', 'C4', 'F4'], 2.8, .055, att=.6, rel=1.4, peak=1400); bell(13.44, 'C6', .05, d=4.6)
# ================================================================== 14.2 - 17.05  his sons were dressed in tunics (29:8): a gentle F major, a piano figure, a lone string at "sons" 15.53, a bell at "dressed" 16.07 and "tunics" 16.70
seg(14.2, 17.1, FM, .29, 1300, .8, ['F3', 'A3', 'C4'], .08)
arp(14.4, 17.0, 41, 4, .045, .42); solo(15.53, 'C5', 1.8, .05, att=.5, bright=1100); bell(16.07, 'F6', .045, d=4.6); bell(16.70, 'A6', .05, d=4.6)
# ================================================================== 17.05 - 19.3  sashes and caps (29:9): a luminous F sus2, a bell at "sashes" 17.56 and "caps" 18.35
seg(17.0, 19.4, FS, .28, 1500, .6, ['F3', 'A3', 'C4'], .09)
arp(17.1, 19.2, 41, 4, .042, .40); bell(17.56, 'C7', .05, d=4.6); bell(18.35, 'A6', .05, d=4.6)
# ================================================================== 19.3 - 23.4  the priesthood would be theirs by a perpetual statute (29:9): a warm F, a bell at "priesthood" 19.51, a lone string at "theirs" 20.38; a rising F, a brass swell and a bell at "perpetual" 21.17, a bell and a timpani step at "statute" 21.76
seg(19.3, 21.1, FM, .29, 1400, .8, ['F3', 'A3', 'C4'], .09)
bell(19.51, 'F6', .045, d=4.6); solo(20.38, 'C5', 1.8, .05, att=.5, bright=1100)
seg(21.0, 23.5, FB, .31, 1800, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
brs(21.17, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500); bell(21.17, 'C6', .05, d=4.6); bell(21.76, 'F6', .05, d=4.6); tim(21.76, 'F1', 2.2, .9, .07)
# ================================================================== 23.4 - 26.3  for seven days, offerings were made: a luminous F sus2, a piano figure, a soft bell for each of the seven gold sparks (24.05 + 0.3 k)
seg(23.4, 26.4, FS, .29, 1500, .8, ['F3', 'A3', 'C4'], .09)
arp(23.5, 26.2, 41, 4, .042, .40)
for k_, nm in enumerate(('F6', 'G6', 'A6', 'C7', 'A6', 'G6', 'F6')): bell(24.05 + .3 * k_, nm, .04, d=4.6)
# ================================================================== 26.3 - 29.2  and the priests were consecrated (29:35-37): the first gentle rise: a rising F, a bell at "priests" 26.73, a brass swell and a bell at "consecrated" 27.32, bells at 28.0 and 28.6
seg(26.3, 29.3, FB, .32, 1800, .6, ['F3', 'A3', 'C4', 'F4', 'A4'], .13, 'ah')
brs(27.32, ['F3', 'A3', 'C4', 'F4'], 3.0, .065, att=.5, rel=1.5, peak=1500)
for t_, nm in ((26.73, 'C6'), (27.32, 'F6'), (28.0, 'A6'), (28.6, 'C7')): bell(t_, nm, .05, d=4.6)
solo(27.32, 'F5', 2.0, .055, att=.5, bright=1400)
# ================================================================== 29.2 - 33.9  every day, two yearling lambs at the entrance of the tent (29:38): a pastoral F sus2, a piano figure, lone strings at "two" 30.32 and "offered" 31.91, bells at "lambs" 31.09 and "tent" 33.19
seg(29.2, 33.95, FS, .27, 1200, .9, ['F3', 'A3', 'C4'], .08)
arp(29.4, 33.8, 41, 4, .042, .40); solo(30.32, 'A4', 1.8, .05, att=.5, bright=1000); bell(31.09, 'F6', .045, d=4.6); solo(31.91, 'C5', 1.8, .05, att=.5, bright=1100); bell(33.19, 'A6', .045, d=4.6)
# ================================================================== 33.9 - 35.5  one in the morning: a bright F major, a bell at "one" 34.22, a soft brass swell and a bell at "morning" 34.73
seg(33.9, 35.55, FM, .28, 1500, .6, ['F3', 'A3', 'C4'], .08)
bell(34.22, 'F6', .045, d=4.6); brs(34.73, ['F3', 'C4'], 2.4, .045, att=.6, rel=1.2, peak=1200); bell(34.73, 'A6', .05, d=4.6); solo(34.73, 'C5', 2.0, .055, att=.5, bright=1300)
# ================================================================== 35.5 - 38.0  one at twilight (29:39): a reverent D minor, a lone string at "one" 35.73, a bell and a soft timpani step at "twilight" 36.11
seg(35.5, 38.1, DM, .27, 900, .8, ['D4', 'F4', 'A4'], .08)
solo(35.73, 'A4', 2.0, .055, att=.5, bright=1000); bell(36.11, 'A6', .045, d=4.6); tim(36.11, 'D1', 2.0, .8, .05)
# ================================================================== 38.0 - 41.9  with each lamb, fine flour mixed with crushed olive oil (29:40): a gentle F major, a piano figure, a bell at "fine" 39.08, "flour" 39.52, "mixed" 39.97 and "oil" 41.24
seg(38.0, 42.0, FM, .28, 1300, .8, ['F3', 'A3', 'C4'], .08)
arp(38.2, 41.8, 41, 4, .045, .42)
for t_, nm in ((39.08, 'F6'), (39.52, 'A6'), (39.97, 'C7'), (41.24, 'A6')): bell(t_, nm, .045, d=4.6)
# ================================================================== 41.9 - 44.9  and a drink offering of wine: a luminous F sus2, a piano figure, a bell at "drink" 42.29, "offering" 42.64 and "wine" 43.27, a lone string at "wine"
seg(41.9, 45.0, FS, .29, 1500, .7, ['F3', 'A3', 'C4'], .09)
arp(42.0, 44.8, 41, 4, .042, .40)
for t_, nm in ((42.29, 'F6'), (42.64, 'A6'), (43.27, 'C7')): bell(t_, nm, .05, d=4.6)
solo(43.27, 'F5', 2.0, .05, att=.5, bright=1300)
# ================================================================== 44.9 - 46.8  There, the LORD said (29:42): a reverent D minor, a brass fifth and a timpani stroke at "LORD" 45.54, a lone string at "said" 45.95
seg(44.9, 46.8, DM, .27, 900, .8, ['D4', 'F4', 'A4'], .08)
brs(45.54, ['D3', 'A3'], 2.4, .05, att=.6, rel=1.2, peak=1100); tim(45.54, 'D1', 2.2, .9, .06); solo(45.95, 'A4', 1.8, .055, att=.5, bright=1000)
# ================================================================== 46.7 - 48.7  I will meet you and speak to you: a rising F major, a brass swell and a bell at "meet" 47.06, bells at "you" 47.39, "speak" 47.63 and 48.13
seg(46.7, 48.7, FB, .31, 1800, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
brs(47.06, ['F3', 'A3', 'C4', 'F4'], 2.6, .055, att=.5, rel=1.3, peak=1400)
for t_, nm in ((47.06, 'F6'), (47.39, 'A6'), (47.63, 'C7'), (48.13, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 48.6 - 52.3  and my glory will make the place holy (29:43): the first peak: a rising choir, a brass swell at "glory" 48.93, bells at "place" 49.97 and "holy" 50.30, a timpani step at "holy"
pad(48.6, 52.4, FB, .32, att=.6, bright=1900); drone(48.6, 52.5, FQ('F1'), .14, att=.6, rel=1.0)
choir(48.7, 52.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .14, 'ah', att=.6)
brs(48.93, ['F3', 'A3', 'C4', 'F4'], 3.2, .062, att=.5, rel=1.5, peak=1600)
for t_, nm in ((48.93, 'C6'), (49.97, 'F6'), (50.30, 'A6'), (50.9, 'C7')): bell(t_, nm, .055, d=4.6)
tim(50.30, 'F1', 2.4, 1.0, .085); solo(48.93, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 52.2 - 55.5  I will dwell among the Israelites and be their God (29:45): a warm F major, a piano figure, a lone string at "dwell" 52.57, bells at "among" 53.00 and "Israelites" 53.40, a brass swell and a bell at "God" 54.69
seg(52.2, 55.6, FM, .30, 1500, .8, ['F3', 'A3', 'C4', 'F4'], .10, 'ah')
arp(52.3, 55.4, 41, 4, .045, .42); solo(52.57, 'C5', 1.8, .05, att=.5, bright=1100); bell(53.00, 'F6', .045, d=4.6); bell(53.40, 'A6', .045, d=4.6)
brs(54.69, ['F3', 'A3', 'C4'], 2.6, .05, att=.6, rel=1.3, peak=1300); bell(54.69, 'C7', .05, d=4.6)
# ================================================================== 55.5 - 57.4  they shall know (29:46): a reverent D minor, a lone string at "know" 56.22
seg(55.5, 57.4, DM, .27, 900, .8, ['D4', 'F4', 'A4'], .08)
solo(56.22, 'A4', 2.0, .055, att=.5, bright=1000)
# ================================================================== 57.3 - 58.7  that I brought them out of Egypt: a rising F, a bell at "out" 57.41, a brass swell and a bell at "Egypt" 57.74
seg(57.3, 58.7, FB, .31, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
bell(57.41, 'C6', .05, d=4.6); brs(57.74, ['F3', 'A3', 'C4', 'F4'], 2.6, .055, att=.5, rel=1.3, peak=1400); bell(57.74, 'F6', .05, d=4.6)
# ================================================================== 58.4 - 60.4  to dwell among them: the gentle peak: a rising choir, a brass swell at "dwell" 58.74, bells at "among" 59.17, "them" 59.55 and 59.95, a timpani step at "them"
pad(58.4, 60.5, FB, .33, att=.6, bright=1800)
drone(58.4, 60.6, FQ('F1'), .14, att=.6, rel=1.0)
choir(58.5, 60.5, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.6)
brs(58.74, ['F3', 'A3', 'C4', 'F4'], 3.0, .065, att=.5, rel=1.5, peak=1600)
for t_, nm in ((58.74, 'C6'), (59.17, 'F6'), (59.55, 'A6'), (59.95, 'C7')): bell(t_, nm, .055, d=4.6)
tim(59.55, 'F1', 2.4, 1.0, .09); solo(58.74, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 59.9 - 63.2  the release into the reflection chord (the last word, "them", ends at about 59.9): a rising choir, bells
choir(59.9, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.9)
bell(60.6, 'C6', .05, d=4.6); bell(61.5, 'F6', .045, d=4.6); bell(62.3, 'A6', .05, d=4.6); bell(63.0, 'C7', .045, d=4.6); solo(60.4, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep79 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.2, 68.9, 72.9, 80.5, 85.3, 90.0]))   # Ep71 reflection times -> Ep79 narration (h1 63.2, h2 68.9, h3 72.9, h4 80.5)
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
    sf.write(f'/home/claude/music/out79/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out79/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

