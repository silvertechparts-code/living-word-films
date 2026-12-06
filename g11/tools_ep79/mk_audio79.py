"""Derive the Episode 79 audio scripts from Episode 78's (shared helpers kept; the story section rewritten for Exodus 29, the reflection re-timed to the Ep79 narration).
Writes /home/claude/music/compose79_music.py, compose79_sfx.py, mix79.py and lowtp79.py.  Run from anywhere:  python3 mk_audio79.py
Timeline (g11/tools_ep79/data79.py; narration words from vo/align/ep79_words.json, clip start + word offset):
0.4 the LORD (0.46) gave Moses (1.19) the rite (1.80) for making Aaron (2.74) and his sons (3.53) priests (3.95) | they were washed (5.30) at the tent entrance (6.45) (29:4) |
8.55 Aaron was dressed (9.08) in the sacred (9.72) garments (10.23) (29:5-6) | and the anointing (11.54) oil (12.24) was poured (12.73) on his head (13.44) (29:7) |
15.4 his sons were dressed (16.07) in tunics (16.70), sashes (17.56) and caps (18.35) (29:8-9) | the priesthood (19.51) would be theirs by a perpetual (21.17) statute (21.76) (29:9) |
23.9 for seven (24.00) days (24.41), offerings (24.94) were made (25.69) | and the priests (26.73) were consecrated (27.32) (29:35-37) |
29.75 every day (29.75-29.99), two (30.32) yearling (30.65) lambs (31.09) were to be offered (31.91) at the entrance (32.65) of the tent (33.19) | one in the morning (34.22-34.73) | one at twilight (35.73-36.11) (29:38-39) |
38.2 with each lamb (38.66), fine flour (39.08-39.52) mixed (39.97) with crushed olive oil (40.44-41.24) | and a drink offering (42.29-42.64) of wine (43.27) (29:40) |
45.15 there, the LORD (45.54) said (45.95), I will meet (47.06) you (47.39) and speak (47.63) to you (48.13) | and my glory (48.93) will make the place (49.97) holy (50.30) (29:42-43) |
52.3 I will dwell (52.57) among (53.00) the Israelites (53.40) and be their God (54.69) | they shall know (56.22) that I brought them out (57.41) of Egypt (57.74) | to dwell (58.74) among (59.17) them (59.55) (29:45-46) | 63.2 reflection.
Exodus 29 is instruction only: the washing, the garments, the oil, the offerings, the flour and the wine and the glory over the tent are shown as the film's picture of it (cinematic interpretation). No animal is killed and no blood is shown or described.
Visual events used: water poured 5.45-7.2; Aaron's garments 9.05 / 9.55 / 10.1 / 10.6; oil poured 12.75-14.15; the sons' tunic 16.55, sash 17.6, cap 18.25; the altar fire kindled 23.5-24.4 and seven gold sparks 24.05 + 0.3 k; the warm light over the five priests 26.5-28.7;
the lambs at the entrance 29.2-38.0; oil on the flour 40.45-41.85; wine poured 42.55-44.1; the glory over the tent 46.8 on (strongest 48.6-50.8).
Narration (placed starts): a1 0.40 | a2 8.55 | b1 15.40 | b2 23.90 | c1 29.75 | c2 38.20 | d1 45.15 | d2 52.30 | h1 63.20 | h2 68.90 | h3 72.90 | h4 80.50 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep79')
from data79 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose78_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 79 (Exodus 29, the consecration of the priests and the daily offering: Aaron and his sons washed at the entrance of the tent, Aaron dressed in the sacred garments and anointed with oil, his sons in tunics, sashes and caps; seven days of consecration; two yearling lambs each day, one in the morning and one at twilight, with fine flour, oil and wine; "there I will meet you ... my glory will make the place holy ... I will dwell among the Israelites and be their God").
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a warm F sus2 with a piano figure and a bell for "sons"; a rising F and a brass swell at "priests"; a calm F major for the washing; a luminous F sus2 with a bell for each garment; a warm F for the anointing with a swell at "head"; a gentle F for the tunics, sashes and caps; a calm F then a rising F with a brass swell and a timpani step at "statute";
a luminous F sus2 with a bell for each of the seven sparks; a rising F and a swell at "consecrated"; a pastoral F sus2 for the lambs; a bright F for the morning, a reverent D minor for twilight; a gentle F for the flour and the oil, a luminous F for the wine; a reverent D minor and a brass fifth at "the LORD said", a rising F at "I will meet you", the first peak at "my glory ... holy" (rising choir, brass swell, bells and a timpani step);
a warm F for "I will dwell among the Israelites and be their God", a reverent D minor for "they shall know", a rising F for "I brought them out of Egypt", the gentle peak at "to dwell among them" (rising choir, brass swell, bells and a timpani step), then a quiet release into the reflection, which keeps the shared reflection arc (re-timed to the Ep79 narration).
Outputs: out79/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out78', 'out79')
a = s.index("brs = lambda t, ns, d, g, att=.7")
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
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

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.2, 67.9, 73.7, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep78 narration (h1 63.2, h2 67.9, h3 73.7, h4 80.6)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.2, 68.9, 72.9, 80.5, 85.3, 90.0]))   # Ep71 reflection times -> Ep79 narration (h1 63.2, h2 68.9, h3 72.9, h4 80.5)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep78 narration', 're-timed to the Ep79 narration')
s = s[:a] + story + refl + s[c:]
for bad in ('out78', 'Episode 78', 'Exodus 28', 'Ep78', '(28:'):
    assert bad not in s, bad
open(M + 'compose79_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose78_sfx.py').read()
s = s.replace('out78', 'out79')
s = rep(s, 'Episode 78 ambience', 'Episode 79 ambience')
s = rep(s, 'world78.js, main78.js, reflect78.js).', 'world79.js, main79.js, reflect79.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 29). Times follow data79.py (B) / world79.js / acts79.js / main79.js / reflect79.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.2, 68.9, 72.9, 80.5, 85.3, 90.0]))   # shared reflection timings -> Ep79 narration (h1 63.2, h2 68.9, h3 72.9, h4 80.5)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 63.0, .04, 2.0)                                                                                                      # a light wind over the mountain and the court
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
bird_bed(3.0, 35.0, .10, .035, 5)                                                                                                  # the morning in the court (the light turns to dusk at 35.5)
fire_bed(23.4, 81.0, [(0, 0), (1.4, .02), (TW(78.0) - 23.4, .02), (TW(81.0) - 23.4, 0)], 1.2)                                       # the altar fire from 23.5 (kindled 23.5-24.4) through the night and the reflection
cricket_bed(38.0, 63.0, [(0, 0), (4.0, .012), (17.5, .02), (21.0, .025), (24.5, 0)], 2.0)                                           # the dusk that becomes night (dusk 35.5, night 55.5)
light_hum(46.8, 62.8, [(0, 0), (2.4, .03), (4.2, .04), (6.0, .042), (12.8, .04), (15.0, .02), (16.0, 0)], 1.2)                      # the glory over the tent (46.8 on, strongest 48.6-50.8), a cinematic interpretation
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.3  The LORD gave Moses the rite: a low note at "LORD" 0.46, a soft swell, cloth at 1.4
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.4, .012, -.1)
# 2.3 - 5.0  Aaron and his sons come into the court: footsteps (2.45 - 4.25), cloth at "Aaron" 2.74, a chime at "sons" 3.53, a swell, a chime and a sparkle at "priests" 3.95
for k_ in range(7): SFX.add(sfx_step(), 2.45 + .3 * k_, .012, -.3 + .1 * k_)
SFX.add(sfx_cloth(1.0), 2.74, .012, 0); SFX.add(sfx_chime(), 3.53, .02, -.1); SFX.add(sfx_grow(2.0), 3.4, .03, 0); SFX.add(sfx_chime(), 3.95, .03, .1); SFX.add(sparkle(1.0, 3), 4.1, .045, 0)
# 5.0 - 8.5  the washing at the entrance: cloth (5.0), a chime at "washed" 5.30, the water poured over Aaron (5.45 - 7.2, soft), a chime at "entrance" 6.45
SFX.add(sfx_cloth(.8), 5.0, .010, 0); SFX.add(sfx_chime(), 5.30, .02, -.1); SFX.add(sfx_pour(1.75), 5.5, .011, 0); SFX.add(sfx_chime(), 6.45, .018, .1)
# 8.55 - 11.2  Aaron is dressed: cloth and a chime for each garment (robe 9.05, ephod 9.55, breastpiece 10.1, turban 10.6), a swell (10.0), sparkles at the breastpiece (10.25) and the turban (10.75)
for t_, p_ in ((9.05, -.2), (9.55, -.1), (10.1, .1), (10.6, .2)): SFX.add(sfx_cloth(.8), t_ - .05, .014, p_); SFX.add(sfx_chime(), t_, .02, p_)
SFX.add(sfx_grow(2.4), 10.0, .035, 0); SFX.add(sparkle(1.0, 10), 10.25, .05, 0); SFX.add(sparkle(1.0, 11), 10.75, .05, 0)
# 11.2 - 14.2  the anointing: chimes at "anointing" 11.54 and "oil" 12.24, the oil poured slowly (12.8 - 14.2, a duller stream), a swell, a chime and a sparkle at "head" 13.44
SFX.add(sfx_chime(), 11.54, .022, 0); SFX.add(sfx_chime(), 12.24, .02, 0); SFX.add(lp(sfx_pour(1.5), 2400, 2).astype(np.float32), 12.8, .008, 0)
SFX.add(sfx_grow(2.4), 12.6, .035, 0); SFX.add(sfx_chime(), 13.44, .03, 0); SFX.add(sparkle(1.0, 13), 13.6, .05, 0)
# 14.2 - 17.05  Aaron joins his sons in the row (steps 14.7 - 15.75), a chime at "sons" 15.53, cloth for the tunic (16.5), a chime at "tunics" 16.70
for t_ in (14.7, 15.05, 15.4, 15.75): SFX.add(sfx_step(), t_, .012, .1)
SFX.add(sfx_chime(), 15.53, .02, 0); SFX.add(sfx_cloth(1.0), 16.5, .016, -.2); SFX.add(sfx_chime(), 16.70, .022, -.2)
# 17.05 - 19.3  sashes and caps: cloth and a chime for the sash (17.55), a soft thump and a chime for the cap (18.25, 18.35)
SFX.add(sfx_cloth(.8), 17.55, .014, 0); SFX.add(sfx_chime(), 17.56, .02, 0); SFX.add(sfx_thump(120, .4, .4), 18.25, .010, .2); SFX.add(sfx_chime(), 18.35, .022, .2)
# 19.3 - 23.4  the priesthood by a perpetual statute: a chime at "priesthood" 19.51, a swell, a chime at "perpetual" 21.17, a low note, a chime and a sparkle at "statute" 21.76
SFX.add(sfx_chime(), 19.51, .02, 0); SFX.add(sfx_grow(2.4), 20.4, .035, 0); SFX.add(sfx_chime(), 21.17, .022, 0)
SFX.add(sfx_low(), 21.76, .03, 0); SFX.add(sfx_chime(), 21.76, .028, 0); SFX.add(sparkle(1.0, 21), 21.9, .05, 0)
# 23.4 - 26.3  for seven days: the altar fire is kindled (swell 23.5, a soft thump 23.6), seven gold sparks (a sparkle each, 24.05 + 0.3 k), chimes at "seven" 24.0 and "made" 25.69
SFX.add(sfx_grow(1.8), 23.5, .03, 0); SFX.add(sfx_thump(60, .9, .5), 23.6, .012, 0)
for k_ in range(7): SFX.add(sparkle(1.0, 24 + k_), 24.05 + .3 * k_, .03, -.3 + .1 * k_)
SFX.add(sfx_chime(), 24.0, .022, 0); SFX.add(sfx_chime(), 25.69, .022, 0)
# 26.3 - 29.2  the priests are consecrated: a swell (26.5), a chime at "priests" 26.73, a chime and a sparkle at "consecrated" 27.32, a sparkle at 28.3
SFX.add(sfx_grow(2.4), 26.5, .04, 0); SFX.add(sfx_chime(), 26.73, .022, 0); SFX.add(sfx_chime(), 27.32, .034, 0); SFX.add(sparkle(1.0, 27), 27.5, .06, 0); SFX.add(sparkle(1.0, 28), 28.3, .04, 0)
# 29.2 - 33.9  the two lambs at the entrance of the tent: a soft bleat at "yearling" 30.65 and at "entrance" 32.65, soft hoof taps (31.2, 31.5)
SFX.add(sfx_bleat(), 30.65, .022, -.15); SFX.add(sfx_bleat(), 32.65, .016, .15); SFX.add(hoof(0), 31.2, .010, -.1); SFX.add(hoof(1), 31.5, .008, .1)
# 33.9 - 35.5  one in the morning: the lamb steps up (34.0, 34.3), a chime at "one" 34.22, a swell, a chime and a sparkle at "morning" 34.73
SFX.add(hoof(2), 34.0, .010, 0); SFX.add(hoof(3), 34.3, .008, 0); SFX.add(sfx_chime(), 34.22, .02, 0); SFX.add(sfx_grow(2.0), 34.4, .03, 0); SFX.add(sfx_chime(), 34.73, .028, 0); SFX.add(sparkle(1.0, 34), 34.85, .05, 0)
# 35.5 - 38.0  one at twilight: the second lamb steps up (35.65, 35.95), a low note and a chime at "twilight" 36.11, a soft bleat at 37.0
SFX.add(hoof(4), 35.65, .010, 0); SFX.add(hoof(0), 35.95, .008, 0); SFX.add(sfx_low(), 36.11, .022, 0); SFX.add(sfx_chime(), 36.11, .02, 0); SFX.add(sfx_bleat(), 37.0, .014, 0)
# 38.0 - 41.9  fine flour with crushed olive oil: Aaron steps to the stand (38.05, 38.35), chimes at "fine" 39.08, "flour" 39.52 and "mixed" 39.97, the oil poured (40.5 - 41.85, a duller stream), a chime at "oil" 41.24
SFX.add(sfx_step(), 38.05, .012, .1); SFX.add(sfx_step(), 38.35, .012, .1)
SFX.add(sfx_chime(), 39.08, .02, -.2); SFX.add(sfx_chime(), 39.52, .02, 0); SFX.add(sfx_chime(), 39.97, .02, .2)
SFX.add(lp(sfx_pour(1.5), 2400, 2).astype(np.float32), 40.5, .008, 0); SFX.add(sfx_chime(), 41.24, .026, 0)
# 41.9 - 44.9  a drink offering of wine: Aaron steps to the altar (41.95, 42.25), a chime at "drink" 42.29, the wine poured (42.6 - 44.1), a chime at "offering" 42.64, a chime and a sparkle at "wine" 43.27
SFX.add(sfx_step(), 41.95, .012, .1); SFX.add(sfx_step(), 42.25, .012, .1); SFX.add(sfx_chime(), 42.29, .02, -.1); SFX.add(lp(sfx_pour(1.6), 3200, 2).astype(np.float32), 42.6, .009, .1)
SFX.add(sfx_chime(), 42.64, .02, 0); SFX.add(sfx_chime(), 43.27, .03, 0); SFX.add(sparkle(1.0, 43), 43.45, .05, 0)
# 44.9 - 48.5  there, the LORD said, I will meet you: Moses and Aaron come before the entrance (steps 44.95 - 45.55), a low note at "LORD" 45.54, a swell (46.6), a chime and a sparkle at "meet" 47.06, a chime at "speak" 47.63
for k_ in range(3): SFX.add(sfx_step(), 44.95 + .3 * k_, .012, -.2 + .2 * k_)
SFX.add(sfx_low(), 45.54, .028, 0); SFX.add(sfx_grow(2.4), 46.6, .04, 0); SFX.add(sfx_chime(), 47.06, .026, 0); SFX.add(sparkle(1.0, 47), 47.4, .05, 0); SFX.add(sfx_chime(), 47.63, .02, 0)
# 48.5 - 52.0  my glory will make the place holy: a swell (48.6), a chime and a sparkle at "glory" 48.93, a low note, a chime and a sparkle at "holy" 50.30
SFX.add(sfx_grow(2.4), 48.6, .04, 0); SFX.add(sfx_chime(), 48.93, .036, 0); SFX.add(sparkle(1.0, 48), 49.05, .07, 0)
SFX.add(sfx_low(), 50.30, .034, 0); SFX.add(sfx_chime(), 50.30, .032, 0); SFX.add(sparkle(1.0, 50), 50.45, .06, 0)
# 52.0 - 55.5  I will dwell among the Israelites and be their God: chimes at "dwell" 52.57 and "Israelites" 53.40, a chime and a sparkle at "God" 54.69
SFX.add(sfx_chime(), 52.57, .02, -.2); SFX.add(sfx_chime(), 53.40, .022, .2); SFX.add(sfx_chime(), 54.69, .03, 0); SFX.add(sparkle(1.0, 54), 54.85, .05, 0)
# 55.5 - 58.5  they shall know that I brought them out of Egypt: a low note at "know" 56.22, a swell (56.8), chimes at "out" 57.41 and "Egypt" 57.74
SFX.add(sfx_low(), 56.22, .02, 0); SFX.add(sfx_grow(2.4), 56.8, .035, 0); SFX.add(sfx_chime(), 57.41, .022, 0); SFX.add(sfx_chime(), 57.74, .028, 0)
# 58.5 - 62.9  to dwell among them: a chime at "dwell" 58.74, a chime, a sparkle and a low note at "them" 59.55; the night settles over the court: a chime at 60.6 and a sparkle
SFX.add(sfx_chime(), 58.74, .03, 0); SFX.add(sfx_chime(), 59.55, .04, 0); SFX.add(sparkle(1.0, 59), 59.7, .06, 0); SFX.add(sfx_low(), 59.55, .03, 0)
SFX.add(sfx_chime(), 60.6, .03, 0); SFX.add(sparkle(1.0, 60), 60.75, .04, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep78 narration)', '# the reflection (shared set, re-timed to the Ep79 narration)')
for bad in ('Ep78', 'out78', 'world78', 'reflect78', 'Episode 78', 'Exodus 28', '(28:'):
    assert bad not in s, bad
open(M + 'compose79_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix78.py').read()
s = rep(s, 'Episode 78 final mix', 'Episode 79 final mix')
s = s.replace('out78', 'out79').replace('out_ep78', 'out_ep79').replace('ep78_', 'ep79_').replace('(Ep78, first pass', '(Ep79, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# the story's last word ("them") ends at about 59.9: the release lift follows it; extra dips where the score or effects peak while the voice speaks: h3 72.9-79.0, h4 80.5-83.4, the question 85.3-87.4
XM = "[(0, 0), (59.8, 0), (60.2, 1.0), (62.9, 1.0), (63.1, 0), (72.7, 0), (73.1, -3.5), (79.0, -3.5), (79.6, 0), (80.3, 0), (80.7, -4.5), (83.6, -4.5), (84.4, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (59.8, 0), (60.2, -3.0), (62.9, -3.0), (63.1, 0), (72.7, 0), (73.1, -4.0), (79.0, -4.0), (79.6, 0), (80.3, 0), (80.7, -4.0), (83.6, -4.0), (84.4, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (51.5, 0), (52.3, -4.0), (59.9, -4.0), (61.0, 0), (90, 0)]"   # the night bed (fire, crickets, the glory hum) is dipped 4 dB while d2 is spoken: first mix measured a voice-to-bed gap of only 9.6 dB there
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('Ep78', 'out_ep78', 'out78', 'ep78_'):
    assert bad not in s, bad
open(M + 'mix79.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp78.py').read()
s = s.replace('Ep78 (script unchanged from Ep75', 'Ep79 (script unchanged from Ep75')
assert 'Ep78' not in s, 'leftover Ep78 in lowtp'
open(M + 'lowtp79.py', 'w').write(s)
print('ok')
