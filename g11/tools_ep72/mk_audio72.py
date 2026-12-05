"""Derive the Episode 72 audio scripts from Episode 71's (shared helpers kept; the story section rewritten, the reflection re-timed to the Ep72 narration).
Writes /home/claude/music/compose72_music.py, compose72_sfx.py, mix72.py and lowtp72.py.  Run from anywhere:  python3 mk_audio72.py
Timeline (g11/tools_ep72/data72.py, cams72.py; narration words from vo/align/ep72_words.json, clip start + word offset):
0.4 At Sinai (0.4), the LORD gave Moses (1.3-1.9) more laws for his people (2.4-3.9) (22:1) | 4.4 a thief must pay back (4.5-5.5) what he took (22:1-4) |
8.0 your animals graze (8.3-8.9) a neighbor's field (9.35-9.84) (22:5) | or your fire (11.07) spreads (11.55) and burns his grain (12.2-12.8) (22:6) | you must make it good (14.1-14.4) |
16.6 goods left in someone's care (16.7-18.0) go missing (18.5) (22:7) | he swears before God (19.4-20.4) that he did not take them (20.9-22.2) (22:8-10) |
24.0 the laws turn to those no one protects (24.3-26.2) | you shall not oppress a foreigner (27.36-28.9) (22:21) | for you were foreigners in Egypt (29.1-31.0) |
33.0 you shall not wrong any widow or orphan (33.0-34.7) (22:22) | if they cry out to me (35.8-36.8) says the LORD (37.0-37.9) | I will surely listen (38.25-39.5) (22:23) |
41.4 when you lend money to a poor neighbor (41.4-43.1) do not charge him interest (43.5-44.5) (22:25) | 47.1 if you take his cloak as a pledge (47.1-48.3) (22:26) return it before sunset (49.26-50.7) | it is his only covering for sleeping (51.26-53.4) (22:27) |
55.1 if he cries out to me (55.1-56.0) I will listen (56.66-57.0) says the LORD (57.4-57.8) for I am compassionate (58.3-59.8) (22:27) | 62.9 reflection.
No lightning, no horn, no rings: the chapter is quiet law-giving. The fire in the field (22:6) is scored as tension, not as spectacle; the shaft of light is a cinematic interpretation (Scripture gives no light), scored as a warm swell.
Narration (placed starts): a1 0.40 | a2 8.00 | b1 16.60 | b2 24.00 | c1 33.00 | c2 41.40 | d1 47.10 | d2 55.10 | h1 63.30 | h2 69.60 | h3 73.50 | h4 81.60 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose71_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 72 (Exodus 22, laws of restitution and of care for the powerless) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn for the laws given to Moses (a low brass fifth at "the LORD gave Moses", a soft choir); a plodding Bb pulse for the thief who pays back; a pastoral F sus2 with a piano figure for the grazing animals;
a tense Bb-minor tremolo with a stroke at "fire" and a brass swell at "spreads", released into a warm F major with bells at "make it good"; a hush for the goods left in care, a grave D minor for the oath before God;
the pad turns tender for "those no one protects" (Bb, then a lone D-minor string for the foreigner, F sus with a soft choir for Egypt), a tender D minor with a piano figure for the widow and the orphan, a Bb tremolo for "if they cry out",
and the lift to F major with a rising choir, brass and bells at "I will surely listen" (the shaft of light); a gentle F sus2 piano figure for lending without interest, an amber Bb for the cloak, a warm F with a bell at "sunset",
a held hush for the one covering for sleeping, a rising D minor for the cry, and the largest swell at "for I am compassionate" into the reflection, which is re-timed to the Ep72 narration.
Outputs: out72/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out71', 'out72')
a = s.index('# ================================================================== 0 - 5.3  After the commandments')
b = s.index('# ================================================================== 60 - 85  the reflection')
c = s.index('# ================================================================== 85 - 90  the question')
HORN = "pan=-.2 + .1 * (nn(m_) % 4)"
story = r'''# ================================================================== 0 - 4.4  At Sinai the LORD gave Moses more laws for his people (22:1): a quiet D-minor dawn, a low brass fifth at "the LORD gave Moses" 1.7, a soft choir, a lone string
pad(0.0, 4.8, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 4.9, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=1100), 1.7, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.6, 4.7, ['D4', 'F4', 'A4'], .09, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.0, .06)
solo(3.0, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 4.4 - 7.6  a thief must pay back what he took (22:1-4): a plodding Bb pulse, a lone string, a soft stroke at "pay back" 5.0
pad(4.4, 8.0, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=800)
drone(4.4, 8.1, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (5.0, 5.9, 6.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .045)
solo(5.6, 'D5', 1.8, .06, att=.6, bright=900)
# ================================================================== 7.6 - 10.9  the animals graze a neighbor's field (22:5): a pastoral F sus2, a piano figure, lone strings
pad(7.6, 11.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=1.0, bright=1100)
drone(7.6, 11.3, FQ('F1'), .10, att=1.0, rel=1.0)
arp(8.0, 10.8, 41, 4, .05, .42)
solo(8.4, 'C5', 1.8, .05, att=.6, bright=1000); solo(9.6, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 10.9 - 13.0  your fire spreads and burns his grain (22:6): a tense Bb minor, a tremolo, a stroke at "fire" 11.07 and "burns" 12.22, a brass swell at "spreads" 11.55
pad(10.9, 13.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.4, bright=900)
drone(10.9, 13.4, FQ('Bb1'), .13, att=.4, rel=1.0)
trem_pad(11.0, 13.2, ['Db3', 'F3', 'Bb3'], .05, 6.5)
for t_ in (11.07, 12.22): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), t_, .07)
for m_ in ('Bb2', 'F3'): B['brass'].add(horn(M(m_), 2.4, att=.9, rel=1.0, peak=1200), 11.55, .045, pan=-.2 + .1 * (nn(m_) % 4))
solo(12.0, 'F5', 1.2, .05, att=.4, bright=900)
# ================================================================== 13.0 - 15.8  you must make it good (22:5-6): the release into F major, a warm choir at "good" 14.4, bells
pad(13.0, 16.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.7, bright=1500)
drone(13.0, 16.2, FQ('F1'), .12, att=.7, rel=1.0)
choir(13.8, 16.0, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.6)
bell(14.12, 'C6', .05, d=4.6); bell(14.45, 'F6', .06, d=4.6); bell(15.0, 'A6', .05, d=4.6); solo(14.2, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 15.8 - 19.0  goods left in someone's care go missing (22:7): a hush on Bb sus, lone strings, a soft stroke at "missing" 18.47
pad(15.8, 19.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(15.8, 19.4, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(16.9, 'C5', 1.8, .05, att=.5, bright=800); solo(18.0, 'Db5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 18.47, .06)
# ================================================================== 19.0 - 23.4  he swears before God that he did not take them (22:8-10): a grave D minor, a brass fifth at "God" 19.98, a soft choir
pad(19.0, 23.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.6, bright=800)
drone(19.0, 23.8, FQ('D1'), .13, att=.6, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.6, rel=1.2, peak=1100), 19.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 19.98, .08)
choir(20.2, 23.2, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(21.0, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 23.4 - 26.9  the laws turn to those no one protects (22:21): the pad turns to a tender Bb, lone strings at "no one protects" 25.3
pad(23.4, 27.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=1.0, bright=900)
drone(23.4, 27.3, FQ('Bb1'), .11, att=1.0, rel=1.0)
solo(24.4, 'F5', 1.6, .05, att=.5, bright=900); solo(25.5, 'D5', 1.8, .06, att=.5, bright=900)
# ================================================================== 26.9 - 29.0  you shall not oppress a foreigner (22:21): a lonely D minor, a lone string
pad(26.9, 29.3, ['D2', 'A2', 'D3', 'F3'], .25, att=.8, bright=700)
drone(26.9, 29.4, FQ('D1'), .11, att=.8, rel=1.0)
solo(27.6, 'A4', 1.8, .06, att=.6, bright=800)
# ================================================================== 29.0 - 32.4  for you were foreigners in Egypt (22:21): a warmer F sus, a soft choir, one bell at "Egypt" 30.4
pad(29.0, 32.7, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1100)
drone(29.0, 32.8, FQ('F1'), .10, att=1.0, rel=1.0)
choir(29.6, 32.6, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
bell(30.4, 'C6', .045, d=4.6)
# ================================================================== 32.4 - 35.6  you shall not wrong any widow or orphan (22:22): a tender D minor, a lone string, a soft piano figure
pad(32.4, 35.9, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(32.4, 36.0, FQ('D1'), .11, att=.8, rel=1.0)
arp(33.0, 35.6, 38, 3, .035, .40)
solo(33.6, 'F5', 1.8, .05, att=.5, bright=900); pno(34.6, 'D5', 2.4, .04, .42)
# ================================================================== 35.6 - 38.0  if they cry out to me, says the LORD (22:23): a rising Bb tension, a tremolo, a soft stroke at "cry" 36.06
pad(35.6, 38.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.5, bright=900)
drone(35.6, 38.4, FQ('Bb1'), .12, att=.5, rel=1.0)
trem_pad(35.9, 38.1, ['Db3', 'F3', 'Bb3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.6, .8), 36.06, .06)
solo(36.6, 'F5', 1.4, .05, att=.4, bright=900)
# ================================================================== 38.0 - 40.9  I will surely listen (22:23): the shaft of light: the pad lifts to F major at 38.0, a rising choir, brass at "listen" 38.98, bells
pad(38.0, 41.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.4, bright=1600)
drone(38.0, 41.3, FQ('F1'), .12, att=.4, rel=1.0)
choir(38.0, 41.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 38.6, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(38.25, 'C6', .06, d=4.6); bell(38.98, 'F6', .07, d=4.6); bell(39.6, 'A6', .06, d=4.6); solo(38.3, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 40.9 - 45.3  when you lend money to a poor neighbor, do not charge him interest (22:25): a gentle F sus2, a piano figure, a soft bell
pad(40.9, 45.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=1.0, bright=1200)
drone(40.9, 45.7, FQ('F1'), .10, att=1.0, rel=1.0)
arp(41.3, 45.2, 41, 4, .05, .42)
solo(42.0, 'C5', 1.8, .05, att=.5, bright=1000); pno(43.6, 'F5', 2.4, .04, .42)
bell(44.0, 'C6', .04, d=4.6)
# ================================================================== 45.3 - 48.9  if you take his cloak as a pledge (22:26): an amber Bb, a tremolo, a lone string, a soft stroke at "cloak" 47.76
pad(45.3, 49.2, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=900)
drone(45.3, 49.3, FQ('Bb1'), .11, att=.8, rel=1.0)
trem_pad(45.8, 48.8, ['D3', 'F3', 'Bb3'], .04, 6.0)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 47.76, .06)
solo(46.6, 'F5', 1.6, .05, att=.5, bright=900)
# ================================================================== 48.9 - 50.8  return it before sunset (22:26): the pad moves to a warm F, a soft choir, a bell at "sunset" 50.17
pad(48.9, 51.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.6, bright=1300)
drone(48.9, 51.2, FQ('F1'), .11, att=.6, rel=1.0)
choir(49.2, 51.0, ['F3', 'A3', 'C4'], .09, 'oo', att=.6)
bell(50.17, 'C6', .05, d=4.6)
# ================================================================== 50.8 - 54.9  it is his only covering for sleeping (22:27): a held Bb sus hush, lone strings
pad(50.8, 55.2, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(50.8, 55.3, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(51.6, 'C5', 1.8, .05, att=.5, bright=800); solo(52.8, 'Db5', 1.8, .05, att=.5, bright=800)
# ================================================================== 54.9 - 58.0  if he cries out to me, I will listen (22:27): a rising D minor, a tremolo, a soft choir, brass at "listen" 56.66
pad(54.9, 58.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.5, bright=1000)
drone(54.9, 58.4, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(55.2, 57.6, ['D3', 'F3', 'A3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 55.27, .06)
choir(55.6, 58.2, ['D4', 'F4', 'A4'], .10, 'oo', att=.8)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1200), 56.66, .05, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 58.0 - 60.3  for I am compassionate (22:27): the largest swell, F major, a rising choir, brass at "compassionate" 58.91, bells
pad(58.0, 60.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.7, bright=1600)
drone(58.0, 60.9, FQ('F1'), .12, att=.7, rel=1.0)
choir(58.1, 61.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1600), 58.9, .06, pan=-.2 + .1 * (nn(m_) % 4))
bell(58.3, 'C6', .05, d=4.6); bell(58.91, 'F6', .07, d=4.6); bell(59.5, 'A6', .06, d=4.6); bell(60.1, 'C7', .05, d=4.4)
solo(58.4, 'C5', 2.0, .07, att=.7, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)
# ================================================================== 60.3 - 63.3  the release into the reflection chord (60.2): a rising choir, bells
choir(60.3, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(60.9, 'C6', .05, d=4.6); bell(61.8, 'A6', .05, d=4.6)

'''
# the reflection, re-timed to the Ep72 narration (h1 63.3, h2 69.6, h3 73.5, h4 81.6, question 85.3): every Ep71 time is mapped through RW
refl = s[b:c]
RW = "RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 69.6, 73.5, 81.6, 85.3, 90.0]))   # Ep71 reflection times -> Ep72 narration (h1 63.3, h2 69.6, h3 73.5, h4 81.6)\n"
refl = refl.replace("# ================================================================== 60 - 85  the reflection:", "# ================================================================== 60 - 85  the reflection (re-timed to the Ep72 narration):", 1)
nl = refl.index('\n') + 1
refl = refl[:nl] + RW + refl[nl:]
refl = rep(refl, "for a, b, ns, r, ti in CH:", "for a, b, ns, r, ti in [(RW(a_), RW(b_), ns_, r_, ti_) for a_, b_, ns_, r_, ti_ in CH]:")
refl = rep(refl, "i = float(np.interp(a + .3, [x for x, y in IKs], [y for x, y in IKs])); pad(", "i = float(np.interp(a + .3, [RW(x) for x, y in IKs], [y for x, y in IKs])); pad(")
refl = rep(refl, "for t_, nm, d in THEME:", "for t_, nm, d in [(RW(t0_), nm_, d_) for t0_, nm_, d_ in THEME]:")
for t0_ in ('61.2', '65.7', '71.7', '78.6', '79.4', '80.6'):
    pass
refl = rep(refl, "bell(61.2, 'D6', .24); bell(65.7, 'F6', .26); bell(71.7, 'C6', .3); bell(78.6, 'F6', .3); bell(79.4, 'D6', .26); bell(80.6, 'F6', .3)",
           "bell(RW(61.2), 'D6', .24); bell(RW(65.7), 'F6', .26); bell(RW(71.7), 'C6', .3); bell(RW(78.6), 'F6', .3); bell(RW(79.4), 'D6', .26); bell(RW(80.6), 'F6', .3)")
refl = rep(refl, "for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), t_, g_ * .6)",
           "for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), RW(t_), g_ * .6)")
s = s[:a] + story + refl + s[c:]
for bad in ('out71', 'Episode 71', 'Exodus 21', 'FLS', 'lightning'):
    assert bad not in s, bad
open(M + 'compose72_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose71_sfx.py').read()
s = s.replace('out71', 'out72')
s = rep(s, 'Episode 71 ambience', 'Episode 72 ambience')
s = rep(s, 'world71.js, main71.js, reflect71.js).', 'world72.js, main72.js, reflect72.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 22). Times follow data72.py (B) / world72.js / main72.js / reflect72.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.3, 69.6, 73.5, 81.6, 85.3, 90.0]))   # shared reflection timings -> Ep72 narration (h1 63.3, h2 69.6, h3 73.5, h4 81.6)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.5, .04, 2.0)                                                                                                      # a light morning-to-evening wind over the camp
murmur_bed(0.0, 4.6, .03, 1.0)                                                                                                     # the people gathered to hear the laws
murmur_bed(4.4, 23.4, .016, 1.5)                                                                                                   # the lane of houses
murmur_bed(23.4, 33.0, .02, 1.5)                                                                                                   # the camp
fire_bed(10.9, 15.2, [(0, 0), (.6, .05), (1.2, .075), (2.6, .07), (3.4, .04), (4.3, 0)], 1.0)                                       # the burning field (22:6)
light_hum(35.8, 41.0, [(0, 0), (1.0, .03), (2.2, .03), (4.6, .04), (5.2, 0)], 1.0)                                                 # the shaft of light on the widow and the orphan (22:22-23)
light_hum(55.2, 58.0, [(0, 0), (.8, .03), (2.0, .03), (2.8, 0)], 1.0)                                                              # the light on the poor man (22:27)
light_hum(58.2, 63.0, [(0, 0), (1.0, .035), (3.6, .035), (4.8, 0)], 1.0)                                                           # the same light on all of them
fire_bed(63.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(80.6) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 4.4  At Sinai (22:1): a low breath, cloth, the people walking to the meeting ground, a soft swell at "the LORD gave Moses" 1.7
SFX.add(sfx_low(), 0.5, .03, 0); SFX.add(sfx_cloth(.9), 1.2, .014, -.1); SFX.add(sfx_grow(2.4), 1.7, .035, 0)
for k_ in range(8): SFX.add(sfx_step(), 1.0 + .3 * k_, .008, -.4 + .1 * k_)
SFX.add(sfx_chime(), 3.3, .03, 0); SFX.add(sfx_cloth(.9), 4.0, .012, .1)
# 4.4 - 7.6  a thief pays back (22:1-4): steps with the bundle, cloth, the bundle set down at 6.3
for k_ in range(5): SFX.add(sfx_step(), 4.6 + .34 * k_, .009, .3 - .1 * k_)
SFX.add(sfx_cloth(.9), 5.6, .014, 0); SFX.add(sfx_sack(.7, 1.0), 6.3, .02, -.1); SFX.add(sfx_cloth(.9), 6.9, .012, .1)
# 7.6 - 10.9  the animals graze (22:5): a few bleats and soft hooves in the grain
SFX.add(sfx_bleat(), 8.3, .035, -.3); SFX.add(sfx_bleat(), 9.3, .03, .3); SFX.add(sfx_bleat(), 10.2, .025, 0)
for k_ in range(6): SFX.add(hoof(k_), 8.6 + .33 * k_, .02, -.3 + .1 * k_)
# 10.9 - 13.0  the fire spreads (22:6): a soft hiss and a low swell at "fire" 11.07, a low note at "burns" 12.22
SFX.add(sfx_hiss(2.0), 11.0, .03, 0); SFX.add(sfx_grow(2.2), 11.1, .035, 0); SFX.add(sfx_low(), 12.2, .03, 0)
# 13.0 - 15.8  make it good (22:5-6): steps, sheaves set down (cloth), a chime and a sparkle at "good" 14.4
for k_ in range(5): SFX.add(sfx_step(), 13.2 + .34 * k_, .008, -.2 + .1 * k_)
SFX.add(sfx_cloth(.9), 14.0, .014, 0); SFX.add(sfx_chime(), 14.4, .04, 0); SFX.add(sparkle(1.0, 14), 14.6, .06, 0); SFX.add(sfx_cloth(.9), 15.1, .012, .1)
# 15.8 - 19.0  goods left in care (22:7): a clay jar set down (stone) at 16.9, cloth, a low note at "missing" 18.47
SFX.add(sfx_stone(), 16.9, .02, -.2); SFX.add(sfx_cloth(.9), 17.4, .014, 0); SFX.add(sfx_low(), 18.47, .03, 0); SFX.add(sfx_breath(1.4), 18.9, .010, 0)
# 19.0 - 23.4  he swears before God (22:8-10): a low note at "God" 19.98, a held breath, cloth
SFX.add(sfx_low(), 19.98, .035, 0); SFX.add(sfx_thump(48, 1.6, .8), 20.0, .03, 0); SFX.add(sfx_cloth(.9), 21.0, .012, 0); SFX.add(sfx_breath(1.4), 22.0, .010, 0)
# 23.4 - 26.9  the laws turn (22:21): a soft swell, slow steps in the camp
SFX.add(sfx_grow(2.4), 23.6, .03, 0)
for k_ in range(6): SFX.add(sfx_step(), 24.8 + .4 * k_, .007, .2 - .1 * k_)
# 26.9 - 32.4  the foreigner (22:21): a low note, cloth, steps of the man with the bundle, a soft chime at "Egypt" 30.4
SFX.add(sfx_low(), 27.4, .03, 0); SFX.add(sfx_cloth(.9), 28.0, .014, 0)
for k_ in range(5): SFX.add(sfx_step(), 28.6 + .38 * k_, .007, -.3 + .1 * k_)
SFX.add(sfx_chime(), 30.4, .03, 0); SFX.add(sfx_cloth(.9), 31.2, .012, .1)
# 32.4 - 38.0  the widow and the orphan (22:22-23): a low note, cloth, a held breath; a swell at "cry" 36.06
SFX.add(sfx_low(), 33.2, .03, 0); SFX.add(sfx_cloth(.9), 34.3, .014, 0); SFX.add(sfx_breath(1.4), 35.0, .010, 0)
SFX.add(sfx_grow(2.2), 35.8, .04, 0); SFX.add(sfx_heartbeat(2.0), 36.3, .010, 0)
# 38.0 - 40.9  I will surely listen (22:23): a chime and a sparkle at "listen" 38.98
SFX.add(sfx_chime(), 38.25, .04, 0); SFX.add(sfx_chime(), 38.98, .05, 0); SFX.add(sparkle(1.0, 38), 39.2, .06, 0); SFX.add(sfx_cloth(.9), 40.2, .012, 0)
# 40.9 - 45.3  lend money to a poor neighbor (22:25): steps, cloth, a few coins on the mat at 43.5
for k_ in range(4): SFX.add(sfx_step(), 41.0 + .36 * k_, .007, .2 - .1 * k_)
SFX.add(sfx_cloth(.9), 42.6, .014, 0)
for k_ in range(4): SFX.add(sfx_clink(k_ % 3), 43.5 + .13 * k_, .012, -.2 + .1 * k_)
# 45.3 - 48.9  the cloak as a pledge (22:26): cloth as it is taken at 47.76, a low note
SFX.add(sfx_cloth(1.2), 47.6, .03, 0); SFX.add(sfx_low(), 47.76, .025, 0)
# 48.9 - 50.8  return it before sunset (22:26): steps, a soft chime at "sunset" 50.17
for k_ in range(4): SFX.add(sfx_step(), 49.0 + .36 * k_, .007, -.2 + .1 * k_)
SFX.add(sfx_cloth(1.2), 49.6, .026, 0); SFX.add(sfx_chime(), 50.17, .035, 0)
# 50.8 - 54.9  his only covering for sleeping (22:27): a held breath, a heartbeat, cloth
SFX.add(sfx_breath(1.4), 51.4, .010, 0); SFX.add(sfx_heartbeat(3.0), 52.0, .011, 0); SFX.add(sfx_cloth(.9), 53.6, .012, 0); SFX.add(sfx_low(), 54.0, .03, 0)
# 54.9 - 58.0  if he cries out (22:27): a swell at "cries" 55.27, a chime at "listen" 56.66
SFX.add(sfx_grow(2.2), 55.2, .04, 0); SFX.add(sfx_low(), 55.3, .03, 0); SFX.add(sfx_chime(), 56.66, .04, 0); SFX.add(sparkle(1.0, 56), 56.9, .05, 0)
# 58.0 - 62.9  for I am compassionate (22:27): a swell, a chime and a sparkle at "compassionate" 58.91 and again at 60.1, a last at 62.0
SFX.add(sfx_grow(2.4), 58.1, .05, 0); SFX.add(sfx_chime(), 58.91, .05, 0); SFX.add(sparkle(1.0, 58), 59.1, .07, 0); SFX.add(sfx_chime(), 60.1, .04, 0); SFX.add(sparkle(1.0, 60), 60.3, .05, 0); SFX.add(sfx_chime(), 62.0, .035, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep71 narration)', '# the reflection (shared set, re-timed to the Ep72 narration)')
for bad in ('Ep71', 'out71', 'world71', 'reflect71', 'Episode 71', 'Exodus 21', 'FLS'):
    assert bad not in s, bad
open(M + 'compose72_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix71.py').read()
s = rep(s, 'Episode 71 final mix', 'Episode 72 final mix')
s = s.replace('out71', 'out72').replace('out_ep71', 'out_ep72').replace('ep71_', 'ep72_').replace('(Ep71, first pass', '(Ep72, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
# extra dips where the score or effects peak while the voice speaks: h3 73.5-79.74, h4 81.6-84.18, the question 85.3-87.0
XM = "[(0, 0), (60.0, 0), (60.8, 1.0), (62.6, 1.0), (63.2, 0), (73.4, 0), (73.8, -3.5), (79.9, -3.5), (80.6, 0), (81.3, 0), (81.7, -4.5), (84.2, -4.5), (84.8, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (60.0, 0), (60.8, -3.0), (62.6, -3.0), (63.2, 0), (73.4, 0), (73.8, -4.0), (79.9, -4.0), (80.6, 0), (81.3, 0), (81.7, -4.0), (84.2, -4.0), (84.8, -1.0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep71', 'out71', 'Ep71'):
    assert bad not in s, bad
open(M + 'mix72.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp71.py').read().replace('Ep71 (script unchanged', 'Ep72 (script unchanged', 1)
s = s.replace('out71', 'out72').replace('ep71_', 'ep72_')
assert 'out71' not in s and 'ep71' not in s and 'Ep71' not in s, 'lowtp71 has Ep71-specific paths'
open(M + 'lowtp72.py', 'w').write(s)
print('ok')
