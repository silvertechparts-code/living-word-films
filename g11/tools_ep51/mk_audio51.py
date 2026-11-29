"""Derive the Episode 51 audio scripts from Episode 50's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose51_music.py, compose51_sfx.py and mix51.py.  Run from anywhere:  python3 mk_audio51.py
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose50_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 51 (Exodus 1, The Midwives Who Said No) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a low hush at Joseph's coffin as the people multiply (a1) -> a cold turn: a new king who knew nothing of Joseph (a2) -> a slow heavy march, the brick yard (b1, b2) -> tension: the order to the midwives (c1) ->
the turn: the midwives feared God and let the boys live, warm and tender (c2) -> the king asks why, a watchful hush (d1) -> God treats the midwives well and gives them families, the warm peak of the story (d2) -> Pharaoh's decree, a cold darkness, then the empty river (d2 end) -> the reflection and question as before.
Outputs: out51/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out50', 'out51')
a = s.index("# ================================================================== 0 - 6.8  Joseph falls on his father's face")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 8.6  that generation died; the Israelites multiplied and the land was filled with them (1:6-7): a low hush that slowly grows
drone(0, 9.0, FQ('D1'), .15, att=1.4, rel=1.6)
pad(0.2, 9.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=1.2, bright=800)
solo(0.9, 'A4', 2.6, .13, att=.7, bright=900); bell(1.6, 'D6', .08, d=4.8); pno(3.2, 'F5', 2.2, .07, .40); solo(4.2, 'D5', 2.4, .12, att=.6, bright=1000); bell(5.4, 'A6', .07, d=4.6)
choir(5.0, 8.8, ['F3', 'A3', 'C4'], .14, 'oo', att=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 2.4, .07)
# ================================================================== 8.6 - 15.8  a new king arose who knew nothing of Joseph (1:8); the Israelites are more numerous than we are (1:9): a cold turn, low brass and timpani
pad(8.6, 16.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.5, bright=700)
drone(8.6, 16.2, FQ('D1'), .17, att=.6, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .7), 8.9, .12)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.6, att=.6, rel=1.5, peak=1000), 9.3, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(10.4, 'F4', 2.4, .12, att=.5, bright=800); pno(12.0, 'A4', 2.2, .07, .40); bell(13.2, 'D6', .08, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 12.4, .09); B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 14.4, .09)
trem_pad(12.6, 16.0, ['D3', 'A3', 'F4'], .05, 5.4)
# ================================================================== 15.8 - 29.5  taskmasters force them into hard labor; Pithom and Raamses; the more they were oppressed the more they multiplied; their lives made bitter (1:11-14): a slow heavy march
pad(15.8, 30.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.6, bright=900)
drone(15.8, 30.0, FQ('D1'), .16, att=.8, rel=1.4)
for k_, t_ in enumerate((16.2, 17.6, 19.0, 20.4, 21.8, 23.2, 24.6, 26.0, 27.4, 28.8)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * (k_ % 3))
for t_ in (16.4, 22.8, 26.4):
    for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.7, rel=1.5, peak=1200), t_, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(17.0, 'A4', 2.4, .13, att=.5, bright=1000); pno(18.8, 'F5', 2.2, .07, .40); bell(20.0, 'D6', .08, d=4.6); solo(21.0, 'F4', 2.4, .12, att=.6, bright=950)
pno(24.0, 'A4', 2.2, .07, .40); bell(25.0, 'F6', .08, d=4.4); solo(27.0, 'D5', 2.4, .12, att=.6, bright=950)
trem_pad(26.2, 29.8, ['D3', 'A3', 'F4'], .06, 5.6)
# ================================================================== 29.5 - 36.7  the king orders the Hebrew midwives, Shiphrah and Puah, to kill the boys at birth (1:15-16): cold tension
pad(29.5, 37.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=800)
drone(29.5, 37.2, FQ('D1'), .14, att=.9, rel=1.4)
trem_pad(29.9, 36.8, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((30.2, 31.6, 33.0, 34.4, 35.6)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .012 * k_)
solo(30.8, 'F4', 2.4, .12, att=.5, bright=850); pno(32.4, 'A4', 2.2, .07, .40); B['timp'].add(S.timpani(FQ('D1'), 2.4, .7), 33.3, .12)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.5, peak=1000), 33.3, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(35.0, 'D6', .08, d=4.6); pno(35.8, 'F4', 2.2, .06, .38)
# ================================================================== 36.7 - 43.4  the midwives feared God and let the boys live (1:17): the turn, warm and tender
pad(36.7, 43.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.9, bright=1100)
choir(37.0, 43.5, ['F3', 'A3', 'C4'], .20, 'oo', att=1.3)
solo(37.4, 'C5', 2.4, .13, att=.6, bright=1100); bell(38.2, 'A6', .09, d=4.6); pno(39.4, 'F5', 2.2, .07, .42); solo(40.4, 'A4', 2.4, .12, att=.6, bright=1100); bell(41.6, 'F6', .09, d=4.6); pno(42.4, 'C6', 2.0, .07, .42)
# ================================================================== 43.4 - 50.5  the king asks why; the midwives answer: Hebrew women are strong (1:18-19): a watchful hush
pad(43.4, 51.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1200)
trem_pad(44.0, 48.0, ['F3', 'A3', 'C4'], .04, 5.4)
solo(44.2, 'D5', 2.4, .12, att=.5, bright=1100); pno(46.0, 'A4', 2.2, .07, .40); bell(47.2, 'F6', .08, d=4.6); solo(48.4, 'C5', 2.4, .12, att=.5, bright=1200); pno(49.6, 'F5', 2.2, .07, .42)
choir(48.0, 51.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
# ================================================================== 50.5 - 53.9  God treated the midwives well and gave them families (1:20-21): the warm peak of the story
pad(50.4, 54.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(50.6, 54.2, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 50.7, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 50.5, .14); bell(50.9, 'F6', .12, d=4.4); solo(51.3, 'D5', 2.4, .16, att=.4, bright=1800); pno(52.4, 'A5', 2.2, .10, .5); bell(53.0, 'C7', .10, d=4.4); solo(53.4, 'F5', 2.4, .14, att=.4, bright=1800)
# ================================================================== 53.9 - 60.6  Pharaoh orders every newborn Hebrew boy thrown into the Nile (1:22): a cold, sudden darkness, then the empty river, a sparse solemn hush
pad(53.9, 61.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.4, bright=700)
drone(53.9, 61.2, FQ('D1'), .16, att=.6, rel=1.6)
B['timp'].add(S.timpani(FQ('D1'), 2.6, .8), 54.2, .13)
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.6, peak=1000), 54.3, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(55.6, 'F4', 2.4, .12, att=.6, bright=900); pno(57.2, 'A4', 2.2, .07, .40); bell(58.2, 'D6', .08, d=4.6); solo(58.8, 'D4', 2.6, .12, att=.7, bright=900); bell(59.8, 'A6', .07, d=4.6)

'''
s = s[:a] + story + s[b:]
open(M + 'compose51_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose50_sfx.py').read()
s = rep(s, 'Episode 50 ambience', 'Episode 51 ambience').replace('out50', 'out51')
s = rep(s, '(g11/src/world50.js, main50.js, reflect50.js)', '(g11/src/world51.js, main51.js, reflect51.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 50)')
b = s.index('# the reflection (shared set, re-timed to the Ep50 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 1). Times follow world51.js / main51.js / reflect51.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 66.8, 72.6, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep51 narration (h1 61.8, h2 66.8, h3 72.6, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8); bird_bed(8.6, 36.0, .03, .02, 5); bird_bed(50.0, 55.0, .05, .03, 9)      # a quiet dusk, then the day in Egypt and Goshen, then the golden light
cricket_bed(0.0, 9.0, [(0, 0), (1.0, .025), (7.0, .025), (9.0, 0)], 1.5)                             # dusk at the coffin
fire_bed(0.0, 4.4, [(0, 0), (.6, .016), (3.2, .016), (4.4, 0)], 1.0)                                  # the lamp by Joseph's coffin
murmur_bed(3.6, 8.9, .035, 1.0); murmur_bed(16.0, 22.8, .03, 1.0); murmur_bed(22.8, 29.5, .04, 1.0)   # the camp fills; the brick yard; the crowded camp and the pit
cricket_bed(36.0, 44.0, [(0, 0), (1.2, .03), (6.8, .03), (8.0, 0)], 1.5)                             # dusk on the road and in the lamp-lit room
fire_bed(40.0, 43.8, [(0, 0), (.8, .02), (2.8, .02), (3.8, 0)], 1.0)                                  # the lamps by the bed
stream_bed(56.4, 61.0, [(0, 0), (1.2, .03), (3.4, .03), (4.6, 0)], 1.2); cricket_bed(56.6, 61.0, [(0, 0), (1.2, .02), (3.4, .02), (4.4, 0)], 1.2)   # the empty Nile at night
wind_bed(60.5, 90.4, .07, 2.0)                                                                  # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)   # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                             # a calm evening
# 0 - 8.6  that generation died; the Israelites multiplied (1:6-7)
SFX.add(sfx_cloth(1.4), 1.3, .04, 0); SFX.add(sfx_creak(1.0), 2.2, .02, 0); SFX.add(sfx_low(), 3.4, .04, 0)
for k_ in range(14): SFX.add(sfx_step(), 4.6 + .22 * k_, .007, -.5 + .08 * k_)
# 8.6 - 15.8  a new king arose (1:8)
SFX.add(sfx_low(), 9.0, .05, 0); SFX.add(sfx_cloth(.9), 9.2, .03, .1); SFX.add(sfx_stone(), 10.0, .02, -.2); SFX.add(sfx_thump(70, 1.2, .5), 12.3, .03, 0); SFX.add(sfx_cloth(.9), 13.0, .03, 0)
# 15.8 - 29.5  the brick yard (1:11-14)
for k_ in range(18): SFX.add(sfx_clack(k_), 16.4 + .72 * k_, .012, -.4 + .05 * k_)
for t_ in (17.4, 20.6, 23.6, 25.8): SFX.add(sfx_thump(120, .5, .3), t_, .014, .2)
SFX.add(sfx_stone(), 19.6, .02, -.2); SFX.add(sfx_stone(), 21.2, .02, .2)
SFX.add(sfx_earth(1.0), 26.4, .035, 0); SFX.add(sfx_spade(), 27.2, .03, .2); SFX.add(sfx_earth(1.0), 28.0, .035, 0); SFX.add(sfx_low(), 28.8, .05, 0)
# 29.5 - 36.7  the king orders the midwives (1:15-16)
for k_ in range(10): SFX.add(sfx_step(), 29.7 + .26 * k_, .008, .3 - .06 * k_)
SFX.add(sfx_cloth(.9), 32.2, .03, 0); SFX.add(sfx_stone(), 33.2, .03, -.2); SFX.add(sfx_low(), 33.3, .05, 0); SFX.add(sfx_heartbeat(3.0), 33.8, .016, 0); SFX.add(sfx_cloth(.9), 35.8, .03, 0)
# 36.7 - 43.4  the midwives feared God; they let the boys live (1:17); a newborn in the lamp-lit room (a cinematic touch)
for k_ in range(14): SFX.add(sfx_step(), 36.8 + .3 * k_, .007, .4 - .06 * k_)
SFX.add(sfx_chime(), 38.2, .05, 0); SFX.add(sfx_cloth(.9), 39.4, .03, 0); SFX.add(sfx_chime(), 40.6, .05, 0)
SFX.add(sfx_baby_cry(.55, 470), 41.9, .03, 0); SFX.add(sfx_chime(), 42.7, .06, 0)
# 43.4 - 50.5  the king asks why (1:18); the midwives answer (1:19)
SFX.add(sfx_cloth(.9), 44.0, .03, 0); SFX.add(sfx_stone(), 45.0, .02, -.2); SFX.add(sfx_cloth(.9), 47.0, .03, .1); SFX.add(sfx_cloth(.9), 49.2, .03, 0)
# 50.5 - 53.9  God treated the midwives well and gave them families (1:20-21)
SFX.add(sfx_grow(2.6), 50.3, .08, 0); SFX.add(sfx_chime(), 50.7, .07, 0); SFX.add(sparkle(1.0, 511), 51.2, .07, 0); SFX.add(sfx_chime(), 52.4, .06, 0); SFX.add(sparkle(1.0, 512), 53.0, .06, 0)
# 53.9 - 60.6  Pharaoh's decree (1:22); the empty Nile
SFX.add(sfx_thump(60, 1.6, .5), 54.3, .06, 0); SFX.add(sfx_low(), 54.4, .06, 0); SFX.add(sfx_cloth(.9), 55.0, .03, 0); SFX.add(sfx_creak(1.0), 56.0, .02, 0)
SFX.add(sfx_chime(), 58.4, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep50 narration)', '# the reflection (shared set, re-timed to the Ep51 narration)')
open(M + 'compose51_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix50.py').read()
s = s.replace('Episode 50 final mix', 'Episode 51 final mix').replace('out50', 'out51').replace('out_ep50', 'out_ep51').replace('ep50_', 'ep51_').replace('(Ep50, first pass', '(Ep51, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 9.0, 'b1': 16.0, 'b2': 22.6, 'c1': 29.7, 'c2': 37.0, 'd1': 43.5, 'd2': 50.2, 'h1': 61.8, 'h2': 66.8, 'h3': 72.6, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
open(M + 'mix51.py', 'w').write(s)
print('ok')
