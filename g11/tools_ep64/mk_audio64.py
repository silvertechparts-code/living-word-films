"""Derive the Episode 64 audio scripts from Episode 63's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose64_music.py, compose64_sfx.py, mix64.py and lowtp64.py.  Run from anywhere:  python3 mk_audio64.py
Timeline (g11/src/world64.js, cams64.py): 0 the LORD tells Moses to camp by the sea (14:1-2), golden hour | 3.1 Pharaoh will think Israel is lost (14:3) | 6.2 Pharaoh changes his mind, the LORD hardens his heart (14:5, 8) |
9.9 six hundred chosen chariots (14:7) | 14.0 the Israelites cry out (14:10-11) | 16.9 "no graves in Egypt?" (14:11-12) | 20.2 dusk, Moses: do not be afraid, stand firm (14:13) | 23.4 the LORD will fight for you, keep still (14:14) |
27.2 night, the LORD: go forward (14:15) | 30.3 stretch out your hand over the sea (14:16) | 33.6 the east wind drives the sea back (14:21) | 36.5 Israel crosses on dry ground (14:22) | 38.8 walls of water on each side (14:22) |
41.6 the Egyptians follow (14:23) | 43.4 before dawn the LORD throws them into panic (14:24) | 46.9 "the LORD fights for Israel" (14:25) | 49.4 daybreak, Moses stretches out his hand (14:27) | 52.0 the sea returns (14:27-28) |
56.0 not one of Pharaoh's army survived (14:28) | 58.4 Israel believed in the LORD and in Moses (14:31) | 60.6 reflection.
Narration (real clip pauses): a1 0.4-5.39 | a2 6.25-13.35 | b1 14.25-19.51 | b2 20.4-26.37 | c1 27.3-32.19 | c2 33.1-40.72 | d1 41.65-48.46 | d2 49.4-59.39 | h1 61.8 | h2 66.6 | h3 72.4 | h4 78.2 | question 85.3-86.96.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose63_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 64 (Exodus 14, The Sea Road) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD speaks at golden hour, a warm hush (a1) -> Pharaoh changes his mind, a darker G-minor pad, a march of timpani for the six hundred chariots (a2) -> the people cry out, a lament over a Bb-minor pad (b1) ->
Moses: do not be afraid, an F-major calm and a hush for "keep still" (b2) -> night and the command to go forward, D minor, the hand stretched out (c1) -> the east wind, a timpani pulse, then a Bb-major lift as Israel crosses between the walls (c2) ->
the Egyptians follow and are thrown into panic, a dark trembling pad and rapid timpani, then a held brass chord for "the LORD fights for Israel" (d1) -> daybreak, a quiet F-major dawn, the sea returns with one heavy hit, a hush for the army, then a warm F-major lift for the faith of Israel (d2) ->
the reflection and question as before.
Outputs: out64/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out63', 'out64')
a = s.index('# ================================================================== 0 - 7.9  the LORD speaks')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.1  the LORD tells Moses to camp by the sea, in front of Baal-zephon (14:1-2): golden hour, a warm hush
pad(0.0, 3.6, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=900)
drone(0.0, 6.8, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.5, 3.6, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(1.6, 'C5', 2.0, .09, att=.6, bright=900)
# ================================================================== 3.1 - 6.2  Pharaoh will think Israel is lost in the wilderness (14:3): the same hush, with the shadow of D minor
pad(3.0, 6.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.8, bright=800)
choir(3.4, 6.4, ['D4', 'F4', 'A4'], .11, 'oo', att=1.0)
solo(3.8, 'F4', 2.4, .08, att=.6, bright=800); B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 4.2, .06)
# ================================================================== 6.2 - 14.0  Pharaoh changed his mind, the LORD hardened his heart, he took six hundred chosen chariots (14:5-8): darker, a march begins
pad(6.0, 14.4, ['G1', 'D2', 'G2', 'Bb2'], .34, att=.8, bright=700)
drone(6.0, 14.4, FQ('G1'), .14, att=.8, rel=1.2)
trem_pad(7.0, 13.8, ['Bb2', 'D3', 'F3'], .05, 5.2)
B['timp'].add(S.timpani(FQ('G1'), 2.2, .8), 6.3, .07); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 6.32, .07)
B['timp'].add(S.timpani(FQ('G1'), 2.4, .8), 7.98, .09); B['sub'].add(S.sub_boom(FQ('G1'), 2.6), 8.0, .09)
solo(8.6, 'D5', 2.2, .07, att=.6, bright=750)
for m_ in ('G3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.0, peak=1100), 10.25, .07, pan=-.2 + .1 * (nn(m_) % 4))
for k_, tt_ in enumerate((10.3, 10.95, 11.6, 12.2, 12.75, 13.25, 13.7)): B['timp'].add(S.timpani(FQ('G1' if k_ % 2 == 0 else 'D1'), 1.4, .8), tt_, .05 + .012 * k_)
# ================================================================== 14.0 - 20.2  the Israelites cried out to the LORD; were there no graves in Egypt? (14:10-12): a lament, a trembling Bb-minor pad
pad(13.8, 20.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.8, bright=700)
drone(13.8, 20.6, FQ('Bb1'), .14, att=.8, rel=1.2)
trem_pad(14.4, 20.0, ['Db3', 'F3', 'A3'], .06, 5.8)
solo(14.6, 'Db5', 2.4, .08, att=.5, bright=700); solo(16.8, 'C5', 2.4, .07, att=.5, bright=700); solo(18.6, 'Bb4', 2.2, .07, att=.5, bright=700)
for tt_ in (16.1, 18.2, 19.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 20.2 - 27.2  Moses: do not be afraid, stand firm, the LORD will fight for you, you have only to keep still (14:13-14): calm F major, a hush for "keep still"
pad(20.0, 27.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.4, bright=1200)
drone(20.0, 27.6, FQ('F1'), .12, att=1.4, rel=1.4)
choir(21.0, 26.6, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=1.3)
solo(21.4, 'C5', 2.4, .09, att=.6, bright=1250); bell(22.4, 'F6', .06, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 22.5, .07)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.9, rel=1.2, peak=1200), 23.55, .07, pan=-.2 + .1 * (nn(m_) % 4))
pno(25.0, 'A5', 2.0, .05, .40); bell(26.0, 'C7', .05, d=4.6)
# ================================================================== 27.2 - 33.6  night; the LORD: tell Israel to go forward, stretch out your hand over the sea (14:15-16): D minor, rising, the hand stretched out
pad(27.0, 34.0, ['D2', 'A2', 'D3', 'F3'], .32, att=1.0, bright=800)
drone(27.0, 34.0, FQ('D1'), .13, att=1.0, rel=1.2)
choir(27.8, 33.6, ['D4', 'F4', 'A4'], .11, 'oo', att=1.3)
solo(28.4, 'F4', 2.4, .08, att=.7, bright=800); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 28.45, .07)
solo(30.5, 'A4', 2.4, .08, att=.7, bright=850); bell(31.0, 'D6', .05, d=4.6)
trem_pad(31.6, 33.8, ['F3', 'A3', 'D4'], .05, 5.6)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 31.9, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 31.92, .09)
# ================================================================== 33.6 - 41.6  a strong east wind drove the sea back; Israel crossed on dry ground, walls of water on each side (14:21-22): a pulse, then a Bb-major lift
pad(33.4, 36.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.6, bright=1000)
drone(33.4, 42.0, FQ('D1'), .14, att=.6, rel=1.2)
choir(34.0, 36.8, ['D4', 'F4', 'A4', 'D5'], .14, 'ah', att=.9)
for m_ in ('D3', 'A3', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.8, rel=1.0, peak=1300), 33.6, .08, pan=-.2 + .1 * (nn(m_) % 4))
for k_, tt_ in enumerate((33.9, 34.8, 35.7)): B['timp'].add(S.timpani(FQ('D1' if k_ % 2 == 0 else 'A1'), 1.6, .8), tt_, .07 + .01 * k_)
pad(36.4, 42.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.6, bright=1300)
choir(36.5, 41.8, ['Bb3', 'D4', 'F4', 'Bb4'], .16, 'ah', att=.8)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.8, rel=1.2, peak=1400), 36.5, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 36.5, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 36.52, .09)
bell(36.8, 'F6', .06, d=4.6); solo(37.0, 'D5', 2.6, .08, att=.7, bright=1200)
for m_ in ('D4', 'F4', 'Bb4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.2, peak=1500), 38.85, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(39.0, 'D6', .06, d=4.6); solo(39.6, 'F5', 2.4, .07, att=.7, bright=1250); pno(40.4, 'D6', 2.0, .05, .42)
# ================================================================== 41.6 - 49.4  the Egyptians followed; before dawn the LORD threw them into panic; "the LORD fights for Israel" (14:23-25): dark, a trembling pad, rapid timpani, then a held chord
pad(41.4, 49.8, ['G1', 'D2', 'G2', 'Bb2'], .36, att=.6, bright=700)
drone(41.4, 49.8, FQ('G1'), .15, att=.6, rel=1.2)
trem_pad(41.7, 46.6, ['Bb2', 'D3', 'F3'], .06, 6.0)
B['timp'].add(S.timpani(FQ('G1'), 2.0, .8), 41.7, .08)
for k_ in range(6): B['timp'].add(S.timpani(FQ('G1' if k_ % 2 == 0 else 'D1'), 1.2, .8), 43.45 + .42 * k_, .07 + .012 * k_)
B['sub'].add(S.sub_boom(FQ('G1'), 2.6), 43.47, .10)
for m_ in ('G3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.7, rel=1.2, peak=1300), 46.9, .09, pan=-.2 + .1 * (nn(m_) % 4))
choir(46.8, 49.6, ['Bb3', 'D4', 'F4'], .15, 'ah', att=.9)
B['timp'].add(S.timpani(FQ('G1'), 2.4, .8), 46.9, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.4), 46.92, .08)
solo(47.4, 'D5', 2.4, .08, att=.7, bright=900)
# ================================================================== 49.4 - 52.2  at daybreak Moses stretched out his hand (14:27): a quiet F-major dawn
pad(49.2, 52.6, ['F2', 'C3', 'F3', 'A3'], .28, att=1.2, bright=1000)
choir(49.6, 52.4, ['F4', 'A4', 'C5'], .14, 'ah', att=1.0)
solo(49.8, 'C5', 2.2, .08, att=.5, bright=1100); bell(50.6, 'A6', .06, d=4.6); pno(51.2, 'C6', 2.0, .05, .42)
drone(51.4, 53.2, FQ('D1'), .12, att=.8, rel=1.0)
# ================================================================== 52.2 - 56.0  the sea returned, not one of Pharaoh's army survived (14:27-28): one heavy hit, then a hush, no triumph
pad(52.0, 56.6, ['D2', 'A2', 'D3', 'F3'], .38, att=.3, bright=800)
drone(52.0, 56.6, FQ('D1'), .15, att=.3, rel=1.4)
trem_pad(52.3, 56.0, ['D3', 'F3', 'A3'], .07, 5.8)
B['timp'].add(S.timpani(FQ('D1'), 3.0, .8), 52.2, .14); B['sub'].add(S.sub_boom(FQ('D1'), 3.2), 52.22, .12)
for m_ in ('D3', 'A3', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1200), 52.2, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('A1'), 2.4, .8), 53.0, .07)
choir(53.5, 56.6, ['D4', 'F4', 'A4'], .10, 'oo', att=1.2)
solo(54.3, 'A4', 2.6, .07, att=.7, bright=800)
# ================================================================== 56.0 - 60.6  Israel believed in the LORD and in Moses (14:31): a warm F-major lift
pad(56.2, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1200)
drone(56.2, 61.0, FQ('F1'), .13, att=1.0, rel=1.4)
choir(56.4, 60.6, ['F4', 'A4', 'C5'], .15, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.4, att=.9, rel=1.2, peak=1300), 56.5, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 56.6, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 56.62, .07)
solo(57.4, 'C5', 2.4, .08, att=.7, bright=1250); bell(58.0, 'A6', .06, d=4.6); bell(59.0, 'C7', .05, d=4.6); pno(59.2, 'F5', 2.0, .05, .42)
bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
assert 'out63' not in s and 'Episode 63' not in s
open(M + 'compose64_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose63_sfx.py').read()
s = s.replace('out63', 'out64')
s = rep(s, 'Episode 63 ambience', 'Episode 64 ambience')
s = rep(s, 'world63.js, main63.js, reflect63.js)', 'world64.js, main64.js, reflect64.js)')
a = s.index('# ---- Episode 63 palette')
b = s.index('# the reflection (shared set, re-timed to the Ep63 narration)')
scene = r'''# ---- Episode 64 palette: chariots at speed, horses, the east wind, the walls of water and the returning sea (built from the shared noise, hoof and voice helpers)
def sfx_whinny(g=1.0):
    """a horse's whinny: a high rising call that wavers and falls away (no words)"""
    n = int(1.1 * SR); t = np.arange(n) / SR; u = t / 1.1
    f = 520 * (1 + .55 * np.sin(np.pi * np.clip(u * 1.2, 0, 1)) ** 1.5 - .25 * u) * (1 + .03 * np.sin(2 * np.pi * 12 * t))
    src = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in range(1, 12))
    y = (bp(src, 800, 1500, 2) + bp(src, 1900, 3200, 2) * .6) * np.sin(np.pi * u) ** .8 * (.7 + .3 * np.sin(2 * np.pi * 9 * t))
    return (y * g * .2).astype(np.float32)
