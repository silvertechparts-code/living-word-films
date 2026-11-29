"""Derive the Episode 54 audio scripts from Episode 53's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose54_music.py, compose54_sfx.py and mix54.py.  Run from anywhere:  python3 mk_audio54.py
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose53_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 54 (Exodus 4, The Signs) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a hush on the night mountain, Moses asks what if they do not believe (a1) -> the three signs: the staff and the snake, the white hand, the Nile water and the blood (a2, b1) ->
slow of speech; the LORD: who gives speech? (b2) -> send someone else; the LORD's anger flares, then your brother Aaron is coming (c1) -> Moses sets out; Pharaoh's heart will be hardened (c2) ->
Israel is my firstborn: let him go (d1) -> Aaron meets Moses, kisses him; the people believe and bow (d2) -> the reflection and question as before.
Outputs: out54/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out53', 'out54')
a = s.index("# ================================================================== 0 - 3.6  Moses tends the flock")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.4  Moses: what if they will not believe me? (4:1): the night on Horeb, a low hush, a question
pad(0.0, 3.9, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=800)
drone(0, 3.9, FQ('D1'), .12, att=1.4, rel=1.3)
solo(0.9, 'A4', 2.0, .10, att=.7, bright=850); bell(1.8, 'D6', .06, d=4.6); solo(2.4, 'F4', 1.8, .10, att=.6, bright=800)
# ================================================================== 3.4 - 5.7  the LORD: what is that in your hand? Throw it on the ground (4:2-3): a gentle awe, the voice from the bush
pad(3.4, 6.1, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
choir(3.6, 6.0, ['F3', 'A3', 'D4'], .16, 'oo', att=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .6), 3.5, .08); bell(3.9, 'F6', .08, d=4.6); solo(4.4, 'D5', 2.2, .12, att=.5, bright=1200)
# ================================================================== 5.7 - 7.9  the staff became a snake (4:3): a start, a tremble, low and quick
trem_pad(5.6, 8.2, ['D3', 'A3', 'F4'], .09, 6.8)
pad(5.7, 8.2, ['D2', 'A2', 'D3', 'F3'], .30, att=.2, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 1.6, .7), 5.72, .12); B['sub'].add(S.sub_boom(FQ('D1'), 1.6), 5.74, .12)
solo(6.3, 'A4', 1.6, .11, att=.3, bright=1000); solo(7.0, 'F4', 1.4, .10, att=.3, bright=900); bell(7.4, 'D6', .06, d=4.6)
# ================================================================== 7.9 - 10.8  take it by the tail (4:4): a held breath, then it is a staff again
pad(7.9, 11.2, ['D2', 'A2', 'D3', 'F3'], .26, att=.6, bright=950)
trem_pad(8.0, 10.2, ['D3', 'A3', 'F4'], .05, 5.4)
solo(8.6, 'C5', 2.0, .11, att=.5, bright=1000); pno(9.4, 'A4', 2.0, .06, .40)
B['timp'].add(S.timpani(FQ('F1'), 1.4, .6), 10.27, .09); bell(10.3, 'F6', .10, d=4.6); pno(10.5, 'C5', 2.2, .07, .44)
# ================================================================== 10.8 - 14.5  his hand white as snow, and healed (4:6-7): cold, glassy, then warm
pad(10.8, 14.9, ['F2', 'C3', 'F3', 'A3'], .24, att=.8, bright=1500)
bell(11.55, 'C7', .10, d=4.4); bell(11.95, 'A6', .08, d=4.6); solo(11.8, 'F5', 2.0, .09, att=.5, bright=1900)
choir(13.1, 14.8, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.5); bell(13.4, 'F6', .12, d=4.6); pno(13.6, 'A5', 2.0, .08, .46); solo(13.4, 'C5', 1.9, .12, att=.4, bright=1500)
# ================================================================== 14.5 - 17.9  Nile water poured on dry ground (4:9): flowing, low, a slow pulse
pad(14.5, 18.3, ['Bb1', 'F2', 'Bb2', 'D3'], .28, att=.8, bright=950)
drone(14.5, 18.3, FQ('Bb1'), .12, att=.8, rel=1.2)
pno(15.2, 'D5', 2.0, .07, .40); pno(15.9, 'F5', 2.0, .07, .40); pno(16.6, 'D5', 2.0, .06, .40); solo(16.2, 'A4', 2.2, .10, att=.6, bright=900)
# ================================================================== 17.9 - 20.0  it will become blood (4:9): dark and heavy
pad(17.9, 20.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=700)
drone(17.9, 20.4, FQ('D1'), .16, att=.3, rel=1.3)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 17.97, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 18.0, .16); solo(18.6, 'F4', 1.8, .11, att=.5, bright=800)
# ================================================================== 20.0 - 22.3  Moses: I am slow of speech (4:10): small, sparse, a lone line
pad(20.0, 22.7, ['F2', 'C3', 'F3'], .18, att=1.0, bright=800)
solo(20.4, 'A4', 2.0, .11, att=.6, bright=850); pno(21.3, 'F4', 2.0, .06, .38); bell(21.8, 'D6', .05, d=4.6)
# ================================================================== 22.3 - 28.2  the LORD: who gives speech? Is it not I? Go, I will teach you (4:11-12): majestic, brass and choir
pad(22.3, 28.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .42, att=.6, bright=1800)
choir(22.5, 28.4, ['F3', 'Bb3', 'D4', 'F4'], .28, 'ah', att=.9)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1700), 22.5, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 22.4, .12); bell(22.9, 'F6', .10, d=4.6); solo(23.6, 'D5', 2.4, .14, att=.4, bright=1700)
pno(24.8, 'A5', 2.2, .09, .46); bell(25.6, 'C7', .08, d=4.4); solo(26.2, 'F5', 2.4, .13, att=.4, bright=1500); pno(27.2, 'D5', 2.2, .08, .44)
# ================================================================== 28.2 - 31.1  Moses: Lord, please send someone else (4:13): pleading, hesitant
pad(28.2, 31.5, ['D2', 'A2', 'D3', 'F3'], .26, att=.6, bright=800)
solo(28.5, 'A4', 2.0, .11, att=.5, bright=850); pno(29.4, 'F4', 2.0, .06, .38); solo(30.0, 'G4', 1.9, .10, att=.5, bright=850)
# ================================================================== 31.1 - 32.6  the LORD's anger was kindled (4:14): a hard flare
pad(30.9, 33.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .40, att=.2, bright=1500)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 31.0, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 31.1, .20)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=.8, peak=1700), 31.1, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 1.4, .6), 32.0, .08)
# ================================================================== 32.6 - 36.0  is there not your brother Aaron? He is coming out to meet you (4:14): the sound lifts, warm, a hope
pad(32.6, 36.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=1400)
choir(33.0, 36.2, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=1.0)
solo(33.2, 'C5', 2.2, .13, att=.4, bright=1300); bell(34.0, 'A6', .09, d=4.6); pno(34.6, 'F5', 2.2, .08, .44); solo(35.0, 'A4', 2.0, .12, att=.5, bright=1200)
# ================================================================== 36.0 - 39.2  Moses set out for Egypt with his wife and sons (4:20): forward motion, a steady pulse
pad(36.0, 39.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1500)
for k_, t_ in enumerate((36.2, 36.7, 37.2, 37.7, 38.2, 38.7)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .5), t_, .06 + .01 * k_)
for m_ in ('F3', 'C4', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.4, rel=1.3, peak=1600), 37.0, .09, pan=-.2 + .1 * (nn(m_) % 4))
solo(36.4, 'A4', 2.0, .12, att=.4, bright=1300); solo(37.4, 'C5', 2.0, .13, att=.4, bright=1400); bell(38.4, 'F6', .09, d=4.6)
# ================================================================== 39.2 - 43.4  I will harden Pharaoh's heart (4:21): the court, cold and heavy, low brass
pad(39.2, 43.8, ['D2', 'A2', 'D3', 'F3'], .34, att=.6, bright=800)
drone(39.2, 43.8, FQ('D1'), .16, att=.6, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .7), 39.4, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.6, att=.7, rel=1.5, peak=1000), 40.2, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(40.6, 'F4', 2.4, .11, att=.6, bright=850); B['timp'].add(S.timpani(FQ('D1'), 2.0, .6), 42.0, .09); bell(42.6, 'D6', .06, d=4.6)
# ================================================================== 43.4 - 45.3  Israel is my firstborn son (4:22): the sound turns warm, tender
pad(43.4, 46.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1400)
choir(43.6, 45.8, ['F3', 'A3', 'D4', 'F4'], .20, 'ah', att=.9)
solo(43.8, 'D5', 2.2, .13, att=.4, bright=1300); bell(44.5, 'A6', .09, d=4.6); pno(45.0, 'F5', 2.2, .08, .44)
# ================================================================== 45.3 - 49.5  let my son go, that he may serve me (4:23): rising, resolute
pad(45.3, 49.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .40, att=.6, bright=1700)
choir(45.5, 49.7, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.8, att=.5, rel=1.4, peak=1800), 46.0, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 45.4, .11); solo(46.4, 'C5', 2.4, .14, att=.4, bright=1600); bell(47.2, 'F6', .10, d=4.6); pno(48.0, 'A5', 2.2, .09, .46); solo(48.6, 'D5', 2.0, .13, att=.4, bright=1500)
# ================================================================== 49.5 - 52.7  Aaron met Moses at the mountain of God and kissed him (4:27): the warmest, most tender moment
pad(49.5, 53.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.9, bright=1300)
choir(49.8, 53.0, ['F3', 'A3', 'C4', 'F4'], .20, 'oo', att=1.0)
solo(50.0, 'A4', 2.2, .12, att=.5, bright=1200); pno(50.8, 'C5', 2.2, .08, .44); bell(51.6, 'F6', .09, d=4.6); solo(51.8, 'C5', 2.2, .13, att=.4, bright=1300); bell(52.4, 'A6', .08, d=4.6)
# ================================================================== 52.7 - 55.4  Aaron repeated all the words the LORD had spoken (4:30): gently rising
pad(52.7, 55.8, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1500)
choir(52.9, 55.6, ['F3', 'A3', 'D4', 'F4'], .22, 'ah', att=.9)
solo(53.2, 'D5', 2.2, .13, att=.4, bright=1400); bell(54.0, 'A6', .09, d=4.6); pno(54.6, 'F5', 2.2, .08, .44)
# ================================================================== 55.4 - 60.6  the people believed, bowed down and worshipped (4:31): the warm peak, then settling into the reflection
pad(55.4, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(55.6, 60.2, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1900), 55.6, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 55.5, .14); bell(55.9, 'F6', .12, d=4.4); solo(56.4, 'D5', 2.4, .16, att=.4, bright=1800); pno(57.4, 'A5', 2.2, .10, .5); bell(58.0, 'C7', .10, d=4.4)
bell(59.0, 'A6', .10, d=4.6); pno(59.6, 'F5', 2.2, .08, .44)

'''
s = s[:a] + story + s[b:]
open(M + 'compose54_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose53_sfx.py').read()
s = rep(s, 'Episode 53 ambience', 'Episode 54 ambience').replace('out53', 'out54')
s = rep(s, '(g11/src/world53.js, main53.js, reflect53.js)', '(g11/src/world54.js, main54.js, reflect54.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 3)')
b = s.index('# the reflection (shared set, re-timed to the Ep53 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 4). Times follow world54.js / main54.js / reflect54.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 65.9, 71.2, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep54 narration (h1 61.8, h2 65.9, h3 71.2, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the mountain
cricket_bed(0.0, 33.5, [(0, 0), (2.0, .02), (29.0, .02), (33.5, 0)], 1.5)                                                         # the night on Horeb, until the dawn
bird_bed(33.0, 60.6, .02, .014, 3)                                                                                                # the dawn and the morning
fire_bed(0.0, 36.0, [(0, 0), (1.4, .05), (30.0, .05), (31.0, .075), (33.0, .05), (34.6, .04), (36.0, 0)], 1.2)                     # the bush still burns; it flares at the LORD's anger
murmur_bed(43.4, 49.5, .045, 1.0)                                                                                                  # the brick yard
murmur_bed(55.2, 60.6, .035, 1.2)                                                                                                  # the people
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.4  Moses asks: what if they will not believe me? (4:1): cloth, a breath
SFX.add(sfx_cloth(.9), 1.4, .03, 0); SFX.add(sfx_low(), 2.6, .03, 0)
# 3.4 - 5.7  the LORD: what is that in your hand? Throw it on the ground (4:2-3): the voice, the staff thrown
SFX.add(sfx_grow(2.0), 3.3, .08, 0); SFX.add(sfx_chime(), 3.9, .07, 0); SFX.add(sfx_cloth(.9), 4.5, .03, 0); SFX.add(sfx_stone(), 5.1, .02, .1); SFX.add(sfx_snap(), 5.1, .014, .1)
# 5.7 - 7.9  it became a snake (4:3): a flash, a hiss, Moses steps back
SFX.add(sfx_burst(1.0), 5.7, .06, 0); SFX.add(sfx_chime(), 5.8, .06, 0); SFX.add(sfx_hiss(1.6), 6.1, .035, .2); SFX.add(sfx_hiss(1.2), 7.0, .028, .2)
SFX.add(sfx_step(), 6.5, .008, -.2); SFX.add(sfx_step(), 6.85, .008, -.2)
# 7.9 - 10.8  take it by the tail (4:4): cloth, a grasp, a flash, the staff again
SFX.add(sfx_cloth(.9), 8.2, .03, 0); SFX.add(sfx_hiss(1.0), 8.6, .02, .2); SFX.add(sfx_burst(1.0), 10.2, .06, 0); SFX.add(sfx_chime(), 10.3, .07, 0); SFX.add(sfx_stone(), 10.6, .014, .1)
# 10.8 - 14.5  the hand white as snow, and healed (4:6-7): a cold shimmer, then a warm chime
SFX.add(sfx_cloth(.9), 11.1, .03, 0); SFX.add(sfx_chime(), 11.55, .07, 0); SFX.add(sparkle(1.0, 1155), 11.8, .06, 0); SFX.add(sfx_cloth(.9), 12.8, .03, 0); SFX.add(sfx_chime(), 13.4, .08, 0); SFX.add(sparkle(1.0, 1340), 13.7, .07, 0)
# 14.5 - 17.9  Nile water poured on the dry ground (4:9): the jar, the pour
SFX.add(sfx_cloth(.9), 15.0, .03, 0); SFX.add(sfx_pour(1.8), 15.9, .06, 0); SFX.add(sfx_earth(.8), 16.6, .012, 0)
# 17.9 - 20.0  it will become blood (4:9): a flash, a low swell
SFX.add(sfx_burst(1.0), 17.95, .05, 0); SFX.add(sfx_low(), 18.1, .055, 0); SFX.add(sfx_thump(55, 1.4, .6), 18.0, .06, 0); SFX.add(sfx_grow(1.6), 17.9, .05, 0)
# 20.0 - 22.3  I am slow of speech (4:10): cloth, a breath
SFX.add(sfx_cloth(.9), 20.9, .03, 0); SFX.add(sfx_low(), 21.7, .03, 0)
# 22.3 - 28.2  who gives speech? Is it not I? (4:11-12): the voice from the bush, a deep swell
SFX.add(sfx_grow(2.4), 22.0, .08, 0); SFX.add(sfx_thump(60, 1.6, .7), 22.4, .06, 0); SFX.add(sparkle(1.0, 2290), 22.9, .06, 0); SFX.add(sfx_chime(), 25.2, .05, 0); SFX.add(sparkle(1.0, 2620), 26.3, .05, 0)
# 28.2 - 31.1  send someone else (4:13): cloth, a breath
SFX.add(sfx_cloth(.9), 29.0, .03, 0); SFX.add(sfx_low(), 29.9, .035, 0)
# 31.1 - 32.6  the LORD's anger was kindled (4:14): the bush flares
SFX.add(sfx_grow(1.4), 30.8, .08, 0); SFX.add(sfx_burst(1.6), 31.05, .09, 0); SFX.add(sfx_thump(48, 1.8, .9), 31.1, .09, 0); SFX.add(sfx_snap(), 31.4, .03, -.2); SFX.add(sfx_snap(), 31.8, .03, .3)
# 32.6 - 36.0  Aaron is coming out to meet you (4:14): steps in the distance, a lift
for k_ in range(6): SFX.add(sfx_step(), 33.2 + .42 * k_, .005, -.5 + .1 * k_)
SFX.add(sfx_riser(2.0), 33.8, .05, 0); SFX.add(sfx_chime(), 35.2, .06, 0)
# 36.0 - 39.2  Moses sets out with his wife and sons and the donkey (4:20): steps, hooves
for k_ in range(9): SFX.add(sfx_step(), 36.3 + .34 * k_, .007, -.2 + .05 * k_)
for k_ in range(8): SFX.add(hoof(k_), 36.6 + .42 * k_, .006, .2)
SFX.add(sfx_cloth(.9), 37.8, .03, 0)
# 39.2 - 43.4  I will harden Pharaoh's heart (4:21): the court, a stone beat
SFX.add(sfx_low(), 39.5, .04, 0); SFX.add(sfx_grow(1.8), 40.6, .06, 0); SFX.add(sfx_thump(50, 1.6, .6), 41.2, .06, 0); SFX.add(sfx_stone(), 42.0, .016, .1)
# 43.4 - 49.5  Israel is my firstborn: let him go (4:22-23): the brick yard, clack of bricks, a spade
for k_ in range(11): SFX.add(sfx_clack(k_), 43.7 + .52 * k_, .008, -.4 + .08 * k_)
SFX.add(sfx_spade(), 45.0, .016, .1); SFX.add(sfx_spade(), 47.6, .014, -.1); SFX.add(sfx_chime(), 46.4, .05, 0)
# 49.5 - 52.7  Aaron met Moses and kissed him (4:27): steps, an embrace
for k_ in range(5): SFX.add(sfx_step(), 49.7 + .32 * k_, .007, -.2 + .1 * k_)
SFX.add(sfx_cloth(.9), 51.7, .035, 0); SFX.add(sfx_chime(), 52.2, .06, 0)
# 52.7 - 55.4  Aaron repeated the words and did the signs (4:30): a gentle chime
SFX.add(sfx_chime(), 53.4, .05, 0); SFX.add(sparkle(1.0, 5340), 53.7, .05, 0)
# 55.4 - 60.6  the people believed, bowed down and worshipped (4:31): cloth, a warm swell into the reflection
SFX.add(sfx_cloth(.9), 57.1, .03, 0); SFX.add(sfx_cloth(.9), 57.8, .03, 0); SFX.add(sfx_grow(2.6), 56.0, .08, 0); SFX.add(sfx_chime(), 58.3, .06, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep53 narration)', '# the reflection (shared set, re-timed to the Ep54 narration)')
open(M + 'compose54_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix53.py').read()
s = s.replace('Episode 53 final mix', 'Episode 54 final mix').replace('out53', 'out54').replace('out_ep53', 'out_ep54').replace('ep53_', 'ep54_').replace('(Ep53, first pass', '(Ep54, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 7.9, 'b1': 14.5, 'b2': 20.0, 'c1': 28.2, 'c2': 36.0, 'd1': 43.4, 'd2': 49.8, 'h1': 61.8, 'h2': 65.9, 'h3': 71.2, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
open(M + 'mix54.py', 'w').write(s)
print('ok')
