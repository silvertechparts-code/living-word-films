"""Derive the Episode 49 audio scripts from Episode 48's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose49_music.py, compose49_sfx.py and mix49.py.  Run from anywhere:  python3 mk_audio49.py
"""
import re
M = '/home/claude/music/'

# ---------------------------------------------------------------- music
s = open(M + 'compose48_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 49 (Genesis 49, Jacob's Last Words) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the twelve sons gather at the old man's bed at evening (a1, tender, a lift as he calls them) -> to Reuben, unstable as water (a2, a minor hush) -> Simeon and Levi, fierce anger, scattered (b1, tremolo and timpani tension) -> Judah, the lion's cub, the ruler's staff (b2, brass and choir, a majestic rise) -> the prayer 'I wait for your salvation, Lord' (c1, reverent) -> Joseph, the bow that stayed firm (c2, strong and warm) -> the twelve tribes (d1, the warm peak of the story) -> the burial charge at Machpelah (d2, a solemn hush) -> he draws his feet into the bed and dies (e1, the softest, then a quiet settle) -> the reflection (same hopeful rise as every episode) -> the question chord.
Outputs: out49/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out48', 'out49')
a = s.index('# ================================================================== 0 - 7.7  Joseph brings')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 6.7  the twelve sons come to the old man's bed at evening; 'gather round' (49:1-2): tender, a lift as he calls
drone(0, 7.0, FQ('F1'), .14, att=1.2, rel=1.8)
pad(0.2, 3.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1300)
bell(0.9, 'C6', .10, d=4.6); solo(1.6, 'A4', 2.6, .14, att=.6, bright=1200); arp(2.0, 3.8, 41, 4, .06, .42); B['timp'].add(S.timpani(FQ('F1'), 1.8, .6), 2.6, .09)
pad(3.4, 7.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.7, bright=1500)
choir(4.0, 7.0, ['F3', 'A3', 'C4'], .18, 'oo', att=1.2); bell(4.6, 'F6', .11, d=4.4); solo(4.8, 'D5', 2.0, .14, att=.4, bright=1500)
# ================================================================== 6.8 - 13.4  to Reuben: first in strength, unstable as water, you will not be first (49:3-4): a minor hush
pad(6.8, 13.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.9, bright=900)
drone(6.8, 13.8, FQ('D1'), .10, att=1.2, rel=1.6)
solo(7.4, 'A4', 2.4, .14, att=.5, bright=950); pno(8.4, 'D5', 2.2, .08, .42); bell(9.0, 'A6', .07, d=4.6); solo(10.0, 'F4', 2.4, .12, att=.6, bright=900); pno(11.0, 'C5', 2.2, .07, .40)
# ================================================================== 13.4 - 21.4  Simeon and Levi: anger fierce, weapons violent, scattered in Israel (49:5-7): tremolo and timpani tension
pad(13.4, 21.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.7, bright=800)
drone(13.4, 21.8, FQ('D1'), .15, att=1.0, rel=1.4)
trem_pad(13.8, 21.2, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((13.8, 15.0, 16.2, 17.4, 18.6, 19.8)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * k_)
solo(14.4, 'F4', 2.4, .13, att=.5, bright=850); pno(16.0, 'A4', 2.2, .07, .40); bell(18.0, 'D6', .08, d=4.6); pno(19.6, 'F4', 2.2, .06, .38)
# ================================================================== 21.4 - 28.6  Judah: your brothers will praise you, a lion's cub, the ruler's staff will not leave you (49:8-10): a majestic rise
pad(21.4, 29.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.6, bright=1800)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1900), 21.8, .15, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 21.6, .15); choir(22.0, 28.4, ['F3', 'Bb3', 'D4', 'F4'], .30, 'ah', att=.8); bell(22.2, 'F6', .12, d=4.4)
solo(22.8, 'D5', 2.4, .17, att=.4, bright=1800); arp(23.6, 27.0, 34, 4, .08, .46); pno(24.8, 'F5', 2.2, .10, .48); bell(25.6, 'C7', .10, d=4.4)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1800), 25.8, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 25.7, .14)
# ================================================================== 28.6 - 35.0  he spoke to more of his sons and prayed: 'I wait for your salvation, Lord' (49:18): reverent
pad(28.6, 35.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1400)
choir(29.0, 34.6, ['F3', 'A3', 'C4', 'F4'], .26, 'oo', att=1.3)
solo(29.8, 'C5', 2.4, .14, att=.6, bright=1300); bell(30.4, 'A6', .09, d=4.6); pno(31.4, 'F5', 2.2, .08, .44)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.5, peak=1400), 31.8, .08, pan=-.2 + .1 * (nn(m_) % 4))
bell(32.0, 'F6', .12, d=4.4); solo(32.4, 'A4', 2.4, .14, att=.5, bright=1400); pno(33.6, 'C6', 2.0, .07, .42)
# ================================================================== 35.0 - 41.8  Joseph: archers attacked him, but his bow stayed firm by the God of Jacob (49:22-24): strong and warm
pad(35.0, 42.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.7, bright=1700)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1700), 35.6, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .7), 35.4, .12); B['timp'].add(S.timpani(FQ('F1'), 1.8, .5), 37.4, .09)
choir(36.0, 41.6, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=1.0); bell(36.4, 'F6', .11, d=4.4); solo(37.0, 'D5', 2.4, .15, att=.5, bright=1600)
pno(38.2, 'F5', 2.2, .09, .46); bell(39.2, 'C7', .09, d=4.4); pno(40.2, 'A5', 2.2, .08, .44)
# ================================================================== 41.8 - 48.0  the twelve tribes of Israel, each with the blessing that fit him (49:28): the warm peak of the story
pad(41.8, 48.6, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .44, att=.6, bright=1900)
choir(42.0, 47.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .32, 'ah', att=.8)
for m_ in ('F3', 'C4', 'F4', 'A4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1900), 42.2, .13, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 42.0, .15); bell(42.4, 'A6', .12, d=4.4); solo(42.6, 'C5', 2.4, .17, att=.4, bright=1800); arp(43.4, 46.8, 41, 4, .08, .46)
pno(44.6, 'A5', 2.2, .10, .5); bell(45.2, 'C7', .10, d=4.4); solo(46.4, 'F5', 2.4, .14, att=.4, bright=1700)
# ================================================================== 48.0 - 54.6  'bury me with my fathers in the cave at Machpelah, which Abraham bought' (49:29-32): a solemn hush
pad(48.0, 55.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=1.0, bright=1000)
drone(48.0, 55.0, FQ('D1'), .12, att=1.4, rel=1.6)
solo(48.6, 'A4', 2.6, .14, att=.6, bright=1000); pno(49.6, 'D5', 2.2, .08, .42); solo(50.8, 'F4', 2.4, .13, att=.6, bright=1000); bell(51.2, 'D6', .09, d=4.6); pno(52.6, 'A4', 2.2, .07, .40)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .5), 51.8, .08)
# ================================================================== 54.6 - 61.7  he drew his feet into the bed, breathed his last, and was gathered to his people (49:33): the softest, then a warm settle
pad(54.6, 61.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1300)
choir(55.0, 61.0, ['F3', 'A3', 'C4', 'F4'], .22, 'oo', att=1.4)
solo(55.4, 'C5', 2.6, .13, att=.7, bright=1200); pno(56.8, 'A5', 2.2, .08, .44); bell(57.6, 'F6', .10, d=4.6); solo(58.0, 'A4', 2.6, .12, att=.7, bright=1200); bell(59.4, 'C7', .10, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.6, .7), 57.0, .10)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.4, peak=1500), 58.2, .08, pan=-.2 + .1 * (nn(m_) % 4))

