"""Derive the Episode 78 audio scripts from Episode 77's (shared helpers kept; the story section rewritten for Exodus 28, the reflection re-timed to the Ep78 narration).
Writes /home/claude/music/compose78_music.py, compose78_sfx.py, mix78.py and lowtp78.py.  Run from anywhere:  python3 mk_audio78.py
Timeline (g11/tools_ep78/data78.py; narration words from vo/align/ep78_words.json, clip start + word offset):
0.4 the LORD (0.46) told Moses (1.06) (28:1) | bring Aaron (2.37) and his sons (3.04) | Nadab (3.94), Abihu (4.57), Eleazar (5.29) and Ithamar (6.23) | to serve me as priests (6.97-8.42) |
8.92 skilled workers (8.92) were to make sacred garments (10.20-10.65) for Aaron (11.33) (28:2-3) | in gold (12.09), violet (13.03), purple (13.89) and scarlet (14.49), and fine linen (15.65) (28:5) |
16.5 on the shoulders (16.67) of the ephod (17.44) (28:12) | two onyx stones (18.70-19.07) | each engraved (20.32) with six (21.15) names (21.50) of the sons (22.15) of Israel (22.69) (28:9-12) |
23.75 on the breastpiece (23.92) (28:15) | twelve gems (24.79-25.16) in four rows (25.73-26.11) (28:17-20) | one for each tribe (27.04-27.68) | each engraved with its name (28.31-29.49) (28:21) |
30.52 when Aaron enters the sanctuary (30.64-31.66) (28:29) | he shall carry the names (33.66) over his heart (34.50) | as a constant reminder (36.27) before the LORD (37.30) |
38.3 on the hem of his robe (38.48) (28:33-34) | golden bells (39.79-40.31) alternate with pomegranates (40.72-41.48) | and their sound is heard (43.07-43.72) when he enters (44.46) and leaves (45.11) (28:35) |
46.41 on his turban (46.69) a plate of pure gold (47.38-48.18) (28:36) | engraved (48.72): Sacred to the LORD (49.85-50.57) |
51.59 his sons receive tunics (52.49), sashes (53.23) and caps (53.94) (28:40) | for glory (54.84) and splendor (55.59) | they are to be anointed (57.23) and installed (58.01) as priests (58.83) (28:41) | 63.2 reflection.
Exodus 28 is instruction only: the garments, the stones, the bells, the plate, the sons' dress and the anointing are shown as the film's picture of it (cinematic interpretation).
Visual events used: workers 8.5-16.4; the screen drawn aside 30.6-46.4; Aaron in the tent 32.3-37.2, out 38.3-39.8, back in 42.9-45.0, out again 45.0-47.7; bell glow 37.4-46.9; plate glow 48.1-51.8; tunic 52.45, sash 53.2, cap 53.95; Moses pours the oil 57.0-59.9; night 59.8-62.9.
Narration (placed starts): a1 0.40 | a2 8.92 | b1 16.50 | b2 23.75 | c1 30.52 | c2 38.30 | d1 46.41 | d2 51.59 | h1 63.20 | h2 67.90 | h3 73.70 | h4 80.60 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep78')
from data78 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose77_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 78 (Exodus 28, the priestly garments: Aaron and his sons called to serve; the ephod with two onyx stones, the breastpiece of twelve gems, the robe with golden bells and pomegranates on its hem, the turban plate "Sacred to the LORD", the sons' tunics, sashes and caps, the anointing) score -- original, synthesised with the shared instrument library.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a warm F sus2 with a piano figure and a bell for each of the four names, a rising F and a brass swell at "priests";
a calm F major for the workers, a luminous F sus2 with a bell for each colour of the yarn and a brass swell at "fine linen"; a warm F for the ephod, bells at "onyx" and "stones", a rising F with a bell for each engraved name and a brass fifth at "Israel";
a luminous F sus2 for the breastpiece, a rising F with a bell for each gem and row, a bell for each tribe and for each engraved name; a reverent D minor for Aaron entering the sanctuary, a warm F for the names over his heart, a rising F and a brass fifth and a timpani step at "LORD";
a shimmering F with a bell at "golden bells" and "pomegranates", a bell for each step of the sound heard when he enters and leaves; a luminous rising F for the plate of pure gold, a reverent D minor, a brass fifth and a timpani step at "Sacred to the LORD";
a gentle F for the tunics, sashes and caps, a rising F and a brass swell at "glory", the gentle peak at "anointed and installed as priests" (rising choir, brass swell, bells and a timpani step), then a quiet release into the reflection, which is re-timed to the Ep78 narration.
Outputs: out78/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out77', 'out78')
a = s.index("brs = lambda t, ns, d, g, att=.7")
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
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

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 69.0, 73.4, 81.4, 85.3, 90.0]))   # Ep71 reflection times -> Ep77 narration (h1 63.3, h2 69.0, h3 73.4, h4 81.4)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.2, 67.9, 73.7, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep78 narration (h1 63.2, h2 67.9, h3 73.7, h4 80.6)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep77 narration', 're-timed to the Ep78 narration')
s = s[:a] + story + refl + s[c:]
for bad in ('out77', 'Episode 77', 'Exodus 27', 'Ep77', '(27:'):
    assert bad not in s, bad
open(M + 'compose78_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose77_sfx.py').read()
s = s.replace('out77', 'out78')
s = rep(s, 'Episode 77 ambience', 'Episode 78 ambience')
s = rep(s, 'world77.js, main77.js, reflect77.js).', 'world78.js, main78.js, reflect78.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 28). Times follow data78.py (B) / world78.js / acts78.js / main78.js / reflect78.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.2, 67.9, 73.7, 80.6, 85.3, 90.0]))   # shared reflection timings -> Ep78 narration (h1 63.2, h2 67.9, h3 73.7, h4 80.6)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 63.0, .04, 2.0)                                                                                                      # a light wind over the mountain and the camp
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
bird_bed(3.0, 56.0, .10, .035, 5)                                                                                                  # the morning and the golden afternoon in the camp
murmur_bed(8.4, 16.6, .012, 1.0)                                                                                                   # the skilled workers (shown 8.5-16.4)
room_bed(32.6, 37.6, .018, 1.2)                                                                                                    # the quiet of the tent while Aaron stands inside (32.3-37.2)
light_hum(47.8, 52.2, [(0, 0), (1.0, .03), (3.0, .035), (4.4, 0)], 1.0)                                                           # the soft glow of the gold plate (visible 48.1-51.8), a cinematic interpretation
fire_bed(56.0, 81.0, [(0, 0), (2.0, .02), (TW(78.0) - 56.0, .02), (TW(81.0) - 56.0, 0)], 1.2)                                      # the lamp-lit court through the night and the reflection
cricket_bed(58.0, 63.0, [(0, 0), (1.5, .02), (3.5, .025), (5.0, 0)], 2.0)                                                           # the evening that becomes night
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# jingling of the golden bells: a shake of small bells (kind 0 of the shared tambourine helper), quiet, with a footstep under each
def bells_step(t_, g_=.022, k_=0, pan_=0.0): SFX.add(sfx_tamb(0, 1.0, 400 + k_), t_, g_, pan_); SFX.add(sfx_step(), t_ - .02, .014, pan_)
# 0 - 2.4  The LORD told Moses: a low note at "LORD" 0.46, a soft swell, cloth at 1.4
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.4, .012, -.1)
# 2.4 - 6.1  bring Aaron and his sons: footsteps as they come (2.4 - 3.6), cloth at "Aaron" 2.37, a soft chime for each name (3.94, 4.57, 5.29)
for k_ in range(5): SFX.add(sfx_step(), 2.5 + .28 * k_, .012, -.3 + .15 * k_)
SFX.add(sfx_cloth(1.0), 2.4, .012, 0)
for k_, t_ in enumerate((3.94, 4.57, 5.29)): SFX.add(sfx_chime(), t_, .022, -.2 + .2 * k_)
# 6.1 - 8.9  Ithamar, to serve me as priests: a chime at "Ithamar" 6.23, a swell (6.9), a chime and a sparkle at "priests" 7.75
SFX.add(sfx_chime(), 6.23, .024, .2); SFX.add(sfx_grow(2.4), 6.9, .035, 0); SFX.add(sfx_chime(), 7.75, .034, 0); SFX.add(sparkle(1.0, 7), 7.9, .05, 0)
# 8.9 - 12.0  the workers weave: cloth drawn across the loom (9.2 ... 11.4), a thread sound at 9.9, a soft clack of the shuttle (10.7, 11.2), a chime at "sacred" 10.20
for k_, t_ in enumerate((9.2, 9.8, 10.4, 11.0, 11.6)): SFX.add(sfx_cloth(.8), t_, .012, -.3 + .15 * k_)
SFX.add(sfx_clack(0), 10.7, .008, -.2); SFX.add(sfx_clack(1), 11.2, .008, .2); SFX.add(sfx_chime(), 10.20, .022, 0)
# 12.0 - 16.5  gold, violet, purple, scarlet, fine linen: a thread drawn and a chime for each colour (12.09, 13.03, 13.89, 14.49), a chime and a sparkle at "linen" 15.65
for k_, t_ in enumerate((12.09, 13.03, 13.89, 14.49)): thread_sfx(t_, .035, -.3 + .2 * k_); SFX.add(sfx_chime(), t_, .024, -.3 + .2 * k_)
SFX.add(sfx_chime(), 15.65, .034, 0); SFX.add(sparkle(1.0, 15), 15.8, .05, 0)
# 16.5 - 19.5  the ephod is lifted onto the shoulders: cloth (16.6), a soft thump at "ephod" 17.44, a chime
SFX.add(sfx_cloth(1.2), 16.6, .018, 0); SFX.add(sfx_thump(80, .8, .5), 17.44, .012, 0); SFX.add(sfx_chime(), 17.44, .022, 0)
# 18.4 - 19.7  two onyx stones: a clink and a chime for each ("two" 18.45, "onyx" 18.70, "stones" 19.07)
for k_, t_ in enumerate((18.45, 18.70, 19.07)): SFX.add(sfx_clink(k_), t_ + .02, .014, -.2 + .2 * k_); SFX.add(sfx_chime(), t_, .02, -.2 + .2 * k_)
# 19.7 - 23.7  engraved with six names: a tap of the engraving tool for each name (20.32, 20.75, 21.15, 21.50, 21.85, 22.15), a chime at "Israel" 22.69 and a sparkle
for k_, t_ in enumerate((20.32, 20.75, 21.15, 21.50, 21.85, 22.15)): SFX.add(sfx_clink(k_ % 4), t_, .012, -.3 + .12 * k_)
SFX.add(sfx_chime(), 22.69, .03, 0); SFX.add(sparkle(1.0, 22), 22.85, .05, 0)
# 23.7 - 27.0  the breastpiece and its twelve gems: cloth at "breastpiece" 23.92, a chime and a sparkle for each of the first gems (24.79, 25.16), then the rows: chimes at "four" 25.73 and "rows" 26.11
SFX.add(sfx_cloth(1.0), 23.92, .016, 0)
for k_, t_ in enumerate((24.79, 25.16, 25.73, 26.11)): SFX.add(sfx_chime(), t_, .024, -.3 + .2 * k_); SFX.add(sparkle(1.0, 24 + k_), t_ + .1, .04, -.3 + .2 * k_)
# 27.0 - 30.4  one for each tribe, each engraved with its name: a chime for each tribe (27.04, 27.41, 27.68), a tap and a chime for each engraved name (28.54, 29.31, 29.49)
for k_, t_ in enumerate((27.04, 27.41, 27.68)): SFX.add(sfx_chime(), t_, .022, -.3 + .3 * k_)
for k_, t_ in enumerate((28.54, 28.95, 29.31, 29.49)): SFX.add(sfx_clink(k_ % 4), t_, .012, -.3 + .2 * k_)
SFX.add(sfx_chime(), 28.54, .024, 0); SFX.add(sfx_chime(), 29.49, .028, 0); SFX.add(sparkle(1.0, 29), 29.65, .05, 0)
# 30.4 - 33.0  Aaron walks to the tent and enters the sanctuary: footsteps (30.6 - 32.2), the screen is drawn aside (cloth 30.6), a low note at "sanctuary" 31.66, cloth at the door (32.3)
SFX.add(sfx_cloth(1.0), 30.6, .014, .1)
for k_ in range(5): SFX.add(sfx_step(), 30.9 + .27 * k_, .012, .15 - .1 * k_)
SFX.add(sfx_low(), 31.66, .025, 0); SFX.add(sfx_cloth(1.0), 32.3, .014, -.1)
# 33.0 - 38.3  he carries the names over his heart: a chime at "names" 33.66, a slow heartbeat at "heart" 34.50 (cinematic), a chime at "reminder" 36.27, a low note and a chime at "LORD" 37.30
SFX.add(sfx_chime(), 33.66, .02, 0); SFX.add(sfx_heartbeat(1.4), 34.50, .02, 0); SFX.add(sfx_chime(), 36.27, .026, 0); SFX.add(sfx_low(), 37.30, .03, 0); SFX.add(sfx_chime(), 37.30, .03, 0)
# 38.3 - 42.4  the hem: Aaron walks out (steps 38.3, 38.8, 39.3, 39.8 with the jingle of the bells), a chime for "golden" 39.79 and "bells" 40.31, a soft chime for "alternate" 40.72 and "pomegranates" 41.48, a sway of bells at 41.0
for k_, t_ in enumerate((38.3, 38.8, 39.3, 39.8)): bells_step(t_, .020 + .003 * k_, k_, .1)
for t_, p_ in ((39.79, -.2), (40.31, .2), (40.72, 0.0), (41.48, .1)): SFX.add(sfx_chime(), t_, .020, p_)
SFX.add(sfx_tamb(0, 1.0, 410), 41.0, .014, .1); SFX.add(sfx_tamb(0, 1.0, 411), 41.9, .012, -.1)
# 42.4 - 46.4  the sound of the bells: Aaron goes back in (steps 42.9 ... 44.5 with the bells), a stronger jingle at "enters" 44.46 and "leaves" 45.11, then out again (45.2 - 46.4)
for k_, t_ in enumerate((42.9, 43.4, 43.9, 44.4)): bells_step(t_, .024, 20 + k_, -.1)
SFX.add(sfx_tamb(0, 1.0, 430), 44.46, .034, 0); SFX.add(sfx_tamb(0, 1.0, 431), 45.11, .034, 0)
for k_, t_ in enumerate((45.3, 45.8, 46.3)): bells_step(t_, .024, 40 + k_, .1)
SFX.add(sfx_chime(), 43.07, .018, -.2); SFX.add(sfx_chime(), 43.72, .018, .2)
# 46.4 - 49.5  the turban: cloth (46.7), a glow swell (47.9), a chime and a sparkle at "gold" 48.18, a chime at "engraved" 48.72
SFX.add(sfx_cloth(.9), 46.7, .012, 0); SFX.add(sfx_grow(2.4), 47.6, .035, 0); SFX.add(sfx_chime(), 48.18, .034, 0); SFX.add(sparkle(1.0, 48), 48.3, .06, 0); SFX.add(sfx_chime(), 48.72, .024, 0)
# 49.5 - 51.5  Sacred to the LORD: a tap of the engraving tool (49.0, 49.3), a low note and a chime at "LORD" 50.57, a sparkle
SFX.add(sfx_clink(1), 49.0, .010, 0); SFX.add(sfx_clink(2), 49.3, .010, 0)
SFX.add(sfx_low(), 50.57, .032, 0); SFX.add(sfx_chime(), 50.57, .032, 0); SFX.add(sparkle(1.0, 50), 50.7, .05, 0)
# 51.5 - 54.6  the sons: footsteps as they come (51.5 - 52.3), cloth for the tunic (52.45), a soft cloth and a thump for the sash (53.2), a soft thump for the cap (53.95), a chime for each
for k_ in range(4): SFX.add(sfx_step(), 51.6 + .25 * k_, .012, -.3 + .2 * k_)
SFX.add(sfx_cloth(1.0), 52.45, .018, -.2); SFX.add(sfx_chime(), 52.49, .020, -.2)
SFX.add(sfx_roll(.9), 53.2, .010, 0); SFX.add(sfx_cloth(.8), 53.2, .014, 0); SFX.add(sfx_chime(), 53.23, .020, 0)
SFX.add(sfx_thump(120, .4, .4), 53.95, .010, .2); SFX.add(sfx_chime(), 53.94, .022, .2)
# 54.6 - 56.7  glory and splendor: a swell (54.7), a chime and a sparkle at "glory" 54.84, a chime at "splendor" 55.59
SFX.add(sfx_grow(2.4), 54.6, .04, 0); SFX.add(sfx_chime(), 54.84, .032, 0); SFX.add(sparkle(1.0, 54), 54.95, .06, 0); SFX.add(sfx_chime(), 55.59, .028, 0)
# 56.7 - 59.9  the anointing: oil poured (57.0 - 59.5, soft), a swell (57.1), a chime at "anointed" 57.23, a chime at "installed" 58.01, a chime, a sparkle and a low note at "priests" 58.83
SFX.add(sfx_pour(2.4), 57.1, .008, 0); SFX.add(sfx_grow(2.4), 57.1, .04, 0)
SFX.add(sfx_chime(), 57.23, .03, 0); SFX.add(sfx_chime(), 58.01, .03, 0); SFX.add(sfx_chime(), 58.83, .04, 0); SFX.add(sparkle(1.0, 58), 59.0, .06, 0); SFX.add(sfx_low(), 58.83, .03, 0)
# 59.8 - 62.9  the night settles over the court: a chime at 60.6 and a sparkle
SFX.add(sfx_chime(), 60.6, .03, 0); SFX.add(sparkle(1.0, 60), 60.75, .04, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep77 narration)', '# the reflection (shared set, re-timed to the Ep78 narration)')
for bad in ('Ep77', 'out77', 'world77', 'reflect77', 'Episode 77', 'Exodus 27', '(27:'):
    assert bad not in s, bad
open(M + 'compose78_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix77.py').read()
s = rep(s, 'Episode 77 final mix', 'Episode 78 final mix')
s = s.replace('out77', 'out78').replace('out_ep77', 'out_ep78').replace('ep77_', 'ep78_').replace('(Ep77, first pass', '(Ep78, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# the story's last word ("priests") ends at about 59.46: the release dips follow it; extra dips where the score or effects peak while the voice speaks: h3 73.7-78.8, h4 80.6-83.9, the question 85.3-87.4
XM = "[(0, 0), (59.6, 0), (60.0, 1.0), (62.9, 1.0), (63.1, 0), (73.5, 0), (73.9, -3.5), (78.9, -3.5), (79.5, 0), (80.4, 0), (80.7, -4.5), (84.1, -4.5), (84.6, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (59.6, 0), (60.0, -3.0), (62.9, -3.0), (63.1, 0), (73.5, 0), (73.9, -4.0), (78.9, -4.0), (79.5, 0), (80.4, 0), (80.7, -4.0), (84.1, -4.0), (84.6, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('77', 'out_ep77'):
    assert bad not in s, bad
open(M + 'mix78.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp77.py').read()
s = s.replace('Ep77 (script unchanged from Ep75', 'Ep78 (script unchanged from Ep75')
assert '77' not in s, 'leftover 77 in lowtp'
open(M + 'lowtp78.py', 'w').write(s)
print('ok')
