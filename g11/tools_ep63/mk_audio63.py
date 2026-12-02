"""Derive the Episode 63 audio scripts from Episode 62's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose63_music.py, compose63_sfx.py, mix63.py and lowtp63.py.  Run from anywhere:  python3 mk_audio63.py
Timeline (g11/src/world63.js, cams63.py): 0 the LORD speaks, consecrate every firstborn (13:1-2) | 3.6 the firstborn of people and animals | 7.6 Moses to the people: remember this day (13:3) | 11.0 by strength of hand the LORD brought you out |
14.6 unleavened bread seven days (13:6-7), the family at the table | 17.7 the son asks | 19.3 the father tells (13:8) | 22.2 a sign on your hand, a reminder on your forehead (13:9) | 24.1 the family |
27.0 the fork, the short road (13:17) | 28.4 the dark cloud of war at the end of the short road | 31.6 the people look back | 34.4 the wilderness road toward the Red Sea (13:18) | 36.0 Moses takes the bones of Joseph, the chest (13:19) |
42.4 the column goes on | 44.6 Etham, at the edge of the wilderness (13:20) | 47.6 the pillar of cloud by day (13:21) | 51.8 night, the pillar of fire | 55.6 faces in the firelight | 57.0 it never left its place (13:22) | 59.2 wide | 60.6 reflection.
Narration (real clip pauses): a1 0.5-6.94 | a2 7.9-14.11 | b1 15.2-21.14 | b2 22.4-25.82 | c1 28.0-34.22 | c2 36.0-42.22 | d1 44.6-51.2 | d2 52.8-58.17 | h1 61.8 | h2 66.8 | h3 72.9 | h4 78.4 | question 85.3-87.65.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose62_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 63 (Exodus 13, The Longer Road) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD speaks at dawn, a warm hush (a1) -> Moses and the people, remember this day, a soft timpani for the strong hand (a2) -> the family at the table, warm and unhurried, a bell for the sign on the hand (b1, b2) ->
the fork and the short road, a darker pad as the war cloud rises, then it clears (c1) -> the wilderness road and the bones of Joseph, a gentle forward pulse and a solemn motif (c2) -> Etham and the pillar of cloud, a luminous F-major lift (d1) -> night and the pillar of fire, warm brass (d2) ->
the reflection and question as before.
Outputs: out63/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out62', 'out63')
a = s.index('# ================================================================== 0 - 7.9  the LORD speaks')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 7.9  the LORD speaks at dawn: consecrate to me every firstborn, of people and of animals (13:1-2): a warm hush
pad(0.0, 8.2, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=900)
drone(0.0, 8.2, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.5, 7.4, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(2.0, 'C5', 2.4, .09, att=.6, bright=900); solo(4.8, 'A4', 2.2, .07, att=.6, bright=900); pno(6.2, 'C6', 2.0, .05, .40)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 3.7, .06)
# ================================================================== 7.9 - 14.6  Moses to the people: remember this day, by strength of hand the LORD brought you out of the house of slavery (13:3): gathered and steady, a soft strong beat for the hand
pad(7.8, 15.0, ['D2', 'A2', 'D3', 'F3'], .32, att=.9, bright=900)
drone(7.8, 15.0, FQ('D1'), .13, att=.9, rel=1.2)
choir(8.6, 14.2, ['D4', 'F4', 'A4'], .11, 'oo', att=1.3)
solo(9.4, 'F4', 2.4, .08, att=.6, bright=900); bell(10.6, 'D6', .05, d=4.6)
for m_ in ('D3', 'A3', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.9, rel=1.2, peak=1100), 11.0, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 11.3, .08); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 11.32, .07)
solo(12.6, 'A4', 2.2, .07, att=.6, bright=900)
# ================================================================== 14.6 - 27.2  unleavened bread seven days; when your son asks, tell him; a sign on your hand, a reminder on your forehead (13:6-9): warm and unhurried, the lamp-lit house
pad(14.4, 27.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1200)
drone(14.4, 27.6, FQ('F1'), .12, att=1.2, rel=1.4)
choir(15.2, 26.6, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=1.3)
solo(15.8, 'C5', 2.4, .09, att=.6, bright=1250); bell(17.0, 'F6', .06, d=4.6); pno(18.2, 'A5', 2.0, .06, .42); solo(19.8, 'A4', 2.4, .08, att=.6, bright=1200)
pno(21.0, 'C6', 2.0, .05, .40); bell(22.6, 'A6', .06, d=4.6); solo(23.0, 'C5', 2.6, .08, att=.7, bright=1250); bell(24.4, 'C7', .05, d=4.6); pno(25.4, 'F5', 2.0, .05, .42)
# ================================================================== 27.2 - 34.4  God did not lead them by the short road through the land of the Philistines, lest they see war and turn back (13:17): darker, a held breath as the cloud of war rises, then it clears
pad(27.0, 34.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=1.0, bright=700)
drone(27.0, 34.8, FQ('Bb1'), .14, att=1.0, rel=1.4)
trem_pad(27.8, 33.6, ['Db3', 'F3', 'A3'], .05, 5.2)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 28.5, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 28.52, .08)
solo(29.4, 'Db5', 2.4, .07, att=.7, bright=700); B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 31.0, .06)
choir(31.8, 34.8, ['Bb3', 'Db4', 'F4'], .10, 'oo', att=1.4)
bell(33.2, 'F6', .05, d=4.6)
# ================================================================== 34.4 - 44.6  God led them by the way of the wilderness toward the Red Sea; Moses took the bones of Joseph (13:18-19): a gentle forward pulse, a solemn motif for the bones
pad(34.2, 45.0, ['D2', 'A2', 'D3', 'F3'], .30, att=1.0, bright=850)
drone(34.2, 45.0, FQ('D1'), .13, att=1.0, rel=1.2)
choir(35.0, 43.6, ['D4', 'F4', 'A4'], .12, 'oo', att=1.3)
for k_, tt_ in enumerate((35.6, 37.4, 39.2, 41.0, 42.8)): B['timp'].add(S.timpani(FQ('D1' if k_ % 2 == 0 else 'A1'), 1.6, .8), tt_, .05 + .005 * k_)
solo(36.4, 'F4', 2.6, .08, att=.7, bright=850); solo(38.6, 'D4', 3.0, .08, att=.8, bright=800); bell(39.4, 'A6', .05, d=4.6); solo(41.6, 'A4', 2.4, .07, att=.7, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 38.6, .08); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 38.62, .07)
# ================================================================== 44.6 - 51.8  Etham at the edge of the wilderness; the LORD went before them in a pillar of cloud by day (13:20-21): a luminous F-major lift
pad(44.4, 52.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1200)
drone(44.4, 52.2, FQ('F1'), .13, att=1.0, rel=1.4)
choir(45.4, 51.8, ['F4', 'A4', 'C5'], .15, 'ah', att=1.3)
solo(45.8, 'C5', 2.4, .08, att=.6, bright=1250)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=1.0, rel=1.2, peak=1300), 47.6, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 47.7, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 47.72, .07)
bell(48.6, 'A6', .06, d=4.6); pno(49.6, 'C6', 2.0, .05, .42); bell(50.4, 'F6', .05, d=4.6)
# ================================================================== 51.8 - 60.6  night, a pillar of fire to give them light; it never left its place (13:21-22): warm brass, then quiet
pad(51.6, 61.0, ['Bb1', 'F2', 'Bb2', 'D3'], .34, att=.5, bright=1000)
drone(51.6, 61.0, FQ('Bb1'), .14, att=.5, rel=1.4)
choir(52.4, 60.6, ['Bb3', 'D4', 'F4'], .16, 'ah', att=1.0)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.8, rel=1.3, peak=1500), 52.0, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 51.9, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 51.92, .09)
solo(54.0, 'F5', 2.6, .08, att=.7, bright=1000); bell(55.4, 'Bb6', .05, d=4.6); solo(56.8, 'D5', 2.6, .07, att=.7, bright=950)
for m_ in ('Bb3', 'D4', 'F4', 'Bb4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.3, peak=1600), 57.1, .07, pan=-.2 + .1 * (nn(m_) % 4))
solo(58.6, 'A4', 2.2, .07, att=.6, bright=1000)
bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
assert 'out62' not in s and 'Episode 62' not in s
open(M + 'compose63_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose62_sfx.py').read()
s = s.replace('out62', 'out63')
s = rep(s, 'Episode 62 ambience', 'Episode 63 ambience')
s = rep(s, 'world62.js, main62.js, reflect62.js)', 'world63.js, main63.js, reflect63.js)')
a = s.index('# ---- Episode 62 palette')
b = s.index('# the reflection (shared set, re-timed to the Ep62 narration)')
scene = r'''# ---- Episode 63 palette: no new sounds (the crowd, flocks, footsteps, the chest's poles and the fire are in the shared set)
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 13). Times follow world63.js / main63.js / reflect63.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.8, 72.9, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep63 narration (h1 61.8, h2 66.8, h3 72.9, h4 78.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(27.4, 34.6, .05, 1.2)                                                                                                    # a stir of wind at the fork, as the dark cloud rises (13:17)
bird_bed(0.2, 14.4, .02, .012, 7)                                                                                                  # morning
cricket_bed(14.8, 27.6, [(0, 0), (1.6, .006), (10.6, .006), (12.6, 0)], 1.6)                                                      # the evening of the house
cicada_bed(27.0, 51.6, [(0, 0), (1.5, .005), (22.0, .005), (24.6, 0)], 1.6)                                                       # the dry day on the road
cricket_bed(51.4, 60.6, [(0, 0), (1.4, .010), (7.6, .012), (9.2, .012)], 1.4)                                                     # the night at Etham
murmur_bed(3.6, 14.6, .018, .8)                                                                                                    # the people gathered round Moses
murmur_bed(27.0, 33.8, .014, .8)                                                                                                   # the people at the fork
murmur_bed(34.4, 47.4, .024, 1.0)                                                                                                  # the column on the wilderness road
murmur_bed(52.0, 60.6, .016, 1.0)                                                                                                  # the camp at night
fire_bed(14.4, 27.6, [(0, 0), (1.0, .016), (11.4, .016), (13.2, 0)], 1.2)                                                          # the lamp of the house
fire_bed(51.6, 61.0, [(0, 0), (1.2, .022), (8.0, .022), (9.4, 0)], 1.2)                                                            # the fires of the camp and the pillar of fire
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.6  the LORD speaks to Moses (13:1): cloth, a low breath, a held riser
SFX.add(sfx_cloth(.9), 0.6, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 1.8, .03, 0); SFX.add(sfx_cloth(.9), 2.8, .02, .1)
# 3.6 - 7.6  the firstborn of people and of animals (13:2): bleats, a low, cloth
SFX.add(sfx_bleat(), 4.4, .012, -.3); SFX.add(sfx_cloth(.9), 5.0, .02, .1); SFX.add(sfx_moo(), 5.6, .012, .2); SFX.add(sfx_bleat(), 6.3, .010, .1); SFX.add(sfx_stone(), 7.0, .008, -.1)
# 7.6 - 11.0  Moses to the people (13:3): steps, cloth, a low breath
SFX.add(sfx_step(), 8.2, .016, -.1); SFX.add(sfx_cloth(.9), 8.8, .02, .2); SFX.add(sfx_low(), 9.6, .02, 0); SFX.add(sfx_cloth(.9), 10.4, .02, -.2)
# 11.0 - 14.6  by strength of hand the LORD brought you out: a held swell, a firm beat, cloth
SFX.add(sfx_grow(2.4), 11.0, .03, 0); SFX.add(sfx_thump(56, 1.6, .8), 12.4, .05, 0); SFX.add(sfx_cloth(.9), 13.4, .02, .1)
# 14.6 - 19.3  unleavened bread, the son asks (13:6-8): cloth, a clink of a cup, a small step
SFX.add(sfx_cloth(.9), 15.0, .02, -.2); SFX.add(sfx_clink(0), 15.8, .012, .2); SFX.add(sfx_cloth(.9), 16.8, .02, .1); SFX.add(sfx_cloth(.9), 18.0, .02, -.1); SFX.add(sfx_step(), 18.6, .014, .2)
# 19.3 - 24.1  the father tells; a sign on the hand (13:8-9): cloth, a cup, a low breath, a soft chime as the hand is raised
SFX.add(sfx_cloth(.9), 19.8, .02, .1); SFX.add(sfx_clink(0), 20.6, .010, -.2); SFX.add(sfx_low(), 21.0, .02, 0); SFX.add(sfx_cloth(.9), 22.6, .02, -.1); SFX.add(sfx_chime(), 23.2, .025, 0)
# 24.1 - 27.0  the family: cloth, a cup, a low breath as the light leaves the house
SFX.add(sfx_cloth(.9), 24.8, .02, .1); SFX.add(sfx_clink(0), 25.8, .010, .2); SFX.add(sfx_low(), 26.4, .03, 0)
# 27.0 - 31.6  the fork; the short road and the dark cloud of war (13:17): a held swell, a low breath, a heavy beat, a stone
SFX.add(sfx_grow(2.4), 28.3, .03, 0); SFX.add(sfx_low(), 29.0, .05, 0); SFX.add(sfx_thump(46, 2.0, .8), 29.8, .05, 0); SFX.add(sfx_stone(), 31.0, .008, .2)
# 31.6 - 34.4  the people look back: cloth, a low breath
SFX.add(sfx_cloth(.9), 32.2, .02, -.2); SFX.add(sfx_low(), 33.0, .03, 0); SFX.add(sfx_cloth(.9), 33.8, .02, .2)
# 34.4 - 38.6  the wilderness road (13:18): steps of the column, a bleat, cloth
for k_ in range(8): SFX.add(sfx_step(), 34.8 + .45 * k_, .020, -.2 + .06 * k_)
SFX.add(sfx_bleat(), 36.4, .010, .2); SFX.add(sfx_cloth(.9), 37.0, .02, 0)
for k_ in range(4): SFX.add(sfx_step(), 37.4 + .5 * k_, .018, .2 - .06 * k_)
# 38.6 - 42.4  the bones of Joseph (13:19): the poles creak, steps, a low breath
SFX.add(sfx_creak(1.6), 38.9, .010, 0)
for k_ in range(5): SFX.add(sfx_step(), 39.2 + .5 * k_, .018, -.1 + .05 * k_)
SFX.add(sfx_low(), 40.6, .03, 0); SFX.add(sfx_chime(), 41.8, .02, 0)
# 42.4 - 44.6  the column goes on: steps, cloth, a swell toward Etham
SFX.add(sfx_step(), 42.6, .016, .1); SFX.add(sfx_step(), 43.1, .016, -.1); SFX.add(sfx_cloth(.9), 43.4, .02, .1); SFX.add(sfx_grow(2.4), 43.6, .02, 0)
# 44.6 - 47.3  Etham (13:20): cloth, a step, a bleat, a cup
SFX.add(sfx_cloth(.9), 45.2, .02, -.1); SFX.add(sfx_step(), 45.6, .014, .1); SFX.add(sfx_bleat(), 46.0, .010, .2); SFX.add(sfx_clink(0), 46.8, .010, -.2)
# 47.3 - 51.8  the pillar of cloud by day (13:21): a riser, a held swell, a chime
SFX.add(sfx_riser(2.0), 47.0, .03, 0); SFX.add(sfx_grow(2.4), 47.4, .04, 0); SFX.add(sfx_chime(), 48.4, .03, 0); SFX.add(sfx_chime(), 49.4, .025, 0); SFX.add(sfx_low(), 50.4, .03, 0)
# 51.8 - 55.6  night; the pillar of fire (13:21): a kindling burst, a chime, cloth, a cup
SFX.add(sfx_burst(.8), 51.9, .012, 0); SFX.add(sfx_chime(), 52.0, .04, 0); SFX.add(sfx_cloth(.9), 53.6, .02, -.1); SFX.add(sfx_clink(0), 54.4, .010, .2)
# 55.6 - 60.6  faces in the firelight; it never left its place (13:22): a low breath, cloth, a chime into the reflection
SFX.add(sfx_low(), 55.8, .03, 0); SFX.add(sfx_cloth(.9), 56.4, .02, .1); SFX.add(sfx_low(), 57.2, .03, 0); SFX.add(sfx_chime(), 58.0, .025, 0); SFX.add(sfx_low(), 59.2, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep62 narration)', '# the reflection (shared set, re-timed to the Ep63 narration)')
for bad in ('Ep62', 'out62', 'world62', 'reflect62', 'Episode 62'):
    assert bad not in s, bad
open(M + 'compose63_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix62.py').read()
s = rep(s, 'Episode 62 final mix', 'Episode 63 final mix')
s = s.replace('out62', 'out63').replace('out_ep62', 'out_ep63').replace('ep62_', 'ep63_').replace('(Ep62, first pass', '(Ep63, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.9, 'b1': 15.2, 'b2': 22.4, 'c1': 28.0, 'c2': 36.0, 'd1': 44.6, 'd2': 52.8, 'h1': 61.8, 'h2': 66.8, 'h3': 72.9, 'h4': 78.4, 'i': 85.3}\n"
s = s.replace(old, new)
assert 'ep62' not in s and 'out62' not in s and 'Ep62' not in s, [m for m in ('ep62', 'out62', 'Ep62') if m in s]
open(M + 'mix63.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp62.py').read().replace('Ep62 (script unchanged', 'Ep63 (script unchanged', 1)
assert 'out62' not in s and 'ep62' not in s, 'lowtp62 has Ep62-specific paths'
open(M + 'lowtp63.py', 'w').write(s)
print('ok')
