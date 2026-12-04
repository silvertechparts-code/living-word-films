"""Derive the Episode 71 audio scripts from Episode 70's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose71_music.py, compose71_sfx.py, mix71.py and lowtp71.py.  Run from anywhere:  python3 mk_audio71.py
Timeline (g11/tools_ep71/data71.py, cams71.py; narration words from vo/align/ep71_words.json, clip start + word offset):
0.4 After the commandments (0.4), the LORD gave Moses laws (1.9-2.7) to set before the people (3.7-4.4) (21:1) | 5.65 a Hebrew slave served six years (6.1-7.3) (21:2) | 8.05 then went free in the seventh (8.1-8.9), owing nothing (9.4-10.2) |
11.05 a daughter sold as a slave did not go free like men (21:7) | 14.4 but if her master withheld food (15.75), clothing (16.49), marriage rights (17.14-17.64) (21:10) | 18.4 she could leave (21:11) |
20.10 whoever killed on purpose was to die (21.93) (21:12) | 22.96 whoever killed by accident could flee (24.73) to a place of refuge (25.3-25.85) (21:13) |
27.40 if a quarrel left a man hurt (28.7) (21:18) | 29.45 the attacker paid for recovery time (30.6) and full healing (31.7-32.0) (21:19) |
33.35 if a slave died (34.06) under his master's rod (35.36) (21:20) | 35.9 the act was to be avenged (37.05) | 38.28 if the slave lived a day or two (39.0-39.7) the master was not punished (41.0-41.3) (21:21) | 42.3 the slave was his property (43.3) |
44.75 if men fighting struck a pregnant woman and she miscarried (45.8-47.4) (21:22) | 48.16 but no further injury followed (49.4), the offender paid what her husband demanded (50.4-52.0) |
53.10 if injury followed (53.6): life for life (54.7-55.1), eye for eye (55.8-56.2) (21:23-24) | 57.55 if a master knocked out a slave's eye or tooth (58.2-59.7) (21:26) | 60.5 the slave went free (61.25) (21:26-27) | 62.9 reflection.
No lightning, no horn, no rings: the chapter is quiet law-giving. Nothing violent is scored as a sound: the weight of the rod, the loss of the slave and the eye/tooth are a low note and a held hush, never an impact.
Narration (placed starts): a1 0.40 | a2 5.65 | b1 11.05 | b2 20.10 | c1 27.40 | c2 33.35 | d1 44.75 | d2 57.55 | h1 63.30 | h2 67.80 | h3 74.60 | h4 80.40 | question 85.30.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import PLACE
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose70_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 71 (Exodus 21, laws for slaves and for injuries) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet, grave dawn for the laws given to Moses (D minor hush, a low brass fifth at "the LORD gave Moses laws", a soft choir); a plodding Bb pulse for the slave's six years of service,
the pad opening into F major with bells at "went free in the seventh, owing nothing"; a grave D minor for the daughter who did not go free like men, a Bb tension with a soft stroke on each of food, clothing and marriage rights,
and a lift to F for "she could leave"; a low D minor with one deep stroke at "was to die" for the killer, the pad softening through Bb sus into a warm F at "a place of refuge"; a tense D minor for the quarrel, then a gentle F sus2 with a piano figure for recovery and full healing;
the darkest passage at "a slave died under his master's rod" (Bb minor, a low note and a held hush, no impact), a firm D-minor brass fifth for "the act was to be avenged", a cold hush for "he was not punished" and a bare D drone for "the slave was his property";
a tense amber Bb for the pregnant woman and the fighting men, a calmer F sus for what her husband demanded, a rising D minor with a stroke on each of "life for life, eye for eye";
then the release at "the slave went free" (F major, a rising choir, bells) and the reflection and question as before.
Outputs: out71/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out70', 'out71')
a = s.index('# ================================================================== 0 - 3.1  the hook')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 5.3  After the commandments, the LORD gave Moses laws to set before the people (21:1): a quiet D-minor dawn, a low brass fifth at "the LORD gave" 1.9, a soft choir, a lone string
pad(0.0, 5.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0.0, 5.7, FQ('D1'), .13, att=1.0, rel=1.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=1100), 1.8, .05, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.7, 5.4, ['D4', 'F4', 'A4'], .09, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.3, .06)
solo(3.2, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 5.3 - 8.0  a Hebrew slave served six years (21:2): a plodding Bb pulse, a lone string, no bells
pad(5.3, 8.4, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.8, bright=800)
drone(5.3, 8.5, FQ('Bb1'), .12, att=.8, rel=1.0)
for t_ in (5.9, 6.8, 7.7): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .045)
solo(6.3, 'D5', 1.8, .06, att=.6, bright=900)
# ================================================================== 8.0 - 11.0  then went free in the seventh, owing nothing (21:2): the pad opens to F major, a warm choir, bells for freedom
pad(8.0, 11.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1500)
drone(8.0, 11.5, FQ('F1'), .12, att=.8, rel=1.0)
choir(8.2, 11.2, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=1.0)
bell(8.6, 'C6', .05, d=4.6); bell(9.2, 'F6', .05, d=4.6); bell(9.9, 'A6', .06, d=4.6); solo(8.8, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 11.0 - 14.4  a daughter sold as a slave did not go free like men (21:7): a grave D minor, a lone falling string, one soft stroke at "did not go free" 12.6
pad(11.0, 14.6, ['D2', 'A2', 'D3', 'F3'], .27, att=.6, bright=800)
drone(11.0, 14.7, FQ('D1'), .12, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 12.6, .06)
solo(12.2, 'A4', 1.8, .06, att=.5, bright=900); solo(13.3, 'F4', 1.8, .05, att=.5, bright=900)
# ================================================================== 14.4 - 18.3  but if her master withheld food, clothing or marriage rights (21:10): a Bb-minor tension, a trembling pad, a soft stroke on each: food 15.75, clothing 16.49, marriage rights 17.14
pad(14.4, 18.5, ['Bb1', 'F2', 'Bb2', 'Db3'], .27, att=.6, bright=800)
drone(14.4, 18.6, FQ('Bb1'), .12, att=.6, rel=1.0)
trem_pad(15.0, 18.2, ['Db3', 'F3', 'Bb3'], .045, 6.5)
for t_ in (15.75, 16.49, 17.14): B['timp'].add(S.timpani(FQ('Bb1'), 1.6, .8), t_, .06)
solo(16.1, 'F5', 1.6, .05, att=.5, bright=900)
# ================================================================== 18.3 - 20.2  she could leave (21:11): the pad lifts to F, a soft choir, bells
pad(18.3, 20.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .29, att=.5, bright=1400)
drone(18.3, 20.7, FQ('F1'), .11, att=.5, rel=1.0)
choir(18.5, 20.4, ['F3', 'A3', 'C4'], .11, 'ah', att=.5)
bell(18.6, 'C6', .05, d=4.6); bell(19.1, 'A6', .05, d=4.6); solo(18.7, 'C5', 1.6, .06, att=.5, bright=1200)
# ================================================================== 20.1 - 22.7  whoever killed on purpose was to die (21:12): a low D minor, a brass fifth, one deep stroke at "die" 21.93
pad(20.1, 23.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.5, bright=800)
drone(20.1, 23.1, FQ('D1'), .13, att=.5, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.5, rel=1.2, peak=1100), 20.4, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 21.93, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 21.95, .08)
solo(20.9, 'A4', 1.6, .05, att=.5, bright=900)
# ================================================================== 22.7 - 27.3  whoever killed by accident could flee to a place of refuge (21:13): Bb sus softening to a warm F, a hurried string, a bell and a choir at "refuge" 25.85
pad(22.7, 25.4, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.7, bright=1000)
drone(22.7, 25.5, FQ('Bb1'), .11, att=.7, rel=1.0)
solo(23.6, 'D5', 1.4, .05, att=.4, bright=900); solo(24.7, 'F5', 1.4, .06, att=.4, bright=1000)
pad(25.2, 27.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(25.2, 27.9, FQ('F1'), .11, att=.7, rel=1.0)
choir(25.4, 27.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.7)
bell(25.9, 'C6', .06, d=4.6); bell(26.5, 'F6', .05, d=4.6)
# ================================================================== 27.3 - 29.4  if a quarrel left a man hurt (21:18): a tense D minor, a tremolo, one soft stroke at "hurt" 28.7
pad(27.3, 29.8, ['D2', 'A2', 'D3', 'F3'], .27, att=.5, bright=800)
drone(27.3, 29.9, FQ('D1'), .12, att=.5, rel=1.0)
trem_pad(27.6, 29.6, ['D3', 'F3', 'A3'], .045, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 28.7, .07)
# ================================================================== 29.4 - 33.4  the attacker paid for recovery time and full healing (21:19): a gentle F sus2, a piano figure, bells, a warm choir at "full healing" 31.7
pad(29.4, 33.8, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1400)
drone(29.4, 33.9, FQ('F1'), .10, att=1.0, rel=1.0)
choir(31.3, 33.6, ['F3', 'A3', 'C4'], .11, 'ah', att=.9)
arp(29.8, 33.2, 41, 4, .055, .44)
bell(30.6, 'C6', .045, d=4.6); bell(31.7, 'A6', .05, d=4.6); bell(32.3, 'F6', .045, d=4.6)
solo(30.4, 'C5', 2.0, .06, att=.6, bright=1100); pno(31.8, 'F5', 2.4, .045, .42)
# ================================================================== 33.4 - 36.0  if a slave died under his master's rod (21:20): the darkest passage, Bb minor, a low note and a held hush, a deep stroke at "died" 34.06 and a softer one at "rod" 35.36 (no impact)
pad(33.4, 36.4, ['Bb1', 'F2', 'Bb2', 'Db3'], .30, att=.6, bright=700)
drone(33.4, 36.5, FQ('Bb1'), .14, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, 1.0), 34.06, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 34.08, .07)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 35.36, .06)
trem_pad(34.4, 36.2, ['Db3', 'F3', 'Bb3'], .04, 6.0); solo(34.8, 'F5', 1.8, .05, att=.5, bright=800)
# ================================================================== 36.0 - 38.3  the act was to be avenged (21:20): a firm D-minor brass fifth at "the act" 36.25, a stroke at "avenged" 37.05
pad(36.0, 38.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.4, bright=1000)
drone(36.0, 38.7, FQ('D1'), .14, att=.4, rel=1.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1300), 36.25, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, 1.0), 37.05, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 37.07, .07)
# ================================================================== 38.3 - 42.3  if the slave lived a day or two, the master was not punished (21:21): a cold Bb sus hush, lone strings, a soft stroke at "not punished" 41.0
pad(38.3, 42.6, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .24, att=.9, bright=800)
drone(38.3, 42.7, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(39.1, 'C5', 1.8, .05, att=.5, bright=800); solo(40.2, 'Db5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 41.0, .06)
# ================================================================== 42.3 - 44.8  the slave was his property (21:21): the coldest: a bare D drone and a single low string, a deep note at "property" 43.3
pad(42.3, 45.2, ['D2', 'A2', 'D3'], .24, att=.8, bright=600)
drone(42.3, 45.3, FQ('D1'), .14, att=.8, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, 1.0), 43.3, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 43.32, .07)
solo(43.7, 'D4', 1.8, .05, att=.6, bright=700)
# ================================================================== 44.8 - 48.2  if men fighting struck a pregnant woman and she miscarried (21:22): a tense amber Bb, a tremolo, a soft stroke at "struck" 45.83, a hush at "miscarried" 47.4
pad(44.8, 48.6, ['Bb1', 'F2', 'Bb2', 'D3'], .26, att=.6, bright=900)
drone(44.8, 48.7, FQ('Bb1'), .11, att=.6, rel=1.0)
trem_pad(45.2, 48.0, ['D3', 'F3', 'Bb3'], .045, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 45.83, .07)
solo(46.4, 'F5', 1.6, .05, att=.5, bright=900); solo(47.5, 'D5', 1.6, .05, att=.5, bright=800)
# ================================================================== 48.2 - 52.8  but no further injury followed, the offender paid what her husband demanded (21:22): a calmer F sus, a piano figure, a warm lone string
pad(48.2, 53.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=.9, bright=1200)
drone(48.2, 53.3, FQ('F1'), .10, att=.9, rel=1.0)
arp(48.6, 52.6, 41, 4, .05, .42)
solo(49.6, 'C5', 1.8, .06, att=.5, bright=1000); solo(51.4, 'A4', 1.8, .05, att=.5, bright=1000)
choir(50.3, 52.9, ['F3', 'A3', 'C4'], .08, 'oo', att=.9)
# ================================================================== 52.8 - 56.8  if injury followed: life for life, eye for eye (21:23-24): a rising D minor, a stroke on each: life 54.67, life 55.10, eye 55.82, eye 56.21; a brass fifth swells
pad(52.8, 57.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.5, bright=1000)
drone(52.8, 57.3, FQ('D1'), .13, att=.5, rel=1.0)
trem_pad(53.2, 56.8, ['D3', 'F3', 'A3'], .05, 7.0)
for t_, g_ in ((54.67, .09), (55.10, .08), (55.82, .09), (56.21, .09)): B['timp'].add(S.timpani(FQ('D1'), 1.8, .9), t_, g_)
B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 54.69, .07)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=1.2, rel=1.0, peak=1300), 54.4, .05, pan=-.2 + .1 * (nn(m_) % 4))
solo(53.6, 'A4', 1.6, .05, att=.5, bright=900)
# ================================================================== 56.8 - 60.3  if a master knocked out a slave's eye or tooth (21:26): a held Bb sus hush, a lone string, a soft stroke at "eye" 59.28 -- nothing violent is sounded
pad(56.8, 60.6, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.9, bright=800)
drone(56.8, 60.7, FQ('Bb1'), .10, att=.9, rel=1.0)
solo(58.1, 'F5', 1.6, .05, att=.5, bright=800)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 59.28, .06)
# ================================================================== 60.3 - 63.3  the slave went free (21:26-27): the release into F major with the reflection chord (60.2), a rising choir, brass at "free" 61.25, bells
choir(60.3, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .20, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.6, peak=1700), 61.1, .07, pan=-.2 + .1 * (nn(m_) % 4))
bell(60.9, 'C6', .06, d=4.6); bell(61.3, 'F6', .07, d=4.6); bell(61.8, 'A6', .06, d=4.6); bell(62.4, 'C7', .05, d=4.4)
solo(60.6, 'C5', 2.0, .08, att=.7, bright=1300); pno(61.2, 'F5', 2.2, .05, .42)

'''
s = s[:a] + story + s[b:]
for bad in ('out70', 'Episode 70', 'Exodus 20', 'FLS', 'lightning'):
    assert bad not in s, bad
open(M + 'compose71_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose70_sfx.py').read()
s = s.replace('out70', 'out71')
s = rep(s, 'Episode 70 ambience', 'Episode 71 ambience')
s = rep(s, 'world70.js, main70.js, reflect70.js).', 'world71.js, main71.js, reflect71.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 21). Times follow data71.py (B) / world71.js / main71.js / reflect71.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0]))   # shared reflection timings -> Ep71 narration (h1 63.3, h2 67.8, h3 74.6, h4 80.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.5, .04, 2.0)                                                                                                      # a light morning-to-evening wind over the camp
murmur_bed(0.0, 5.0, .03, 1.0)                                                                                                     # the people gathered to hear the laws
murmur_bed(5.0, 20.5, .018, 1.5)                                                                                                   # the town (Goshen mud-brick houses)
murmur_bed(44.0, 60.6, .02, 1.5)                                                                                                   # the camp in the golden evening
fire_bed(44.7, 61.0, [(0, 0), (2.0, .03), (8.0, .04), (12.0, .05), (15.0, .04), (16.0, 0)], 1.2)                                    # the firelight of the fighting men and the husband (21:22)
light_hum(60.3, 63.3, [(0, 0), (.8, .03), (2.2, .03), (3.0, 0)], 1.0)                                                              # the release at "the slave went free"
fire_bed(63.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 63.0, .02), (TW(80.6) - 63.0, 0)], 1.2)                                       # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 5.1  after the commandments (21:1): a low breath, cloth, the people walking to the meeting ground, a soft swell at "the LORD gave Moses laws"
SFX.add(sfx_low(), 0.5, .03, 0); SFX.add(sfx_cloth(.9), 1.2, .014, -.1); SFX.add(sfx_grow(2.4), 1.9, .035, 0)
for k_ in range(9): SFX.add(sfx_step(), 1.4 + .3 * k_, .008, -.4 + .1 * k_)
SFX.add(sfx_chime(), 3.7, .03, 0); SFX.add(sfx_cloth(.9), 4.3, .012, .1)
# 5.1 - 10.9  a Hebrew slave served six years (21:2): steps with his bundle, a door, cloth; then a chime and a sparkle at "went free"
for k_ in range(6): SFX.add(sfx_step(), 5.2 + .42 * k_, .009, .3 - .1 * k_)
SFX.add(sfx_cloth(.9), 6.2, .014, 0); SFX.add(sfx_stone(), 7.3, .02, -.2); SFX.add(sfx_cloth(.9), 7.8, .012, .1)
for k_ in range(5): SFX.add(sfx_step(), 9.0 + .38 * k_, .008, -.2 + .1 * k_)
SFX.add(sfx_chime(), 8.6, .04, 0); SFX.add(sparkle(1.0, 8), 8.8, .06, 0); SFX.add(sfx_chime(), 9.9, .035, 0)
# 10.9 - 20.0  the daughter (21:7, 21:10-11): a low note, cloth, a door as the master goes in at 15.3, heartbeats for food, clothing and marriage rights, steps as she leaves, a chime and a sparkle at "she could leave"
SFX.add(sfx_low(), 12.6, .035, 0); SFX.add(sfx_cloth(.9), 13.2, .014, 0); SFX.add(sfx_door(), 15.4, .02, -.2)
for t_ in (15.75, 16.49, 17.14): SFX.add(sfx_thump(52, 1.2, .8), t_, .03, 0)
SFX.add(sfx_heartbeat(2.4), 16.0, .010, 0)
for k_ in range(6): SFX.add(sfx_step(), 18.7 + .36 * k_, .008, .2 - .12 * k_)
SFX.add(sfx_chime(), 18.9, .04, 0); SFX.add(sparkle(1.0, 18), 19.1, .06, 0)
# 20.0 - 27.3  killer and the place of refuge (21:12-13): a low note and a held breath at "die" 21.93, running steps from 22.9 to the town gate, a chime and a sparkle at "refuge" 25.85
SFX.add(sfx_low(), 21.9, .04, 0); SFX.add(sfx_thump(48, 1.6, .8), 22.0, .035, 0); SFX.add(sfx_breath(1.4), 22.4, .010, 0)
for k_ in range(10): SFX.add(sfx_step(), 22.9 + .22 * k_, .012, -.3 + .06 * k_)
SFX.add(sfx_cloth(.9), 23.4, .016, 0)
SFX.add(sfx_chime(), 25.85, .045, 0); SFX.add(sparkle(1.0, 25), 26.0, .06, 0); SFX.add(sfx_cloth(.9), 26.6, .012, 0)
# 27.3 - 33.4  the quarrel and the cost of healing (21:18-19): a low note at "hurt" 28.7, steps as the attacker comes at 30.4, cloth, a chime and a sparkle at "full healing" 31.7
SFX.add(sfx_low(), 28.7, .03, 0); SFX.add(sfx_cloth(.9), 29.5, .014, 0)
for k_ in range(5): SFX.add(sfx_step(), 29.9 + .34 * k_, .008, .3 - .1 * k_)
SFX.add(sfx_cloth(.9), 31.1, .014, .1); SFX.add(sfx_chime(), 31.7, .035, 0); SFX.add(sparkle(1.0, 31), 31.9, .05, 0)
# 33.3 - 44.7  the rod and the slave (21:20-21): only a low note at "died" 34.06 and at "property" 43.3, a heavy beat at "avenged" 37.05, a heartbeat and cloth; no impact is sounded
SFX.add(sfx_low(), 34.06, .04, 0); SFX.add(sfx_thump(48, 1.6, .8), 34.1, .03, 0); SFX.add(sfx_cloth(.9), 34.9, .012, 0); SFX.add(sfx_breath(1.4), 35.5, .010, 0)
SFX.add(sfx_grow(2.2), 36.1, .04, 0); SFX.add(sfx_thump(52, 1.4, .8), 37.05, .04, 0); SFX.add(sfx_low(), 37.0, .035, 0)
SFX.add(sfx_heartbeat(3.0), 39.2, .011, 0); SFX.add(sfx_cloth(.9), 40.0, .012, 0); SFX.add(sfx_low(), 41.0, .03, 0); SFX.add(sfx_breath(1.4), 41.6, .010, 0)
SFX.add(sfx_low(), 43.3, .04, 0); SFX.add(sfx_thump(46, 1.6, .8), 43.4, .03, 0); SFX.add(sfx_riser(1.6), 43.2, .02, 0)
# 44.7 - 52.8  the pregnant woman and her husband (21:22): a low swell, a hush at "miscarried" 47.4, cloth, steps as the offender comes at 49.3, a few coins at 50.95
SFX.add(sfx_grow(2.4), 45.0, .03, 0); SFX.add(sfx_low(), 45.83, .03, 0); SFX.add(sfx_breath(1.4), 47.4, .010, 0)
SFX.add(sfx_cloth(.9), 48.4, .012, 0)
for k_ in range(5): SFX.add(sfx_step(), 49.3 + .32 * k_, .008, -.3 + .1 * k_)
SFX.add(sfx_cloth(.9), 50.5, .014, .1)
for k_ in range(4): SFX.add(sfx_clink(k_ % 3), 50.95 + .13 * k_, .012, -.2 + .1 * k_)
# 52.8 - 56.8  the balance, life for life, eye for eye (21:23-24): the beam creaks softly, a heavy beat on each of life 54.67, life 55.10, eye 55.82, eye 56.21, a swell
SFX.add(sfx_grow(2.4), 53.0, .04, 0); SFX.add(sfx_creak(1.2), 53.4, .014, 0); SFX.add(sfx_creak(1.0), 55.4, .012, .1)
for t_, f_ in ((54.67, 50), (55.10, 54), (55.82, 50), (56.21, 54)): SFX.add(sfx_thump(f_, 1.2, .8), t_, .035, 0)
SFX.add(sfx_low(), 54.7, .03, 0); SFX.add(sfx_riser(1.6), 55.2, .025, 0)
# 56.7 - 62.9  the slave's eye or tooth and the slave who went free (21:26-27): cloth, a low note at "eye" 59.28, steps as he walks out from 60.9, a chime and a sparkle at "went free" 61.25 and again at 62.0
SFX.add(sfx_cloth(.9), 57.4, .012, 0); SFX.add(sfx_low(), 59.28, .03, 0); SFX.add(sfx_breath(1.4), 59.8, .010, 0)
for k_ in range(8): SFX.add(sfx_step(), 60.9 + .36 * k_, .009, -.3 + .1 * k_)
SFX.add(sfx_grow(2.2), 60.4, .05, 0); SFX.add(sfx_chime(), 61.25, .05, 0); SFX.add(sparkle(1.0, 61), 61.4, .07, 0); SFX.add(sfx_chime(), 62.0, .04, 0); SFX.add(sparkle(1.0, 62), 62.2, .05, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep70 narration)', '# the reflection (shared set, re-timed to the Ep71 narration)')
for bad in ('Ep70', 'out70', 'world70', 'reflect70', 'Episode 70', 'Exodus 20', 'FLS'):
    assert bad not in s, bad
open(M + 'compose71_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix70.py').read()
s = rep(s, 'Episode 70 final mix', 'Episode 71 final mix')
s = s.replace('out70', 'out71').replace('out_ep70', 'out_ep71').replace('ep70_', 'ep71_').replace('(Ep70, first pass', '(Ep71, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
XM = "[(0, 0), (60.0, 0), (60.8, 1.0), (62.6, 1.0), (63.2, 0), (74.3, 0), (74.7, -3.5), (79.3, -3.5), (80.0, 0), (80.3, 0), (80.7, -4.5), (83.0, -4.5), (83.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (60.0, 0), (60.8, -3.0), (62.6, -3.0), (63.2, 0), (74.3, 0), (74.7, -4.0), (79.3, -4.0), (80.0, 0), (80.3, 0), (80.7, -4.0), (83.0, -4.0), (83.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep70', 'out70', 'Ep70'):
    assert bad not in s, bad
open(M + 'mix71.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp70.py').read().replace('Ep70 (script unchanged', 'Ep71 (script unchanged', 1)
s = s.replace('out70', 'out71').replace('ep70_', 'ep71_')
assert 'out70' not in s and 'ep70' not in s and 'Ep70' not in s, 'lowtp70 has Ep70-specific paths'
open(M + 'lowtp71.py', 'w').write(s)
print('ok')