def chariot_bed(t0, t1, keys, g=.07, rate=4.6, seed=0, fade=1.0):
    """a column of chariots at speed: a low rumble of wheels with a rattle of wood and iron, and the beat of many hooves. keys = (time from the start, level 0..1)"""
    rr = np.random.default_rng(seed + 61); d = t1 - t0; n = int(d * SR); t = np.arange(n) / SR
    env = np.clip(np.minimum(t / fade, (d - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        rum = lp(nz(n), 160, 3) * 1.5 * (.6 + .4 * np.sin(2 * np.pi * (2.1 + .2 * c) * t) ** 2) + bp(nz(n), 350, 1700, 2) * .22 * (.5 + .5 * np.clip(smooth_noise(n, 8), 0, 2))
        ch.append((rum * env * lv * g * .55).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
    tt = 0.0; k = 0
    while tt < d - .25:
        a_ = float(np.interp(tt, [x for x, y in keys], [y for x, y in keys])) * float(np.clip(min(tt / fade, (d - tt) / fade), 0, 1))
        if a_ > .03: SFX.add(hoof(k), t0 + tt, g * a_ * rr.uniform(.6, 1.0), pan=rr.uniform(-.6, .6))
        tt += rr.uniform(.8, 1.2) / rate; k += 1
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 14). Times follow world64.js / main64.js / reflect64.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.6, 72.4, 78.2, 85.3, 90.0]))   # shared reflection timings -> Ep64 narration (h1 61.8, h2 66.6, h3 72.4, h4 78.2)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 32.4, .028, 1.8)                                                                                                    # the open air by the sea
wind_bed(32.2, 42.2, .13, 2.0)                                                                                                    # the strong east wind that drove the sea back (14:21)
wind_bed(41.8, 52.2, .04, 1.6)                                                                                                    # the wind drops through the panic and the night's end
sea_bed(0.0, 33.4, [(0, .05), (33.4, .05)], 2.0)                                                                                  # gentle waves at the camp by the sea
sea_bed(33.0, 52.6, [(0, .10), (2.0, .32), (6.0, .30), (18.0, .26), (19.6, .12)], 1.6)                                           # the sea held back: a heavy water roar between the walls
sea_bed(52.0, 57.6, [(0, .10), (.5, .50), (3.2, .55), (5.6, .10)], .8)                                                           # the sea returns (14:27)
bird_bed(0.2, 14.0, .02, .012, 7)                                                                                                  # the afternoon by the sea
bird_bed(50.0, 60.6, .08, .03, 3)                                                                                                  # dawn
cricket_bed(20.6, 49.2, [(0, 0), (1.6, .007), (22.0, .007), (23.0, .002), (27.6, .002), (28.6, 0)], 1.6)                          # the night, quiet in the panic
murmur_bed(3.0, 14.0, .016, .8)                                                                                                    # the camp
murmur_bed(14.0, 20.4, .03, .8)                                                                                                    # the people afraid
murmur_bed(36.5, 41.8, .026, 1.0)                                                                                                  # the crowd crossing
murmur_bed(56.0, 60.6, .018, .8)                                                                                                   # the people at daybreak
crowd_shout(14.2, 20.0, .05, seed=1)                                                                                               # the people cry out (14:10-11)
crowd_shout(43.6, 47.6, .06, seed=2)                                                                                               # the Egyptians in panic (14:24)
fire_bed(3.0, 14.2, [(0, 0), (1.0, .012), (9.6, .012), (11.2, 0)], 1.2)                                                            # the camp fires
fire_bed(20.2, 52.0, [(0, 0), (1.5, .018), (30.0, .018), (31.8, 0)], 1.2)                                                          # the camp fires and the pillar of fire
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
chariot_bed(10.1, 14.2, [(0, 0), (1.2, .6), (3.2, 1), (4.1, .5)], .07, 4.6, 1)                                                     # the six hundred chosen chariots set out (14:7)
chariot_bed(41.4, 44.4, [(0, 0), (1.0, .5), (2.6, 1), (3.0, .8)], .08, 5.0, 2)                                                     # the Egyptians follow into the sea (14:23)
chariot_bed(43.4, 46.6, [(0, 1), (1.6, .8), (3.2, 0)], .08, 7.0, 3)                                                                 # the chariots in panic (14:24-25)
# 0 - 3.1  the LORD speaks to Moses (14:1-2): cloth, a low breath, a held riser
SFX.add(sfx_cloth(.9), 0.6, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 1.8, .03, 0); SFX.add(sfx_cloth(.9), 2.8, .02, .1)
# 3.1 - 6.2  Pharaoh will think Israel is lost (14:3): a low breath, cloth, a bleat, a cup
SFX.add(sfx_low(), 3.4, .03, 0); SFX.add(sfx_cloth(.9), 4.0, .02, -.1); SFX.add(sfx_bleat(), 4.4, .010, .2); SFX.add(sfx_clink(0), 5.0, .010, -.2); SFX.add(sfx_cloth(.9), 5.6, .02, .1)
# 6.2 - 9.9  Pharaoh changed his mind, the LORD hardened his heart (14:5, 8): cloth, a low breath, a heartbeat, a heavy beat, a riser
SFX.add(sfx_cloth(.9), 6.5, .02, 0); SFX.add(sfx_low(), 7.0, .04, 0); SFX.add(sfx_heartbeat(3.2), 7.7, .02, 0); SFX.add(sfx_thump(46, 2.0, .8), 8.0, .05, 0); SFX.add(sfx_riser(1.6), 8.5, .03, 0)
# 9.9 - 14.0  the six hundred chosen chariots (14:7): a heavy beat, wheels clacking, whinnies
SFX.add(sfx_thump(52, 1.8, .8), 10.3, .05, 0)
for k_ in range(7): SFX.add(sfx_clack(k_), 10.6 + .5 * k_, .008, -.4 + .12 * k_)
SFX.add(sfx_whinny(), 11.4, .014, -.3); SFX.add(sfx_whinny(), 12.8, .014, .3)
# 14.0 - 16.9  the Israelites cry out (14:10-11): a low breath, a baby's cry, cloth
SFX.add(sfx_low(), 14.2, .03, 0); SFX.add(sfx_baby_cry(.55, 470), 15.0, .02, -.2); SFX.add(sfx_cloth(.9), 15.6, .02, .1); SFX.add(sfx_baby_cry(.5, 480), 16.3, .02, .2)
# 16.9 - 20.2  "were there no graves in Egypt?" (14:11): a cry, a low breath, cloth, a heartbeat
SFX.add(sfx_baby_cry(.5, 465), 17.6, .02, 0); SFX.add(sfx_low(), 18.4, .04, 0); SFX.add(sfx_cloth(.9), 19.0, .02, -.1); SFX.add(sfx_heartbeat(2.6), 19.0, .016, 0)
# 20.2 - 23.4  Moses: do not be afraid, stand firm (14:13): cloth, a low breath, a chime, a step, a firm beat
SFX.add(sfx_cloth(.9), 20.6, .02, .1); SFX.add(sfx_low(), 20.9, .03, 0); SFX.add(sfx_chime(), 21.4, .03, 0); SFX.add(sfx_step(), 22.0, .014, -.1); SFX.add(sfx_thump(56, 1.4, .8), 22.5, .04, 0); SFX.add(sfx_cloth(.9), 22.8, .02, -.1)
# 23.4 - 27.2  the LORD will fight for you; you have only to keep still (14:14): a held swell, a chime, a low breath, quiet
SFX.add(sfx_grow(2.4), 23.5, .03, 0); SFX.add(sfx_chime(), 24.7, .025, 0); SFX.add(sfx_low(), 25.0, .03, 0); SFX.add(sfx_cloth(.9), 26.2, .015, .1); SFX.add(sfx_low(), 26.6, .03, 0)
# 27.2 - 30.3  night; the LORD: tell Israel to go forward (14:15): cloth, a held swell, a low breath, a step, a beat
SFX.add(sfx_cloth(.9), 27.6, .02, -.1); SFX.add(sfx_grow(2.4), 28.4, .03, 0); SFX.add(sfx_low(), 29.0, .04, 0); SFX.add(sfx_step(), 29.5, .014, .1); SFX.add(sfx_thump(52, 1.6, .8), 29.9, .04, 0)
# 30.3 - 33.6  stretch out your hand over the sea (14:16): a riser, a chime, a heavy beat as the hand is stretched out, a held swell
SFX.add(sfx_riser(2.0), 30.3, .03, 0); SFX.add(sfx_chime(), 31.0, .03, 0); SFX.add(sfx_thump(46, 2.0, .8), 31.9, .06, 0); SFX.add(sfx_grow(2.4), 32.3, .04, 0)
# 33.6 - 36.5  a strong east wind drove the sea back (14:21): a riser, a rush of water, a deep rumble, a swirl
SFX.add(sfx_riser(2.4), 33.4, .04, 0); SFX.add(sfx_burst(2.6), 33.8, .02, 0); SFX.add(sfx_rumble(3.0), 34.0, .05, 0); SFX.add(sfx_thump(40, 2.4, .8), 34.4, .05, 0); SFX.add(sfx_swirl(2.4), 35.0, .03, 0)
# 36.5 - 38.8  Israel crossed on dry ground (14:22): a chime, the steps of the people, cloth, a bleat
SFX.add(sfx_chime(), 36.6, .03, 0)
for k_ in range(14): SFX.add(sfx_step(), 36.7 + .32 * k_, .02, -.3 + .045 * k_)
SFX.add(sfx_cloth(.9), 37.2, .02, .1); SFX.add(sfx_bleat(), 37.6, .010, .2); SFX.add(sfx_cloth(.9), 38.2, .02, -.2)
# 38.8 - 41.6  walls of water on each side (14:22): a swirl, a held swell, a chime, steps, a low breath
SFX.add(sfx_swirl(3.0), 38.9, .04, 0); SFX.add(sfx_grow(2.8), 39.0, .04, 0); SFX.add(sfx_chime(), 39.0, .04, 0)
for k_ in range(6): SFX.add(sfx_step(), 39.2 + .4 * k_, .018, .2 - .06 * k_)
SFX.add(sfx_low(), 40.4, .03, 0)
# 41.6 - 43.4  the Egyptians followed (14:23): a heavy beat, wheels clacking, a whinny
SFX.add(sfx_thump(48, 1.6, .8), 41.7, .05, 0)
for k_ in range(4): SFX.add(sfx_clack(k_), 41.9 + .4 * k_, .008, .3 - .15 * k_)
SFX.add(sfx_whinny(), 42.6, .012, .2)
# 43.4 - 46.9  before dawn the LORD threw them into panic (14:24-25): a heavy beat, whinnies, a chariot breaking up, wheels, a riser
SFX.add(sfx_thump(40, 2.0, .8), 43.5, .07, 0); SFX.add(sfx_whinny(), 43.6, .02, -.3); SFX.add(sfx_whinny(), 44.1, .02, .3); SFX.add(sfx_whinny(), 44.8, .018, 0)
SFX.add(sfx_planks(1.8), 44.7, .03, .1)
for k_ in range(6): SFX.add(sfx_clack(k_), 44.9 + .3 * k_, .010, -.3 + .12 * k_)
SFX.add(sfx_riser(1.8), 45.0, .04, 0)
# 46.9 - 49.4  "the LORD fights for Israel" (14:25): a held swell, a chime, a low breath, cloth
SFX.add(sfx_grow(2.6), 46.8, .05, 0); SFX.add(sfx_chime(), 47.4, .04, 0); SFX.add(sfx_low(), 48.0, .04, 0); SFX.add(sfx_cloth(.9), 48.8, .02, .1)
# 49.4 - 52.0  daybreak, Moses stretches out his hand (14:27): a held swell, a chime, cloth, a riser, a heavy beat
SFX.add(sfx_grow(2.4), 49.5, .04, 0); SFX.add(sfx_chime(), 49.6, .04, 0); SFX.add(sfx_cloth(.9), 50.4, .02, -.1); SFX.add(sfx_riser(2.0), 50.6, .04, 0); SFX.add(sfx_thump(46, 2.2, .8), 51.5, .04, 0)
# 52.0 - 56.0  the sea returned, not one of Pharaoh's army survived (14:27-28): the water falls back, a wash and a rumble, wreckage on the surface, then a low breath
SFX.add(sfx_rumble(3.5), 52.0, .08, 0); SFX.add(sfx_splash(3.4, 1.2), 52.3, .08, 0); SFX.add(sfx_burst(3.0), 52.4, .05, 0); SFX.add(sfx_thump(38, 2.8, 1.0), 52.4, .09, 0)
SFX.add(sfx_swirl(3.0), 53.4, .05, 0); SFX.add(sfx_splash(2.6, 1.0), 54.3, .05, .2); SFX.add(sfx_planks(2.6), 54.4, .02, -.2); SFX.add(sfx_low(), 55.2, .04, 0)
# 56.0 - 58.4  the water settles, Israel saw the great work of the LORD (14:30-31): a low breath, a chime, cloth, a step
SFX.add(sfx_low(), 56.2, .04, 0); SFX.add(sfx_chime(), 56.9, .04, 0); SFX.add(sfx_cloth(.9), 57.4, .02, .1); SFX.add(sfx_step(), 57.9, .014, -.1)
# 58.4 - 60.6  Israel believed in the LORD and in Moses (14:31): a chime, a low breath, a chime into the reflection
SFX.add(sfx_chime(), 58.6, .03, 0); SFX.add(sfx_low(), 59.4, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep63 narration)', '# the reflection (shared set, re-timed to the Ep64 narration)')
for bad in ('Ep63', 'out63', 'world63', 'reflect63', 'Episode 63'):
    assert bad not in s, bad
