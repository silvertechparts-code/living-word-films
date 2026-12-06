"""Derive the Episode 76 audio scripts from Episode 75's (shared helpers kept; the story section rewritten for Exodus 26, the reflection re-timed to the Ep76 narration).
Writes /home/claude/music/compose76_music.py, compose76_sfx.py, mix76.py and lowtp76.py.  Run from anywhere:  python3 mk_audio76.py
Timeline (g11/tools_ep76/data76.py, cams76.py; narration words from vo/align/ep76_words.json, clip start + word offset):
0.4 then the LORD (0.65) described the tent itself (1.05-2.0) (26:1) | ten sheets (3.12) of fine linen (3.80-4.29) | with violet (5.13), purple (6.03) and scarlet (6.63) yarn (7.16) | and cherubim (8.02) woven (8.62) into them |
10.4 over it a tent of eleven (11.46) sheets of goat (12.34) hair (26:7) | and over that (13.74) coverings (14.50) of red-dyed (15.19) rams' skins (16.32) (26:14) |
18.0 upright frames of acacia wood (18.00-19.40) (26:15) | overlaid with gold (20.11-20.80) (26:29) | stood on silver bases (21.65-22.54) (26:19) | held together by bars (23.45-24.34) (26:26) |
26.0 set up the tent exactly as it was shown you on the mountain (26.00-28.64) (26:30) | the LORD said (29.60-30.06) |
31.4 inside hang a veil (31.40-32.29) of violet (32.84), purple (33.71) and scarlet (34.22) (26:31) | with cherubim (35.17) woven in | on four gold-covered columns (36.75-38.13) (26:32) |
39.8 the veil will divide (40.46) the holy place (41.05) from the holy of holies (42.63) (26:33) | the innermost room (43.73-44.27) |
45.5 behind it place the ark (46.55) of the covenant (47.05) with its cover (47.88) (26:34) | outside it (48.92) the table (50.15) on the north side (50.80-51.14) and the lampstand (51.82) on the south (52.76) (26:35) |
54.3 at the entrance (54.59) hang a screen (55.50) of violet (56.07), purple (56.80), scarlet (57.37) and fine (58.07) linen (58.47) (26:36) | on five (59.30) gold-covered (59.78) columns (60.56) (26:37) | 63.3 reflection.
Exodus 26 is instruction only: the tent, its sheets, frames, veil, ark, table, lampstand and screen are shown as the film's picture of it (cinematic interpretation).
Narration (placed starts): a1 0.40 | a2 10.40 | b1 18.00 | b2 26.00 | c1 31.40 | c2 39.80 | d1 45.50 | d2 54.30 | h1 63.30 | h2 68.30 | h3 75.30 | h4 81.00 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose75_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 76 (Exodus 26, the tent: ten sheets of fine linen with cherubim, goat hair and rams' skins, frames of acacia wood on silver bases, the veil, the ark, the table, the lampstand and the screen on five columns) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); a bright F major with a bell for each of the fine linen and the violet, purple and scarlet yarns, a rising choir and a brass swell at the cherubim;
a darker D minor with a soft timpani step for the goat hair and a brass fifth at the rams' skins; a steady, warm F major with a piano figure for the frames, golden bells for the gold and the silver bases and a soft step for each bar;
a rising F major for the setting up of the tent and a brass fifth at "mountain"; a hushed D minor at "the LORD said"; a luminous hush for the veil with a bell for each colour and four bells for the four columns;
a rising choir and brass at the cherubim in the veil; a reverent hush at "divide" and "holy of holies"; a D-minor timpani step for the ark and a brass fifth at "covenant", a bright F major at the cover; a warm homely F for the table and a rising F for the lampstand;
a gentle F for the screen, a bell for each colour, and the climax at the five gold-covered columns (brass, choir, timpani, five rising bells); a rising choir into the reflection, which is re-timed to the Ep76 narration.
Outputs: out76/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out75', 'out76')
a = s.index("brs = lambda t, ns, d, g, att=.7")
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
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

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep75 narration (h1 63.3, h2 70.2, h3 74.4, h4 81.0)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 68.3, 75.3, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep76 narration (h1 63.3, h2 68.3, h3 75.3, h4 81.0)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep75 narration', 're-timed to the Ep76 narration')
# the story's last words ("columns") end at about 61.25: the reflection score starts after them
refl = rep(refl, "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.6, .2)", "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 61.6, .2)")
refl = rep(refl, "CH = [(60.6, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)", "CH = [(61.6, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)")
s = s[:a] + story + refl + s[c:]
for bad in ('out75', 'Episode 75', 'Exodus 25', 'Ep75', '(25:'):
    assert bad not in s, bad
open(M + 'compose76_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose75_sfx.py').read()
s = s.replace('out75', 'out76')
s = rep(s, 'Episode 75 ambience', 'Episode 76 ambience')
s = rep(s, 'world75.js, main75.js, reflect75.js).', 'world76.js, main76.js, reflect76.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 26). Times follow data76.py (B) / world76.js / main76.js / reflect76.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 68.3, 75.3, 81.0, 85.3, 90.0]))   # shared reflection timings -> Ep76 narration (h1 63.3, h2 68.3, h3 75.3, h4 81.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 63.0, .04, 2.0)                                                                                                      # a light wind over the mountain and the camp
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
bird_bed(3.0, 25.6, .10, .035, 5)                                                                                                  # the morning on the terrace
murmur_bed(25.4, 31.4, .014, 1.5)                                                                                                  # the craftsmen who raise the tent (26:30)
light_hum(40.9, 45.6, [(0, 0), (1.0, .03), (3.0, .035), (4.2, .03), (4.7, 0)], 1.0)                                                # the soft light in the holy of holies, a cinematic interpretation
fire_bed(63.0, 81.0, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(81.0) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.9  Then the LORD described the tent itself: a low note at "LORD" 0.65, a soft swell, cloth at "tent" 1.7
SFX.add(sfx_low(), 0.65, .03, 0); SFX.add(sfx_grow(2.4), 0.7, .035, 0); SFX.add(sfx_cloth(.9), 1.7, .012, -.1)
# 2.9 - 5.0  ten sheets of fine linen: the sheets are laid on the terrace (cloth 3.12-4.4), a chime at "linen" 4.29
for t_, p_ in ((3.12, -.2), (3.5, 0.0), (3.95, .1), (4.4, .2)): SFX.add(sfx_cloth(.9), t_, .014, p_)
SFX.add(sfx_chime(), 4.29, .028, 0)
# 5.0 - 7.9  violet, purple and scarlet yarn: a soft chime and a sparkle for each colour (5.13, 6.03, 6.63), a thread drawn at 7.0
for k_, t_ in enumerate((5.13, 6.03, 6.63)): SFX.add(sfx_chime(), t_, .03, -.3 + .3 * k_); SFX.add(sparkle(1.0, 5 + k_), t_ + .12, .04, -.3 + .3 * k_)
SFX.add(sfx_roll(1.4), 7.0, .010, 0)
# 7.9 - 10.2  cherubim woven in: a swell, a chime and a sparkle at "cherubim" 8.02, a chime at "woven" 8.62, cloth at 9.0
SFX.add(sfx_grow(2.4), 7.8, .04, 0); SFX.add(sfx_chime(), 8.02, .04, 0); SFX.add(sparkle(1.0, 8), 8.2, .06, 0); SFX.add(sfx_chime(), 8.62, .03, .1); SFX.add(sfx_cloth(.9), 9.0, .012, 0)
# 10.2 - 15.0  eleven sheets of goat hair laid out: heavier cloth (11.46-13.7)
for t_, p_ in ((11.46, -.2), (12.34, 0.0), (13.0, .15), (13.7, .2)): SFX.add(sfx_cloth(1.2), t_, .016, p_)
# 15.0 - 17.7  coverings of red-dyed rams' skins: a pour at "red-dyed" 15.19 (the dye), cloth at 15.9 and 16.6, a thump at "skins" 16.32
SFX.add(sfx_pour(1.2), 15.19, .010, 0); SFX.add(sfx_cloth(1.2), 15.9, .016, -.1); SFX.add(sfx_thump(80, .8, .6), 16.32, .016, 0); SFX.add(sfx_cloth(1.2), 16.6, .014, .1)
# 17.7 - 20.0  frames of acacia wood: the planks rise (18.3), thumps at 18.9, a creak at 19.3
SFX.add(sfx_planks(1.4), 18.3, .02, 0); SFX.add(sfx_thump(70, 1.0, .7), 18.9, .016, 0); SFX.add(sfx_creak(1.0), 19.3, .008, 0)
# 20.0 - 21.5  overlaid with gold: a chime and a sparkle at "gold" 20.80
SFX.add(sfx_chime(), 20.80, .035, 0); SFX.add(sparkle(1.0, 20), 20.95, .05, 0)
# 21.5 - 23.4  silver bases: the sockets are set down (21.65-22.45), a chime and a sparkle at "silver" 22.13
for k_ in range(5): SFX.add(sfx_stone(), 21.65 + .2 * k_, .010, -.4 + .2 * k_)
SFX.add(sfx_chime(), 22.13, .03, 0); SFX.add(sparkle(1.0, 22), 22.25, .04, 0)
# 23.4 - 25.6  the bars slide through the rings (24.0), clinks at 24.5-24.86
SFX.add(sfx_roll(1.4), 24.0, .014, -.1)
for k_ in range(4): SFX.add(sfx_clink(k_ % 2), 24.5 + .12 * k_, .014, -.3 + .2 * k_)
# 25.6 - 29.3  set up the tent: the sheets are lowered and drawn over the frames (cloth 26.2-28.3), a thump as the roof settles at 28.9, a swell at "mountain" 28.64
for t_, p_ in ((26.2, -.3), (26.9, -.1), (27.6, .1), (28.3, .3)): SFX.add(sfx_cloth(1.2), t_, .018, p_)
SFX.add(sfx_grow(2.4), 27.8, .04, 0); SFX.add(sfx_thump(60, 1.2, .8), 28.9, .02, 0); SFX.add(sfx_chime(), 28.64, .03, 0)
# 29.3 - 31.3  the LORD said: a low note at 29.60
SFX.add(sfx_low(), 29.60, .03, 0); SFX.add(sfx_grow(2.4), 29.9, .03, 0)
# 31.3 - 35.0  the veil: cloth as it is hung (32.0), a chime at "veil" 32.29, a chime and a sparkle for each colour (32.84, 33.71, 34.22)
SFX.add(sfx_cloth(1.2), 32.0, .016, 0); SFX.add(sfx_chime(), 32.29, .03, 0)
for k_, t_ in enumerate((32.84, 33.71, 34.22)): SFX.add(sfx_chime(), t_, .028, -.3 + .3 * k_); SFX.add(sparkle(1.0, 32 + k_), t_ + .12, .04, -.3 + .3 * k_)
# 35.0 - 39.3  cherubim in the veil: a swell, a chime and a sparkle at "cherubim" 35.17; the four columns are set down (36.90, 37.30, 37.72, 38.13)
SFX.add(sfx_grow(2.4), 34.9, .04, 0); SFX.add(sfx_chime(), 35.17, .04, 0); SFX.add(sparkle(1.0, 35), 35.35, .06, 0)
for k_, t_ in enumerate((36.90, 37.30, 37.72, 38.13)): SFX.add(sfx_thump(80, .8, .6), t_, .014, -.4 + .27 * k_); SFX.add(sfx_chime(), t_ + .05, .024, -.4 + .27 * k_)
# 39.3 - 45.2  the veil divides: a low note at "divide" 40.46, a swell (40.9), a chime at "holy" 41.05, a low note, a chime and a sparkle at "holies" 42.63
SFX.add(sfx_low(), 40.46, .025, 0); SFX.add(sfx_grow(2.4), 40.9, .04, 0); SFX.add(sfx_chime(), 41.05, .03, 0)
SFX.add(sfx_low(), 42.63, .03, 0); SFX.add(sfx_chime(), 42.63, .035, 0); SFX.add(sparkle(1.0, 42), 42.8, .05, 0)
# 45.2 - 48.7  the ark is lowered in (45.6-46.8): a thump at "ark" 46.55, a low note at "covenant" 47.05, the cover is laid on (47.6-48.5): a chime and a sparkle at "cover" 47.88, the cherubim (48.1+)
SFX.add(sfx_thump(60, 1.2, .8), 46.55, .02, 0); SFX.add(sfx_planks(1.2), 46.0, .014, 0); SFX.add(sfx_low(), 47.05, .03, 0)
SFX.add(sfx_roll(1.4), 47.6, .012, 0); SFX.add(sfx_chime(), 47.88, .04, 0); SFX.add(sparkle(1.0, 47), 48.0, .06, 0); SFX.add(sfx_chime(), 48.30, .03, 0); SFX.add(sparkle(1.0, 48), 48.4, .05, 0)
# 48.7 - 51.7  the table is lowered (49.3-50.5): wood set down, a chime at "table" 50.15, the bread set down from 50.95 (+.2 each)
SFX.add(sfx_planks(1.2), 49.3, .016, 0); SFX.add(sfx_thump(70, 1.0, .7), 50.4, .018, 0); SFX.add(sfx_chime(), 50.15, .03, 0)
for k_ in range(6): SFX.add(sfx_thump(100, .5, .5), 50.95 + .2 * k_, .012, -.1 + .04 * k_)
# 51.7 - 54.3  the lampstand: a chime at "lampstand" 51.82, the stem rises (52.2-53.1: cloth, a swell), the branches open (53.0+: three chimes)
SFX.add(sfx_chime(), 51.82, .035, 0); SFX.add(sparkle(1.0, 51), 52.0, .05, 0); SFX.add(sfx_cloth(1.2), 52.3, .016, -.2); SFX.add(sfx_grow(2.4), 52.4, .04, 0)
for k_ in range(3): SFX.add(sfx_chime(), 53.1 + .35 * k_, .026, -.2 + .2 * k_)
# 54.3 - 58.9  the screen: the five columns are set down (54.5-55.3), the screen is hung (55.4-56.7: cloth), a chime for each colour (56.07, 56.80, 57.37) and a last chime at "linen" 58.47
for k_ in range(5): SFX.add(sfx_stone(), 54.5 + .2 * k_, .010, -.4 + .2 * k_)
for t_, p_ in ((55.5, -.2), (56.0, 0.0), (56.5, .2)): SFX.add(sfx_cloth(1.2), t_, .016, p_)
for k_, t_ in enumerate((56.07, 56.80, 57.37)): SFX.add(sfx_chime(), t_, .026, -.3 + .3 * k_)
SFX.add(sfx_chime(), 58.47, .03, 0)
# 58.9 - 62.9  five gold-covered columns: a swell and a riser (59.0), the gold is laid on the columns from 59.8 (a chime and a sparkle for each), a low thump at "five" 59.30 and "columns" 60.56, a last chime at 62.0
SFX.add(sfx_grow(2.4), 58.9, .05, 0); SFX.add(sfx_riser(1.6), 58.7, .05, 0)
for k_, t_ in enumerate((59.78, 60.0, 60.28, 60.56)): SFX.add(sfx_chime(), t_, .03, -.4 + .27 * k_); SFX.add(sparkle(1.0, 59 + k_), t_ + .1, .04, -.4 + .27 * k_)
SFX.add(sfx_thump(48, 1.6, .8), 59.30, .03, 0); SFX.add(sfx_thump(44, 1.8, .9), 60.56, .035, 0); SFX.add(sfx_chime(), 62.0, .035, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep75 narration)', '# the reflection (shared set, re-timed to the Ep76 narration)')
for bad in ('Ep75', 'out75', 'world75', 'reflect75', 'Episode 75', 'Exodus 25', '(25:'):
    assert bad not in s, bad
open(M + 'compose76_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix75.py').read()
s = rep(s, 'Episode 75 final mix', 'Episode 76 final mix')
s = s.replace('out75', 'out76').replace('out_ep75', 'out_ep76').replace('ep75_', 'ep76_').replace('(Ep75, first pass', '(Ep76, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# the story's last words ("columns") end at about 61.25: the music/score ramp (AUTO) and the release dips follow them; extra dips where the score or effects peak while the voice speaks: h3 75.3-79.0, h4 81.0-82.9, the question 85.3-87.4
XM = "[(0, 0), (61.5, 0), (61.9, 1.0), (62.9, 1.0), (63.2, 0), (75.2, 0), (75.6, -3.5), (79.3, -3.5), (79.9, 0), (80.8, 0), (81.1, -4.5), (83.7, -4.5), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (61.5, 0), (61.9, -3.0), (62.9, -3.0), (63.2, 0), (75.2, 0), (75.6, -4.0), (79.3, -4.0), (79.9, 0), (80.8, 0), (81.1, -4.0), (83.7, -4.0), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
s = rep(s, "[0, 59, 61, 84.6, 85.0, 90], [0, 0, -1.5, -1.5, -2.5, -2.5]", "[0, 60, 62, 84.6, 85.0, 90], [0, 0, -1.5, -1.5, -2.5, -2.5]")
for bad in ('ep75', 'out75', 'Ep75', 'Episode 75'):
    assert bad not in s, bad
open(M + 'mix76.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp75.py').read()
s = rep(s, '"""Ep75 (changed from Ep52-Ep54:', '"""Ep76 (script unchanged from Ep75, which changed from Ep52-Ep54:')
s = s.replace('out75', 'out76').replace('ep75_', 'ep76_')
assert 'out75' not in s and 'ep75_' not in s
open(M + 'lowtp76.py', 'w').write(s)
print('ok')
