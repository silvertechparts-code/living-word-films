"""Derive the Episode 75 audio scripts from Episode 74's (shared helpers kept; the story section rewritten for Exodus 25, the reflection re-timed to the Ep75 narration).
Writes /home/claude/music/compose75_music.py, compose75_sfx.py, mix75.py and lowtp75.py.  Run from anywhere:  python3 mk_audio75.py
Timeline (g11/tools_ep75/data75.py, cams75.py; narration words from vo/align/ep75_words.json, clip start + word offset):
0.4 the LORD told Moses (0.46-1.5) (25:1) | ask the Israelites for gifts (2.29-4.2) (25:2) | from everyone whose heart prompts them to give (4.44-6.8) |
8.2 gold (8.2), silver (8.7), bronze (9.27), colored yarns (9.96-10.8), fine linen (11.29), acacia wood (11.63-12.1), lamp oil (12.7-13.3), spices (13.39), precious stones (14.22-15.0) (25:3-7) |
16.6 let them make me a sanctuary (16.6-18.2) (25:8) | the LORD said (18.47) | that I may dwell in their midst (19.25-21.3) |
22.6 an ark of acacia wood (22.6-24.1) (25:10) | covered in gold inside and out (24.53-26.6) (25:11) | rings and poles to carry it (26.63-28.6) (25:12-15) | place the covenant inside (29.15-30.5) (25:16) |
32.2 a cover of pure gold (32.2-33.7) (25:17) | two golden cherubim facing each other (34.04-36.4) (25:18-20) | their wings spread over it (36.76-38.0) |
39.6 there I will meet you (39.6-40.5) (25:22) | the LORD said (40.64) | and from above the cover I will speak to you (41.89-44.2) |
45.6 a table of acacia overlaid with gold (45.6-48.3) (25:23-24) | keep bread on it always before me (48.75-51.1) (25:30) |
52.4 a lampstand of beaten gold (52.4-54.3) (25:31) | with six branches (54.73-55.7) (25:32) | and seven lamps (55.81-56.85) (25:37) | build it all by the pattern shown you on the mountain (57.36-60.2) (25:9, 25:40) | 62.9 reflection.
Exodus 25 is instruction only: the gold, silver and bronze, the ark, the cover and the cherubim, the table with the bread and the lampstand are shown as the film's picture of it (cinematic interpretation); the light above the cover is a shape of light only.
Narration (placed starts): a1 0.40 | a2 8.20 | b1 16.60 | b2 22.60 | c1 32.20 | c2 39.60 | d1 45.60 | d2 52.40 | h1 63.30 | h2 70.20 | h3 74.40 | h4 81.00 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep75')
from data75 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
LAMPT = [55.94, 56.04, 56.2, 56.34, 56.48, 56.62, 56.78]

# ---------------------------------------------------------------- music
s = open(M + 'compose74_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 75 (Exodus 25, the gifts, the sanctuary, the ark with its cover and cherubim, the table with the bread, the lampstand: a home among them) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD", a soft choir); a rising F-major call for the gifts, a bell for each gift (gold, silver, bronze, the yarns, the linen, the wood, the oil, the spices, the stones);
a warm hopeful F major for the sanctuary and "dwell in their midst"; a reverent D minor with a soft timpani step for the ark, golden bells for the gold, a steady step for the poles that carry it and a brass fifth at "covenant";
a bright F major for the cover and a rising choir with brass and bells for the cherubim and their wings; a luminous hush with a brass fifth at "meet" and high bells for the voice above the cover; a warm homely F with a piano figure for the table and the bread;
a rising F major for the lampstand, a bell for each branch and the climax at the seven lamps (brass, choir, timpani, seven rising bells); a luminous plateau for the pattern shown on the mountain and a rising choir into the reflection, which is re-timed to the Ep75 narration.
Outputs: out75/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out74', 'out75')
a = s.index("brs = lambda t, ns, d, g, att=.7")
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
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

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.4, 74.6, 80.8, 85.3, 90.0]))   # Ep71 reflection times -> Ep74 narration (h1 63.3, h2 70.4, h3 74.6, h4 80.8)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 81.0, 85.3, 90.0]))   # Ep71 reflection times -> Ep75 narration (h1 63.3, h2 70.2, h3 74.4, h4 81.0)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep74 narration', 're-timed to the Ep75 narration')
# the story's last words ("the mountain") end at about 60.2: the reflection score starts after them
refl = rep(refl, "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 61.0, .2)", "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.6, .2)")
refl = rep(refl, "CH = [(61.0, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)", "CH = [(60.6, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)")
s = s[:a] + story + refl + s[c:]
for bad in ('out74', 'Episode 74', 'Exodus 24', 'Ep74', '(24:'):
    assert bad not in s, bad
open(M + 'compose75_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose74_sfx.py').read()
s = s.replace('out74', 'out75')
s = rep(s, 'Episode 74 ambience', 'Episode 75 ambience')
s = rep(s, 'world74.js, main74.js, reflect74.js).', 'world75.js, main75.js, reflect75.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 25). Times follow data75.py (B) / world75.js / main75.js / reflect75.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 70.2, 74.4, 81.0, 85.3, 90.0]))   # shared reflection timings -> Ep75 narration (h1 63.3, h2 70.2, h3 74.4, h4 81.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.5, .04, 2.0)                                                                                                      # a light wind over the mountain and the camp
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
murmur_bed(2.0, 22.4, .016, 1.5)                                                                                                   # the people gathering and bringing their gifts (25:2-7)
bird_bed(6.0, 30.0, .10, .035, 5)                                                                                                  # the morning at the foot of the mountain
light_hum(39.5, 45.4, [(0, 0), (1.0, .03), (3.0, .035), (5.0, .03), (5.9, 0)], 1.0)                                                # the light above the cover (25:22), a cinematic interpretation
fire_bed(55.8, 62.0, [(0, 0), (1.0, .03), (2.0, .05), (4.0, .045), (5.5, .03), (6.2, 0)], 1.0)                                    # the seven lamps burning (25:37)
fire_bed(63.0, 81.0, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(81.0) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.2  The LORD told Moses: a low note at "LORD" 0.46, a soft swell, cloth
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.2, .012, -.1)
# 2.2 - 8.0  ask for gifts, from everyone whose heart prompts them: cloth, a breath, soft steps as the first people come
SFX.add(sfx_cloth(.9), 2.8, .012, .1); SFX.add(sfx_breath(1.4), 4.6, .010, 0)
for k_ in range(6): SFX.add(sfx_step(), 6.0 + .38 * k_, .007, -.3 + .1 * k_)
# 8.0 - 16.3  the gifts are set down on the pile: gold 8.35, silver 8.85, bronze 9.45 (metal), yarns 10.15 (cloth), linen 11.2 (cloth), acacia 11.95 (wood), oil 12.95 (a pour), spices 13.7 (a sack), stones 14.6 (stone and a sparkle), more 15.2-16.6
SFX.add(sfx_chime(), 8.35, .03, 0); SFX.add(sfx_chime(), 8.85, .028, .1); SFX.add(sfx_chime(), 9.45, .026, -.1)
SFX.add(sfx_cloth(.9), 10.15, .014, 0); SFX.add(sfx_cloth(.9), 11.2, .014, .1)
SFX.add(sfx_thump(120, .6, .5), 11.95, .02, 0); SFX.add(sfx_pour(1.2), 12.95, .012, 0); SFX.add(sfx_sack(.7, 1.0), 13.7, .012, 0)
SFX.add(sfx_stone(), 14.6, .014, 0); SFX.add(sparkle(1.0, 14), 14.7, .05, 0)
for t_ in (15.2, 15.9, 16.4): SFX.add(sfx_cloth(.9), t_, .010, 0)
for k_ in range(10): SFX.add(sfx_step(), 12.0 + .4 * k_, .006, .3 - .06 * k_)
# 16.3 - 19.2  let them make me a sanctuary: the stakes driven in (16.7-18.7), the cord drawn (18.4)
for k_ in range(10): SFX.add(sfx_thump(90, .5, .5), 16.7 + .22 * k_, .014, -.4 + .09 * k_)
SFX.add(sfx_roll(1.6), 18.4, .012, 0)
# 19.2 - 22.4  that I may dwell in their midst: the floor of pale stone laid (19.5-20.6), a swell, a chime and a sparkle at "midst" 20.71
for k_ in range(14): SFX.add(sfx_stone(), 19.5 + .08 * k_, .008 + .0003 * k_, -.5 + .08 * k_)
SFX.add(sfx_grow(2.4), 19.9, .035, 0); SFX.add(sfx_chime(), 20.71, .035, 0); SFX.add(sparkle(1.0, 20), 20.9, .05, 0); SFX.add(sfx_low(), 21.2, .02, 0)
# 22.4 - 24.8  an ark of acacia wood: the planks rise (22.7-24.2), a thump at "ark" 22.83
SFX.add(sfx_planks(1.4), 22.9, .02, 0); SFX.add(sfx_thump(60, 1.2, .8), 22.83, .02, 0); SFX.add(sfx_creak(1.0), 23.6, .008, 0)
# 24.8 - 28.8  gold inside and out, rings and poles: a shimmer at "gold" 25.05 (the gold rises), a chime at "inside" 25.7, the rings clink at 26.85-27.0 (4), the poles slide in 27.5-28.4
SFX.add(sfx_chime(), 25.05, .035, 0); SFX.add(sparkle(1.0, 25), 25.2, .05, 0); SFX.add(sfx_chime(), 25.7, .03, 0)
for k_ in range(4): SFX.add(sfx_clink(k_ % 2), 26.85 + .05 * k_, .014, -.3 + .2 * k_)
SFX.add(sfx_roll(1.4), 27.5, .016, -.1); SFX.add(sfx_roll(1.4), 27.7, .014, .1)
# 28.8 - 32.0  the covenant (two tablets) is lowered into the ark (29.3-30.5): a stone set down at 30.4, a low note at "covenant" 29.53, a glow
SFX.add(sfx_low(), 29.53, .03, 0); SFX.add(sfx_stone(), 30.4, .02, 0); SFX.add(sfx_grow(2.4), 30.0, .03, 0); SFX.add(sparkle(1.0, 30), 30.5, .05, 0)
# 32.0 - 34.0  the cover of pure gold is lowered (32.35-33.55): a long slide, a chime and a sparkle as it settles at 33.6
SFX.add(sfx_roll(1.4), 32.4, .014, 0); SFX.add(sfx_chime(), 33.6, .04, 0); SFX.add(sparkle(1.0, 33), 33.7, .06, 0)
# 34.0 - 38.4  the cherubim rise (34.1) and open their wings (35.7-37.5): a swell, a chime and a sparkle at "cherubim" 35.0, airy cloth as the wings spread
SFX.add(sfx_grow(2.4), 34.2, .04, 0); SFX.add(sfx_chime(), 35.0, .04, 0); SFX.add(sparkle(1.0, 35), 35.2, .06, 0)
SFX.add(sfx_cloth(1.2), 35.9, .016, -.2); SFX.add(sfx_cloth(1.2), 36.4, .016, .2); SFX.add(sfx_chime(), 36.92, .035, 0); SFX.add(sparkle(1.0, 37), 37.2, .05, 0)
# 38.4 - 45.4  there I will meet you: Moses kneels (cloth at 39.4), a swell before "meet", a low note at 40.07, a chime and a sparkle at "above" 42.19
SFX.add(sfx_cloth(.9), 39.4, .014, 0); SFX.add(sfx_grow(2.4), 39.6, .04, 0); SFX.add(sfx_low(), 40.07, .03, 0)
SFX.add(sfx_chime(), 42.19, .035, 0); SFX.add(sparkle(1.0, 42), 42.4, .05, 0); SFX.add(sfx_chime(), 43.32, .035, 0)
# 45.4 - 48.6  a table of acacia overlaid with gold: wood set down (45.8-47.0), a chime at "gold" 47.81
SFX.add(sfx_planks(1.2), 45.9, .016, 0); SFX.add(sfx_thump(70, 1.0, .7), 46.9, .018, 0); SFX.add(sfx_chime(), 47.81, .03, 0); SFX.add(sparkle(1.0, 47), 47.9, .05, 0)
# 48.6 - 52.2  the bread: six loaves set down from 48.95 (+.24 each)
for k_ in range(6): SFX.add(sfx_thump(100, .5, .5), 48.95 + .24 * k_, .012, -.1 + .04 * k_)
SFX.add(sfx_cloth(.9), 50.4, .010, 0)
# 52.2 - 58.2  the tent rises (52.3-53.9): cloth; a chime at "lampstand" 52.59, the stem rises, the branches open (54.35+), the seven flames are lit at 55.94-56.78 (a small flare for each)
SFX.add(sfx_cloth(1.2), 52.4, .02, -.2); SFX.add(sfx_cloth(1.2), 53.1, .018, .2); SFX.add(sfx_chime(), 52.59, .035, 0); SFX.add(sparkle(1.0, 52), 52.8, .05, 0)
for k_ in range(3): SFX.add(sfx_chime(), 54.45 + .4 * k_, .026, -.2 + .2 * k_)
SFX.add(sfx_grow(2.4), 55.2, .05, 0); SFX.add(sfx_riser(1.6), 55.3, .05, 0)
for k_, t_ in enumerate([55.94, 56.04, 56.2, 56.34, 56.48, 56.62, 56.78]): SFX.add(sparkle(1.0, 55 + k_), t_ + .05, .04, -.4 + .13 * k_)
SFX.add(sfx_thump(48, 1.6, .8), 55.94, .03, 0); SFX.add(sfx_thump(44, 1.8, .9), 56.78, .035, 0)
# 58.2 - 62.9  the pattern shown on the mountain: a chime at "pattern" 58.29, a low note and a soft chime at "mountain" 59.59, a last chime at 62.0
SFX.add(sfx_chime(), 58.29, .035, 0); SFX.add(sfx_low(), 59.59, .025, 0); SFX.add(sfx_chime(), 59.8, .035, 0); SFX.add(sparkle(1.0, 60), 60.0, .05, 0); SFX.add(sfx_chime(), 62.0, .035, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep74 narration)', '# the reflection (shared set, re-timed to the Ep75 narration)')
for bad in ('Ep74', 'out74', 'world74', 'reflect74', 'Episode 74', 'Exodus 24', '(24:'):
    assert bad not in s, bad
open(M + 'compose75_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix74.py').read()
s = rep(s, 'Episode 74 final mix', 'Episode 75 final mix')
s = s.replace('out74', 'out75').replace('out_ep74', 'out_ep75').replace('ep74_', 'ep75_').replace('(Ep74, first pass', '(Ep75, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# extra dips where the score or effects peak while the voice speaks: h3 74.4-79.1, h4 81.0-82.5, the question 85.3-87.2; the release after "mountain" (60.2) into the reflection 60.6-62.6
XM = "[(0, 0), (60.4, 0), (60.8, 1.0), (62.6, 1.0), (63.2, 0), (74.3, 0), (74.7, -3.5), (79.1, -3.5), (79.8, 0), (80.8, 0), (81.1, -4.5), (83.7, -4.5), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (60.4, 0), (60.8, -3.0), (62.6, -3.0), (63.2, 0), (74.3, 0), (74.7, -4.0), (79.1, -4.0), (79.8, 0), (80.8, 0), (81.1, -4.0), (83.7, -4.0), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep74', 'out74', 'Ep74', 'Episode 74'):
    assert bad not in s, bad
open(M + 'mix75.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp74.py').read().replace('Ep74 (script unchanged', 'Ep75 (script unchanged', 1)
s = s.replace('out74', 'out75').replace('ep74_', 'ep75_')
assert 'out74' not in s and 'ep74' not in s and 'Ep74' not in s, 'lowtp74 has Ep74-specific paths'
open(M + 'lowtp75.py', 'w').write(s)
print('ok')
