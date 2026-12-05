"""Derive the Episode 74 audio scripts from Episode 73's (shared helpers kept; the story section rewritten for Exodus 24, the reflection re-timed to the Ep74 narration).
Writes /home/claude/music/compose74_music.py, compose74_sfx.py, mix74.py and lowtp74.py.  Run from anywhere:  python3 mk_audio74.py
Timeline (g11/tools_ep74/data74.py, cams74.py; narration words from vo/align/ep74_words.json, clip start + word offset):
0.4 the LORD told Moses (0.46-1.5) (24:1) | come up with Aaron (2.05-2.9), Nadab (3.01), Abihu (3.65), and seventy elders (4.33-5.4) | worship from a distance (5.94-7.17) | only Moses comes near (7.52-9.0) |
10.1 Moses told the people the LORD's words (10.1-12.5) (24:3) | they answered (12.86-13.6) | we will do everything the LORD has said (13.87-15.4) |
16.6 Moses wrote them down (17.1-17.9) (24:4) | at dawn he built an altar (18.43-19.9) | with twelve pillars (20.02-20.95) | one for each tribe (21.28-22.4) |
23.5 he read the book of the covenant aloud (23.62-25.4) (24:7) | the people said (25.86-26.5) | we will hear and do (26.91-28.0) |
29.2 Moses sprinkled the blood (29.62-31.0) on the people (24:8) | saying (31.17) | this is the blood of the covenant (32.17-33.8) | the LORD makes with you (33.91-35.07) |
36.2 Moses, Aaron, Nadab, Abihu and the elders (36.2-38.9) saw the God of Israel (39.4-40.8) (24:9-10) | sapphire beneath his feet (40.88-42.4) | they ate and drank (42.89-44.1) (24:11) |
45.4 the LORD called Moses higher (45.46-47.15) (24:12) | for stone tablets (47.59-48.8) | he went with Joshua (49.3-50.4) (24:13) | leaving Aaron and Hur behind (50.48-52.4) (24:14) |
53.8 the cloud covered Sinai (53.86-55.2) (24:15-16) | the LORD's glory (55.73-56.7) looked like a consuming fire (57.13-58.28) (24:17) | Moses forty days and nights (58.84-61.0) (24:18) | 62.9 reflection.
No lightning, no horn, no rings: Exodus 24 has the covenant meal, the cloud and the fire (rendered as a warm cloud and a glow). The vision of God's feet on a sapphire pavement (24:10) is a cinematic interpretation scored as luminous bells and a soft hum.
Narration (placed starts): a1 0.40 | a2 10.10 | b1 16.60 | b2 23.50 | c1 29.20 | c2 36.20 | d1 45.40 | d2 53.80 | h1 63.30 | h2 70.40 | h3 74.60 | h4 80.80 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose73_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 74 (Exodus 24, the covenant sealed, the meal on the mountain, the cloud and the fire) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD", a soft choir), a rising F-major processional for the leaders called up (a soft timpani step and a lone string for each of Aaron, Nadab, Abihu, a brass fifth at "seventy"),
a Bb hush for the distance, a grave D minor with a brass fifth at "Moses" and a stroke at "near"; a pastoral F sus2 piano figure for the words told to the people, then a warm rising F major with brass and bells at "we will do everything";
a quiet piano figure for the writing, a warm F major with bells at "dawn", "twelve", "pillars", "each" and "tribe" and a stroke at "altar"; a reverent D minor for the book of the covenant and a hopeful F major with bells at "hear" and "do";
a grave Bb-minor tremolo with strokes at "sprinkled" and "blood", a D-minor swell with brass and a stroke at "covenant" that opens into F major with a choir, brass and bells at "LORD" and "you";
a rising Bb-to-F processional for the leaders who go up, the awe at "saw" and "God" (brass swell, choir, bell), luminous bells and a high choir for the sapphire, a gentle piano figure for the meal;
a D-minor rise with a brass fifth at "called" and a stroke at "tablets", a plodding pulse for the climb with Joshua, a Bb hush with lone strings for Aaron and Hur left behind,
a D-minor swell with tremolo for the cloud, the climax of brass, choir, timpani and a sub boom at "glory", "consuming" and "fire", then a hush with slow bells for "forty days and nights" and a rising choir into the reflection, which is re-timed to the Ep74 narration.
Outputs: out74/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out73', 'out74')
a = s.index('# ================================================================== 0 - 3.8  the laws go on')
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
# ================================================================== 0 - 2.0  The LORD told Moses (24:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir and a timpani stroke
pad(0.0, 2.3, ['D2', 'A2', 'D3', 'F3'], .27, att=1.0, bright=800)
drone(0.0, 2.4, FQ('D1'), .13, att=.9, rel=1.0)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.5, .06)
choir(0.7, 2.4, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(1.0, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.0 - 5.6  come up with Aaron, Nadab, Abihu and seventy elders (24:1): a rising F-major processional, a soft timpani step and a lone string for each name (2.54, 3.01, 3.65), a brass fifth at "seventy" 4.44
pad(2.0, 5.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.8, bright=1100)
drone(2.0, 5.9, FQ('F1'), .11, att=.8, rel=1.0)
for t_, nm in ((2.54, 'A4'), (3.01, 'C5'), (3.65, 'D5'), (4.44, 'F5')):
    B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .035); solo(t_, nm, 1.5, .05, att=.4, bright=1000)
brs(4.44, ['F3', 'A3', 'C4'], 2.4, .05, att=.7, rel=1.2, peak=1200)
choir(3.0, 5.8, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
# ================================================================== 5.6 - 7.4  worship from a distance (24:1): a Bb hush, a thin tremolo and a lone string at "worship" 5.94
pad(5.6, 7.7, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.6, bright=800)
drone(5.6, 7.8, FQ('Bb1'), .11, att=.6, rel=1.0)
trem_pad(5.8, 7.4, ['Db3', 'F3', 'Bb3'], .035, 6.0)
solo(5.94, 'C5', 1.6, .05, att=.5, bright=800)
# ================================================================== 7.4 - 10.0  only Moses comes near (24:2): a grave D minor, a brass fifth at "Moses" 7.83, a timpani stroke at "near" 8.75, a soft choir
pad(7.4, 10.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.6, bright=800)
drone(7.4, 10.4, FQ('D1'), .13, att=.6, rel=1.0)
brs(7.83, ['D3', 'A3'], 2.6, .055, att=.7, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 8.75, .08)
choir(8.2, 10.2, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(8.4, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 10.0 - 13.4  Moses told the people all the words of the LORD (24:3): a pastoral F sus2, a piano figure, lone strings
pad(10.0, 13.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=.9, bright=1100)
drone(10.0, 13.7, FQ('F1'), .10, att=.9, rel=1.0)
arp(10.3, 13.3, 41, 4, .05, .42)
solo(10.7, 'C5', 1.8, .05, att=.6, bright=1000); solo(11.9, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 13.4 - 16.4  we will do everything the LORD has said (24:3): a warm rising F major, a choir, brass at "we" 13.87, bells at "everything" 14.37 and "said" 15.15
pad(13.3, 16.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.7, bright=1500)
drone(13.3, 16.8, FQ('F1'), .12, att=.7, rel=1.0)
choir(13.6, 16.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.7)
brs(13.87, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1400)
bell(14.37, 'C6', .05, d=4.6); bell(15.15, 'F6', .055, d=4.6); bell(15.55, 'A6', .045, d=4.6); solo(13.9, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 16.4 - 18.3  Moses wrote them down (24:4): a quiet F sus2 piano figure, a lone string at "wrote" 17.1
pad(16.4, 18.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .24, att=.9, bright=1000)
drone(16.4, 18.7, FQ('F1'), .10, att=.9, rel=1.0)
arp(16.6, 18.3, 41, 4, .045, .40)
solo(17.1, 'A4', 1.4, .05, att=.5, bright=1000)
# ================================================================== 18.3 - 23.3  at dawn an altar with twelve pillars, one for each tribe (24:4): a warm F major, a bell at "dawn" 18.55, brass at "built" 19.11, a stroke at "altar" 19.44, bells at "twelve" 20.02 and "pillars" 20.37, a rising choir and bells at "each" 21.62 and "tribe" 21.91
pad(18.3, 23.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1400)
drone(18.3, 23.7, FQ('F1'), .12, att=.7, rel=1.0)
bell(18.55, 'C6', .05, d=4.6)
brs(19.11, ['F3', 'A3', 'C4'], 2.6, .05, att=.6, rel=1.2, peak=1300)
B['timp'].add(S.timpani(FQ('F1'), 1.8, .9), 19.44, .07)
bell(20.02, 'F6', .05, d=4.6); bell(20.37, 'A6', .05, d=4.6)
choir(21.1, 23.6, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.7)
bell(21.62, 'C7', .05, d=4.4); bell(21.91, 'F6', .055, d=4.6); solo(19.6, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 23.3 - 25.6  he read the book of the covenant aloud (24:7): a reverent D minor, a soft choir, a lone string at "book" 24.03, a soft brass fifth at "covenant" 24.51
pad(23.3, 25.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.8, bright=800)
drone(23.3, 26.0, FQ('D1'), .12, att=.8, rel=1.0)
choir(23.6, 25.8, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(24.03, 'A4', 1.8, .05, att=.5, bright=900)
brs(24.51, ['D3', 'A3'], 2.2, .045, att=.6, rel=1.0, peak=1100)
# ================================================================== 25.6 - 29.0  we will hear and do (24:7): a hopeful F major, a rising choir, brass at "we" 26.91, bells at "hear" 27.17, "do" 27.69
pad(25.6, 29.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1400)
drone(25.6, 29.3, FQ('F1'), .12, att=.6, rel=1.0)
choir(26.0, 29.1, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.6)
brs(26.91, ['F3', 'A3', 'C4'], 2.6, .055, att=.5, rel=1.2, peak=1400)
bell(27.17, 'C6', .05, d=4.6); bell(27.69, 'F6', .055, d=4.6); bell(28.0, 'A6', .05, d=4.6); solo(26.9, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 29.0 - 31.4  Moses sprinkled the blood on the people (24:8): a grave Bb minor, a tremolo, soft strokes at "sprinkled" 29.62 and "blood" 30.45
pad(29.0, 31.7, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .28, att=.5, bright=800)
drone(29.0, 31.8, FQ('Bb1'), .13, att=.5, rel=1.0)
trem_pad(29.1, 31.4, ['Db3', 'F3', 'Bb3'], .05, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), 29.62, .05); B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 30.45, .08)
solo(30.0, 'Db5', 1.4, .05, att=.4, bright=800)
# ================================================================== 31.4 - 35.4  this is the blood of the covenant the LORD makes with you (24:8): a D-minor swell, brass and a stroke at "covenant" 33.27, then F major with a choir, brass at "LORD" 33.91 and bells at "you" 34.88
pad(31.4, 33.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.6, bright=900)
drone(31.4, 33.7, FQ('D1'), .13, att=.6, rel=1.0)
choir(31.7, 33.5, ['D4', 'F4', 'A4'], .08, 'oo', att=.8)
brs(33.27, ['D3', 'A3', 'D4'], 2.6, .06, att=.5, rel=1.2, peak=1300)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 33.27, .07)
pad(33.6, 35.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(33.6, 35.8, FQ('F1'), .12, att=.6, rel=1.0)
choir(33.7, 35.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
brs(33.91, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1400)
bell(34.88, 'C6', .05, d=4.6); bell(35.15, 'F6', .045, d=4.6); solo(33.9, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 35.4 - 40.4  Moses, Aaron, Nadab, Abihu and the elders go up and see the God of Israel (24:9-10): a rising Bb-to-F processional, a timpani step and a lone string at each name (36.88, 37.31, 38.14, 38.99), the awe at "saw" 39.4: a choir, brass at "God" 39.68, a bell at "Israel" 40.16
pad(35.4, 37.7, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=.8, bright=1000)
drone(35.4, 37.8, FQ('Bb1'), .11, att=.8, rel=1.0)
pad(37.5, 40.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1400)
drone(37.5, 40.8, FQ('F1'), .12, att=.7, rel=1.0)
for t_, nm in ((36.88, 'F4'), (37.31, 'A4'), (38.14, 'C5'), (38.99, 'D5')):
    B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .03); solo(t_, nm, 1.4, .05, att=.4, bright=1000)
choir(39.0, 40.7, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
brs(39.68, ['F3', 'A3', 'C4', 'F4'], 3.2, .065, att=.6, rel=1.5, peak=1600)
bell(40.16, 'C6', .05, d=4.6)
# ================================================================== 40.4 - 43.0  sapphire beneath his feet (24:10): luminous bells at "sapphire" 40.88, "beneath" 41.49, "feet" 42.02, a high choir, a piano note
pad(40.4, 43.3, ['F2', 'C3', 'F3', 'G3', 'C4'], .28, att=.6, bright=1700)
drone(40.4, 43.4, FQ('F1'), .11, att=.6, rel=1.0)
choir(40.5, 43.2, ['A3', 'C4', 'F4', 'A4', 'C5'], .15, 'ah', att=.6)
bell(40.88, 'C6', .055, d=4.6); bell(41.49, 'F6', .055, d=4.6); bell(42.02, 'A6', .06, d=4.6); bell(42.5, 'C7', .05, d=4.4)
solo(41.0, 'C5', 2.0, .06, att=.5, bright=1400); pno(41.5, 'F5', 2.2, .05, .42)
# ================================================================== 43.0 - 45.2  they ate and drank (24:11): a warm F, a gentle piano figure, a soft choir, a bell at "drank" 43.67
pad(43.0, 45.5, ['F2', 'C3', 'F3', 'A3', 'C4'], .26, att=.8, bright=1200)
drone(43.0, 45.6, FQ('F1'), .11, att=.8, rel=1.0)
arp(43.2, 45.2, 41, 4, .045, .42)
choir(43.3, 45.3, ['F3', 'A3', 'C4'], .08, 'oo', att=.8)
bell(43.67, 'F6', .04, d=4.6)
# ================================================================== 45.2 - 48.6  the LORD called Moses higher, for the stone tablets (24:12): a D-minor rise, a brass fifth at "called" 45.85, lone strings at "higher" 46.66 and "stone" 47.59, a stroke at "tablets" 48.10
pad(45.2, 48.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.5, bright=1000)
drone(45.2, 49.0, FQ('D1'), .13, att=.5, rel=1.0)
brs(45.85, ['D3', 'A3'], 2.6, .055, att=.6, rel=1.2, peak=1200)
choir(46.0, 48.8, ['D4', 'F4', 'A4'], .09, 'oo', att=.8)
solo(46.66, 'A4', 1.8, .05, att=.5, bright=900); solo(47.59, 'D5', 1.6, .05, att=.5, bright=1000)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 48.10, .07)
# ================================================================== 48.6 - 50.4  he went up with Joshua (24:13): a plodding pulse of soft timpani steps (48.9, 49.3, 49.7, 50.1), a lone string
pad(48.6, 50.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.4, bright=1000)
drone(48.6, 50.8, FQ('D1'), .12, att=.4, rel=1.0)
for t_ in (48.9, 49.3, 49.7, 50.1): B['timp'].add(S.timpani(FQ('D1'), 1.0, .7), t_, .04)
solo(49.4, 'F5', 1.4, .05, att=.4, bright=1000)
# ================================================================== 50.4 - 53.6  leaving Aaron and Hur behind (24:14): a Bb hush, lone strings at "Aaron" 50.96 and "Hur" 51.51, a thin tremolo
pad(50.4, 53.9, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.7, bright=800)
drone(50.4, 54.0, FQ('Bb1'), .11, att=.7, rel=1.0)
solo(50.96, 'D5', 1.6, .05, att=.5, bright=800); solo(51.51, 'C5', 1.8, .05, att=.5, bright=800)
trem_pad(51.8, 53.6, ['Db3', 'F3', 'Bb3'], .03, 6.0)
# ================================================================== 53.6 - 55.6  the cloud covered the mountain (24:15-16): a D-minor swell, a tremolo, soft strokes at "cloud" 53.86 and "covered" 54.36, a brass fifth at "covered"
pad(53.6, 55.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .31, att=.5, bright=1000)
drone(53.6, 56.0, FQ('D1'), .15, att=.5, rel=1.0)
trem_pad(53.8, 55.7, ['D3', 'F3', 'A3'], .045, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 53.86, .07); B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 54.36, .06)
brs(54.36, ['D3', 'A3'], 2.4, .05, att=.6, rel=1.1, peak=1200)
# ================================================================== 55.6 - 58.3  the glory of the LORD like a consuming fire (24:17): the climax: brass at "LORD's" 55.73, a stroke at "glory" 56.11, a choir, the largest brass swell and strokes at "consuming" 57.13 and "fire" 57.71, a sub boom
pad(55.6, 58.6, ['D2', 'A2', 'D3', 'F3', 'A3', 'D4'], .33, att=.5, bright=1500)
drone(55.6, 58.7, FQ('D1'), .15, att=.5, rel=1.0)
brs(55.73, ['D3', 'A3', 'D4'], 3.0, .06, att=.5, rel=1.3, peak=1400)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 56.11, .09)
choir(56.2, 58.8, ['D4', 'F4', 'A4', 'D5'], .16, 'ah', att=.7)
brs(57.13, ['D3', 'A3', 'D4', 'F4'], 3.2, .07, att=.4, rel=1.6, peak=1800)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 57.13, .08); B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 57.71, .10)
B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 57.71, .35)
# ================================================================== 58.3 - 61.2  Moses stayed forty days and nights (24:18): a D-minor hush, a soft choir, a lone string at "Moses" 58.84, slow bells at "forty" 59.61 and "nights" 60.52
pad(58.3, 61.5, ['D2', 'A2', 'D3', 'F3', 'A3'], .26, att=.8, bright=900)
drone(58.3, 61.6, FQ('D1'), .11, att=.8, rel=1.0)
choir(58.6, 61.4, ['D4', 'F4', 'A4'], .09, 'oo', att=.9)
solo(58.84, 'A4', 2.0, .06, att=.6, bright=900)
bell(59.61, 'D6', .05, d=4.6); bell(60.52, 'A6', .055, d=4.6)
# ================================================================== 61.0 - 63.3  the release into the reflection chord: a rising choir, bells
choir(61.0, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(61.5, 'C6', .05, d=4.6); bell(62.0, 'F6', .045, d=4.6); bell(62.6, 'A6', .05, d=4.6); solo(61.3, 'C5', 1.8, .06, att=.5, bright=1200)

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep73 narration (h1 63.3, h2 70.2, h3 74.4, h4 80.6)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.4, 74.6, 80.8, 85.3, 90.0]))   # Ep71 reflection times -> Ep74 narration (h1 63.3, h2 70.4, h3 74.6, h4 80.8)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep73 narration', 're-timed to the Ep74 narration')
# the story's last words ("forty days and nights") end at 61.04: the reflection score starts after them
refl = rep(refl, "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.0, .2)", "B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 61.0, .2)")
refl = rep(refl, "CH = [(60.2, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)", "CH = [(61.0, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4)")
s = s[:a] + story + refl + s[c:]
for bad in ('out73', 'Episode 73', 'Exodus 23', 'Ep73', '(23:'):
    assert bad not in s, bad
open(M + 'compose74_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose73_sfx.py').read()
s = s.replace('out73', 'out74')
s = rep(s, 'Episode 73 ambience', 'Episode 74 ambience')
s = rep(s, 'world73.js, main73.js, reflect73.js).', 'world74.js, main74.js, reflect74.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 24). Times follow data74.py (B) / world74.js / main74.js / reflect74.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 70.4, 74.6, 80.8, 85.3, 90.0]))   # shared reflection timings -> Ep74 narration (h1 63.3, h2 70.4, h3 74.6, h4 80.8)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.5, .04, 2.0)                                                                                                      # a light dawn wind over the mountain and the camp
wind_bed(53.6, 61.5, .05, 1.5)                                                                                                     # the wind rises as the cloud covers the mountain (24:15-16)
bird_bed(0.0, 3.0, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
murmur_bed(2.0, 16.4, .018, 1.5)                                                                                                   # the people gathered below the mountain (24:1-3)
bird_bed(17.8, 30.0, .10, .035, 5)                                                                                                 # the morning at the altar
murmur_bed(16.4, 35.4, .014, 1.5)                                                                                                  # the people at the altar and the sprinkling
murmur_bed(43.0, 53.6, .012, 1.5)                                                                                                  # the camp left behind as Moses goes up
light_hum(40.3, 45.2, [(0, 0), (1.0, .03), (3.0, .035), (4.2, .03), (4.9, 0)], 1.0)                                                # the vision on the sapphire pavement (24:10-11), a cinematic interpretation
fire_bed(56.0, 61.0, [(0, 0), (1.0, .03), (2.3, .05), (3.4, .045), (4.6, .03), (5.0, 0)], 1.0)                                    # the glory of the LORD like a consuming fire (24:17)
fire_bed(63.0, 80.8, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(80.8) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.0  The LORD told Moses: a low note at "LORD" 0.46, a soft swell, cloth
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.0, .012, -.1)
# 2.0 - 5.6  come up with Aaron, Nadab, Abihu and the seventy elders: the leaders' steps and cloth
for k_ in range(8): SFX.add(sfx_step(), 2.4 + .4 * k_, .008, -.4 + .1 * k_)
SFX.add(sfx_cloth(.9), 3.0, .014, .1); SFX.add(sfx_cloth(.9), 4.5, .012, -.1)
# 5.6 - 7.4  worship from a distance: cloth as they bow, a held breath
SFX.add(sfx_cloth(1.2), 6.0, .016, 0); SFX.add(sfx_breath(1.4), 6.5, .010, 0)
# 7.4 - 10.0  only Moses comes near: a low note at "Moses" 7.83, his steps, a thump at "near" 8.75
SFX.add(sfx_low(), 7.83, .03, 0)
for k_ in range(5): SFX.add(sfx_step(), 7.7 + .42 * k_, .008, .2 - .08 * k_)
SFX.add(sfx_thump(52, 1.4, .8), 8.75, .026, 0); SFX.add(sfx_cloth(.9), 9.3, .012, 0)
# 10.0 - 13.4  Moses told the people the words: cloth
SFX.add(sfx_cloth(.9), 10.3, .014, 0); SFX.add(sfx_cloth(.9), 11.6, .012, .1)
# 13.4 - 16.4  we will do everything: the people answer (crowd voices 13.9-15.5), a swell at "we" 13.87, a chime and a sparkle at "said" 15.15
crowd_shout(13.9, 15.5, .014, 4); SFX.add(sfx_grow(2.4), 13.87, .035, 0); SFX.add(sfx_chime(), 15.15, .04, 0); SFX.add(sparkle(1.0, 15), 15.3, .05, 0)
# 16.4 - 18.3  Moses wrote them down: cloth and a held breath
SFX.add(sfx_cloth(.9), 17.0, .014, 0); SFX.add(sfx_breath(1.4), 17.6, .010, 0)
# 18.3 - 23.3  at dawn he built an altar with twelve pillars: a chime and a sparkle at "dawn" 18.55, the heavy stone rolled and set down at 19.2-19.44, twelve stones set down from 20.02, a chime at "tribe" 21.91
SFX.add(sfx_chime(), 18.55, .03, 0); SFX.add(sparkle(1.0, 18), 18.7, .04, 0)
SFX.add(sfx_roll(1.6), 18.2, .02, -.1); SFX.add(sfx_stone(), 19.44, .022, 0); SFX.add(sfx_thump(48, 1.6, .8), 19.45, .026, 0)
for k_ in range(12): SFX.add(sfx_stone(), 20.02 + .1 * k_, .008 + .0004 * k_, -.6 + .11 * k_)
SFX.add(sfx_chime(), 21.91, .035, 0); SFX.add(sparkle(1.0, 21), 22.1, .05, 0); SFX.add(sfx_cloth(.9), 22.7, .012, 0)
# 23.3 - 25.6  he read the book of the covenant aloud: the scroll opened (cloth), a low note at "covenant" 24.51
SFX.add(sfx_cloth(1.2), 23.5, .02, 0); SFX.add(sfx_low(), 24.51, .03, 0); SFX.add(sfx_breath(1.4), 25.0, .010, 0)
# 25.6 - 29.0  we will hear and do: the people answer (crowd voices 26.9-28.0), a swell, a chime and a sparkle at "do" 27.69
crowd_shout(26.9, 28.0, .014, 6); SFX.add(sfx_grow(2.4), 26.91, .035, 0); SFX.add(sfx_chime(), 27.69, .04, 0); SFX.add(sparkle(1.0, 27), 27.9, .05, 0)
# 29.0 - 31.4  Moses sprinkled the blood: the bowl (29.3), a spray of drops from 29.62, a low note and a thump at "blood" 30.45
SFX.add(sfx_bowl_red(1.0), 29.3, .02, 0)
for k_ in range(8): SFX.add(sfx_drip(.5), 29.62 + .12 * k_, .012, -.4 + .1 * k_)
SFX.add(sfx_low(), 30.45, .035, 0); SFX.add(sfx_thump(48, 1.6, .8), 30.46, .03, 0); SFX.add(sfx_cloth(.9), 30.9, .012, 0)
# 31.4 - 35.4  the blood of the covenant: a swell at 32.2, a low note at "covenant" 33.27, a chime and a sparkle at "LORD" 33.91, a chime at "you" 34.88
SFX.add(sfx_grow(2.4), 32.2, .035, 0); SFX.add(sfx_low(), 33.27, .035, 0); SFX.add(sfx_chime(), 33.91, .04, 0); SFX.add(sparkle(1.0, 33), 34.1, .05, 0); SFX.add(sfx_chime(), 34.88, .035, 0)
# 35.4 - 40.4  the leaders go up: steps and cloth, a swell before "saw" 39.0, a chime and a sparkle at "God" 39.68
for k_ in range(8): SFX.add(sfx_step(), 36.0 + .42 * k_, .008, -.3 + .08 * k_)
SFX.add(sfx_cloth(.9), 37.0, .014, 0); SFX.add(sfx_grow(2.4), 39.0, .05, 0); SFX.add(sfx_chime(), 39.68, .05, 0); SFX.add(sparkle(1.0, 39), 39.9, .07, 0)
# 40.4 - 43.0  sapphire beneath his feet: chimes at "sapphire" 40.88, "beneath" 41.49, "feet" 42.02 and a sparkle
SFX.add(sfx_chime(), 40.88, .04, 0); SFX.add(sfx_chime(), 41.49, .035, 0); SFX.add(sfx_chime(), 42.02, .04, 0); SFX.add(sparkle(1.0, 41), 41.6, .06, 0)
# 43.0 - 45.2  they ate and drank: a spoon at "ate" 43.17, water poured at "drank" 43.67, cloth
SFX.add(sfx_spoon(0), 43.17, .012, .2); SFX.add(sfx_pour(1.4), 43.67, .014, -.2); SFX.add(sfx_spoon(1), 44.3, .010, .1); SFX.add(sfx_cloth(.9), 44.7, .010, 0)
# 45.2 - 48.6  the LORD called Moses higher: a low note at "called" 45.85, a swell at 46.2, a stone set down and a low note at "tablets" 48.10
SFX.add(sfx_low(), 45.85, .035, 0); SFX.add(sfx_grow(2.4), 46.2, .035, 0); SFX.add(sfx_stone(), 48.10, .02, 0); SFX.add(sfx_low(), 48.10, .03, 0)
# 48.6 - 50.4  he went up with Joshua: their steps and cloth
for k_ in range(8): SFX.add(sfx_step(), 49.0 + .18 * k_, .008, .3 - .08 * k_)
SFX.add(sfx_cloth(.9), 49.6, .012, 0)
# 50.4 - 53.6  leaving Aaron and Hur behind: a low note at "behind" 51.78, a soft heartbeat, a held breath
SFX.add(sfx_low(), 51.78, .03, 0); SFX.add(sfx_heartbeat(2.0), 52.2, .010, 0); SFX.add(sfx_breath(1.4), 52.8, .010, 0)
# 53.6 - 58.3  the cloud and the fire: a low note and a rumble at "cloud" 53.86, a riser into "consuming" 57.13, a rumble and a thump at "fire" 57.71
SFX.add(sfx_low(), 53.86, .035, 0); SFX.add(sfx_rumble(3.0), 53.9, .04, 0); SFX.add(sfx_grow(2.4), 55.0, .05, 0); SFX.add(sfx_riser(1.6), 55.9, .06, 0)
SFX.add(sfx_thump(48, 1.6, .8), 57.13, .03, 0); SFX.add(sfx_rumble(3.0), 57.71, .05, 0); SFX.add(sfx_thump(44, 1.8, .9), 57.72, .035, 0)
# 58.3 - 62.9  Moses stayed forty days and nights: chimes at "forty" 59.61 and "nights" 60.52, a last at 62.0
SFX.add(sfx_chime(), 59.61, .035, 0); SFX.add(sfx_chime(), 60.52, .04, 0); SFX.add(sparkle(1.0, 60), 60.7, .05, 0); SFX.add(sfx_chime(), 62.0, .035, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep73 narration)', '# the reflection (shared set, re-timed to the Ep74 narration)')
for bad in ('Ep73', 'out73', 'world73', 'reflect73', 'Episode 73', 'Exodus 23', '(23:'):
    assert bad not in s, bad
open(M + 'compose74_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix73.py').read()
s = rep(s, 'Episode 73 final mix', 'Episode 74 final mix')
s = s.replace('out73', 'out74').replace('out_ep73', 'out_ep74').replace('ep73_', 'ep74_').replace('(Ep73, first pass', '(Ep74, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# extra dips where the score or effects peak while the voice speaks: h3 74.6-79.12, h4 80.8-83.12, the question 85.3-87.02; the release after "nights" (61.04) into the reflection 61.5-62.6
XM = "[(0, 0), (61.1, 0), (61.5, 1.0), (62.6, 1.0), (63.2, 0), (74.5, 0), (74.9, -3.5), (78.9, -3.5), (79.6, 0), (80.6, 0), (80.9, -4.5), (83.7, -4.5), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (61.1, 0), (61.5, -3.0), (62.6, -3.0), (63.2, 0), (74.5, 0), (74.9, -4.0), (78.9, -4.0), (79.6, 0), (80.6, 0), (80.9, -4.0), (83.7, -4.0), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep73', 'out73', 'Ep73', 'Episode 73'):
    assert bad not in s, bad
open(M + 'mix74.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp73.py').read().replace('Ep73 (script unchanged', 'Ep74 (script unchanged', 1)
s = s.replace('out73', 'out74').replace('ep73_', 'ep74_')
assert 'out73' not in s and 'ep73' not in s and 'Ep73' not in s, 'lowtp73 has Ep73-specific paths'
open(M + 'lowtp74.py', 'w').write(s)
print('ok')
