"""Derive the Episode 52 audio scripts from Episode 51's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose52_music.py, compose52_sfx.py and mix52.py.  Run from anywhere:  python3 mk_audio52.py
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose51_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 52 (Exodus 2, Drawn from the Water) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a low hush, three months in hiding (a1) -> tender, hushed work: the sealed basket among the reeds (a2) -> a held breath, then wonder: the sister watches, Pharaoh's daughter finds the baby (b1) ->
the first warm peak: she pities him, the baby's own mother is brought (b2) -> calm and settled: he grows, is adopted, is named Moses (c1) -> dark and taut: the beating, the killing (c2) -> cold and watchful, then a running pulse: the next day, Pharaoh hears, Moses flees (d1) ->
heavy, then lifting: the Israelites groan, their cry rises (d2) -> the warm peak of the story: God heard and remembered his covenant -> the reflection and question as before.
Outputs: out52/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out51', 'out52')
a = s.index("# ================================================================== 0 - 8.6  that generation died")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.5  a Levite woman hid her fine baby for three months (2:2): a low hush, fear held quiet
drone(0, 4.4, FQ('D1'), .14, att=1.4, rel=1.4)
pad(0.2, 4.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.0, bright=700)
solo(0.9, 'A4', 2.2, .11, att=.7, bright=850); bell(1.8, 'D6', .07, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 0.3, .06)
# ================================================================== 3.5 - 9.0  she could hide him no more: she sealed a papyrus basket with pitch (2:3): tender, hushed work
pad(3.5, 9.6, ['F2', 'C3', 'F3', 'A3'], .28, att=1.0, bright=900)
trem_pad(5.0, 8.8, ['D3', 'A3', 'F4'], .04, 5.2)
pno(4.0, 'F5', 2.2, .07, .40); solo(5.0, 'D5', 2.4, .12, att=.6, bright=950); pno(6.6, 'A4', 2.2, .07, .40); bell(7.4, 'A6', .07, d=4.6); solo(7.8, 'F5', 2.2, .11, att=.6, bright=1000)
# ================================================================== 9.0 - 16.9  placed among the Nile reeds; his sister watched from afar; Pharaoh's daughter came to bathe (2:3-5): gentle drift, then a held breath
pad(9.0, 17.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1000)
choir(9.4, 16.9, ['F3', 'A3', 'C4'], .14, 'oo', att=1.4)
bell(10.0, 'F6', .08, d=4.6); pno(11.0, 'C5', 2.2, .07, .40); solo(12.4, 'A4', 2.4, .11, att=.6, bright=1000); pno(14.0, 'F5', 2.2, .07, .42); bell(14.8, 'C7', .07, d=4.4)
trem_pad(14.8, 17.2, ['D3', 'A3', 'F4'], .05, 5.6)
# ================================================================== 16.9 - 20.0  she found the basket and saw a crying baby (2:5-6): a quiet swell of wonder
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .6), 16.9, .08)
pad(16.9, 20.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
solo(17.1, 'D5', 2.4, .13, att=.5, bright=1200); bell(17.6, 'F6', .09, d=4.6); pno(18.6, 'A5', 2.2, .08, .42); solo(19.0, 'F5', 2.2, .12, att=.5, bright=1200)
# ================================================================== 20.0 - 26.7  she pitied him; his sister offered a Hebrew nurse; the baby's own mother (2:6-9): warm, rising
pad(20.0, 27.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=.9, bright=1500)
choir(20.2, 26.8, ['F3', 'A3', 'C4', 'F4'], .26, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.6, att=.6, rel=1.4, peak=1500), 20.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
solo(20.6, 'C5', 2.4, .14, att=.5, bright=1400); bell(21.4, 'A6', .09, d=4.6); pno(22.4, 'F5', 2.2, .08, .44); solo(23.4, 'A4', 2.4, .12, att=.5, bright=1300); pno(24.8, 'C6', 2.0, .08, .44); bell(25.6, 'F6', .10, d=4.6)
# ================================================================== 26.7 - 35.2  when he grew he was adopted; she named him Moses: I drew him out of the water (2:10): calm and settled, a warm swell at the name
pad(26.7, 35.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1300)
choir(27.4, 32.8, ['F3', 'A3', 'C4'], .16, 'oo', att=1.3)
solo(27.8, 'A4', 2.4, .12, att=.6, bright=1100); pno(29.4, 'F5', 2.2, .07, .42); bell(30.2, 'C7', .07, d=4.4); pno(31.6, 'A5', 2.2, .07, .42); solo(31.4, 'C5', 2.4, .12, att=.5, bright=1200)
choir(33.0, 36.0, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.8); bell(33.1, 'F6', .12, d=4.6); pno(33.6, 'C6', 2.0, .08, .44); solo(34.0, 'A4', 2.2, .12, att=.5, bright=1200)
# ================================================================== 35.2 - 41.3  Moses saw an Egyptian beating a Hebrew; he looked around and killed him (2:11-12): dark and taut, timpani and low brass
pad(35.2, 41.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.4, bright=700)
drone(35.2, 41.8, FQ('D1'), .17, att=.5, rel=1.4)
trem_pad(35.6, 40.4, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((36.0, 37.0, 38.0, 38.9)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .05 + .012 * k_)
solo(36.6, 'F4', 2.4, .12, att=.5, bright=850)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.4, rel=1.5, peak=1100), 39.6, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.6, .8), 39.9, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 40.0, .22)
bell(40.6, 'D6', .08, d=4.6)
# ================================================================== 41.3 - 48.9  the next day, a Hebrew asked who made you our judge; Pharaoh heard; Moses fled to Midian (2:13-15): cold and watchful, then a running pulse
pad(41.3, 49.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=900)
trem_pad(42.0, 46.0, ['F3', 'A3', 'C4'], .05, 5.4)
solo(42.4, 'D5', 2.4, .11, att=.5, bright=1000); pno(44.0, 'A4', 2.2, .07, .40); bell(44.8, 'F6', .08, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .7), 45.3, .11)
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1000), 45.4, .09, pan=-.2 + .1 * (nn(m_) % 4))
for k_, t_ in enumerate((46.9, 47.5, 48.1, 48.7)): B['timp'].add(S.timpani(FQ('D1'), 1.0, .5), t_, .07 + .012 * k_)
solo(46.6, 'F4', 2.2, .12, att=.4, bright=900)
# ================================================================== 48.9 - 53.9  the Israelites groaned under slavery, and their cry rose to God (2:23): heavy, then lifting
pad(48.9, 54.4, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.5, bright=800)
drone(48.9, 54.4, FQ('D1'), .16, att=.7, rel=1.4)
for k_, t_ in enumerate((49.4, 50.4, 51.4)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .01 * k_)
solo(49.8, 'A4', 2.2, .12, att=.5, bright=900)
solo(51.3, 'A4', 1.6, .12, att=.4, bright=1100); solo(52.0, 'C5', 1.6, .13, att=.4, bright=1300); solo(52.7, 'F5', 1.8, .14, att=.4, bright=1500)
choir(51.4, 54.2, ['F3', 'A3', 'C4'], .20, 'oo', att=1.0)
# ================================================================== 53.9 - 60.6  God heard, and remembered his covenant with Abraham, Isaac and Jacob (2:24): the warm peak of the story, then settling into the reflection
pad(53.8, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(54.0, 60.0, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 54.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 53.9, .14); bell(54.3, 'F6', .12, d=4.4); solo(54.9, 'D5', 2.4, .16, att=.4, bright=1800); pno(56.2, 'A5', 2.2, .10, .5); bell(57.0, 'C7', .10, d=4.4); solo(57.6, 'F5', 2.4, .14, att=.4, bright=1700)
bell(58.6, 'A6', .10, d=4.6); pno(59.0, 'F5', 2.2, .08, .44)

'''
s = s[:a] + story + s[b:]
open(M + 'compose52_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose51_sfx.py').read()
s = rep(s, 'Episode 51 ambience', 'Episode 52 ambience').replace('out51', 'out52')
s = rep(s, '(g11/src/world51.js, main51.js, reflect51.js)', '(g11/src/world52.js, main52.js, reflect52.js)')
s = rep(s, "np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 66.8, 72.6, 79.0, 85.0, 90.0])", "np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 67.3, 72.6, 79.0, 85.0, 90.0])")
s = rep(s, '(h1 61.8, h2 66.8, h3 72.6, h4 79.0)', '(h1 61.8, h2 67.3, h3 72.6, h4 79.0)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 1)')
b = s.index('# the reflection (shared set, re-timed to the Ep51 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 2). Times follow world52.js / main52.js / reflect52.js
TW = lambda t: float(np.interp(t, [60, 61.4, 67.3, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 67.3, 72.6, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep52 narration (h1 61.8, h2 67.3, h3 72.6, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8); bird_bed(0.0, 4.0, .02, .015, 3); bird_bed(9.0, 41.0, .03, .02, 5); bird_bed(51.0, 53.0, .04, .02, 9)      # dawn, then the day on the Nile, then the evening
cricket_bed(51.5, 61.0, [(0, 0), (1.8, .025), (8.0, .025), (9.5, 0)], 1.5)                           # the night over Goshen
stream_bed(8.6, 36.0, [(0, 0), (1.2, .028), (25.0, .028), (27.4, 0)], 1.2)                           # the Nile at the reeds, then the bank
murmur_bed(14.8, 22.0, .025, 1.0); murmur_bed(32.8, 41.0, .035, 1.0); murmur_bed(41.3, 45.3, .03, 1.0)   # the princess's maids; the brick yard; the next day
murmur_bed(48.9, 54.0, .04, 1.2)                                                                # the Israelites groaning under slavery
fire_bed(54.2, 61.0, [(0, 0), (1.2, .014), (5.6, .014), (6.8, 0)], 1.0)                            # the lit tents of Goshen
wind_bed(60.5, 90.4, .07, 2.0)                                                                  # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)   # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                             # a calm evening
# 0 - 3.5  three months in hiding (2:2): a faint whimper from the hidden baby, an officer's steps on the road
SFX.add(sfx_cloth(1.4), 1.0, .03, 0); SFX.add(sfx_baby_cry(.4, 440), 2.1, .012, -.2)
for k_ in range(8): SFX.add(sfx_step(), 0.6 + .45 * k_, .005, .5 - .1 * k_)
# 3.5 - 9.0  the papyrus basket sealed with pitch (2:3)
SFX.add(sfx_creak(1.0), 4.0, .02, 0); SFX.add(sfx_cloth(.9), 4.8, .03, 0); SFX.add(sfx_stone(), 6.2, .015, .1); SFX.add(sfx_cloth(.9), 7.4, .03, 0); SFX.add(sfx_creak(1.0), 8.2, .02, 0); SFX.add(sfx_low(), 8.5, .03, 0)
# 9.0 - 16.9  placed among the reeds; the sister watches (2:3-4)
SFX.add(sfx_pour(1.0), 10.9, .02, -.1); SFX.add(sfx_cloth(.9), 11.6, .03, 0)
for k_ in range(6): SFX.add(sfx_step(), 12.4 + .4 * k_, .006, -.3 + .1 * k_)
# 14.9 - 20  Pharaoh's daughter and her attendants come to bathe, find the basket, see a crying baby (2:5-6)
for k_ in range(12): SFX.add(sfx_step(), 14.9 + .3 * k_, .007, .5 - .08 * k_)
SFX.add(sfx_cloth(.9), 16.0, .03, 0); SFX.add(sfx_cloth(.9), 16.9, .03, 0); SFX.add(sfx_pour(1.0), 17.2, .02, -.1)
SFX.add(sfx_baby_cry(.55, 470), 17.4, .03, 0); SFX.add(sfx_baby_cry(.55, 480), 18.3, .03, 0); SFX.add(sfx_baby_cry(.55, 475), 19.2, .03, 0)
# 20 - 26.7  she pities him; the sister speaks; the baby's own mother is brought (2:6-9)
SFX.add(sfx_baby_cry(.5, 465), 20.5, .026, 0); SFX.add(sfx_baby_cry(.5, 470), 21.5, .02, 0); SFX.add(sfx_cloth(.9), 22.0, .03, 0)
for k_ in range(6): SFX.add(sfx_step(), 22.5 + .32 * k_, .006, -.3 + .1 * k_)
SFX.add(sfx_cloth(.9), 24.6, .03, 0); SFX.add(sfx_chime(), 25.6, .06, 0); SFX.add(sparkle(1.0, 252), 25.9, .05, 0)
# 26.7 - 35.2  he grows; adopted; named Moses: I drew him out of the water (2:10)
for k_ in range(10): SFX.add(sfx_step(), 27.4 + .35 * k_, .006, .4 - .08 * k_)
SFX.add(sfx_cloth(.9), 30.2, .03, 0); SFX.add(sfx_chime(), 31.4, .06, 0); SFX.add(sfx_pour(1.4), 33.3, .03, -.1); SFX.add(sfx_chime(), 33.6, .07, 0); SFX.add(sparkle(1.0, 333), 33.9, .05, 0)
# 35.2 - 41.3  the brick yard; Moses sees an Egyptian beating a Hebrew; he looks around and kills him (2:11-12): restrained, no outcry
for k_ in range(10): SFX.add(sfx_clack(k_), 35.5 + .6 * k_, .010, -.4 + .06 * k_)
for t_ in (36.1, 36.6, 37.1): SFX.add(sfx_thump(120, .5, .3), t_, .016, .2)
SFX.add(sfx_cloth(.9), 37.8, .03, 0); SFX.add(sfx_low(), 38.6, .04, 0)
SFX.add(sfx_thump(80, .8, .6), 39.9, .06, 0); SFX.add(sfx_earth(1.0), 40.7, .03, 0); SFX.add(sfx_spade(), 41.0, .02, .1)
# 41.3 - 48.9  the next day; who made you our judge; Pharaoh heard; Moses fled to Midian (2:13-15)
SFX.add(sfx_cloth(.9), 43.3, .03, 0); SFX.add(sfx_stone(), 44.4, .02, -.2); SFX.add(sfx_low(), 45.4, .05, 0); SFX.add(sfx_thump(70, 1.2, .5), 45.5, .03, 0)
for k_ in range(14): SFX.add(sfx_step(), 46.9 + .15 * k_, .012, .5 - .08 * k_)
SFX.add(sfx_cloth(.9), 47.4, .03, 0)
# 48.9 - 53.9  groaning under slavery; their cry rose to God (2:23)
SFX.add(sfx_low(), 49.2, .05, 0); SFX.add(sfx_cloth(.9), 50.4, .03, 0); SFX.add(sfx_riser(2.0), 51.3, .06, 0); SFX.add(sfx_chime(), 53.2, .05, 0)
# 53.9 - 60.6  God heard and remembered his covenant (2:24)
SFX.add(sfx_grow(2.6), 53.8, .08, 0); SFX.add(sfx_chime(), 54.0, .07, 0); SFX.add(sparkle(1.0, 541), 54.5, .07, 0); SFX.add(sfx_chime(), 55.2, .06, 0); SFX.add(sparkle(1.0, 552), 56.0, .06, 0)
SFX.add(sfx_chime(), 57.4, .05, 0); SFX.add(sfx_chime(), 58.6, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep51 narration)', '# the reflection (shared set, re-timed to the Ep52 narration)')
open(M + 'compose52_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix51.py').read()
s = s.replace('Episode 51 final mix', 'Episode 52 final mix').replace('out51', 'out52').replace('out_ep51', 'out_ep52').replace('ep51_', 'ep52_').replace('(Ep51, first pass', '(Ep52, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 4.6, 'b1': 12.7, 'b2': 20.2, 'c1': 26.9, 'c2': 35.3, 'd1': 41.4, 'd2': 49.0, 'h1': 61.8, 'h2': 67.3, 'h3': 72.6, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
open(M + 'mix52.py', 'w').write(s)
print('ok')
