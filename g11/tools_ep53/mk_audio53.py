"""Derive the Episode 53 audio scripts from Episode 52's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose53_music.py, compose53_sfx.py and mix53.py.  Run from anywhere:  python3 mk_audio53.py
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose52_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 53 (Exodus 3, The Burning Bush) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a pastoral hush on the slope (a1) -> awe: the angel of the LORD in the flame of the bush, burning and not consumed (a2) -> Moses turns aside; the voice calls his name; here I am (b1) ->
reverent and slow: take off your sandals, holy ground, the God of Abraham, Isaac and Jacob; Moses hides his face (b2) -> dark and heavy: I have seen their misery; then warm: I have come down to rescue them (c1) ->
forward: now go; who am I; I will be with you (c2) -> expectant, then mighty: I am who I am (d1) -> the warm peak of the story: the LORD, the God of your ancestors; this is my name forever (d2) -> the reflection and question as before.
Outputs: out53/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out52', 'out53')
a = s.index("# ================================================================== 0 - 3.5  a Levite woman hid her fine baby")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.6  Moses tends the flock of his father-in-law Jethro (3:1): a pastoral hush at golden hour
pad(0.0, 4.2, ['F2', 'C3', 'F3', 'A3'], .26, att=1.2, bright=1000)
drone(0, 4.2, FQ('F1'), .10, att=1.4, rel=1.4)
solo(0.7, 'A4', 2.2, .11, att=.7, bright=950); pno(1.8, 'C5', 2.2, .07, .40); bell(2.4, 'F6', .06, d=4.6); solo(2.8, 'F4', 2.0, .10, att=.6, bright=900)
# ================================================================== 3.6 - 7.9  he came to Horeb, the mountain of God (3:1): broad, quiet awe
pad(3.6, 8.4, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=1.0, bright=900)
choir(4.0, 8.0, ['D3', 'F3', 'A3'], .14, 'oo', att=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .6), 3.7, .07)
pno(4.6, 'A4', 2.2, .07, .40); solo(5.4, 'D5', 2.4, .11, att=.6, bright=1000); bell(6.2, 'D6', .07, d=4.6); pno(6.8, 'F5', 2.2, .07, .42)
# ================================================================== 7.9 - 11.0  the angel of the LORD appeared as fire in a bush (3:2): a shimmering swell
trem_pad(7.9, 11.4, ['D3', 'A3', 'F4'], .08, 6.2)
pad(7.9, 11.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.8, bright=1400)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .7), 8.0, .10); bell(8.2, 'F6', .10, d=4.6); sparkle_m = None
solo(8.8, 'D5', 2.4, .13, att=.5, bright=1300); bell(9.6, 'A6', .09, d=4.6); pno(10.2, 'F5', 2.2, .08, .42)
# ================================================================== 11.0 - 14.5  it burned, but was not consumed (3:2): wonder, bright and sustained
pad(11.0, 14.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'A3'], .38, att=.7, bright=1900)
choir(11.2, 14.6, ['F3', 'A3', 'D4', 'F4'], .22, 'ah', att=.9)
solo(11.4, 'F5', 2.4, .14, att=.4, bright=1700); bell(12.0, 'C7', .08, d=4.4); pno(12.6, 'A5', 2.2, .08, .44); bell(13.4, 'F6', .10, d=4.6); solo(13.6, 'D5', 2.2, .12, att=.5, bright=1500)
# ================================================================== 14.5 - 17.2  Moses turned aside to see (3:3): a held breath, quiet steps
pad(14.5, 17.6, ['F2', 'C3', 'F3', 'A3'], .28, att=.8, bright=1000)
trem_pad(14.6, 17.4, ['D3', 'A3', 'F4'], .05, 5.4)
drone(14.5, 17.6, FQ('F1'), .10, att=.8, rel=1.2)
solo(15.2, 'A4', 2.2, .11, att=.5, bright=1000); pno(16.0, 'C5', 2.2, .06, .40); bell(16.6, 'A6', .06, d=4.6)
# ================================================================== 17.2 - 21.3  God called: Moses! Moses! -- here I am (3:4): warm, answering
pad(17.2, 21.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.7, bright=1300)
choir(17.4, 21.4, ['F3', 'A3', 'C4'], .18, 'oo', att=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.2, .6), 17.3, .08)
solo(17.8, 'C5', 2.4, .13, att=.4, bright=1300); bell(18.6, 'A6', .08, d=4.6); pno(19.4, 'F5', 2.2, .08, .44); solo(20.0, 'A4', 2.2, .12, att=.5, bright=1200); bell(20.6, 'F6', .08, d=4.6)
# ================================================================== 21.3 - 25.0  take off your sandals, for this is holy ground (3:5): reverent, slow
pad(21.3, 25.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=1.0, bright=1100)
choir(21.5, 25.4, ['D3', 'F3', 'A3', 'D4'], .20, 'oo', att=1.2)
bell(22.2, 'D6', .09, d=4.6); pno(22.8, 'A4', 2.2, .07, .42); solo(23.4, 'F5', 2.4, .12, att=.6, bright=1100); bell(24.2, 'A6', .09, d=4.6)
# ================================================================== 25.0 - 28.4  I am the God of Abraham, Isaac and Jacob (3:6): majestic, brass and choir
pad(25.0, 28.8, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .42, att=.5, bright=1800)
choir(25.2, 28.6, ['F3', 'Bb3', 'D4', 'F4'], .28, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1700), 25.2, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 25.0, .12); bell(25.5, 'F6', .10, d=4.6); solo(26.0, 'D5', 2.4, .15, att=.4, bright=1700); pno(27.0, 'A5', 2.2, .09, .46)
# ================================================================== 28.4 - 31.2  Moses hid his face, afraid to look at God (3:6): the sound drops, a low hush
pad(28.4, 31.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.4, bright=700)
drone(28.4, 31.6, FQ('D1'), .15, att=.4, rel=1.3)
trem_pad(28.6, 31.4, ['D3', 'A3', 'F4'], .06, 5.8)
solo(29.2, 'F4', 2.4, .11, att=.5, bright=850); bell(30.2, 'D6', .07, d=4.6)
# ================================================================== 31.2 - 34.5  I have seen my people's misery and heard their cry (3:7): dark and heavy, a slow pulse
pad(31.2, 34.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.5, bright=800)
drone(31.2, 34.9, FQ('D1'), .16, att=.5, rel=1.3)
for k_, t_ in enumerate((31.5, 32.5, 33.5)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .01 * k_)
solo(31.8, 'A4', 2.2, .12, att=.5, bright=900); solo(33.2, 'F4', 2.0, .12, att=.5, bright=950)
# ================================================================== 34.5 - 37.5  I have come down to rescue them (3:8): the sound lifts, warm
pad(34.5, 38.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.6, bright=1500)
choir(34.7, 37.8, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1500), 34.8, .08, pan=-.2 + .1 * (nn(m_) % 4))
solo(35.0, 'C5', 2.2, .13, att=.4, bright=1400); bell(35.8, 'A6', .09, d=4.6); pno(36.4, 'F5', 2.2, .08, .44)
# ================================================================== 37.5 - 40.5  now go: I am sending you to Pharaoh (3:10): forward motion, a rising pulse
pad(37.5, 40.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.5, bright=1500)
for k_, t_ in enumerate((37.6, 38.1, 38.6, 39.1, 39.6, 40.1)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .5), t_, .06 + .01 * k_)
for m_ in ('F3', 'C4', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.4, rel=1.3, peak=1600), 38.6, .09, pan=-.2 + .1 * (nn(m_) % 4))
solo(37.8, 'A4', 2.0, .12, att=.4, bright=1300); solo(38.8, 'C5', 2.0, .13, att=.4, bright=1400); bell(39.6, 'F6', .09, d=4.6)
# ================================================================== 40.5 - 44.3  who am I? -- I will be with you (3:11-12): tender, then warm
pad(40.5, 44.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.9, bright=1200)
choir(41.5, 44.4, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=1.0)
solo(40.8, 'D5', 2.2, .11, att=.5, bright=1000); pno(41.6, 'A4', 2.2, .07, .42); bell(42.2, 'F6', .08, d=4.6); solo(42.8, 'F5', 2.4, .13, att=.4, bright=1300); bell(43.6, 'C7', .08, d=4.4)
# ================================================================== 44.3 - 48.5  if Israel asks your name, what do I say? (3:13): expectant, a held chord
pad(44.3, 48.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1100)
trem_pad(44.6, 48.4, ['F3', 'A3', 'C4'], .05, 5.4)
solo(45.0, 'D5', 2.4, .11, att=.5, bright=1000); pno(46.2, 'A4', 2.2, .07, .40); bell(47.0, 'F6', .08, d=4.6)
# ================================================================== 48.5 - 52.5  I am who I am: say, I AM has sent me (3:14): mighty and still
pad(48.5, 52.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.4, bright=1900)
choir(48.7, 52.7, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.7)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.8, att=.5, rel=1.4, peak=1900), 48.7, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 48.6, .13); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 48.7, .20)
bell(49.0, 'F6', .12, d=4.6); solo(49.6, 'D5', 2.4, .15, att=.4, bright=1800); pno(50.6, 'A5', 2.2, .09, .46); bell(50.8, 'C7', .10, d=4.4); solo(51.4, 'F5', 2.4, .14, att=.4, bright=1700)
# ================================================================== 52.5 - 56.5  tell Israel: the LORD, the God of your ancestors, has sent me (3:15): warm, rising
pad(52.5, 57.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .40, att=.8, bright=1700)
choir(52.7, 56.8, ['F3', 'A3', 'C4', 'F4'], .26, 'ah', att=.9)
solo(53.0, 'C5', 2.4, .14, att=.4, bright=1500); bell(53.8, 'A6', .09, d=4.6); pno(54.4, 'F5', 2.2, .08, .44); solo(55.0, 'A4', 2.4, .13, att=.4, bright=1400); bell(55.8, 'F6', .10, d=4.6)
# ================================================================== 56.5 - 60.6  this is my name forever (3:15): the warm peak of the story, then settling into the reflection
pad(56.4, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(56.6, 60.0, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 56.6, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 56.5, .14); bell(56.9, 'F6', .12, d=4.4); solo(57.4, 'D5', 2.4, .16, att=.4, bright=1800); pno(58.4, 'A5', 2.2, .10, .5); bell(59.0, 'C7', .10, d=4.4)
bell(59.6, 'A6', .10, d=4.6); pno(59.9, 'F5', 2.2, .08, .44)

'''
s = s[:a] + story + s[b:]
s = s.replace('sparkle_m = None', '')
open(M + 'compose53_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose52_sfx.py').read()
s = rep(s, 'Episode 52 ambience', 'Episode 53 ambience').replace('out52', 'out53')
s = rep(s, '(g11/src/world52.js, main52.js, reflect52.js)', '(g11/src/world53.js, main53.js, reflect53.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 2)')
b = s.index('# the reflection (shared set, re-timed to the Ep52 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 3). Times follow world53.js / main53.js / reflect53.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 65.9, 71.2, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep53 narration (h1 61.8, h2 65.9, h3 71.2, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .035, 1.8); bird_bed(0.0, 8.0, .03, .02, 3); bird_bed(8.0, 14.0, .012, .008, 5)                                    # golden hour on the slope; the birds go quiet at the fire
cricket_bed(21.0, 61.0, [(0, 0), (2.0, .02), (36.0, .02), (39.0, 0)], 1.5)                                                         # dusk, then the night on Horeb
fire_bed(7.9, 60.6, [(0, 0), (1.4, .05), (15.0, .05), (20.0, .035), (52.7, .035), (52.7 + 1.5, 0)], 1.2)                          # the bush burns, not consumed: a soft steady crackle under the whole scene
murmur_bed(31.2, 34.5, .045, 1.0)                                                                                                  # the vision: the brick yard, the people's cry
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.6  the flock: sheep steps and bleats, a staff on the ground (3:1)
for k_ in range(10): SFX.add(hoof(k_), 0.4 + .3 * k_, .008, -.4 + .08 * k_)
SFX.add(sfx_bleat(), 1.0, .03, -.3); SFX.add(sfx_bleat(), 2.2, .026, .3); SFX.add(sfx_cloth(.9), 1.6, .03, 0); SFX.add(sfx_stone(), 3.0, .012, .1)
# 3.6 - 7.9  Horeb, the mountain of God: wind and a distant bleat (3:1)
SFX.add(sfx_bleat(), 4.8, .02, .3); SFX.add(sfx_low(), 6.2, .03, 0)
for k_ in range(8): SFX.add(hoof(k_), 5.4 + .4 * k_, .006, .3 - .08 * k_)
# 7.9 - 11.0  the angel of the LORD in the flame of the bush (3:2): the fire ignites
SFX.add(sfx_grow(2.4), 7.7, .10, 0); SFX.add(sfx_burst(1.2), 8.0, .06, 0); SFX.add(sfx_chime(), 8.4, .09, 0); SFX.add(sparkle(1.0, 84), 8.8, .08, 0); SFX.add(sfx_snap(), 9.6, .02, .2)
# 11.0 - 14.5  burning, not consumed (3:2): crackle and shimmer
SFX.add(sfx_snap(), 11.6, .02, -.2); SFX.add(sfx_snap(), 12.5, .018, .3); SFX.add(sfx_chime(), 12.2, .08, 0); SFX.add(sparkle(1.0, 123), 12.7, .08, 0); SFX.add(sfx_snap(), 13.6, .02, 0)
# 14.5 - 17.2  Moses turned aside to see (3:3): steps on the slope
for k_ in range(8): SFX.add(sfx_step(), 14.5 + .33 * k_, .007, -.3 + .1 * k_)
SFX.add(sfx_cloth(.9), 16.8, .03, 0)
# 17.2 - 21.3  the voice calls: Moses! Moses! -- here I am (3:4)
SFX.add(sfx_chime(), 17.5, .08, 0); SFX.add(sparkle(1.0, 175), 17.8, .06, 0); SFX.add(sfx_low(), 18.6, .04, 0); SFX.add(sfx_chime(), 19.4, .07, 0)
# 21.3 - 25.0  take off your sandals; holy ground (3:5): the straps, the sandals set down
SFX.add(sfx_cloth(.9), 22.0, .03, 0); SFX.add(sfx_rip(.4, .8), 22.6, .014, 0); SFX.add(sfx_cloth(.9), 23.2, .03, 0); SFX.add(sfx_stone(), 23.8, .02, -.1); SFX.add(sfx_stone(), 24.2, .016, -.2); SFX.add(sfx_chime(), 24.4, .06, 0)
# 25.0 - 28.4  I am the God of Abraham, Isaac and Jacob (3:6): a deep swell
SFX.add(sfx_grow(2.6), 24.9, .08, 0); SFX.add(sfx_thump(60, 1.6, .7), 25.1, .07, 0); SFX.add(sfx_chime(), 25.5, .06, 0); SFX.add(sparkle(1.0, 255), 26.0, .07, 0)
# 28.4 - 31.2  Moses hid his face (3:6): cloth, a held breath
SFX.add(sfx_cloth(.9), 28.8, .035, 0); SFX.add(sfx_low(), 29.6, .045, 0)
# 31.2 - 34.5  the vision of the brick yard (3:7): clack of bricks, spade, a low sound
for k_ in range(8): SFX.add(sfx_clack(k_), 31.4 + .4 * k_, .009, -.4 + .1 * k_)
SFX.add(sfx_spade(), 32.4, .016, .1); SFX.add(sfx_low(), 33.2, .045, 0)
# 34.5 - 37.5  I have come down to rescue them (3:8): a lift
SFX.add(sfx_riser(2.0), 34.6, .06, 0); SFX.add(sfx_chime(), 35.6, .07, 0); SFX.add(sparkle(1.0, 356), 36.0, .06, 0)
# 37.5 - 40.5  now go (3:10): steps forward
for k_ in range(8): SFX.add(sfx_step(), 37.8 + .32 * k_, .008, -.2 + .06 * k_)
SFX.add(sfx_cloth(.9), 39.4, .03, 0)
# 40.5 - 44.3  who am I? I will be with you (3:11-12): a held calm, a soft chime
SFX.add(sfx_cloth(.9), 41.0, .03, 0); SFX.add(sfx_chime(), 43.0, .08, 0); SFX.add(sparkle(1.0, 430), 43.3, .07, 0)
# 44.3 - 48.5  what is your name? (3:13): breath, a cricket pause
SFX.add(sfx_low(), 45.2, .03, 0); SFX.add(sfx_cloth(.9), 46.6, .03, 0)
# 48.5 - 52.5  I AM WHO I AM (3:14): the great swell
SFX.add(sfx_grow(2.6), 48.4, .10, 0); SFX.add(sfx_thump(55, 1.8, .8), 48.6, .08, 0); SFX.add(sfx_chime(), 49.0, .08, 0); SFX.add(sparkle(1.0, 490), 49.4, .08, 0); SFX.add(sfx_chime(), 50.5, .07, 0); SFX.add(sparkle(1.0, 505), 50.8, .07, 0)
# 52.5 - 56.5  tell Israel (3:15): gentle chimes
SFX.add(sfx_chime(), 53.4, .06, 0); SFX.add(sfx_chime(), 54.8, .06, 0); SFX.add(sparkle(1.0, 548), 55.2, .06, 0)
# 56.5 - 60.6  this is my name forever (3:15): the warm peak, a long swell into the reflection
SFX.add(sfx_grow(2.6), 56.4, .09, 0); SFX.add(sfx_chime(), 56.9, .07, 0); SFX.add(sparkle(1.0, 569), 57.4, .07, 0); SFX.add(sfx_chime(), 58.6, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep52 narration)', '# the reflection (shared set, re-timed to the Ep53 narration)')
open(M + 'compose53_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix52.py').read()
s = s.replace('Episode 52 final mix', 'Episode 53 final mix').replace('out52', 'out53').replace('out_ep52', 'out_ep53').replace('ep52_', 'ep53_').replace('(Ep52, first pass', '(Ep53, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 7.9, 'b1': 14.5, 'b2': 21.3, 'c1': 31.2, 'c2': 37.5, 'd1': 44.3, 'd2': 52.5, 'h1': 61.8, 'h2': 65.9, 'h3': 71.2, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
old = re.search(r"_XM = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XM = [(0, 0), (70.9, 0), (71.3, -4.0), (77.7, -4.0), (78.3, 0), (78.6, 0), (78.9, -4.5), (82.0, -4.5), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XS = [(0, 0), (70.9, 0), (71.3, -4.5), (77.7, -4.5), (78.3, 0), (78.6, 0), (78.9, -4.0), (82.0, -4.0), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]\n")
open(M + 'mix53.py', 'w').write(s)
print('ok')