'''
s = s[:a] + story + s[b:]
open(M + 'compose49_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose48_sfx.py').read()
s = s.replace('Episode 48 ambience', 'Episode 49 ambience').replace('out48', 'out49')
s = s.replace('(g11/src/world48.js, main48.js, reflect48.js)', '(g11/src/world49.js, main49.js, reflect49.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 48)')
b = s.index('# the reflection (shared set, re-timed to the Ep48 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 49). Times follow world49.js / main49.js / reflect49.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 66.8, 72.6, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep49 narration (h1 61.8, h2 66.8, h3 72.6, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8); bird_bed(0.2, 20.0, .04, .02, 5)                                    # Goshen at golden hour
cricket_bed(14.0, 62.0, [(0, 0), (8.0, .02), (28.0, .03), (44.0, .03), (45.0, .03)], 2.5)         # sunset to dusk
fire_bed(0.5, 59.8, [(0, 0), (2.5, .016), (53.0, .016), (59.0, .004)], 1.2)                        # the lamps by Jacob's bed, dimming at the end
wind_bed(60.5, 90.4, .07, 2.0)                                                                  # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)   # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                             # a calm evening
# 0 - 6.7  the twelve sons come to the bed (49:1); 'gather round' (49:2)
for k_ in range(14): SFX.add(sfx_step(), .4 + .3 * k_, .010 - .0004 * k_, -.5 + .07 * k_)
for k_ in range(10): SFX.add(sfx_step(), .7 + .36 * k_, .007, .3 - .06 * k_)
SFX.add(sfx_bleat(), .9, .008, -.4); SFX.add(sfx_bleat(), 2.3, .007, -.3)
SFX.add(sfx_cloth(1.4), 4.2, .04, 0); SFX.add(sfx_creak(1.2), 4.6, .03, 0); SFX.add(sfx_grow(2.2), 4.8, .06, 0); SFX.add(sfx_chime(), 4.8, .07, 0)
# 6.8 - 13.4  to Reuben (49:3-4)
SFX.add(sfx_cloth(.9), 7.6, .03, .1); SFX.add(sfx_low(), 9.8, .04, 0); SFX.add(sfx_cloth(.9), 11.4, .025, 0)
# 13.4 - 21.4  Simeon and Levi (49:5-7)
SFX.add(sfx_low(), 13.8, .05, 0); SFX.add(sfx_heartbeat(3.0), 14.0, .018, 0); SFX.add(sfx_cloth(1.0), 15.4, .04, 0); SFX.add(sfx_thump(80, .6, .3), 17.4, .02, 0); SFX.add(sfx_low(), 18.6, .04, 0)
# 21.4 - 28.6  Judah (49:8-10)
SFX.add(sfx_grow(2.4), 22.0, .08, 0); SFX.add(sfx_chime(), 22.2, .10, 0); SFX.add(sparkle(1.0, 491), 22.4, .08, 0); SFX.add(sfx_cloth(.9), 23.4, .03, 0); SFX.add(sfx_chime(), 25.0, .08, 0)
# 28.6 - 35.0  the prayer (49:18)
SFX.add(sfx_cloth(.9), 29.0, .03, 0); SFX.add(sfx_grow(2.6), 31.0, .10, 0); SFX.add(sfx_chime(), 31.2, .10, 0); SFX.add(sparkle(1.0, 492), 31.4, .08, 0)
# 35.0 - 41.8  Joseph, the bow (49:22-24)
SFX.add(sfx_chime(), 35.8, .07, 0); SFX.add(sfx_creak(1.0), 37.4, .03, 0); SFX.add(sfx_grow(2.4), 38.6, .08, 0); SFX.add(sfx_chime(), 38.8, .09, 0); SFX.add(sparkle(1.0, 493), 39.0, .07, 0)
# 41.8 - 48.0  the twelve tribes (49:28)
SFX.add(sfx_grow(2.6), 42.2, .09, 0); SFX.add(sfx_chime(), 42.4, .10, 0); SFX.add(sparkle(1.0, 494), 42.6, .08, 0); SFX.add(sfx_cloth(.9), 44.0, .03, 0); SFX.add(sfx_chime(), 45.4, .08, 0)
# 48.0 - 54.6  the charge: the cave at Machpelah (49:29-32)
SFX.add(sfx_low(), 48.4, .05, 0); SFX.add(sfx_cloth(.9), 50.0, .03, 0); SFX.add(sfx_low(), 51.4, .04, 0); SFX.add(sfx_chime(), 52.4, .05, 0)
# 54.6 - 61.7  he drew his feet into the bed and breathed his last (49:33)
SFX.add(sfx_cloth(1.4), 55.2, .04, 0); SFX.add(sfx_creak(1.2), 55.6, .025, 0); SFX.add(sfx_heartbeat(3.4), 55.6, .016, 0); SFX.add(sfx_low(), 57.6, .04, 0)
SFX.add(sfx_chime(), 58.6, .07, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep48 narration)', '# the reflection (shared set, re-timed to the Ep49 narration)')
open(M + 'compose49_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix48.py').read()
s = s.replace('Episode 48 final mix', 'Episode 49 final mix').replace('out48', 'out49').replace('out_ep48', 'out_ep49').replace('ep48_', 'ep49_').replace('(Ep47, first pass', '(Ep49, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 6.8, 'b1': 13.4, 'b2': 21.4, 'c1': 28.6, 'c2': 35.0, 'd1': 41.8, 'd2': 48.0, 'e1': 54.6, 'h1': 61.8, 'h2': 66.8, 'h3': 72.6, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
# Ep49 h3 runs to 77.33: hold the dips under it a little longer
assert "(76.3, -4.0), (77.0, 0)" in s and "(76.3, -4.5), (77.0, 0)" in s
s = s.replace("(76.3, -4.0), (77.0, 0)", "(77.5, -4.0), (78.1, 0)").replace("(76.3, -4.5), (77.0, 0)", "(77.5, -4.5), (78.1, 0)")
open(M + 'mix49.py', 'w').write(s)
print('ok')
