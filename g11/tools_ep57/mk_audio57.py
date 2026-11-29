"""Derive the Episode 57 audio scripts from Episode 56's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose57_music.py, compose57_sfx.py, mix57.py and lowtp57.py.  Run from anywhere:  python3 mk_audio57.py
Timeline (g11/src/world57.js, cams57.py): 0 the LORD's light over the Nile | 1.9 Pharaoh's court (7:1-4) | 4.0 the Egyptians will know the LORD (7:5) | 6.7 Moses 80, Aaron 83 (7:7) |
11.0 Aaron's staff thrown down 11.9, a snake 12.85 (7:10) | 15.4 the magicians' staffs thrown 17.7/18.2/18.7, snakes (7:11-12) | 19.9 Aaron's snake swallows them 20.6/21.2/21.8 (7:12) |
22.9 Pharaoh's heart is hard (7:13) | 25.4 he would not listen | 29.0 the bank of the Nile in the morning (7:15) | 31.7 the LORD sent me | 35.0 let my people go (7:16) |
37.9 by this you shall know (7:17) | 41.0 the strike at 43.3 (7:20) | 46.4 the fish die, the river stinks (7:21) | 49.7 the magicians' bowls turn red 50.9/51.3/51.7 (7:22) |
52.6 Pharaoh goes into his house 54.7 (7:23) | 55.4 the Egyptians dig (7:24) | 57.6 seven days (7:25) | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose56_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 57 (Exodus 7, The Nile Turns to Blood) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD's light over the Nile, Pharaoh in his court, the Egyptians will know the LORD (a1) -> two old brothers, the staff becomes a snake, the magicians do the same, the snake swallows theirs (a2, b1) ->
Pharaoh's heart is hard, he will not listen (b2) -> the morning on the bank, let my people go, by this you will know (c1, c2) -> the strike, the water turns to blood, the fish die (d1) -> the magicians copy it, Pharaoh goes into his house (d2) ->
the Egyptians dig, seven days (d2) -> the reflection and question as before.
Outputs: out57/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out56', 'out57')
a = s.index("# ================================================================== 0 - 3.0  the LORD speaks to Moses (6:1)")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 1.9  the LORD's light over the Nile: a hushed, sacred opening
pad(0.0, 2.3, ['F2', 'C3', 'F3', 'A3'], .30, att=.5, bright=1000)
choir(0.1, 2.2, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.8)
bell(0.5, 'F6', .09, d=4.6); solo(1.0, 'C5', 2.0, .10, att=.4, bright=1100)
# ================================================================== 1.9 - 4.0  Pharaoh in his court (7:1-4): the throne, low brass and a drum
pad(1.9, 4.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=800)
drone(1.9, 4.4, FQ('D1'), .16, att=.3, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.05, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 2.08, .13)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.4, rel=1.2, peak=1000), 2.6, .08, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 4.0 - 6.7  the Egyptians shall know that I am the LORD (7:5): a glowing pad
pad(4.0, 7.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1500)
choir(4.2, 6.9, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.8)
bell(4.5, 'F6', .08, d=4.6); solo(5.0, 'D5', 2.0, .12, att=.4, bright=1400); bell(6.0, 'C7', .06, d=4.4)
# ================================================================== 6.7 - 11.0  Moses eighty, Aaron eighty-three (7:7): sparse, aged
pad(6.7, 11.3, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=900)
solo(7.4, 'A4', 2.0, .10, att=.5, bright=900); pno(8.5, 'F4', 2.0, .06, .38); solo(9.3, 'G4', 1.8, .09, att=.5, bright=900); bell(10.2, 'D6', .05, d=4.6)
# ================================================================== 11.0 - 15.4  Aaron's staff, thrown down, becomes a snake (7:10): a held breath, then the swell
pad(11.0, 12.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.4, bright=850)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 11.9, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 11.92, .11)
trem_pad(12.3, 15.6, ['D3', 'A3', 'F4'], .08, 5.8)
pad(12.5, 15.7, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.25, bright=1100)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 12.85, .14); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 12.88, .15)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 2.6, att=.25, rel=1.2, peak=1500), 12.85, .10, pan=-.2 + .1 * (nn(m_) % 4))
bell(12.9, 'Db6', .06, d=4.6); solo(13.6, 'Db5', 1.8, .10, att=.4, bright=1000)
# ================================================================== 15.4 - 19.9  the magicians of Egypt do the same (7:11-12): eerie, a shimmer under low strings
trem_pad(15.4, 20.2, ['D3', 'A3', 'F4'], .08, 6.6)
pad(15.4, 20.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=1000)
for t_, nm in ((17.7, 'F5'), (18.2, 'A5'), (18.7, 'Db6')): bell(t_ + .5, nm, .06, d=3.6)
solo(16.6, 'Db5', 2.0, .09, att=.5, bright=950); solo(18.6, 'F5', 1.8, .08, att=.4, bright=1100)
# ================================================================== 19.9 - 22.9  Aaron's staff swallows theirs (7:12): the peak, three hard hits and brass
pad(19.9, 23.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .42, att=.3, bright=1800)
choir(20.2, 23.0, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.5)
for k_, t_ in enumerate((20.6, 21.2, 21.8)):
    B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .9), t_, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 1.8), t_ + .02, .13)
    for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=1.0, peak=1900), t_, .08 + .02 * k_, pan=-.2 + .1 * (nn(m_) % 4))
bell(21.9, 'F6', .08, d=4.6); solo(22.0, 'D5', 2.0, .12, att=.3, bright=1600)
# ================================================================== 22.9 - 25.4  Pharaoh's heart is hard (7:13): heavy, falling
pad(22.9, 25.8, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=750)
drone(22.9, 25.8, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 23.3, .11); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 23.32, .12); solo(24.0, 'F4', 2.0, .10, att=.6, bright=800)
# ================================================================== 25.4 - 29.0  he would not listen, as the LORD had said (7:13): cold, low brass
pad(25.4, 29.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.6, bright=800)
drone(25.4, 29.4, FQ('G1'), .13, att=.6, rel=1.4)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=950), 26.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(27.4, 'Bb4', 2.0, .09, att=.6, bright=800); pno(28.2, 'D4', 1.8, .05, .36)
# ================================================================== 29.0 - 31.7  the morning on the bank of the Nile (7:15): quiet, a little light
pad(29.0, 32.0, ['F2', 'C3', 'F3', 'A3'], .26, att=1.0, bright=1100)
solo(29.4, 'F4', 2.0, .10, att=.5, bright=1100); pno(30.4, 'C5', 2.0, .06, .40); bell(31.0, 'A6', .06, d=4.6)
# ================================================================== 31.7 - 35.0  the LORD, the God of the Hebrews, sent me to you (7:16): firm and warm
pad(31.7, 35.3, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
choir(31.9, 35.1, ['F3', 'Bb3', 'D4'], .18, 'oo', att=.9)
solo(32.2, 'D5', 2.2, .11, att=.5, bright=1300); pno(33.4, 'Bb4', 2.0, .06, .42); bell(34.0, 'F6', .06, d=4.6)
# ================================================================== 35.0 - 37.9  let my people go, that they may serve me (7:16): hope rises
pad(35.0, 38.2, ['F2', 'C3', 'F3', 'A3'], .34, att=.8, bright=1400)
choir(35.2, 37.9, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.9)
solo(35.5, 'C5', 2.2, .12, att=.5, bright=1400); bell(36.0, 'F6', .08, d=4.6); pno(36.8, 'A5', 2.0, .07, .44)
# ================================================================== 37.9 - 41.0  by this you shall know that I am the LORD (7:17): a glowing pad, a held tension
pad(37.9, 41.5, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1500)
choir(38.1, 41.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.8)
solo(38.4, 'D5', 2.2, .12, att=.4, bright=1400); bell(39.2, 'C7', .06, d=4.4)
trem_pad(40.0, 43.3, ['D3', 'A3', 'F4'], .07, 5.6)
# ================================================================== 41.0 - 46.4  the strike (7:20): a rise to 43.3, a great hit, the red spreads
pad(41.0, 43.3, ['D2', 'A2', 'D3', 'F3'], .34, att=1.2, bright=1000)
drone(41.0, 43.4, FQ('D1'), .15, att=1.0, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 43.3, .16); B['sub'].add(S.sub_boom(FQ('D1'), 3.2), 43.3, .18)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.4, att=.1, rel=1.6, peak=2000), 43.3, .12, pan=-.2 + .1 * (nn(m_) % 4))
pad(43.3, 47.0, ['D2', 'A2', 'D3', 'F3', 'Bb3'], .40, att=.2, bright=1300)
choir(43.5, 46.8, ['D3', 'F3', 'A3', 'D4'], .22, 'ah', att=.4)
bell(43.4, 'D6', .09, d=4.6); solo(44.6, 'F4', 2.0, .11, att=.5, bright=1000)
# ================================================================== 46.4 - 49.7  the fish die, the river stinks, the Egyptians cannot drink (7:21): dark and low
trem_pad(46.4, 50.0, ['D3', 'A3', 'F4'], .07, 5.6)
pad(46.4, 50.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.5, bright=800)
drone(46.4, 50.0, FQ('Bb1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 46.6, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.6, att=.7, rel=1.2, peak=950), 47.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(48.2, 'Db5', 1.8, .08, att=.5, bright=800)
# ================================================================== 49.7 - 52.6  the magicians do the same with their magic (7:22): the bowls turn red, a cold shimmer
pad(49.7, 52.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=900)
for t_, nm in ((50.9, 'D6'), (51.3, 'F6'), (51.7, 'A6')): bell(t_, nm, .07, d=3.8)
drone(49.7, 52.9, FQ('D1'), .14, att=.5, rel=1.2)
# ================================================================== 52.6 - 55.4  Pharaoh turns and goes into his house (7:23): a held, closing weight
pad(52.6, 55.8, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.5, bright=750)
drone(52.6, 55.8, FQ('G1'), .14, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('G1'), 2.0, .7), 54.7, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.0), 54.72, .12)
solo(53.4, 'D5', 2.0, .09, att=.6, bright=800)
# ================================================================== 55.4 - 57.6  the Egyptians dig along the Nile for water (7:24): sparse, uneasy
pad(55.4, 58.0, ['D2', 'A2', 'D3', 'F3'], .26, att=.6, bright=800)
solo(55.9, 'F4', 1.8, .08, att=.5, bright=850); pno(56.8, 'A4', 1.8, .05, .36)
# ================================================================== 57.6 - 60.6  seven days (7:25): a warm swell into the reflection
pad(57.6, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.0, bright=1200)
choir(57.8, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.0)
solo(58.0, 'D5', 2.2, .12, att=.5, bright=1300); bell(58.4, 'F6', .08, d=4.6); pno(59.0, 'A5', 2.0, .07, .44); solo(59.4, 'F5', 1.8, .10, att=.5, bright=1200)
bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
open(M + 'compose57_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose56_sfx.py').read()
s = rep(s, 'Episode 56 ambience', 'Episode 57 ambience').replace('out56', 'out57')
s = rep(s, '(g11/src/world56.js, main56.js, reflect56.js)', '(g11/src/world57.js, main57.js, reflect57.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 6)')
b = s.index('# the reflection (shared set, re-timed to the Ep56 narration)')
scene = r'''# ---- Episode 57 palette: a staff striking water, snakes, flies, the red bowls, the Egyptians' spades
def sfx_splash(d=2.2, g=1.0):
    """a staff struck on the surface of a river: a sharp slap and crack, a heavy low thump, a spray of drops, then a slow rolling wash"""
    n = int(d * SR); t = np.arange(n) / SR
    slap = bp(nz(n), 1200, 7500, 2) * np.exp(-t / .045) * 1.1 + hp(nz(n), 3000, 1) * np.exp(-t / .012) * .5
    thump = np.sin(2 * np.pi * (74 - 26 * (1 - np.exp(-t / .12))) * t) * np.exp(-t / .22) * .9 + lp(nz(n), 200, 2) * np.exp(-t / .16) * 1.1
    spray = bp(nz(n), 2500, 9000, 2) * np.minimum(1, t / .05) * np.exp(-(t - .05).clip(0) / .35) * .35
    for _ in range(int(d * 34)):
        i = int(r_.uniform(.04, d * .7) * SR); m = int(.05 * SR); tt = np.arange(m) / SR; f = r_.uniform(600, 2200) * (1 + 1.4 * tt / .05)
        spray[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / .012) * r_.uniform(.08, .3) * np.exp(-i / SR / (d * .45))
    wash = bp(nz(n), 300, 2400, 2) * (.5 + .5 * smooth_noise(n, 3.0)) * np.minimum(1, t / .3) * np.exp(-t / (d * .45)) * .3
    return ((slap + thump + spray + wash) * g * .5).astype(np.float32)
def sfx_slither(d=1.3, g=1.0):
    """a snake moving on stone: a dry, scaly rustle that swells and falls, with a faint hiss"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.3
    y = bp(nz(n), 1800, 6500, 2) * np.clip(.55 + .6 * smooth_noise(n, 17.0), 0, 2) * .5 + bp(nz(n), 500, 1600, 2) * .16 * (.5 + .5 * np.sin(2 * np.pi * 4.5 * t))
    for _ in range(int(d * 40)):
        i = int(r_.uniform(0, d - .02) * SR); m = int(.014 * SR); y[i:i + m] += hp(nz(m), 2500, 1) * np.exp(-np.arange(m) / SR / .004) * r_.uniform(.08, .3)
    return (y * env * g * .45).astype(np.float32)
