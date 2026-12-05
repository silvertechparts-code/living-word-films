"""Derive the Episode 73 audio scripts from Episode 72's (shared helpers kept; the story section rewritten, the reflection re-timed to the Ep73 narration).
Writes /home/claude/music/compose73_music.py, compose73_sfx.py, mix73.py and lowtp73.py.  Run from anywhere:  python3 mk_audio73.py
Timeline (g11/tools_ep73/data73.py, cams73.py; narration words from vo/align/ep73_words.json, clip start + word offset):
0.4 the laws go on (0.4-1.5) | do not repeat a false report (1.95-3.1) | do not follow the crowd (3.7-4.9) in doing wrong (5.3-6.1) (23:1-2) |
8.2 do not twist justice (8.2-9.0) against the poor (9.5-9.95) in court (10.4) (23:6) | never take a bribe (11.4-12.55) (23:8) |
14.6 your enemy's ox or donkey wandering (15.0-17.6) (23:4) | bring it back (17.9-18.5) | if it has collapsed under its load (19.2-20.9) (23:5) | help lift it (21.06-21.79) |
23.9 you shall not oppress a foreigner (24.2-25.4) (23:9) | you know what it is to be one (25.9-27.3) | for you were foreigners in Egypt (27.5-29.34) |
31.5 sow and harvest for six years (31.5-33.4) (23:10) | in the seventh (33.9-34.6) let the land lie fallow (34.85-36.2) (23:11) | so the poor may eat from it (36.44-37.79) |
40.0 work six days (40.0-40.8) and rest on the seventh (41.12-42.07) (23:12) | so that animals (42.93) servants (43.74) and foreigners (44.41) may be refreshed (45.03-45.97) |
48.2 three times a year (48.2-49.2) keep a pilgrim feast (49.5-50.54) (23:14-15) | unleavened bread (50.96) the harvest (52.19) the ingathering (53.05-53.65) (23:15-16) |
55.8 the LORD said (55.8-56.58) I am sending an angel before you (57.0-58.9) (23:20) | to guard you on the way (59.01-60.19) | listen to him (60.64-61.35) | 62.9 reflection.
No lightning, no horn, no rings: the chapter is quiet law-giving. The shaft of light for the angel (23:20) is a cinematic interpretation (Scripture gives no light), scored as a warm swell.
Narration (placed starts): a1 0.40 | a2 8.20 | b1 14.60 | b2 23.90 | c1 31.50 | c2 40.00 | d1 48.20 | d2 55.80 | h1 63.30 | h2 70.20 | h3 74.40 | h4 80.60 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose72_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 73 (Exodus 23, justice, kindness to an enemy, rest and an angel on the way) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn for the laws that go on (a low brass fifth at "laws", a soft choir) with a thin tremolo at "false report"; a plodding Bb pulse for the crowd with timpani steps and a stroke at "wrong";
a grave D minor with a brass fifth at "justice" for the court, a tense Bb-minor tremolo with strokes at "never" and "bribe"; a pastoral F sus2 with a piano figure for the enemy's wandering ox, a warm F with a bell at "back";
a Bb hush with a stroke at "collapsed", then the lift into F major with a choir, brass and bells at "lift"; the pad turns tender for the foreigner (Bb, then a lone D-minor string), F sus with a choir and a bell at "Egypt";
a pastoral F sus2 piano figure for sowing, a hush for the fallow year, a rising F major with brass and bells at "eat"; a gentle piano figure for work and rest and bells at "animals, servants, foreigners, refreshed";
a rising D minor processional with soft timpani and a brass fifth at "pilgrim", a bright F with bells for the feasts; a D-minor hush for "the LORD said", the lift into F major with brass and bells at "angel", the largest swell at "guard you on the way",
and a rising choir at "listen to him" into the reflection, which is re-timed to the Ep73 narration.
Outputs: out73/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out72', 'out73')
a = s.index('# ================================================================== 0 - 4.4  At Sinai')
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
story = r'''# ================================================================== 0 - 3.8  the laws go on (hall) and do not repeat a false report (23:1): a quiet D-minor dawn, a low brass fifth at "laws" 0.5, a soft choir, a thin tremolo and a soft stroke at "false report" 2.69
pad(0.0, 4.1, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 4.2, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.8, rel=1.2, peak=1100), 0.5, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(0.7, 3.8, ['D4', 'F4', 'A4'], .08, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.6, .06)
solo(1.4, 'A4', 1.8, .06, att=.6, bright=900)
trem_pad(2.3, 3.9, ['F3', 'A3', 'D4'], .035, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), 2.69, .05)
# ================================================================== 3.8 - 7.6  do not follow the crowd in doing wrong (23:2): a plodding Bb pulse, timpani steps, a lone string, a stroke at "wrong" 5.79
pad(3.8, 8.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.8, bright=800)
drone(3.8, 8.1, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (4.2, 4.9, 5.6, 6.3, 7.0): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .04)
solo(5.0, 'D5', 1.8, .06, att=.6, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 5.79, .07)
trem_pad(5.3, 7.4, ['Db3', 'F3', 'Bb3'], .035, 6.0)
# ================================================================== 7.6 - 10.9  do not twist justice against the poor in court (23:6): a grave D minor, a brass fifth and a stroke at "justice" 8.97, a soft choir
pad(7.6, 11.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.7, bright=800)
drone(7.6, 11.3, FQ('D1'), .13, att=.7, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.7, rel=1.2, peak=1100), 8.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 8.97, .08)
choir(9.0, 11.0, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(9.4, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 10.9 - 14.0  never take a bribe (23:8): a tense Bb minor, a tremolo, strokes at "never" 11.4 and "bribe" 11.98, a brass swell at "take" 11.65
pad(10.9, 14.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.4, bright=900)
drone(10.9, 14.4, FQ('Bb1'), .13, att=.4, rel=1.0)
trem_pad(11.0, 13.9, ['Db3', 'F3', 'Bb3'], .05, 6.5)
for t_ in (11.4, 11.98): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), t_, .07)
for m_ in ('Bb2', 'F3'): B['brass'].add(horn(M(m_), 2.4, att=.9, rel=1.0, peak=1200), 11.65, .045, pan=-.2 + .1 * (nn(m_) % 4))
solo(12.6, 'F5', 1.2, .05, att=.4, bright=900)
# ================================================================== 14.0 - 17.4  your enemy's ox or donkey wandering (23:4): a pastoral F sus2, a piano figure, lone strings
pad(14.0, 17.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(14.0, 17.8, FQ('F1'), .10, att=1.0, rel=1.0)
arp(14.4, 17.3, 41, 4, .05, .42)
solo(15.0, 'C5', 1.8, .05, att=.6, bright=1000); solo(16.2, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 17.4 - 19.3  bring it back (23:4): the pad moves to a warm F major, a soft choir, a bell at "back" 18.25
pad(17.4, 19.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.6, bright=1300)
drone(17.4, 19.7, FQ('F1'), .12, att=.6, rel=1.0)
choir(17.7, 19.5, ['F3', 'A3', 'C4', 'F4'], .11, 'ah', att=.6)
bell(18.25, 'C6', .05, d=4.6); bell(18.6, 'F6', .045, d=4.6); solo(17.9, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 19.3 - 21.0  if it has collapsed under its load (23:5): a Bb sus hush, a stroke at "collapsed" 19.51, a thin tremolo, a lone string
pad(19.3, 21.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.5, bright=800)
drone(19.3, 21.4, FQ('Bb1'), .11, att=.5, rel=.8)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 19.51, .07)
trem_pad(19.6, 21.1, ['Db3', 'F3', 'Bb3'], .035, 6.0)
solo(20.0, 'Db5', 1.4, .05, att=.4, bright=800)
# ================================================================== 21.0 - 23.6  help lift it (23:5): the lift into F major, a rising choir, brass at "lift" 21.4, bells
pad(21.0, 24.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
drone(21.0, 24.1, FQ('F1'), .12, att=.5, rel=1.0)
choir(21.1, 23.9, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.8, att=.7, rel=1.3, peak=1400), 21.4, .055, pan=-.2 + .1 * (nn(m_) % 4))
bell(21.55, 'C6', .05, d=4.6); bell(22.1, 'F6', .055, d=4.6); bell(22.7, 'A6', .05, d=4.6); solo(21.3, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 23.6 - 27.0  you shall not oppress a foreigner; you know what it is to be one (23:9): a tender Bb, then a lone D minor, lone strings
pad(23.6, 26.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .25, att=1.0, bright=900)
drone(23.6, 26.3, FQ('Bb1'), .11, att=1.0, rel=1.0)
solo(24.5, 'F5', 1.6, .05, att=.5, bright=900)
pad(25.8, 27.6, ['D2', 'A2', 'D3', 'F3'], .25, att=.8, bright=700)
drone(25.8, 27.7, FQ('D1'), .11, att=.8, rel=1.0)
solo(26.1, 'A4', 1.8, .06, att=.6, bright=800)
# ================================================================== 27.0 - 31.2  for you were foreigners in Egypt (23:9): a warmer F sus, a soft choir, a bell at "Egypt" 28.73
pad(27.4, 31.5, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1100)
drone(27.4, 31.6, FQ('F1'), .10, att=1.0, rel=1.0)
choir(27.8, 31.3, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(28.73, 'C6', .045, d=4.6); solo(29.6, 'C5', 1.8, .05, att=.5, bright=1000)
# ================================================================== 31.2 - 33.9  sow and harvest for six years (23:10): a pastoral F sus2, a piano figure, a lone string
pad(31.2, 34.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(31.2, 34.3, FQ('F1'), .10, att=1.0, rel=1.0)
arp(31.5, 33.9, 41, 4, .05, .42)
solo(32.3, 'A4', 1.8, .05, att=.5, bright=1000)
# ================================================================== 33.9 - 36.5  the seventh year, let the land lie fallow (23:11): a held Bb sus hush, lone strings
pad(33.9, 36.8, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(33.9, 36.9, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(34.5, 'C5', 1.8, .05, att=.5, bright=800); solo(35.5, 'Db5', 1.6, .05, att=.5, bright=800)
# ================================================================== 36.5 - 39.8  so the poor may eat from it (23:11): the pad lifts to a warm F major, a rising choir, brass at "poor" 36.9, bells at "eat" 37.27
pad(36.5, 40.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(36.5, 40.2, FQ('F1'), .12, att=.6, rel=1.0)
choir(36.8, 40.0, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1400), 36.9, .055, pan=-.2 + .1 * (nn(m_) % 4))
bell(37.27, 'C6', .055, d=4.6); bell(37.9, 'F6', .06, d=4.6); bell(38.6, 'A6', .05, d=4.6); solo(36.9, 'C5', 2.0, .06, att=.5, bright=1300)
# ================================================================== 39.8 - 42.4  work six days, rest on the seventh (23:12): a gentle F sus2, a piano figure, a soft choir and a bell at "seventh" 41.64
pad(39.8, 42.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=.9, bright=1200)
drone(39.8, 42.8, FQ('F1'), .10, att=.9, rel=1.0)
arp(40.0, 42.4, 41, 4, .05, .42)
choir(41.1, 42.7, ['F3', 'A3', 'C4'], .08, 'oo', att=.6)
bell(41.64, 'F6', .045, d=4.6)
# ================================================================== 42.4 - 46.3  so that animals, servants and foreigners may be refreshed (23:12): a warm F, a soft choir, a bell for each: animals 42.93, servants 43.74, foreigners 44.41, refreshed 45.31
pad(42.4, 46.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=1.0, bright=1300)
drone(42.4, 46.7, FQ('F1'), .11, att=1.0, rel=1.0)
choir(42.8, 46.5, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(42.93, 'C6', .045, d=4.6); bell(43.74, 'F6', .045, d=4.6); bell(44.41, 'A6', .045, d=4.6); bell(45.31, 'C7', .05, d=4.4)
solo(43.3, 'C5', 1.8, .05, att=.5, bright=1100)
# ================================================================== 46.3 - 50.9  three times a year keep a pilgrim feast (23:14-17): a rising D minor processional, soft timpani steps, a brass fifth at "pilgrim" 49.5
pad(46.3, 51.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=1.0, bright=1000)
drone(46.3, 51.3, FQ('D1'), .12, att=1.0, rel=1.0)
for t_ in (46.9, 47.6, 48.3, 49.0, 49.7, 50.4): B['timp'].add(S.timpani(FQ('D1'), 1.0, .7), t_, .035)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1100), 49.5, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(48.2, 51.0, ['D4', 'F4', 'A4'], .09, 'oo', att=.8)
solo(47.5, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 50.9 - 55.4  unleavened bread, the harvest, the ingathering (23:15-16): a bright F, a rising choir, bells at 50.96, 52.19, 53.05, 53.65
pad(50.9, 55.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.7, bright=1500)
drone(50.9, 55.9, FQ('F1'), .12, att=.7, rel=1.0)
choir(51.4, 55.6, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.8)
bell(50.96, 'C6', .05, d=4.6); bell(52.19, 'F6', .055, d=4.6); bell(53.05, 'A6', .055, d=4.6); bell(53.65, 'C7', .05, d=4.4)
solo(51.4, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 55.4 - 57.4  the LORD said (23:20): a D-minor hush, a thin tremolo, a stroke at "LORD" 55.86, a brass fifth at "said" 56.1
pad(55.4, 57.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.5, bright=900)
drone(55.4, 57.8, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(55.6, 57.3, ['D3', 'F3', 'A3'], .04, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 55.86, .06)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.2, att=.6, rel=1.0, peak=1100), 56.1, .05, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 57.4 - 60.4  I am sending an angel before you, to guard you on the way (23:20): the shaft of light: F major at 57.4, a rising choir, brass at "angel" 57.74, the largest swell at "guard" 59.01, bells
pad(57.4, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.5, bright=1600)
drone(57.4, 61.1, FQ('F1'), .12, att=.5, rel=1.0)
choir(57.5, 61.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 57.74, .06, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1600), 59.01, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(57.74, 'C6', .06, d=4.6); bell(58.23, 'F6', .07, d=4.6); bell(58.9, 'A6', .06, d=4.6); bell(59.5, 'C7', .05, d=4.4)
solo(57.8, 'C5', 2.0, .07, att=.6, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)
# ================================================================== 60.4 - 63.3  listen to him (23:21), the release into the reflection chord: a rising choir, bells
choir(60.4, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(60.64, 'C6', .05, d=4.6); bell(60.9, 'F6', .045, d=4.6); bell(61.8, 'A6', .05, d=4.6); solo(60.7, 'C5', 1.8, .06, att=.5, bright=1200)

'''
refl = s[b:c]
RWold = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 69.6, 73.5, 81.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep72 narration (h1 63.3, h2 69.6, h3 73.5, h4 81.6)"
RWnew = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.2, 74.4, 80.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep73 narration (h1 63.3, h2 70.2, h3 74.4, h4 80.6)"
refl = rep(refl, RWold, RWnew)
refl = refl.replace('re-timed to the Ep72 narration', 're-timed to the Ep73 narration')
s = s[:a] + story + refl + s[c:]
for bad in ('out72', 'Episode 72', 'Exodus 22', 'Ep72', '(22:'):
    assert bad not in s, bad
open(M + 'compose73_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose72_sfx.py').read()
s = s.replace('out72', 'out73')
s = rep(s, 'Episode 72 ambience', 'Episode 73 ambience')
s = rep(s, 'world72.js, main72.js, reflect72.js).', 'world73.js, main73.js, reflect73.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 23). Times follow data73.py (B) / world73.js / main73.js / reflect73.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 70.2, 74.4, 80.6, 85.3, 90.0]))   # shared reflection timings -> Ep73 narration (h1 63.3, h2 70.2, h3 74.4, h4 80.6)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.5, .04, 2.0)                                                                                                      # a light morning-to-evening wind over the camp and the fields
murmur_bed(0.0, 7.8, .028, 1.2)                                                                                                    # the people gathered, the whisper of the report, the crowd (23:1-2)
murmur_bed(7.6, 23.6, .015, 1.5)                                                                                                   # the court, the lane of houses
murmur_bed(23.6, 31.4, .018, 1.5)                                                                                                  # the camp, the foreigner
bird_bed(31.2, 46.3, .10, .035, 5)                                                                                                 # the fields, the fallow year, the day of rest
murmur_bed(46.3, 55.4, .02, 1.5)                                                                                                   # the pilgrims and the feasts
light_hum(55.8, 63.0, [(0, 0), (1.6, .03), (2.8, .035), (5.6, .04), (7.2, 0)], 1.0)                                                # the shaft of light for the angel (23:20)
fire_bed(63.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(80.6) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 1.9  the laws go on: a low breath, cloth, the people walking, a soft swell at "laws" 0.5
SFX.add(sfx_low(), 0.4, .03, 0); SFX.add(sfx_cloth(.9), 0.9, .014, -.1); SFX.add(sfx_grow(2.4), 0.5, .035, 0)
for k_ in range(5): SFX.add(sfx_step(), 0.6 + .3 * k_, .008, -.4 + .1 * k_)
# 1.9 - 3.8  a false report (23:1): a whisper of cloth, a held breath, a low note at "false" 2.69
SFX.add(sfx_cloth(.9), 2.1, .014, .1); SFX.add(sfx_breath(1.4), 2.4, .010, 0); SFX.add(sfx_low(), 2.69, .03, 0)
# 3.8 - 7.6  the crowd (23:2): a crowd shout bed, steps of many people, a low note at "wrong" 5.79
crowd_shout(4.2, 7.0, .018, 3)
for k_ in range(12): SFX.add(sfx_step(), 4.0 + .26 * k_, .008, -.5 + .09 * k_)
SFX.add(sfx_low(), 5.79, .03, 0); SFX.add(sfx_thump(48, 1.6, .8), 5.8, .028, 0); SFX.add(sfx_cloth(.9), 6.6, .012, .1)
# 7.6 - 10.9  the court (23:6): a clay jar and a stone set down at 9.0, cloth, a low note at "justice" 8.97
SFX.add(sfx_stone(), 8.97, .02, -.2); SFX.add(sfx_low(), 8.97, .03, 0); SFX.add(sfx_cloth(.9), 9.8, .014, 0); SFX.add(sfx_breath(1.4), 10.2, .010, 0)
# 10.9 - 14.0  a bribe (23:8): a few coins pressed in a hand at 11.98, a low note and a held breath, a swell at "never" 11.4
SFX.add(sfx_grow(2.2), 11.3, .035, 0); SFX.add(sfx_low(), 11.4, .03, 0)
for k_ in range(4): SFX.add(sfx_clink(k_ % 3), 11.98 + .13 * k_, .012, -.2 + .1 * k_)
SFX.add(sfx_cloth(.9), 12.9, .012, 0); SFX.add(sfx_breath(1.4), 13.2, .010, 0)
# 14.0 - 17.4  the wandering ox and donkey (23:4): a few bleats and soft hooves
SFX.add(sfx_bleat(), 15.1, .035, -.3); SFX.add(sfx_bleat(), 16.1, .03, .3); SFX.add(sfx_bleat(), 17.0, .025, 0)
for k_ in range(8): SFX.add(hoof(k_), 15.3 + .32 * k_, .02, -.3 + .1 * k_)
# 17.4 - 19.3  bring it back (23:4): steps, a soft chime and a sparkle at "back" 18.25
for k_ in range(5): SFX.add(sfx_step(), 17.5 + .34 * k_, .008, -.2 + .1 * k_)
SFX.add(sfx_chime(), 18.25, .035, 0); SFX.add(sparkle(1.0, 18), 18.4, .05, 0)
# 19.3 - 23.6  the collapsed load (23:5): a low note at "collapsed" 19.51, the sacks falling at 19.7, a held breath, the lift at 21.0-21.8, a chime at "lift" 21.55
SFX.add(sfx_low(), 19.51, .035, 0); SFX.add(sfx_sack(.7, 1.0), 19.7, .02, -.1); SFX.add(sfx_thump(52, 1.4, .8), 19.72, .026, 0); SFX.add(sfx_breath(1.4), 20.4, .010, 0)
SFX.add(sfx_cloth(1.2), 21.0, .026, 0); SFX.add(sfx_grow(2.2), 21.1, .035, 0); SFX.add(sfx_sack(.7, 1.0), 21.5, .016, .1)
SFX.add(sfx_chime(), 21.55, .04, 0); SFX.add(sparkle(1.0, 21), 21.7, .05, 0); SFX.add(sfx_cloth(.9), 22.6, .012, 0)
# 23.6 - 27.0  the foreigner (23:9): a swell, a low note, cloth, slow steps
SFX.add(sfx_grow(2.4), 23.8, .03, 0); SFX.add(sfx_low(), 25.9, .03, 0); SFX.add(sfx_cloth(.9), 26.4, .014, 0)
for k_ in range(6): SFX.add(sfx_step(), 24.6 + .4 * k_, .007, .2 - .1 * k_)
# 27.0 - 31.2  you were foreigners in Egypt (23:9): cloth, steps of the man with the bundle, a soft chime at "Egypt" 28.73
SFX.add(sfx_cloth(.9), 27.5, .014, 0)
for k_ in range(5): SFX.add(sfx_step(), 28.0 + .38 * k_, .007, -.3 + .1 * k_)
SFX.add(sfx_chime(), 28.73, .03, 0); SFX.add(sfx_cloth(.9), 30.0, .012, .1)
# 31.2 - 33.9  sow and harvest (23:10): seed pattering, steps, cloth
seed_patter(31.6, 33.6, .03, 14)
for k_ in range(4): SFX.add(sfx_step(), 32.0 + .4 * k_, .007, .2 - .1 * k_)
SFX.add(sfx_cloth(.9), 33.0, .012, 0)
# 33.9 - 36.5  the fallow year (23:11): a low note, a held breath, a soft heartbeat
SFX.add(sfx_low(), 34.6, .03, 0); SFX.add(sfx_breath(1.4), 35.2, .010, 0); SFX.add(sfx_heartbeat(2.0), 35.5, .010, 0)
# 36.5 - 39.8  the poor may eat (23:11): a swell, a chime and a sparkle at "eat" 37.27, steps, cloth
SFX.add(sfx_grow(2.4), 36.6, .035, 0); SFX.add(sfx_chime(), 37.27, .04, 0); SFX.add(sparkle(1.0, 37), 37.5, .05, 0)
for k_ in range(4): SFX.add(sfx_step(), 38.2 + .36 * k_, .007, -.2 + .1 * k_)
SFX.add(sfx_cloth(.9), 39.2, .012, 0)
# 39.8 - 42.4  six days of work, rest on the seventh (23:12): the work sounds (a spade, earth), then a chime at "seventh" 41.64
SFX.add(sfx_spade(), 40.2, .014, -.2); SFX.add(sfx_earth(1.0), 40.5, .012, .1); SFX.add(sfx_spade(), 40.9, .014, 0); SFX.add(sfx_cloth(.9), 41.2, .012, 0); SFX.add(sfx_chime(), 41.64, .035, 0)
# 42.4 - 46.3  animals, servants and foreigners are refreshed (23:12): a bleat at "animals" 42.93, a soft chime at "refreshed" 45.31, a breath of rest
SFX.add(sfx_bleat(), 43.0, .03, -.3); SFX.add(sfx_breath(1.4), 44.5, .010, 0); SFX.add(sfx_chime(), 45.31, .035, 0); SFX.add(sparkle(1.0, 45), 45.5, .04, 0)
# 46.3 - 50.9  the pilgrims (23:14-15): steps of the pilgrims, a tambourine pattern as they go up, cloth
for k_ in range(10): SFX.add(sfx_step(), 46.7 + .42 * k_, .008, -.4 + .09 * k_)
SFX.add(sfx_cloth(.9), 48.0, .014, 0); SFX.add(sfx_cloth(.9), 50.0, .012, .1)
tamb_pattern(48.8, 50.9, .02, 72.0, 7)
# 50.9 - 55.4  the feasts (23:15-16): chimes at "unleavened" 50.96, "harvest" 52.19 and "ingathering" 53.05, a pot and a spoon, laughter of a crowd
SFX.add(sfx_chime(), 50.96, .03, 0); SFX.add(sfx_chime(), 52.19, .035, 0); SFX.add(sfx_chime(), 53.05, .04, 0); SFX.add(sparkle(1.0, 53), 53.2, .05, 0)
SFX.add(sfx_pour(1.4), 51.6, .012, -.2); SFX.add(sfx_spoon(0), 52.6, .012, .2); SFX.add(sfx_spoon(1), 53.4, .012, .1); SFX.add(sfx_cloth(.9), 54.4, .012, 0)
# 55.4 - 59.8  the LORD said / an angel before you (23:20): a low note at "LORD" 55.86, a swell, a chime and a sparkle at "angel" 57.74
SFX.add(sfx_low(), 55.86, .035, 0); SFX.add(sfx_grow(2.4), 57.0, .05, 0); SFX.add(sfx_chime(), 57.74, .05, 0); SFX.add(sparkle(1.0, 57), 57.95, .07, 0)
# 59.8 - 62.9  guard you on the way, listen to him (23:20-21): a chime at "guard" 59.01, a sparkle at 59.2, a chime at "listen" 60.64, a last at 62.0
SFX.add(sfx_chime(), 59.01, .05, 0); SFX.add(sparkle(1.0, 59), 59.2, .06, 0); SFX.add(sfx_chime(), 60.64, .04, 0); SFX.add(sparkle(1.0, 60), 60.8, .05, 0); SFX.add(sfx_chime(), 62.0, .035, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep72 narration)', '# the reflection (shared set, re-timed to the Ep73 narration)')
for bad in ('Ep72', 'out72', 'world72', 'reflect72', 'Episode 72', 'Exodus 22', '(22:'):
    assert bad not in s, bad
open(M + 'compose73_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix72.py').read()
s = rep(s, 'Episode 72 final mix', 'Episode 73 final mix')
s = s.replace('out72', 'out73').replace('out_ep72', 'out_ep73').replace('ep72_', 'ep73_').replace('(Ep72, first pass', '(Ep73, first pass')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# extra dips where the score or effects peak while the voice speaks: h3 74.4-78.47, h4 80.6-83.65, the question 85.3-87.33
XM = "[(0, 0), (60.0, 0), (60.8, 1.0), (62.6, 1.0), (63.2, 0), (74.3, 0), (74.7, -3.5), (78.7, -3.5), (79.4, 0), (80.4, 0), (80.7, -4.5), (83.7, -4.5), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (60.0, 0), (60.8, -3.0), (62.6, -3.0), (63.2, 0), (74.3, 0), (74.7, -4.0), (78.7, -4.0), (79.4, 0), (80.4, 0), (80.7, -4.0), (83.7, -4.0), (84.3, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep72', 'out72', 'Ep72', 'Episode 72'):
    assert bad not in s, bad
open(M + 'mix73.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp72.py').read().replace('Ep72 (script unchanged', 'Ep73 (script unchanged', 1)
s = s.replace('out72', 'out73').replace('ep72_', 'ep73_')
assert 'out72' not in s and 'ep72' not in s and 'Ep72' not in s, 'lowtp72 has Ep72-specific paths'
open(M + 'lowtp73.py', 'w').write(s)
print('ok')
