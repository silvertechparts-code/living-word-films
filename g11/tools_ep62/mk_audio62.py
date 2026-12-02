"""Derive the Episode 62 audio scripts from Episode 61's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose62_music.py, compose62_sfx.py, mix62.py and lowtp62.py.  Run from anywhere:  python3 mk_audio62.py
Timeline (g11/src/world62.js, cams62.py): 0 the LORD speaks to Moses and Aaron, the first month (12:1-2) | 3.4 the tenth day, a household takes a lamb (12:3) | 7.5 twilight of the fourteenth day, the doors open (12:6) | 10.8 the blood on the doorposts and lintel (12:7; marks 12.5, 12.95, 13.3) |
14.0 the meal: roasted, unleavened bread, bitter herbs (12:8) | 17.2 dressed for travel (12:11) | 20.2 the LORD's Passover | 22.0 I will pass through Egypt this night (12:12) | 24.8 when I see the blood I will pass over you (12:13) |
28.0 Moses tells the elders (12:21) | 30.2 the people bow (12:27) | 32.6 they stay in until morning, the door closes (12:22) | 36.0 at midnight (12:29) | 38.5 the LORD struck down every firstborn | 40.6 a loud wailing, no house without its dead (12:30) |
44.0 Pharaoh calls Moses and Aaron (12:31) | 47.6 leave | 49.4 take your flocks too (12:32) | 52.3 they left Rameses (12:37) | 54.6 six hundred thousand men on foot | 56.9 besides children | 59.0 a mixed crowd (12:38) | 60.6 reflection.
Narration (real clip pauses): a1 0.5-6.95 | a2 7.9-13.16 | b1 14.15-21.23 | b2 22.2-27.24 | c1 28.25-35.03 | c2 36.1-43.98 | d1 45.1-51.35 | d2 52.5-59.74 | h1 61.8 | h2 66.8 | h3 72.9 | h4 78.4 | question 85.3-87.02.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose61_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 62 (Exodus 12, The Night of the Passover) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the month begins, a warm hush (a1) -> twilight and the blood on the doorposts, three soft timpani for the three marks (a2) -> the meal, warm and watchful (b1) -> the LORD passes through, a dark pad with a slow weight (b2) ->
Moses tells the elders, the people bow, a hushed choir (c1) -> midnight, the firstborn struck, the wailing, a mournful held choir (c2) -> Pharaoh calls Moses and Aaron, rising brass and timpani (d1) -> they leave Rameses, a hopeful F-major lift to six hundred thousand men, then quiet (d2) -> the reflection and question as before.
Outputs: out62/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out61', 'out62')
a = s.index('# ================================================================== 0 - 7.6  the LORD: one more blow')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 7.9  the LORD speaks, this month begins your year, the tenth day, a household takes a lamb (12:1-3): a warm hush under the thin crescent
pad(0.0, 8.2, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=900)
drone(0.0, 8.2, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.5, 7.4, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(1.8, 'C5', 2.4, .09, att=.6, bright=900); solo(4.6, 'A4', 2.2, .07, att=.6, bright=900); pno(6.2, 'C6', 2.0, .05, .40)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 3.3, .07)
# ================================================================== 7.9 - 14.2  twilight on the fourteenth day, the blood on the doorposts and the lintel (12:6-7): darker, a held breath; three soft timpani for the three marks
pad(7.8, 14.6, ['D2', 'A2', 'D3', 'F3'], .32, att=.8, bright=800)
drone(7.8, 14.6, FQ('D1'), .13, att=.8, rel=1.2)
trem_pad(9.0, 13.8, ['D3', 'A3', 'F4'], .05, 5.2)
solo(10.2, 'F4', 2.2, .08, att=.6, bright=850); bell(11.4, 'D6', .05, d=4.6)
for tt_, g_ in ((12.5, .09), (12.95, .09), (13.3, .10)): B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), tt_, g_)
B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 12.52, .08)
# ================================================================== 14.2 - 22.0  the meal, roasted, with unleavened bread and bitter herbs, dressed for travel, the LORD's Passover (12:8-11): warm and watchful, the lamp-lit house
pad(14.0, 22.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1200)
choir(14.6, 21.8, ['F3', 'A3', 'C4', 'F4'], .16, 'ah', att=1.2)
solo(15.4, 'C5', 2.4, .09, att=.6, bright=1250); bell(16.6, 'F6', .06, d=4.6); pno(18.0, 'A5', 2.0, .06, .42); bell(19.4, 'A6', .05, d=4.6); pno(20.4, 'C6', 2.0, .05, .40)
# ================================================================== 22.0 - 28.2  I will pass through Egypt this night; when I see the blood I will pass over you (12:12-13): a dark pad with a slow weight, a last light at the end
pad(22.0, 28.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=1.0, bright=700)
drone(22.0, 28.6, FQ('Bb1'), .15, att=1.0, rel=1.4)
trem_pad(22.6, 27.6, ['Db3', 'F3', 'A3'], .05, 5.0)
for k_, tt_ in enumerate((22.6, 24.4, 26.2)): B['timp'].add(S.timpani(FQ('Bb1' if k_ % 2 == 0 else 'F1'), 1.8, .7), tt_, .07)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.0), 22.62, .08)
solo(24.0, 'Db5', 2.2, .07, att=.7, bright=700)
choir(25.6, 28.2, ['Bb3', 'Db4', 'F4'], .10, 'oo', att=1.4)
bell(27.0, 'F6', .05, d=4.6)
# ================================================================== 28.2 - 36.0  Moses tells the elders, the people bow and stay in until morning (12:21-27): hushed and solemn, a slow beat as the door closes
pad(28.0, 36.4, ['D2', 'A2', 'D3', 'F3'], .30, att=1.0, bright=800)
drone(28.0, 36.4, FQ('D1'), .13, att=1.0, rel=1.2)
choir(29.0, 35.6, ['D4', 'F4', 'A4'], .12, 'oo', att=1.3)
solo(30.4, 'F4', 2.4, .08, att=.7, bright=850); solo(33.4, 'D4', 2.4, .07, att=.7, bright=800); bell(31.6, 'A6', .05, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 30.4, .07); B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 33.8, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 33.82, .08)
# ================================================================== 36.0 - 44.4  at midnight the LORD struck down every firstborn, a loud wailing, no house without its dead (12:29-30): a mournful held choir, no wail in the effects
pad(35.8, 44.6, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .38, att=1.0, bright=800)
drone(35.8, 44.6, FQ('Bb1'), .14, att=1.0, rel=1.4)
choir(36.4, 43.6, ['Bb3', 'Db4', 'F4'], .22, 'oo', att=1.3, rel=1.8)
choir(38.4, 43.4, ['F4', 'Bb4'], .12, 'oo', att=1.4)
trem_pad(36.6, 43.4, ['Db3', 'F3', 'Bb3'], .05, 5.2)
solo(37.4, 'Db5', 3.0, .08, att=.9, bright=700); solo(40.8, 'F4', 2.6, .07, att=.8, bright=700); bell(39.0, 'Db6', .04, d=4.6)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 36.2, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 36.22, .10)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 38.7, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 38.72, .11)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 42.2, .08)
# ================================================================== 44.4 - 52.4  Pharaoh calls Moses and Aaron by night: leave, take your flocks too (12:31-32): rising tension, brass and timpani
pad(44.2, 52.6, ['G2', 'D3', 'G3', 'Bb3'], .32, att=.5, bright=900)
drone(44.2, 52.6, FQ('G1'), .13, att=.5, rel=1.2)
trem_pad(44.6, 49.6, ['D3', 'A3', 'F4'], .06, 5.8)
B['timp'].add(S.timpani(FQ('G1'), 2.2, .8), 45.2, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 45.22, .10)
solo(46.0, 'Bb4', 2.2, .08, att=.6, bright=900)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1300), 47.9, .08, pan=-.2 + .1 * (nn(m_) % 4))
for k_, (tt_, g_) in enumerate(((49.0, .08), (49.8, .09), (50.4, .10), (50.9, .12), (51.3, .13), (51.7, .14))): B['timp'].add(S.timpani(FQ('G1' if k_ % 2 == 0 else 'D1'), 1.4, .8), tt_, g_)
# ================================================================== 52.4 - 60.6  they left Rameses, six hundred thousand men on foot, besides children, a mixed crowd (12:37-38): a hopeful lift in F major, then quiet
pad(52.2, 61.0, ['F2', 'C3', 'F3', 'A3'], .34, att=1.0, bright=1000)
drone(52.2, 61.0, FQ('F1'), .14, att=1.0, rel=1.4)
choir(53.4, 60.6, ['F4', 'A4', 'C5'], .16, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1200), 54.6, .07, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('C3', 'F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.3, peak=1700), 56.8, .09, pan=-.2 + .1 * (nn(m_) % 4))
for k_, tt_ in enumerate((53.0, 54.0, 55.0, 56.0)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C1'), 1.4, .8), tt_, .06 + .01 * k_)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .9), 56.9, .11); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 56.92, .11)
solo(58.0, 'A4', 2.2, .08, att=.6, bright=1000)
bell(59.6, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
assert 'out61' not in s
open(M + 'compose62_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose61_sfx.py').read()
s = s.replace('out61', 'out62')
s = rep(s, 'Episode 61 ambience', 'Episode 62 ambience')
s = rep(s, 'world61.js, main61.js, reflect61.js)', 'world62.js, main62.js, reflect62.js)')
a = s.index('# ---- Episode 61 palette')
b = s.index('# the reflection (shared set, re-timed to the Ep61 narration)')
scene = r'''# ---- Episode 62 palette: no new sounds (the doors, lamb, flocks and footsteps are in the shared set)
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 12). Times follow world62.js / main62.js / reflect62.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.8, 72.9, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep62 narration (h1 61.8, h2 66.8, h3 72.9, h4 78.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(38.2, 43.6, .06, 1.0)                                                                                                    # a stir of wind as the firstborn are struck (12:29-30)
bird_bed(0.2, 7.8, .02, .012, 5)                                                                                                   # sunset, the first month
cricket_bed(7.5, 60.6, [(0, 0), (1.6, .008), (6.5, .012), (30.0, .012), (31.0, .004), (36.5, .004), (37.6, .010), (53.1, .008)], 1.6)   # the night; it falls away for the wailing (38.5-44.0) and returns
murmur_bed(7.5, 10.9, .016, .8)                                                                                                    # the households at their doors, twilight
murmur_bed(28.0, 32.4, .014, .8)                                                                                                   # the elders, then the people bowing
murmur_bed(52.3, 60.6, .03, 1.0)                                                                                                   # the people leaving Rameses
fire_bed(11.6, 22.6, [(0, 0), (1.0, .016), (9.0, .016), (11.0, 0)], 1.2)                                                           # the lamp of the house at the meal
fire_bed(32.6, 36.2, [(0, 0), (.6, .010), (2.6, .010), (3.6, 0)], 1.0)                                                             # the lamp behind the closed door
fire_bed(38.0, 44.6, [(0, 0), (1.0, .014), (5.4, .014), (6.6, 0)], 1.0)                                                            # the torches at the gate of Egypt
fire_bed(43.6, 52.8, [(0, 0), (1.2, .014), (8.0, .014), (9.2, 0)], 1.2)                                                            # the torches of Pharaoh's house
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.4  the LORD speaks to Moses and Aaron (12:1): cloth, a low breath, a held riser
SFX.add(sfx_cloth(.9), 0.6, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 1.8, .03, 0); SFX.add(sfx_cloth(.9), 2.8, .02, .1)
# 3.4 - 7.5  the tenth day: a household takes a lamb (12:3): a bleat, cloth, a small stone
SFX.add(sfx_bleat(), 4.4, .012, -.2); SFX.add(sfx_cloth(.9), 5.0, .02, .1); SFX.add(sfx_bleat(), 5.8, .010, .2); SFX.add(sfx_stone(), 6.8, .008, -.1)
# 7.5 - 10.8  twilight, the doors open: a creak, a clink of a jar, cloth
SFX.add(sfx_creak(1.6), 7.2, .010, -.2); SFX.add(sfx_cloth(.9), 8.2, .02, -.2); SFX.add(sfx_clink(0), 9.2, .012, .2); SFX.add(sfx_cloth(.9), 10.0, .02, .2)
# 10.8 - 14.0  the blood on the doorposts and the lintel (12:7): a low breath, three soft dabs of the hyssop (12.5, 12.95, 13.3)
SFX.add(sfx_low(), 11.6, .03, 0); SFX.add(sfx_cloth(.6), 12.5, .016, -.1); SFX.add(sfx_cloth(.6), 12.95, .016, .1); SFX.add(sfx_cloth(.6), 13.3, .016, 0)
# 14.0 - 22.0  the meal (12:8-11): the roast catches, cups clink, belts and sandals, the lamb is shared
SFX.add(sfx_burst(.8), 14.0, .012, 0); SFX.add(sfx_cloth(.9), 15.4, .02, -.2); SFX.add(sfx_clink(0), 16.2, .012, .2); SFX.add(sfx_cloth(.9), 17.6, .02, .1)
SFX.add(sfx_cloth(.9), 18.4, .02, -.1); SFX.add(sfx_step(), 19.0, .016, .1); SFX.add(sfx_step(), 19.5, .016, -.1); SFX.add(sfx_clink(0), 20.2, .010, 0); SFX.add(sfx_cloth(.9), 21.0, .02, .1)
# 22.0 - 28.0  I will pass through Egypt this night (12:12-13): a held swell, a low breath, a heavy beat, a last soft chime where the blood is seen
SFX.add(sfx_grow(2.4), 22.2, .03, 0); SFX.add(sfx_low(), 22.8, .05, 0); SFX.add(sfx_thump(48, 1.8, .8), 24.4, .05, 0); SFX.add(sfx_low(), 25.6, .04, 0); SFX.add(sfx_chime(), 27.0, .03, 0)
# 28.0 - 32.6  Moses tells the elders, the people bow (12:21-27): footsteps, cloth as they bow
SFX.add(sfx_cloth(.9), 28.6, .02, -.1); SFX.add(sfx_step(), 29.2, .016, .1); SFX.add(sfx_step(), 29.7, .016, -.1)
SFX.add(sfx_cloth(.9), 30.6, .02, -.2); SFX.add(sfx_cloth(.9), 31.2, .02, .2); SFX.add(sfx_cloth(.9), 31.8, .02, 0)
# 32.6 - 36.0  they stay in until morning (12:22): the doors creak shut, a firm beat, a low breath
SFX.add(sfx_creak(1.6), 33.3, .012, 0); SFX.add(sfx_thump(62, 1.0, .9), 33.8, .03, 0); SFX.add(sfx_low(), 34.5, .04, 0)
# 36.0 - 38.5  at midnight (12:29): a held swell and a heavy beat
SFX.add(sfx_grow(2.4), 36.0, .03, 0); SFX.add(sfx_thump(46, 2.0, .8), 36.3, .06, 0); SFX.add(sfx_low(), 37.0, .04, 0)
# 38.5 - 44.0  the LORD struck down every firstborn, a loud wailing (12:29-30): no wailing sound; a heavy beat, a low breath, a creak, a distant weight
SFX.add(sfx_thump(44, 2.2, .9), 38.7, .07, 0); SFX.add(sfx_low(), 39.2, .05, 0); SFX.add(sfx_creak(1.6), 40.0, .01, -.2); SFX.add(sfx_grow(2.4), 41.0, .03, 0)
SFX.add(sfx_low(), 42.0, .05, 0); SFX.add(sfx_thump(46, 2.0, .8), 42.4, .06, 0)
# 44.0 - 49.4  Pharaoh calls Moses and Aaron, leave (12:31): a low breath, cloth, a stone, a firm beat
SFX.add(sfx_low(), 44.4, .04, 0); SFX.add(sfx_cloth(.9), 45.2, .02, -.2); SFX.add(sfx_stone(), 46.0, .008, .2); SFX.add(sfx_thump(56, 1.6, .8), 47.0, .04, 0); SFX.add(sfx_cloth(.9), 48.0, .02, .2)
# 49.4 - 52.3  take your flocks too (12:32): bleats and a low
SFX.add(sfx_bleat(), 49.8, .012, -.3); SFX.add(sfx_cloth(.9), 50.2, .02, 0); SFX.add(sfx_moo(), 50.5, .014, .2); SFX.add(sfx_bleat(), 51.0, .010, .1); SFX.add(sfx_bleat(), 51.6, .010, -.1)
# 52.3 - 60.6  they left Rameses, six hundred thousand men on foot (12:37-38): steps of the column, flocks, a swell as the multitude is seen, a low breath and a chime into the reflection
for k_ in range(8): SFX.add(sfx_step(), 52.6 + .45 * k_, .020, -.2 + .06 * k_)
SFX.add(sfx_bleat(), 53.6, .010, .2); SFX.add(sfx_moo(), 54.4, .012, -.2); SFX.add(sfx_cloth(.9), 55.0, .02, 0); SFX.add(sfx_grow(2.4), 56.2, .03, 0)
for k_ in range(6): SFX.add(sfx_step(), 56.4 + .5 * k_, .018, .2 - .06 * k_)
SFX.add(sfx_bleat(), 58.0, .010, 0); SFX.add(sfx_low(), 59.0, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep61 narration)', '# the reflection (shared set, re-timed to the Ep62 narration)')
for bad in ('Ep61', 'out61', 'world61', 'reflect61', 'Episode 61', 'grind_bed(2'):
    assert bad not in s, bad
open(M + 'compose62_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix61.py').read()
s = rep(s, 'Episode 61 final mix', 'Episode 62 final mix')
s = s.replace('out61', 'out62').replace('out_ep61', 'out_ep62').replace('ep61_', 'ep62_').replace('(Ep61, first pass', '(Ep62, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.9, 'b1': 14.15, 'b2': 22.2, 'c1': 28.25, 'c2': 36.1, 'd1': 45.1, 'd2': 52.5, 'h1': 61.8, 'h2': 66.8, 'h3': 72.9, 'h4': 78.4, 'i': 85.3}\n"
s = s.replace(old, new)
assert 'ep61' not in s and 'out61' not in s and 'Ep61' not in s, [m for m in ('ep61', 'out61', 'Ep61') if m in s]
open(M + 'mix62.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp61.py').read().replace('Ep61 (script unchanged', 'Ep62 (script unchanged', 1)
open(M + 'lowtp62.py', 'w').write(s)
print('ok')