def flies_bed(t0, t1, keys, fade=1.5):
    """flies over a dead river: many thin wavering buzzes that drift in and out; level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = np.zeros(n)
        for _ in range(9):
            f0 = r_.uniform(150, 260); ph = np.cumsum(f0 * (1 + .06 * smooth_noise(n, r_.uniform(1.5, 4.0))) / SR) * 2 * np.pi
            amp = np.clip(.5 + 1.1 * smooth_noise(n, r_.uniform(.3, .9)), 0, 2) ** 2
            y += (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * amp * .1
        y = bp(y + bp(nz(n), 1200, 4500, 1) * .02, 120, 3200, 2)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sfx_bowl_red(d=1.0, g=1.0):
    """a bowl of water going dark: a soft wet swirl and a low pulse under it"""
    n = int(d * SR); t = np.arange(n) / SR
    sw = bp(nz(n), 300, 1800, 2) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5 * (.5 + .5 * smooth_noise(n, 5.0)) * .45
    pulse = np.sin(2 * np.pi * 58 * t) * np.exp(-t / .3) * .6 + lp(nz(n), 160, 2) * np.exp(-t / .2) * .35
    return ((sw + pulse) * g * .5).astype(np.float32)

# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 7). Times follow world57.js / main57.js / reflect57.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 67.2, 72.4, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep57 narration (h1 61.8, h2 67.2, h3 72.4, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
cricket_bed(0.0, 3.4, [(0, .004), (1.0, .014), (2.0, .01), (3.4, 0)], 1.0)                                                         # the last of the night, the hook
bird_bed(1.9, 29.0, .02, .012, 5)                                                                                                  # the court in daylight
stream_bed(0.0, 4.4, [(0, 0), (.8, .016), (3.4, .016), (4.4, 0)], .8)                                                              # the Nile under the shaft of light
stream_bed(28.6, 49.7, [(0, 0), (1.5, .022), (14.2, .022), (16.6, .008), (21.1, .004)], 1.2)                                       # the Nile, and then the red water
bird_bed(29.0, 42.5, .03, .02, 7)                                                                                                  # the morning on the bank
murmur_bed(46.4, 52.8, .035, 1.2)                                                                                                  # the Egyptians at the dead river
flies_bed(46.0, 60.6, [(0, 0), (2.0, .035), (7.0, .045), (12.0, .04), (14.6, .02)], 1.5)                                           # the flies over the red water
cricket_bed(55.6, 62.0, [(0, 0), (2.0, .016), (6.4, .02)], 1.5)                                                                     # dusk, the seven days
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 1.9  the LORD's light over the Nile: the voice of light swells, a chime
SFX.add(sfx_grow(2.0), 0.0, .05, 0); SFX.add(sfx_chime(), 0.5, .05, 0); SFX.add(sparkle(1.0, 570), 1.0, .04, 0)
# 1.9 - 4.0  Pharaoh in his court (7:1-4): a low beat, stone, cloth
SFX.add(sfx_low(), 2.0, .04, 0); SFX.add(sfx_thump(52, 1.6, .7), 2.1, .05, 0); SFX.add(sfx_cloth(.9), 2.9, .025, 0); SFX.add(sfx_stone(), 3.4, .012, .1)
# 4.0 - 6.7  the Egyptians shall know that I am the LORD (7:5): chimes, sparkle
SFX.add(sfx_chime(), 4.4, .05, 0); SFX.add(sparkle(1.0, 6440), 4.8, .035, 0); SFX.add(sfx_cloth(.9), 5.6, .02, 0); SFX.add(sfx_chime(), 6.0, .04, 0)
# 6.7 - 11.0  Moses and Aaron, old men, before Pharaoh (7:7): cloth, a low breath, a staff set on stone
SFX.add(sfx_cloth(.9), 7.2, .025, 0); SFX.add(sfx_low(), 8.2, .03, 0); SFX.add(sfx_clack(1), 9.4, .008, .1); SFX.add(sfx_cloth(.9), 10.2, .02, 0)
# 11.0 - 15.4  Aaron throws down the staff (11.9), it becomes a snake (12.85) (7:10): a lift, a clack, a burst and a chime, hisses
SFX.add(sfx_cloth(.9), 11.3, .025, 0); SFX.add(sfx_clack(0), 11.95, .012, -.1); SFX.add(sfx_stone(), 12.0, .008, -.1)
SFX.add(sfx_burst(1.0), 12.8, .06, 0); SFX.add(sfx_chime(), 12.9, .06, 0); SFX.add(sparkle(1.0, 6280), 13.0, .04, 0)
SFX.add(sfx_hiss(1.6), 13.1, .035, -.2); SFX.add(sfx_slither(1.4), 13.4, .04, -.1); SFX.add(sfx_hiss(1.2), 14.2, .025, -.2); SFX.add(sfx_slither(1.1), 14.2, .03, -.15)
# 15.4 - 19.9  the magicians do the same (7:11-12): three clacks, three smaller bursts, hisses
SFX.add(sfx_cloth(.9), 16.2, .02, 0)
for k_, (t_, p_) in enumerate(((17.7, -.3), (18.2, 0.0), (18.7, .3))):
    SFX.add(sfx_clack(k_ + 1), t_, .01, p_)
    SFX.add(sfx_burst(.8), t_ + .5, .04, p_); SFX.add(sparkle(1.0, 6180 + 20 * k_), t_ + .55, .03, p_); SFX.add(sfx_hiss(1.3), t_ + .65, .022, p_); SFX.add(sfx_slither(1.2), t_ + .8, .025, p_)
# 19.9 - 22.9  Aaron's snake swallows theirs (7:12): three gulps with low hits, a hiss, a ring
for k_, (t_, p_) in enumerate(((20.6, -.3), (21.2, 0.0), (21.8, .3))):
    SFX.add(sfx_thump(46 - 2 * k_, 1.3, .7), t_, .075 + .01 * k_, 0); SFX.add(sfx_hiss(.8), t_ - .1, .02, p_); SFX.add(sfx_cloth(.5), t_ + .05, .02, p_)
SFX.add(sfx_chime(), 22.0, .05, 0); SFX.add(sparkle(1.0, 6220), 22.2, .035, 0)
# 22.9 - 25.4  Pharaoh's heart is hard (7:13): a low beat, cloth
SFX.add(sfx_low(), 23.1, .04, 0); SFX.add(sfx_thump(50, 1.6, .7), 23.3, .05, 0); SFX.add(sfx_cloth(.9), 24.2, .02, 0)
# 25.4 - 29.0  he would not listen (7:13): stone, a low breath
SFX.add(sfx_stone(), 26.0, .012, .1); SFX.add(sfx_low(), 26.8, .03, 0); SFX.add(sfx_cloth(.9), 27.6, .02, 0)
# 29.0 - 31.7  the morning on the bank (7:15): steps along the bank, cloth
for k_ in range(6): SFX.add(sfx_step(), 29.3 + .42 * k_, .005, -.3 + .1 * k_)
SFX.add(sfx_cloth(.9), 30.4, .02, 0)
# 31.7 - 35.0  the LORD sent me to you (7:16): cloth, a chime
SFX.add(sfx_cloth(.9), 32.1, .02, 0); SFX.add(sfx_chime(), 32.8, .04, 0)
# 35.0 - 37.9  let my people go (7:16): a rising glow
SFX.add(sfx_grow(2.0), 35.1, .04, 0); SFX.add(sfx_chime(), 35.9, .04, 0); SFX.add(sparkle(1.0, 6350), 36.4, .03, 0)
# 37.9 - 41.0  by this you shall know (7:17): a glow, Aaron lifts the staff, a rising swell into the strike
SFX.add(sfx_grow(2.0), 38.0, .04, 0); SFX.add(sfx_chime(), 38.6, .04, 0); SFX.add(sfx_cloth(.9), 40.2, .025, 0)
SFX.add(sfx_riser(1.8), 41.5, .07, 0)
# 41.0 - 46.4  the strike (7:20) at 43.3: the water slapped, a great low hit, a flash, then the red spreading
SFX.add(sfx_splash(2.4), 43.25, .12, 0); SFX.add(sfx_thump(46, 2.0, 1.0), 43.3, .07, 0); SFX.add(sfx_burst(1.4), 43.3, .05, 0); SFX.add(sfx_low(), 43.4, .05, 0)
SFX.add(sfx_grow(2.6), 43.5, .05, 0); SFX.add(sfx_pour(1.4), 44.0, .018, -.2); SFX.add(sfx_pour(1.2), 44.9, .014, .2); SFX.add(sfx_bowl_red(1.4), 44.4, .03, 0)
# 46.4 - 49.7  the fish die, the river stinks (7:21): a low beat, cloth, steps back
SFX.add(sfx_low(), 46.6, .04, 0); SFX.add(sfx_cloth(.9), 47.4, .02, 0); SFX.add(sfx_cloth(.9), 48.5, .02, 0); SFX.add(sfx_stone(), 49.0, .01, .1)
# 49.7 - 52.6  the magicians' bowls (7:22) turn red at 50.9, 51.3, 51.7: a swirl, a low pulse, a cold chime
for t_, p_ in ((50.9, -.3), (51.3, 0.0), (51.7, .3)):
    SFX.add(sfx_bowl_red(1.0), t_ - .1, .035, p_); SFX.add(sfx_chime(), t_, .03, p_); SFX.add(sparkle(1.0, 5000 + int(t_ * 10)), t_ + .1, .02, p_)
SFX.add(sfx_cloth(.9), 50.2, .02, 0)
# 52.6 - 55.4  Pharaoh turns and goes into his house (7:23): steps, a door, a heavy beat
for k_ in range(5): SFX.add(sfx_step(), 52.8 + .38 * k_, .006, .05 - .06 * k_)
SFX.add(sfx_door(), 54.7, .05, -.2); SFX.add(sfx_thump(50, 1.4, .6), 54.75, .05, 0); SFX.add(sfx_low(), 54.8, .04, 0)
# 55.4 - 57.6  the Egyptians dig (7:24): spades and earth
for k_, (t_, p_) in enumerate(((55.55, -.4), (55.95, .2), (56.3, -.2), (56.7, .4), (57.05, 0.0))):
    SFX.add(sfx_spade(), t_, .03, p_)
SFX.add(sfx_earth(.8), 56.15, .012, .1); SFX.add(sfx_earth(.8), 57.2, .012, -.1)
# 57.6 - 60.6  seven days (7:25): seven notches cut in the post, a warm swell into the reflection
for k_ in range(7): SFX.add(sfx_clack(k_), 57.75 + .22 * k_, .018, .15)
SFX.add(sfx_grow(2.4), 58.0, .05, 0); SFX.add(sfx_chime(), 58.6, .05, 0); SFX.add(sparkle(1.0, 5860), 58.9, .04, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep56 narration)', '# the reflection (shared set, re-timed to the Ep57 narration)')
open(M + 'compose57_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix56.py').read()
s = s.replace('Episode 56 final mix', 'Episode 57 final mix').replace('out56', 'out57').replace('out_ep56', 'out_ep57').replace('ep56_', 'ep57_').replace('(Ep56, first pass', '(Ep57, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 6.7, 'b1': 15.4, 'b2': 23.3, 'c1': 29.2, 'c2': 35.8, 'd1': 42.5, 'd2': 50.0, 'h1': 61.8, 'h2': 67.2, 'h3': 72.4, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
xm = "_XM = [(0, 0), (72.1, 0), (72.5, -4.0), (76.7, -4.0), (77.3, 0), (78.7, 0), (79.0, -4.5), (81.9, -4.5), (82.5, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]"
xs = "_XS = [(0, 0), (72.1, 0), (72.5, -4.5), (76.7, -4.5), (77.3, 0), (78.7, 0), (79.0, -4.0), (81.9, -4.0), (82.5, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
open(M + 'mix57.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp56.py').read().replace('Ep56 (script unchanged', 'Ep57 (script unchanged', 1)
open(M + 'lowtp57.py', 'w').write(s)
print('ok')
