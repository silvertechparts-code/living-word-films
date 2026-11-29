"""Derive the Episode 56 audio scripts from Episode 55's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose56_music.py, compose56_sfx.py, mix56.py and lowtp56.py.  Run from anywhere:  python3 mk_audio56.py
Timeline (g11/src/world56.js, cams56.py): 0 the LORD speaks, the shaft of light (6:1) | 3.0 Pharaoh will let them go | 6.0 the altars: I am the LORD, God Almighty to Abraham, Isaac, Jacob (6:2-3) |
11.9 by my name | 16.1 the covenant, I remember (6:4-5) | 19.1 the groaning in the brick yard | 22.2 tell them: I will free you (6:6) | 27.2 the outstretched arm |
30.8 my people, your God (6:7) | 34.0 you will know I am the LORD | 37.5 the land I swore (6:8) | 41.1 Moses told them (6:9) | 44.0 they did not listen, worn down |
47.0 go to Pharaoh (6:11) | 50.1 Israel did not listen (6:12) | 52.4 how will Pharaoh? | 54.8 Aaron and Moses (6:13, 6:26-27), dusk | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose55_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 56 (Exodus 6, I Will Free You) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD speaks at the prayer place and Pharaoh stands firm (a1) -> I am the LORD, the God of the fathers, the covenant remembered (a2, b1) -> the groaning in the yard, then the promises
rise: I will free you, an outstretched arm, my people, your God (b2, c1) -> the land sworn; Moses tells the people but worn down they do not listen (c2) -> go to Pharaoh, how will he listen? (d1) ->
Moses and Aaron together at dusk (d2) -> the reflection and question as before.
Outputs: out56/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out55', 'out56')
a = s.index("# ================================================================== 0 - 3.6  Moses and Aaron before Pharaoh (5:1)")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.0  the LORD speaks to Moses (6:1): a hushed, sacred opening under a shaft of light
pad(0.0, 3.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1000)
choir(0.3, 3.3, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=1.0)
bell(0.9, 'F6', .09, d=4.6); solo(1.4, 'C5', 2.0, .10, att=.5, bright=1100)
# ================================================================== 3.0 - 6.0  Pharaoh will let them go (6:1): the throne, low brass and a drum
pad(3.0, 6.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=800)
drone(3.0, 6.4, FQ('D1'), .16, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 3.15, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 3.18, .13)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1000), 3.7, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(4.4, 'F4', 1.8, .10, att=.5, bright=850)
# ================================================================== 6.0 - 11.9  I am the LORD; to Abraham, Isaac and Jacob as God Almighty (6:2-3): the altars, majestic
pad(5.8, 12.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.8, bright=1500)
choir(6.4, 12.0, ['F3', 'Bb3', 'D4', 'F4'], .24, 'ah', att=.9)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 6.45, .13); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 6.48, .13)
bell(7.6, 'F6', .08, d=4.6); solo(8.0, 'D5', 2.4, .12, att=.4, bright=1400); pno(9.2, 'A5', 2.2, .08, .44)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 2.6, att=.4, rel=1.2, peak=1700), 10.8, .10, pan=-.2 + .1 * (nn(m_) % 4))
bell(10.9, 'C7', .08, d=4.4)
# ================================================================== 11.9 - 16.1  by my name, the LORD, I was not known to them (6:3): sparse, searching
pad(11.9, 16.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=900)
solo(12.6, 'A4', 2.0, .10, att=.5, bright=900); pno(13.6, 'F4', 2.0, .06, .38); solo(14.4, 'G4', 1.8, .09, att=.5, bright=900); bell(15.2, 'D6', .05, d=4.6)
# ================================================================== 16.1 - 19.1  I made my covenant, I remember it (6:4-5): warm and steady
pad(16.1, 19.4, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.8, bright=1000)
choir(16.3, 19.2, ['G3', 'Bb3', 'D4'], .16, 'oo', att=1.0)
solo(16.6, 'D5', 2.2, .11, att=.5, bright=1100); pno(17.8, 'Bb4', 2.0, .07, .40); bell(18.2, 'D6', .05, d=4.6)
# ================================================================== 19.1 - 22.2  I have heard Israel's groaning (6:5): the brick yard at dusk, a tremble under low brass
trem_pad(19.1, 22.6, ['D3', 'A3', 'F4'], .07, 5.6)
pad(19.1, 22.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 19.25, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1000), 20.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(20.4, 'Db5', 2.0, .10, att=.5, bright=900); bell(21.6, 'Db6', .05, d=4.6)
# ================================================================== 22.2 - 27.2  tell them: I will free you, deliver you, (6:6): hope rises
pad(22.2, 27.6, ['F2', 'C3', 'F3', 'A3'], .34, att=.9, bright=1200)
choir(22.6, 27.4, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .6), 23.2, .09)
solo(23.0, 'C5', 2.2, .12, att=.5, bright=1300); bell(23.4, 'F6', .08, d=4.6); pno(24.6, 'A5', 2.2, .07, .44); bell(26.2, 'C7', .07, d=4.4)
# ================================================================== 27.2 - 30.8  redeem you with an outstretched arm (6:6): the swell, brass and a drum
pad(27.0, 31.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .40, att=.6, bright=1700)
choir(27.3, 31.0, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.7)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.4, rel=1.3, peak=1800), 28.5, .11, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 28.55, .14); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 28.58, .15)
bell(28.7, 'F6', .09, d=4.6); solo(29.4, 'D5', 2.2, .13, att=.4, bright=1500)
# ================================================================== 30.8 - 34.0  I will take you as my people, and be your God (6:7): tender
pad(30.8, 34.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1100)
choir(31.0, 34.2, ['F3', 'A3', 'C4'], .18, 'oo', att=1.0)
solo(31.2, 'A4', 2.0, .11, att=.5, bright=1100); pno(32.0, 'C5', 2.0, .07, .42); bell(32.8, 'F6', .07, d=4.6)
# ================================================================== 34.0 - 37.5  you will know that I am the LORD (6:7): a glowing pad
pad(34.0, 37.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.8, bright=1400)
choir(34.2, 37.5, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.9)
solo(34.6, 'D5', 2.4, .12, att=.4, bright=1400); bell(35.4, 'C7', .07, d=4.4); pno(36.4, 'F5', 2.2, .07, .44)
# ================================================================== 37.5 - 41.1  the land I swore to give (6:8): wide and sparse
pad(37.5, 41.5, ['F2', 'C3', 'F3', 'A3'], .24, att=1.0, bright=1100)
solo(37.8, 'F4', 2.0, .10, att=.5, bright=1100); bell(38.6, 'A6', .07, d=4.6); pno(39.4, 'C5', 2.0, .06, .40); solo(40.0, 'A4', 1.8, .09, att=.5, bright=1000); bell(40.6, 'F6', .06, d=4.6)
# ================================================================== 41.1 - 44.0  Moses told the Israelites (6:9): gentle, then a held breath
pad(41.1, 44.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.7, bright=900)
solo(41.6, 'D5', 2.0, .10, att=.5, bright=950); pno(42.6, 'Bb4', 2.0, .06, .38); bell(43.2, 'D6', .05, d=4.6)
# ================================================================== 44.0 - 47.0  they did not listen, worn down by slavery (6:9): heavy, falling
pad(44.0, 47.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=750)
drone(44.0, 47.4, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .7), 44.2, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 44.22, .11); solo(45.0, 'F4', 2.2, .10, att=.6, bright=800)
# ================================================================== 47.0 - 50.1  go to Pharaoh (6:11): firm, low brass
pad(46.8, 50.4, ['Bb1', 'F2', 'Bb2', 'Db3'], .36, att=.3, bright=1000)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 47.3, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 47.33, .12)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.4, att=.4, rel=1.1, peak=1100), 47.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(48.6, 'Db5', 1.8, .09, att=.4, bright=900)
# ================================================================== 50.1 - 52.4  Israel did not listen to me (6:12): weary
pad(50.1, 52.8, ['G2', 'D3', 'G3', 'Bb3'], .24, att=.6, bright=850)
solo(50.5, 'D5', 2.0, .10, att=.5, bright=900); pno(51.6, 'A4', 1.8, .06, .38)
# ================================================================== 52.4 - 54.8  how will Pharaoh listen to me? (6:12): a held tension under the throne
trem_pad(52.4, 55.0, ['D3', 'A3', 'F4'], .07, 5.6)
pad(52.4, 55.2, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=850)
drone(52.4, 55.2, FQ('D1'), .15, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 52.55, .11); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 52.58, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.2, att=.6, rel=1.1, peak=1000), 53.2, .08, pan=-.1 + .1 * (nn(m_) % 4))
bell(54.2, 'D6', .05, d=4.6)
# ================================================================== 54.8 - 60.6  Moses and Aaron stand together, dusk (6:13, 6:26-27); I will free you: a warm swell into the reflection
pad(54.8, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.2, bright=1200)
choir(55.2, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.2)
solo(55.6, 'D5', 2.4, .12, att=.5, bright=1300); bell(56.0, 'F6', .09, d=4.6); pno(57.0, 'A5', 2.2, .08, .46); solo(58.0, 'F5', 2.2, .11, att=.5, bright=1200)
bell(58.8, 'C7', .07, d=4.4); pno(59.4, 'F5', 2.2, .07, .44)

'''
s = s[:a] + story + s[b:]
open(M + 'compose56_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose55_sfx.py').read()
s = rep(s, 'Episode 55 ambience', 'Episode 56 ambience').replace('out55', 'out56')
s = rep(s, '(g11/src/world55.js, main55.js, reflect55.js)', '(g11/src/world56.js, main56.js, reflect56.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 5)')
b = s.index('# the reflection (shared set, re-timed to the Ep55 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 6). Times follow world56.js / main56.js / reflect56.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 69.0, 74.2, 79.6, 85.0, 90.0]))   # shared reflection timings -> Ep56 narration (h1 61.8, h2 69.0, h3 74.2, h4 79.6)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open meadow and the road
cricket_bed(0.0, 19.4, [(0, .004), (1.5, .018), (8.0, .022), (18.0, .018)], 1.5)                                                  # dusk at the prayer place
murmur_bed(19.1, 22.4, .045, 1.0)                                                                                                 # the brick yard
murmur_bed(22.2, 47.2, .035, 1.4)                                                                                                 # the people on the road
stream_bed(37.0, 47.6, [(0, 0), (1.5, .02), (8.0, .02), (10.6, 0)], 1.0)                                                          # the river
cricket_bed(47.0, 62.0, [(0, 0), (2.0, .02), (8.0, .026), (14.0, .022)], 1.5)                                                     # dusk again
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.0  the LORD speaks (6:1): the voice of light swells, a chime
SFX.add(sfx_grow(2.0), 0.1, .05, 0); SFX.add(sfx_chime(), 0.9, .05, 0); SFX.add(sparkle(1.0, 610), 1.8, .04, 0); SFX.add(sfx_cloth(.9), 2.4, .02, 0)
# 3.0 - 6.0  Pharaoh on his throne: a low beat, stone, cloth
SFX.add(sfx_low(), 3.1, .04, 0); SFX.add(sfx_thump(52, 1.6, .7), 3.9, .05, 0); SFX.add(sfx_cloth(.9), 4.6, .025, 0); SFX.add(sfx_stone(), 5.2, .012, .1)
# 6.0 - 11.9  I am the LORD (6:2-3): the altars, chimes and stone
SFX.add(sfx_chime(), 6.4, .05, 0); SFX.add(sfx_stone(), 7.4, .01, -.1); SFX.add(sfx_stone(), 9.0, .01, .1); SFX.add(sparkle(1.0, 6310), 10.9, .04, 0); SFX.add(sfx_chime(), 11.0, .04, 0)
# 11.9 - 16.1  by my name (6:3): cloth, a low breath
SFX.add(sfx_cloth(.9), 12.6, .025, 0); SFX.add(sfx_low(), 13.6, .03, 0)
# 16.1 - 19.1  the covenant, I remember it (6:4-5): a chime, sparkle
SFX.add(sfx_chime(), 17.0, .04, 0); SFX.add(sparkle(1.0, 6540), 17.4, .03, 0); SFX.add(sfx_cloth(.9), 18.4, .02, 0)
# 19.1 - 22.2  the groaning (6:5): bricks laid, loads set down, low groans
SFX.add(sfx_low(), 19.3, .04, 0)
for k_ in range(5): SFX.add(sfx_clack(k_), 19.4 + .55 * k_, .007, -.3 + .15 * k_)
SFX.add(sfx_sack(.7), 20.2, .02, .1)
SFX.add(formant_voice(120, .8, [(450, 700), (900, 1300)], vib=3, drop=.3, g=1.0), 20.6, .03, -.3); SFX.add(formant_voice(130, .7, [(450, 700), (900, 1300)], vib=3, drop=.3, g=1.0), 21.5, .03, .3)
# 22.2 - 27.2  tell them: I will free you (6:6): cloth, a chime, the loads laid down
SFX.add(sfx_cloth(.9), 22.7, .02, 0); SFX.add(sfx_chime(), 24.0, .04, 0); SFX.add(sfx_sack(.7), 25.2, .03, 0); SFX.add(sfx_earth(.8), 25.4, .01, 0); SFX.add(sparkle(1.0, 6260), 26.0, .03, 0)
# 27.2 - 30.8  an outstretched arm (6:6): the swell, a hard beat, a chime
SFX.add(sfx_grow(2.0), 27.0, .05, 0); SFX.add(sfx_thump(55, 1.6, .7), 28.6, .06, 0); SFX.add(sfx_chime(), 28.7, .05, 0); SFX.add(sparkle(1.0, 6290), 29.0, .04, 0)
# 30.8 - 34.0  my people, your God (6:7): cloth, a chime
SFX.add(sfx_cloth(.9), 31.6, .02, 0); SFX.add(sfx_chime(), 32.7, .04, 0)
# 34.0 - 37.5  you will know that I am the LORD (6:7): a rising glow
SFX.add(sfx_grow(2.0), 34.0, .04, 0); SFX.add(sfx_chime(), 34.4, .04, 0); SFX.add(sparkle(1.0, 6350), 35.5, .03, 0)
# 37.5 - 41.1  the land (6:8): distant birds, cloth
bird_bed(37.5, 45.5, .02, .014, 5); SFX.add(sfx_cloth(.9), 39.0, .02, 0)
# 41.1 - 44.0  Moses told them (6:9): cloth, a low breath
SFX.add(sfx_cloth(.9), 41.6, .02, 0); SFX.add(sfx_low(), 43.0, .03, 0)
# 44.0 - 47.0  they did not listen, worn down (6:9): a low beat, steps going away
SFX.add(sfx_low(), 44.4, .04, 0)
for k_ in range(8): SFX.add(sfx_step(), 44.6 + .3 * k_, .005, -.3 + .08 * k_)
# 47.0 - 50.1  go to Pharaoh (6:11): a firm beat, cloth
SFX.add(sfx_thump(52, 1.4, .6), 47.3, .05, 0); SFX.add(sfx_low(), 47.5, .04, 0); SFX.add(sfx_cloth(.9), 48.0, .025, 0)
# 50.1 - 52.4  Israel did not listen (6:12): a low breath, cloth
SFX.add(sfx_low(), 50.6, .03, 0); SFX.add(sfx_cloth(.9), 51.4, .02, 0)
# 52.4 - 54.8  how will Pharaoh listen? (6:12): the throne, a hard beat, stone
SFX.add(sfx_thump(50, 1.6, .7), 52.6, .05, 0); SFX.add(sfx_low(), 52.5, .04, 0); SFX.add(sfx_stone(), 53.5, .012, .1)
# 54.8 - 60.6  Moses and Aaron at dusk (6:13, 6:26-27): a warm swell into the reflection
SFX.add(sfx_grow(2.4), 55.2, .05, 0); SFX.add(sfx_chime(), 55.9, .05, 0); SFX.add(sparkle(1.0, 5590), 56.2, .04, 0); SFX.add(sfx_cloth(.9), 57.0, .02, 0)
SFX.add(sfx_chime(), 58.4, .05, 0); SFX.add(sparkle(1.0, 5880), 58.7, .04, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep55 narration)', '# the reflection (shared set, re-timed to the Ep56 narration)')
open(M + 'compose56_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix55.py').read()
s = s.replace('Episode 55 final mix', 'Episode 56 final mix').replace('out55', 'out56').replace('out_ep55', 'out_ep56').replace('ep55_', 'ep56_').replace('(Ep55, first pass', '(Ep56, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 6.3, 'b1': 16.3, 'b2': 22.4, 'c1': 31.0, 'c2': 37.7, 'd1': 47.2, 'd2': 55.0, 'h1': 61.8, 'h2': 69.0, 'h3': 74.2, 'h4': 79.6, 'i': 85.3}\n"
s = s.replace(old, new)
xm = "_XM = [(0, 0), (74.2, 0), (74.6, -4.0), (77.7, -4.0), (78.3, 0), (79.2, 0), (79.5, -4.5), (82.0, -4.5), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]"
xs = "_XS = [(0, 0), (74.2, 0), (74.6, -4.5), (77.7, -4.5), (78.3, 0), (79.2, 0), (79.5, -4.0), (82.0, -4.0), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
open(M + 'mix56.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp55.py').read().replace('Ep55 (script unchanged', 'Ep56 (script unchanged', 1)
open(M + 'lowtp56.py', 'w').write(s)
print('ok')
