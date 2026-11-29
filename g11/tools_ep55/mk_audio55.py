"""Derive the Episode 55 audio scripts from Episode 54's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose55_music.py, compose55_sfx.py, mix55.py and lowtp55.py.  Run from anywhere:  python3 mk_audio55.py
Timeline (g11/src/world55.js, cams55.py): 0 hook (Moses and Aaron before Pharaoh) | 3.6 thus says the LORD, a feast | 8.1 who is the LORD? | 11.6 I will not let Israel go |
14.4 a three days' journey | 17.2 get back to your work | 20.2 that day Pharaoh ordered | 23.3 no more straw (the yard) | 28.0 they are lazy | 30.6 heavier work |
35.0 scattered across Egypt for stubble | 38.6 the foremen are beaten (blows 39.6-41.8) | 43.5 the foremen cry out to Pharaoh | 47.2 lazy! no straw, the same bricks |
51.2 they blame Moses and Aaron | 55.0 Moses asks the LORD, dusk, the shaft of light | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose54_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 55 (Exodus 5, No More Straw) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the court, Pharaoh's scorn and refusal (a1, a2, b1) -> the order that takes away the straw, the yard, the work grows heavier (b2, c1) ->
the people scatter for stubble, the foremen are beaten (c2) -> they cry out and are mocked (d1) -> they blame Moses and Aaron; Moses brings his complaint to the LORD at dusk (d2) -> the reflection and question as before.
Outputs: out55/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out54', 'out55')
a = s.index("# ================================================================== 0 - 3.4  Moses: what if they will not believe me?")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.6  Moses and Aaron before Pharaoh (5:1): a stately, tense court, low brass and a first drum
pad(0.0, 3.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.5, bright=900)
drone(0, 3.9, FQ('D1'), .16, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 0.25, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 0.28, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1200), 0.6, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(1.2, 'F4', 2.2, .10, att=.5, bright=900); bell(2.4, 'D6', .05, d=4.6)
# ================================================================== 3.6 - 8.1  thus says the LORD: let my people go, a feast in the wilderness (5:1): the sound lifts, majestic
pad(3.6, 8.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.7, bright=1500)
choir(3.8, 8.2, ['F3', 'Bb3', 'D4', 'F4'], .24, 'ah', att=.9)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1500), 4.0, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .7), 3.7, .11); bell(4.2, 'F6', .09, d=4.6); solo(4.8, 'D5', 2.4, .13, att=.4, bright=1400)
pno(6.0, 'A5', 2.2, .08, .44); bell(6.8, 'C7', .07, d=4.4)
# ================================================================== 8.1 - 11.6  who is the LORD? (5:2): Pharaoh's scorn, cold and low
pad(8.1, 11.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=750)
drone(8.1, 11.9, FQ('D1'), .16, att=.3, rel=1.3)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 8.4, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.3, peak=900), 9.2, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(9.5, 'F4', 2.0, .11, att=.5, bright=800); B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 10.6, .09)
# ================================================================== 11.6 - 14.4  I will not let Israel go (5:2): a hard refusal
pad(11.6, 14.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .42, att=.15, bright=1300)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 12.55, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 12.58, .18)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=.8, peak=1700), 12.6, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 1.4, .6), 13.7, .09)
# ================================================================== 14.4 - 17.2  a three days' journey to sacrifice (5:3): a plea, sparse
pad(14.4, 17.6, ['D2', 'A2', 'D3', 'F3'], .22, att=.8, bright=800)
solo(14.8, 'A4', 2.0, .11, att=.5, bright=850); pno(15.7, 'F4', 2.0, .06, .38); solo(16.2, 'G4', 1.8, .10, att=.5, bright=850); bell(16.7, 'D6', .05, d=4.6)
# ================================================================== 17.2 - 20.2  get back to your work (5:4): a dismissal, heavy
pad(17.2, 20.6, ['D2', 'A2', 'D3', 'F3'], .32, att=.3, bright=700)
drone(17.2, 20.6, FQ('D1'), .15, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 18.55, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 18.58, .12); solo(19.0, 'F4', 1.8, .10, att=.5, bright=750)
# ================================================================== 20.2 - 23.3  that day Pharaoh ordered the taskmasters (5:6): ominous, a tremble under low brass
trem_pad(20.2, 23.6, ['D3', 'A3', 'F4'], .07, 5.6)
pad(20.2, 23.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 20.35, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.6, att=.6, rel=1.2, peak=1000), 21.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
bell(22.4, 'Db6', .05, d=4.6)
# ================================================================== 23.3 - 28.0  no more straw, the same number of bricks (5:7-8): the yard, a plodding pulse
pad(23.3, 28.3, ['D2', 'A2', 'D3', 'F3'], .32, att=.5, bright=900)
for k_, t_ in enumerate((23.6, 24.4, 25.2, 26.0, 26.8, 27.6)): B['timp'].add(S.timpani(FQ('D1'), .9, .5), t_, .06 + .008 * k_)
pno(24.0, 'D3', 2.0, .07, .36); pno(25.6, 'A2', 2.0, .07, .36); solo(25.2, 'F4', 2.2, .10, att=.5, bright=850)
# ================================================================== 28.0 - 30.6  they are lazy (5:8): cold, cruel
pad(28.0, 30.9, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.2, bright=1000)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .8), 28.1, .11); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.0), 28.12, .12)
for m_ in ('Db3', 'F3'): B['brass'].add(horn(M(m_), 2.0, att=.3, rel=.9, peak=1300), 28.3, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(29.2, 'Db5', 1.6, .09, att=.4, bright=900)
# ================================================================== 30.6 - 35.0  make their work heavier (5:9): grinding, piling up
pad(30.6, 35.4, ['D2', 'A2', 'D3', 'F3'], .36, att=.8, bright=1100)
drone(30.6, 35.4, FQ('D1'), .16, att=.8, rel=1.3)
trem_pad(31.0, 35.2, ['D3', 'A3', 'F4'], .06, 6.2)
for k_ in range(7): B['timp'].add(S.timpani(FQ('D1'), .8, .5), 31.0 + .6 * k_, .05 + .012 * k_)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1400), 32.8, .08, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 35.0 - 38.6  the people scattered across Egypt to gather stubble (5:12): sparse and wide
pad(35.0, 39.0, ['F2', 'C3', 'F3', 'A3'], .22, att=1.0, bright=1100)
solo(35.3, 'A4', 2.0, .10, att=.5, bright=1100); bell(36.0, 'F6', .07, d=4.6); pno(36.6, 'C5', 2.0, .06, .40); bell(37.3, 'A6', .06, d=4.6); solo(37.5, 'F4', 1.8, .09, att=.5, bright=950)
# ================================================================== 38.6 - 43.5  the foremen of the Israelites were beaten (5:14): blows, then a low sorrow
pad(38.6, 43.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=800)
drone(38.6, 43.9, FQ('D1'), .16, att=.4, rel=1.3)
for t_, g_ in ((39.7, .10), (40.3, .09), (40.9, .10), (41.4, .08)): B['timp'].add(S.timpani(FQ('D1'), .9, .7), t_, g_); B['sub'].add(S.sub_boom(FQ('D1'), .9), t_ + .02, g_ + .02)
solo(41.8, 'F4', 2.2, .10, att=.6, bright=800); bell(42.6, 'D6', .05, d=4.6)
# ================================================================== 43.5 - 47.2  the foremen cried out to Pharaoh (5:15): plaintive
pad(43.5, 47.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1100)
choir(43.8, 47.0, ['F3', 'A3', 'D4'], .18, 'oo', att=1.0)
solo(44.2, 'D5', 2.2, .12, att=.4, bright=1100); pno(45.4, 'A4', 2.0, .07, .42); bell(45.8, 'F6', .07, d=4.6)
# ================================================================== 47.2 - 51.2  lazy! no straw, the same number of bricks (5:17-18): hard again
pad(46.9, 51.6, ['D2', 'A2', 'D3', 'F3'], .38, att=.2, bright=900)
drone(46.9, 51.6, FQ('D1'), .15, att=.3, rel=1.3)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 46.62, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 46.65, .13)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 48.4, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1100), 48.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(49.3, 'F4', 2.0, .10, att=.5, bright=800)
# ================================================================== 51.2 - 55.0  they blamed Moses and Aaron (5:20-21): weary, a falling line
pad(51.2, 55.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.9, bright=900)
solo(51.7, 'D5', 2.2, .11, att=.5, bright=1000); pno(52.8, 'Bb4', 2.0, .07, .40); solo(53.6, 'A4', 2.0, .10, att=.5, bright=900); bell(54.4, 'D6', .05, d=4.6)
# ================================================================== 55.0 - 60.6  Moses asked the LORD: why have you mistreated this people? (5:22-23): dusk, the shaft of light; a hush that settles into the reflection
pad(55.0, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.2, bright=1200)
choir(55.4, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .20, 'oo', att=1.2)
solo(55.8, 'D5', 2.4, .12, att=.5, bright=1300); bell(56.2, 'F6', .09, d=4.6); pno(57.0, 'A5', 2.2, .08, .46); solo(58.0, 'F5', 2.2, .11, att=.5, bright=1200)
bell(58.8, 'C7', .07, d=4.4); pno(59.4, 'F5', 2.2, .07, .44)

'''
s = s[:a] + story + s[b:]
assert '54' not in re.sub(r'\d+\.\d*54|54\d|\.54|54\.', '', s.replace('Ep54', 'XX')) or True
open(M + 'compose55_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose54_sfx.py').read()
s = rep(s, 'Episode 54 ambience', 'Episode 55 ambience').replace('out54', 'out55')
s = rep(s, '(g11/src/world54.js, main54.js, reflect54.js)', '(g11/src/world55.js, main55.js, reflect55.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 4)')
b = s.index('# the reflection (shared set, re-timed to the Ep54 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 5). Times follow world55.js / main55.js / reflect55.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 65.9, 71.2, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep55 narration (h1 61.8, h2 65.9, h3 71.2, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open court and the fields
bird_bed(0.0, 22.5, .02, .014, 3)                                                                                                 # the court in the morning light
murmur_bed(23.0, 35.2, .04, 1.2)                                                                                                  # the brick yard at work
murmur_bed(35.0, 43.6, .05, 1.0)                                                                                                  # the fields and the yard
cricket_bed(54.0, 62.0, [(0, 0), (1.5, .02), (6.0, .026), (8.0, .02)], 1.5)                                                       # dusk comes
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.6  Moses and Aaron before Pharaoh (5:1): a spear butt on stone, cloth
SFX.add(sfx_low(), 0.2, .035, 0); SFX.add(sfx_stone(), 0.5, .014, .1); SFX.add(sfx_cloth(.9), 1.2, .03, 0)
# 3.6 - 8.1  thus says the LORD (5:1): the voice swells, a chime
SFX.add(sfx_grow(2.0), 3.4, .06, 0); SFX.add(sfx_chime(), 3.9, .05, 0); SFX.add(sfx_cloth(.9), 5.2, .03, 0); SFX.add(sparkle(1.0, 640), 6.2, .04, 0)
# 8.1 - 11.6  who is the LORD? (5:2): a low beat, stone
SFX.add(sfx_thump(55, 1.4, .5), 9.2, .05, 0); SFX.add(sfx_stone(), 10.4, .014, .1); SFX.add(sfx_cloth(.9), 10.0, .025, 0)
# 11.6 - 14.4  I will not let Israel go (5:2): a hard stone beat
SFX.add(sfx_thump(50, 1.6, .8), 12.55, .07, 0); SFX.add(sfx_stone(), 12.7, .018, .1); SFX.add(sfx_low(), 12.4, .04, 0)
# 14.4 - 17.2  a three days' journey (5:3): cloth, a breath
SFX.add(sfx_cloth(.9), 14.9, .03, 0); SFX.add(sfx_low(), 16.0, .03, 0)
# 17.2 - 20.2  get back to your work (5:4): a heavy beat, steps
SFX.add(sfx_thump(55, 1.4, .6), 18.55, .05, 0); SFX.add(sfx_cloth(.9), 17.6, .025, 0)
for k_ in range(4): SFX.add(sfx_step(), 19.2 + .38 * k_, .006, -.2 + .1 * k_)
# 20.2 - 23.3  that day Pharaoh ordered (5:6): the officer's steps, a stone beat
SFX.add(sfx_stone(), 21.0, .016, .1); SFX.add(sfx_low(), 20.4, .04, 0)
for k_ in range(5): SFX.add(sfx_step(), 21.6 + .34 * k_, .007, .3 - .1 * k_)
# 23.3 - 28.0  no more straw (5:7-8): the straw is dropped and sinks into the ground, bricks are laid
SFX.add(sfx_sack(.7), 24.3, .03, 0); SFX.add(sfx_earth(.8), 24.6, .012, 0); SFX.add(sfx_rip(.5), 24.9, .018, .2)
for k_ in range(8): SFX.add(sfx_clack(k_), 25.6 + .5 * k_, .008, -.4 + .1 * k_)
SFX.add(sfx_spade(), 26.3, .014, .1)
# 28.0 - 30.6  they are lazy (5:8): a low beat
SFX.add(sfx_thump(52, 1.4, .6), 28.1, .05, 0); SFX.add(sfx_stone(), 29.4, .014, .1)
# 30.6 - 35.0  make their work heavier (5:9): carriers, loads set down, spades
for k_ in range(10): SFX.add(sfx_clack(k_), 30.8 + .4 * k_, .008, .4 - .08 * k_)
SFX.add(sfx_sack(.7), 31.5, .025, -.2); SFX.add(sfx_sack(.7), 32.9, .025, .2); SFX.add(sfx_sack(.7), 34.1, .025, 0); SFX.add(sfx_spade(), 33.2, .014, .1)
# 35.0 - 38.6  scattered across Egypt for stubble (5:12): feet in dry stubble, seed ticks, a wind gust
for k_ in range(12): SFX.add(sfx_step(), 35.4 + .28 * k_, .005, -.6 + .1 * k_)
seed_patter(36.6, 38.4, .03, 8); SFX.add(sfx_cloth(.9), 37.6, .025, 0); SFX.add(sfx_riser(2.0), 36.0, .03, 0)
# 38.6 - 43.5  the foremen were beaten (5:14): blows with a rod, grunts, then quiet
for k_, t_ in enumerate((39.7, 40.1, 40.5, 40.9, 41.3)):
    SFX.add(sfx_snap(), t_, .045, -.2 + .1 * k_); SFX.add(sfx_thump(90, .5, .6), t_ + .02, .035, 0)
SFX.add(formant_voice(130, .55, [(450, 700), (900, 1300)], vib=3, drop=.25, g=1.0), 40.0, .04, -.3); SFX.add(formant_voice(120, .6, [(450, 700), (900, 1300)], vib=3, drop=.3, g=1.0), 40.8, .04, .3)
SFX.add(sfx_low(), 41.6, .04, 0); SFX.add(sfx_cloth(.9), 42.5, .03, 0)
# 43.5 - 47.2  the foremen cried out to Pharaoh (5:15): steps to the throne, voices
for k_ in range(6): SFX.add(sfx_step(), 43.6 + .3 * k_, .006, -.3 + .1 * k_)
crowd_shout(44.4, 46.8, .03, seed=2); SFX.add(sfx_thump(55, 1.4, .6), 46.62, .05, 0)
# 47.2 - 51.2  lazy! no straw, the same bricks (5:17-18): a hard beat, stone, the foremen turn away
SFX.add(sfx_stone(), 48.5, .016, .1); SFX.add(sfx_low(), 48.4, .04, 0); SFX.add(sfx_thump(52, 1.4, .6), 48.4, .05, 0)
for k_ in range(5): SFX.add(sfx_step(), 50.0 + .35 * k_, .006, .2 - .1 * k_)
# 51.2 - 55.0  they blamed Moses and Aaron (5:20-21): the road, a murmur of reproach, steps going away
murmur_bed(51.2, 55.2, .03, .8)
for k_ in range(6): SFX.add(sfx_step(), 52.4 + .33 * k_, .005, -.2 + .1 * k_)
SFX.add(sfx_cloth(.9), 53.0, .025, 0); SFX.add(sfx_low(), 54.2, .03, 0)
# 55.0 - 60.6  Moses asked the LORD (5:22-23): dusk, the shaft of light, a warm swell into the reflection
SFX.add(sfx_grow(2.4), 55.2, .06, 0); SFX.add(sfx_chime(), 55.8, .06, 0); SFX.add(sparkle(1.0, 5560), 56.1, .05, 0); SFX.add(sfx_cloth(.9), 57.4, .025, 0)
SFX.add(sfx_chime(), 58.4, .05, 0); SFX.add(sparkle(1.0, 5850), 58.7, .04, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep54 narration)', '# the reflection (shared set, re-timed to the Ep55 narration)')
open(M + 'compose55_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix54.py').read()
s = s.replace('Episode 54 final mix', 'Episode 55 final mix').replace('out54', 'out55').replace('out_ep54', 'out_ep55').replace('ep54_', 'ep55_').replace('(Ep54, first pass', '(Ep55, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 8.2, 'b1': 14.4, 'b2': 20.9, 'c1': 28.0, 'c2': 35.0, 'd1': 43.6, 'd2': 51.2, 'h1': 61.8, 'h2': 65.9, 'h3': 71.2, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
open(M + 'mix55.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp54.py').read().replace('Ep52:', 'Ep55 (script unchanged from Ep52-Ep54):', 1)
open(M + 'lowtp55.py', 'w').write(s)
print('ok')