open(M + 'compose64_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix63.py').read()
s = rep(s, 'Episode 63 final mix', 'Episode 64 final mix')
s = s.replace('out63', 'out64').replace('out_ep63', 'out_ep64').replace('ep63_', 'ep64_').replace('(Ep63, first pass', '(Ep64, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.4, 'a2': 6.25, 'b1': 14.25, 'b2': 20.4, 'c1': 27.3, 'c2': 33.1, 'd1': 41.65, 'd2': 49.4, 'h1': 61.8, 'h2': 66.6, 'h3': 72.4, 'h4': 78.2, 'i': 85.3}\n"
s = s.replace(old, new)
old_xm = re.search(r"_XM = \[.*?\]\n", s).group(0); old_xs = re.search(r"_XS = \[.*?\]\n", s).group(0)
new_xm = "_XM = [(0, 0), (72.2, 0), (72.6, -4.0), (76.6, -4.0), (77.2, 0), (77.9, 0), (78.3, -4.5), (81.5, -4.5), (82.2, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n"
new_xs = "_XS = [(0, 0), (72.2, 0), (72.6, -4.5), (76.6, -4.5), (77.2, 0), (77.9, 0), (78.3, -4.0), (81.5, -4.0), (82.2, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n"
s = s.replace(old_xm, new_xm).replace(old_xs, new_xs)
assert 'ep63' not in s and 'out63' not in s and 'Ep63' not in s, [m for m in ('ep63', 'out63', 'Ep63') if m in s]
open(M + 'mix64.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp63.py').read().replace('Ep63 (script unchanged', 'Ep64 (script unchanged', 1)
assert 'out63' not in s and 'ep63' not in s, 'lowtp63 has Ep63-specific paths'
open(M + 'lowtp64.py', 'w').write(s)
print('ok')
