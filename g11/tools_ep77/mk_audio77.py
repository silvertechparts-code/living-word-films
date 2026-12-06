"""Derive the Episode 77 audio scripts from Episode 76's (shared helpers kept; the story section rewritten for Exodus 27, the reflection re-timed to the Ep77 narration).
Writes /home/claude/music/compose77_music.py, compose77_sfx.py, mix77.py and lowtp77.py.  Run from anywhere:  python3 mk_audio77.py
Timeline (g11/tools_ep77/data77.py; narration words from vo/align/ep77_words.json, clip start + word offset):
0.4 the LORD (0.46) told Moses (1.14) (27:1) | make an altar (2.54) for burnt (3.13) offerings (3.53) | of acacia wood (4.61-5.12) | with a horn (5.93) at each corner (6.76) | covered in bronze (7.24-7.82) |
9.7 its pots (9.83) for the ashes (10.51) (27:3) | its shovels (11.65), basins (12.20), forks (12.96) and fire pans (13.99) were all to be bronze (15.10) |
17.0 make a bronze (17.19) grating (17.69) (27:4) | with rings (18.44) and poles (18.98) (27:7) | so the altar can be carried (19.83-20.74) |
22.4 make it hollow (22.63) out of planks (23.42) (27:8) | just as it was shown you on the mountain (24.32-25.75) |
27.6 then make a courtyard (27.94) around the tent (28.99) (27:9) | with hangings (29.98) of fine linen (30.67-31.17) on columns (31.69) set in bronze bases (32.69-33.09) (27:10-11) | with silver hooks (34.23-34.69) |
36.6 at its entrance (36.86) a curtain (37.92) (27:16) of violet (38.58), purple (39.14) and scarlet (39.83) yarn (40.38) | even the tent pegs (42.05) were to be bronze (42.75) (27:19) |
44.9 tell the Israelites (45.20) to bring clear oil (46.35-46.84) of crushed olives (47.36-47.75) (27:20) | so that the lamps (49.17) may be kept burning continually (50.16-50.68) |
52.9 Aaron (52.90) and his sons shall tend it (54.32) from evening (55.06) to morning (55.56) before the LORD (56.42) (27:21) | a lasting law (57.42-57.99) for their generations (58.69) | 63.3 reflection.
Exodus 27 is instruction only: the altar, its utensils, the court, the curtain, the pegs, the oil and the lamp are shown as the film's picture of it (cinematic interpretation).
Narration (placed starts): a1 0.40 | a2 9.70 | b1 17.00 | b2 22.40 | c1 27.60 | c2 36.60 | d1 44.90 | d2 52.90 | h1 63.30 | h2 69.00 | h3 73.40 | h4 81.40 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep77')
from data77 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose76_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 77 (Exodus 27, the altar of burnt offering with its bronze utensils, grating, rings and poles; the court with its hangings on bronze bases and silver hooks, the gate curtain, the bronze pegs; the oil for the lamp, Aaron and his sons tending it from evening to morning) score -- original, synthesised with the shared instrument library.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD"); an earthy D minor with timpani at "altar" and "burnt", a warm F major with a piano figure for the acacia wood and the horns, a bell and a brass swell at "bronze";
a D-minor step for the pots and the ashes, a steady F major with a bronze bell for each utensil and a swell at "all to be bronze"; a pastoral F with a bell for each part of the grating, the rings and the poles; a hushed D minor for the hollow planks and a rising F, a brass fifth and a bell at "mountain";
a wide F major for the courtyard, a luminous F sus2 for the linen and the bronze bases, bright bells for the silver hooks, a hush at the entrance and a bell for each colour of the curtain; a D-minor step for each peg and a brass fifth at "bronze";
a warm homely F for the oil of crushed olives; a gently rising F for the lamps, a bell at "burning" and "continually"; a reverent D minor for Aaron and his sons, bells at "evening" and "morning", a brass fifth and a timpani step at "LORD";
the gentle peak at "a lasting law for their generations" (rising choir, brass swell, three bells and a timpani step), then a quiet release into the reflection, which is re-timed to the Ep77 narration.
Outputs: out77/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out76', 'out77')
a = s.index("brs = lambda t, ns, d, g, att=.7")
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
DM = ['D2', 'A2', 'D3', 'F3', 'A3']; FM = ['F2', 'C3', 'F3', 'A3', 'C4']; FS = ['F2', 'C3', 'F3', 'G3', 'C4']; FB = ['F2', 'C3', 'F3', 'A3', 'C4', 'F4']
def seg(t0, t1, ch, g=.28, bright=1300, att=.8, vc=None, cg=.08, vow='oo', dg=.12):
    pad(t0, t1, ch, g, att=att, bright=bright); drone(t0, t1 + .1, FQ(ch[0][:-1] + '1'), dg, att=att, rel=1.0)
    if vc: choir(t0 + .2, t1, vc, cg, vow, att=att + .2)
tim = lambda t, n_='D1', d=2.0, v=.8, g=.06: B['timp'].add(S.timpani(FQ(n_), d, v), t, g)
# ================================================================== 0 - 2.0  The LORD told Moses (27:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir, a timpani stroke, a lone string at "Moses" 1.14
seg(0.0, 2.2, DM, .27, 800, 1.0, ['D4', 'F4', 'A4'], .08, dg=.13)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100); tim(0.5, 'D1', 2.2, .8, .06)
solo(1.14, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.0 - 4.5  make an altar for burnt offerings: an earthy D minor, a timpani stroke at "altar" 2.54, a brass fifth and a stroke at "burnt" 3.13, a chime at "offerings" 3.53
seg(2.0, 4.7, DM, .29, 900, .5, ['D4', 'F4', 'A4'], .09, dg=.14)
tim(2.54, 'D1', 2.2, .9, .08); brs(3.13, ['D3', 'A3'], 2.6, .05, att=.6, rel=1.2, peak=1200); tim(3.13, 'D1', 2.0, .8, .06)
bell(3.53, 'A6', .045, d=4.6); solo(2.54, 'D4', 1.8, .05, att=.5, bright=900)
# ================================================================== 4.5 - 7.2  of acacia wood, with a horn at each corner: a warm F major, a piano figure, a lone string at "wood" 5.12, a soft step for each horn (5.93 ... 6.76)
seg(4.5, 7.4, FM, .29, 1300, .7, ['F3', 'A3', 'C4'], .08)
arp(4.6, 7.2, 41, 4, .045, .42); solo(5.12, 'C5', 1.8, .05, att=.5, bright=1100)
for t_ in (5.93, 6.35, 6.76): tim(t_, 'F1', 1.0, .7, .035)
# ================================================================== 7.2 - 9.5  covered in bronze: a bright rising F major, a bell at "bronze" 7.82 and 8.2, a brass swell and a rising choir
seg(7.2, 9.7, FB, .32, 1800, .5, ['F3', 'A3', 'C4', 'F4', 'A4'], .13, 'ah', dg=.13)
brs(7.82, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500)
bell(7.82, 'F6', .05, d=4.6); bell(8.30, 'A6', .045, d=4.6); bell(8.85, 'C7', .04, d=4.6); solo(7.82, 'F5', 2.0, .055, att=.5, bright=1400)
# ================================================================== 9.5 - 12.1  its pots for the ashes, its shovels (27:3): a D-minor step, a soft timpani stroke at "pots" 9.83 and "ashes" 10.51, a bronze bell at "shovels" 11.65
seg(9.5, 12.3, DM, .27, 900, .6, ['D4', 'F4', 'A4'], .08)
tim(9.83, 'D1', 1.8, .8, .06); tim(10.51, 'D1', 1.8, .8, .06); bell(11.65, 'D6', .045, d=4.6)
# ================================================================== 12.1 - 14.4  shovels, basins, forks and fire pans: a steady F major, a piano figure, a bronze bell for each (basins 12.20, forks 12.96, pans 13.99)
seg(12.1, 14.5, FM, .29, 1300, .6, ['F3', 'A3', 'C4'], .08)
arp(12.2, 14.4, 41, 4, .045, .42)
for t_, nm in ((12.20, 'F6'), (12.96, 'A6'), (13.99, 'C7')): bell(t_, nm, .05, d=4.6)
# ================================================================== 14.4 - 16.6  were all to be bronze: a rising F, a brass swell, a bell and a timpani stroke at "bronze" 15.10
seg(14.4, 16.8, FB, .31, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', dg=.13)
brs(15.10, ['F3', 'A3', 'C4', 'F4'], 2.8, .06, att=.5, rel=1.4, peak=1500); tim(15.10, 'F1', 2.0, .8, .06)
bell(15.10, 'C6', .05, d=4.6); bell(15.55, 'F6', .045, d=4.6)
# ================================================================== 16.6 - 21.6  make a bronze grating, with rings and poles, so the altar can be carried (27:4-7): a pastoral F sus2 under a piano figure, a bell for each part (bronze 17.19, grating 17.69, rings 18.44, poles 18.98), a lone string at "carried" 20.74
seg(16.6, 21.8, FS, .28, 1400, .7, ['F3', 'A3', 'C4'], .08, dg=.11)
arp(16.8, 21.4, 41, 4, .045, .40)
for t_, nm in ((17.19, 'F6'), (17.69, 'A6'), (18.44, 'C7'), (18.98, 'A6')): bell(t_, nm, .05, d=4.6)
brs(20.74, ['F3', 'C4'], 2.4, .045, att=.6, rel=1.2, peak=1200); solo(20.74, 'C5', 2.0, .055, att=.5, bright=1200)
# ================================================================== 21.6 - 24.8  make it hollow, out of planks (27:8): a hushed D minor, a soft timpani step at "hollow" 22.63 and "planks" 23.42, a lone low string
seg(21.6, 25.0, DM, .27, 800, .8, ['D4', 'F4', 'A4'], .08)
tim(22.63, 'D1', 1.8, .8, .06); tim(23.42, 'D1', 1.8, .8, .06); solo(23.42, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 24.8 - 27.6  just as it was shown you on the mountain: a rising F major, a brass fifth, a timpani stroke and a bell at "mountain" 25.75
seg(24.8, 27.8, FM, .31, 1500, .6, ['F3', 'A3', 'C4', 'F4'], .12, 'ah')
brs(25.75, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1300); tim(25.75, 'F1', 2.0, .8, .06); bell(25.75, 'C6', .05, d=4.6)
# ================================================================== 27.6 - 29.8  then make a courtyard around the tent (27:9): a wide, calm F major, a lone string at "courtyard" 27.94, a bell at "tent" 28.99
seg(27.6, 30.0, FM, .29, 1400, .8, ['F3', 'A3', 'C4', 'F4'], .10, 'ah')
solo(27.94, 'C5', 2.0, .055, att=.5, bright=1200); bell(28.99, 'F6', .045, d=4.6)
# ================================================================== 29.8 - 34.0  hangings of fine linen on columns set in bronze bases (27:10-11): a luminous F sus2, a piano figure, a bell at "fine" 30.67, "linen" 31.17 and "columns" 31.69, a bronze bell at 32.69 and a soft timpani step at "bases" 33.09
seg(29.8, 34.2, FS, .28, 1500, .8, ['F3', 'A3', 'C4'], .09)
arp(30.0, 33.9, 41, 4, .042, .40)
for t_, nm in ((30.67, 'F6'), (31.17, 'A6'), (31.69, 'C7'), (32.69, 'D6')): bell(t_, nm, .05, d=4.6)
tim(33.09, 'F1', 1.8, .8, .05)
# ================================================================== 34.0 - 36.6  with silver hooks: bright bells at "silver" 34.23 and "hooks" 34.69, and a rising choir
seg(34.0, 36.8, FM, .30, 1700, .5, ['F3', 'A3', 'C4', 'F4'], .11, 'ah')
for t_, nm in ((34.23, 'C7'), (34.69, 'A6'), (35.05, 'F6'), (35.5, 'C7')): bell(t_, nm, .05, d=4.6)
# ================================================================== 36.6 - 37.9  at its entrance (27:16): a hush, a lone string at "entrance" 36.86
seg(36.5, 38.1, FS, .26, 1200, .6, ['F3', 'A3', 'C4'], .07)
solo(36.86, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 37.9 - 41.2  a curtain of violet, purple and scarlet yarn: a luminous F sus2 hush, a bell for each colour (violet 38.58, purple 39.14, scarlet 39.83), a bell at "yarn" 40.38
seg(37.9, 41.4, FS, .27, 1300, .8, ['F3', 'A3', 'C4'], .08)
for t_, nm in ((38.58, 'F6'), (39.14, 'A6'), (39.83, 'C7'), (40.38, 'A6')): bell(t_, nm, .05, d=4.6)
solo(38.58, 'C5', 2.0, .05, att=.5, bright=1100)
# ================================================================== 41.2 - 44.8  even the tent pegs were to be bronze (27:19): a D-minor step, a timpani stroke for each blow (41.6, 42.05, 42.4, 42.75), a brass fifth and a bell at "bronze" 42.75, then a lift as the curtain is drawn aside (43.6)
seg(41.2, 44.0, DM, .28, 900, .5, ['D4', 'F4', 'A4'], .08)
for t_ in (41.6, 42.05, 42.4): tim(t_, 'D1', 1.4, .8, .05)
tim(42.75, 'D1', 2.2, .9, .07); brs(42.75, ['D3', 'A3'], 2.4, .05, att=.5, rel=1.2, peak=1200); bell(42.75, 'A6', .045, d=4.6)
choir(43.6, 45.2, ['F3', 'A3', 'C4'], .07, 'oo', att=.8)
# ================================================================== 44.8 - 48.6  tell the Israelites to bring clear oil of crushed olives (27:20): a warm homely F, a piano figure, bells at "clear" 46.35, "oil" 46.84 and "olives" 47.75
seg(44.4, 48.8, FM, .28, 1200, .8, ['F3', 'A3', 'C4'], .08)
arp(44.9, 48.6, 41, 4, .045, .42)
for t_, nm in ((46.35, 'F6'), (46.84, 'A6'), (47.75, 'C7')): bell(t_, nm, .045, d=4.6)
# ================================================================== 48.6 - 52.6  so that the lamps may be kept burning continually: a gently rising F, a bell at "lamps" 49.17, "burning" 50.16 and "continually" 50.68, a lone string like a flame
seg(48.6, 52.8, FM, .30, 1500, .7, ['F3', 'A3', 'C4', 'F4'], .10, 'ah')
solo(49.17, 'C5', 2.2, .055, att=.5, bright=1200)
for t_, nm in ((49.17, 'C6'), (50.16, 'F6'), (50.68, 'A6')): bell(t_, nm, .05, d=4.6)
# ================================================================== 52.6 - 56.1  Aaron and his sons shall tend it from evening to morning before the LORD (27:21): a reverent D minor, a lone string at "Aaron" 52.90, bells at "evening" 55.06 and "morning" 55.56, a brass fifth and a timpani stroke at "LORD" 56.42
seg(52.6, 56.0, DM, .27, 900, .8, ['D4', 'F4', 'A4'], .08)
solo(52.90, 'A4', 2.0, .055, att=.5, bright=1000); bell(55.06, 'F6', .045, d=4.6); bell(55.56, 'A6', .045, d=4.6)
# ================================================================== 56.0 - 59.9  before the LORD, a lasting law for their generations (27:21): the gentle peak: a rising choir, a brass swell at "lasting" 57.42, bells at "law" 57.99 and "generations" 58.69, a timpani stroke at "generations"
pad(55.9, 60.2, FB, .33, att=.6, bright=1800)
drone(55.9, 60.3, FQ('F1'), .14, att=.6, rel=1.0)
brs(56.42, ['D3', 'A3'], 2.2, .045, att=.6, rel=1.2, peak=1100); tim(56.42, 'D1', 2.0, .8, .06)
choir(56.5, 60.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.6)
brs(57.42, ['F3', 'A3', 'C4', 'F4'], 3.0, .065, att=.5, rel=1.5, peak=1600)
for t_, nm in ((57.42, 'C6'), (57.99, 'F6'), (58.69, 'A6'), (59.15, 'C7')): bell(t_, nm, .055, d=4.6)
tim(58.69, 'F1', 2.4, 1.0, .09); solo(57.42, 'F5', 2.2, .06, att=.5, bright=1400)
# ================================================================== 59.9 - 63.3  the release into the reflection chord (the last words, "generations", end at about 59.7): a rising choir, bells
choir(59.9, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.9)
bell(60.4, 'C6', .05, d=4.6); bell(61.3, 'F6', .045, d=4.6); bell(62.2, 'A6', .05, d=4.6); bell(63.0, 'C7', .045, d=4.6); solo(60.2, 'C5', 1.8, .06, att=.5, bright=1200)

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 68.3, 75.3, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep76 narration (h1 63.3, h2 68.3, h3 75.3, h4 81.0)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 69.0, 73.4, 81.4, 85.3, 90.0]))   # Ep71 reflection times -> Ep77 narration (h1 63.3, h2 69.0, h3 73.4, h4 81.4)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep76 narration', 're-timed to the Ep77 narration')
s = s[:a] + story + refl + s[c:]
for bad in ('out76', 'Episode 76', 'Exodus 26', 'Ep76', '(26:'):
    assert bad not in s, bad
open(M + 'compose77_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose76_sfx.py').read()
s = s.replace('out76', 'out77')
s = rep(s, 'Episode 76 ambience', 'Episode 77 ambience')
s = rep(s, 'world76.js, main76.js, reflect76.js).', 'world77.js, main77.js, reflect77.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 27). Times follow data77.py (B) / world77.js / main77.js / reflect77.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 69.0, 73.4, 81.4, 85.3, 90.0]))   # shared reflection timings -> Ep77 narration (h1 63.3, h2 69.0, h3 73.4, h4 81.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 63.0, .04, 2.0)                                                                                                      # a light wind over the mountain and the camp
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
bird_bed(3.0, 46.0, .10, .035, 5)                                                                                                  # the morning and the golden afternoon in the court
murmur_bed(26.4, 36.4, .012, 1.5)                                                                                                  # the workers who raise the court
light_hum(48.8, 63.0, [(0, 0), (1.2, .03), (4.0, .035), (9.0, .035), (13.0, .03), (14.2, 0)], 1.2)                                # the soft light of the lamp, a cinematic interpretation
fire_bed(48.4, 81.0, [(0, 0), (2.0, .02), (TW(78.0) - 48.4, .02), (TW(81.0) - 48.4, 0)], 1.2)                                      # the lamp-lit tent through the night and the reflection
cricket_bed(54.0, 63.0, [(0, 0), (2.0, .02), (7.0, .025), (9.0, 0)], 2.0)                                                           # the evening that becomes night
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.0  The LORD told Moses: a low note at "LORD" 0.46, a soft swell, cloth at 1.4
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.4, .012, -.1)
# 2.0 - 5.7  make an altar for burnt offerings of acacia wood: the planks are set (2.54), a thump as the altar settles (2.9), a low note at "burnt" 3.13, a chime at "offerings" 3.53, a creak at 4.6, a thump at "wood" 5.12
SFX.add(sfx_planks(1.4), 2.5, .02, 0); SFX.add(sfx_thump(60, 1.2, .8), 2.9, .02, 0); SFX.add(sfx_low(), 3.13, .025, 0); SFX.add(sfx_chime(), 3.53, .028, 0)
SFX.add(sfx_creak(1.0), 4.6, .008, 0); SFX.add(sfx_thump(70, 1.0, .7), 5.12, .016, 0)
# 5.7 - 9.5  a horn at each corner: a soft thump for each horn (5.93, 6.35, 6.76, 7.1), then the bronze is laid on: clinks (7.3-7.7), a chime and a sparkle at "bronze" 7.82, a last chime at 8.4
for k_, t_ in enumerate((5.93, 6.35, 6.76, 7.1)): SFX.add(sfx_thump(90, .6, .5), t_, .014, -.4 + .27 * k_)
for k_ in range(4): SFX.add(sfx_clink(k_ % 2), 7.3 + .12 * k_, .014, -.3 + .2 * k_)
SFX.add(sfx_chime(), 7.82, .04, 0); SFX.add(sparkle(1.0, 7), 7.95, .06, 0); SFX.add(sfx_chime(), 8.4, .026, 0)
# 9.5 - 12.1  its pots for the ashes: a clink at "pots" 9.83, ash lifted at "ashes" 10.51 (earth, soft), a shovel at "shovels" 11.65
SFX.add(sfx_clink(0), 9.83, .016, -.2); SFX.add(sfx_earth(1.0), 10.51, .010, .1); SFX.add(sfx_spade(), 11.65, .010, .2)
# 12.1 - 16.5  basins, forks and fire pans: a clink for each (12.20, 12.96, 13.99), a thump at 14.0; all to be bronze: a chime and a sparkle at "bronze" 15.10
for k_, t_ in enumerate((12.20, 12.96, 13.99)): SFX.add(sfx_clink(k_ % 2), t_, .018, -.3 + .3 * k_)
SFX.add(sfx_thump(80, .8, .6), 14.0, .012, 0); SFX.add(sfx_chime(), 15.10, .04, 0); SFX.add(sparkle(1.0, 15), 15.25, .06, 0); SFX.add(sfx_chime(), 15.55, .026, 0)
# 16.5 - 18.25  make a bronze grating: the grating is laid (17.2: roll), a chime at "grating" 17.69, clinks as the rings are fixed (18.44 ...)
SFX.add(sfx_roll(1.4), 17.2, .014, -.1); SFX.add(sfx_chime(), 17.69, .03, 0)
for k_ in range(4): SFX.add(sfx_clink(k_ % 2), 18.44 + .12 * k_, .016, -.3 + .2 * k_)
# 18.25 - 22.2  the poles: wood slid through the rings (18.98 planks, 19.9 roll), a thump at 20.2, a chime at "carried" 20.74
SFX.add(sfx_planks(1.4), 18.98, .016, 0); SFX.add(sfx_roll(1.4), 19.9, .014, .1); SFX.add(sfx_thump(70, 1.0, .7), 20.2, .014, 0); SFX.add(sfx_chime(), 20.74, .03, 0)
# 22.2 - 24.2  make it hollow, out of planks: the planks are set (22.6, 23.4), a creak at 23.0, a thump at "planks" 23.42
SFX.add(sfx_planks(1.4), 22.6, .02, 0); SFX.add(sfx_creak(1.0), 23.0, .008, 0); SFX.add(sfx_planks(1.2), 23.4, .016, 0); SFX.add(sfx_thump(70, 1.0, .7), 23.8, .016, 0)
# 24.2 - 27.2  just as it was shown you on the mountain: a swell (24.6), a low note and a chime at "mountain" 25.75
SFX.add(sfx_grow(2.4), 24.6, .04, 0); SFX.add(sfx_low(), 25.75, .03, 0); SFX.add(sfx_chime(), 25.75, .03, 0)
# 27.2 - 29.5  the courtyard: posts set down (27.7, 28.1, 28.5: stone), cloth as the hangings go up (28.2 - 29.2)
for k_, t_ in enumerate((27.7, 28.1, 28.5)): SFX.add(sfx_stone(), t_, .010, -.3 + .3 * k_)
for t_, p_ in ((28.2, -.2), (28.7, 0.0), (29.2, .2)): SFX.add(sfx_cloth(1.0), t_, .014, p_)
# 29.5 - 32.3  hangings of fine linen: cloth drawn along the columns (29.9 - 31.4), a chime at "linen" 31.17
for t_, p_ in ((29.9, -.3), (30.4, -.1), (30.9, .1), (31.4, .3)): SFX.add(sfx_cloth(1.0), t_, .016, p_)
SFX.add(sfx_chime(), 31.17, .028, 0)
# 32.3 - 36.4  the bronze bases are set down (32.7 - 33.5, stone), a chime at "bronze" 32.69, then the silver hooks: clinks (34.23 ...) and a chime and a sparkle at "silver" 34.23
for k_ in range(5): SFX.add(sfx_stone(), 32.6 + .2 * k_, .010, -.4 + .2 * k_)
SFX.add(sfx_chime(), 32.69, .026, 0)
SFX.add(sfx_chime(), 34.23, .03, 0); SFX.add(sparkle(1.0, 34), 34.4, .05, 0)
for k_ in range(5): SFX.add(sfx_clink(k_ % 2), 34.7 + .15 * k_, .012, -.4 + .2 * k_)
# 36.4 - 38.3  at its entrance: the gate posts are set (36.9: stone), a chime at "entrance" 36.86, cloth as the curtain is unrolled (37.7 - 38.9)
SFX.add(sfx_stone(), 36.9, .010, 0); SFX.add(sfx_chime(), 36.86, .024, 0); SFX.add(sfx_cloth(1.2), 37.7, .018, 0)
# 38.3 - 41.2  the curtain: a chime and a sparkle for each colour (violet 38.58, purple 39.14, scarlet 39.83), a thread drawn at 40.38
for k_, t_ in enumerate((38.58, 39.14, 39.83)): SFX.add(sfx_chime(), t_, .028, -.3 + .3 * k_); SFX.add(sparkle(1.0, 38 + k_), t_ + .12, .04, -.3 + .3 * k_)
SFX.add(sfx_roll(1.4), 40.38, .010, 0)
# 41.2 - 44.8  the tent pegs: a mallet blow for each peg (41.6, 42.05, 42.4, 42.75) with a clink, a chime at "bronze" 42.75; the curtain is drawn aside (43.6): cloth
for k_, t_ in enumerate((41.6, 42.05, 42.4, 42.75)): SFX.add(sfx_thump(110, .5, .6), t_, .016, -.3 + .2 * k_); SFX.add(sfx_clink(k_ % 2), t_ + .03, .012, -.3 + .2 * k_)
SFX.add(sfx_chime(), 42.75, .03, 0); SFX.add(sfx_cloth(1.0), 43.6, .016, .1)
# 44.8 - 46.3  the oil-bearers come in: footsteps (45.0 - 46.1), a jar set down at 46.2
for k_ in range(7): SFX.add(sfx_step(), 44.7 + .25 * k_, .014, -.3 + .1 * k_)
SFX.add(sfx_clink(0), 46.2, .012, 0)
# 46.3 - 48.6  clear oil of crushed olives: oil poured (46.7), a chime at "oil" 46.84 and at "olives" 47.75, a sparkle at 47.9
SFX.add(sfx_pour(1.4), 46.7, .010, 0); SFX.add(sfx_chime(), 46.84, .024, 0); SFX.add(sfx_chime(), 47.75, .03, 0); SFX.add(sparkle(1.0, 47), 47.9, .05, 0)
# 48.6 - 52.6  the lamps: a swell at 48.9, a chime and a sparkle at "lamps" 49.17, a chime at "burning" 50.16 and "continually" 50.68
SFX.add(sfx_grow(2.4), 48.9, .04, 0); SFX.add(sfx_chime(), 49.17, .035, 0); SFX.add(sparkle(1.0, 49), 49.3, .06, 0)
SFX.add(sfx_chime(), 50.16, .028, .1); SFX.add(sfx_chime(), 50.68, .03, -.1); SFX.add(sparkle(1.0, 50), 50.8, .05, 0)
# 52.6 - 56.1  Aaron and his sons tend the lamp: a low note at "Aaron" 52.90, oil topped up (54.5: pour, soft), a chime at "evening" 55.06 and "morning" 55.56, a low note and a swell at "LORD" 56.42
SFX.add(sfx_low(), 52.90, .025, 0); SFX.add(sfx_pour(1.2), 54.5, .008, .1); SFX.add(sfx_chime(), 55.06, .026, -.1); SFX.add(sfx_chime(), 55.56, .026, .1)
SFX.add(sfx_low(), 56.42, .03, 0); SFX.add(sfx_grow(2.4), 56.5, .035, 0)
# 56.1 - 62.9  a lasting law for their generations: a swell (57.1), a chime at "law" 57.99, a chime, a sparkle and a low note at "generations" 58.69, a chime at 60.6 as the night settles
SFX.add(sfx_grow(2.4), 57.1, .04, 0); SFX.add(sfx_chime(), 57.99, .03, 0); SFX.add(sfx_chime(), 58.69, .04, 0); SFX.add(sparkle(1.0, 58), 58.85, .06, 0); SFX.add(sfx_low(), 58.69, .03, 0)
SFX.add(sfx_chime(), 60.6, .03, 0); SFX.add(sparkle(1.0, 60), 60.75, .04, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep76 narration)', '# the reflection (shared set, re-timed to the Ep77 narration)')
for bad in ('Ep76', 'out76', 'world76', 'reflect76', 'Episode 76', 'Exodus 26', '(26:'):
    assert bad not in s, bad
open(M + 'compose77_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix76.py').read()
s = rep(s, 'Episode 76 final mix', 'Episode 77 final mix')
s = s.replace('out76', 'out77').replace('out_ep76', 'out_ep77').replace('ep76_', 'ep77_').replace('(Ep76, first pass', '(Ep77, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# the story's last words ("generations") end at about 59.7: the release dips follow them; extra dips where the score or effects peak while the voice speaks: h3 73.4-79.7, h4 81.4-83.8, the question 85.3-87.4
XM = "[(0, 0), (59.9, 0), (60.3, 1.0), (62.9, 1.0), (63.2, 0), (73.2, 0), (73.6, -3.5), (79.3, -3.5), (79.9, 0), (81.2, 0), (81.5, -4.5), (84.1, -4.5), (84.6, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (59.9, 0), (60.3, -3.0), (62.9, -3.0), (63.2, 0), (73.2, 0), (73.6, -4.0), (79.3, -4.0), (79.9, 0), (81.2, 0), (81.5, -4.0), (84.1, -4.0), (84.6, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
s = rep(s, "[0, 60, 62, 84.6, 85.0, 90], [0, 0, -1.5, -1.5, -2.5, -2.5]", "[0, 59, 61, 84.6, 85.0, 90], [0, 0, -1.5, -1.5, -2.5, -2.5]")
for bad in ('ep76', 'out76', 'Ep76', 'Episode 76'):
    assert bad not in s, bad
open(M + 'mix77.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp76.py').read()
s = s.replace('out76', 'out77').replace('ep76_', 'ep77_')
s = s.replace('Ep76 (script unchanged from Ep75', 'Ep77 (script unchanged from Ep75')
assert 'out76' not in s and 'ep76_' not in s
open(M + 'lowtp77.py', 'w').write(s)
print('ok')
