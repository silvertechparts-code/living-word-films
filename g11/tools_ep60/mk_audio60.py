"""Derive the Episode 60 audio scripts from Episode 59's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose60_music.py, compose60_sfx.py, mix60.py and lowtp60.py.  Run from anywhere:  python3 mk_audio60.py
Timeline (g11/src/world60.js, cams60.py): 0 Moses and Aaron warn Pharaoh (10:3-4) | 4.3 tomorrow, locusts (10:4) | 7.5 the servants: let them go, Egypt is ruined (10:7) | 12.7 who is to go (10:8) | 14.6 Moses: all of us, young and old, with our flocks (10:9) |
18.4 Pharaoh: only the men (10:11) | 21.0 the east wind all day and night (10:13) | 22.3 the swarm arrives, 24.7 the land eaten bare (10:14-15) | 27.9 Pharaoh: I have sinned, forgive me (10:16-17) | 31.2 the west wind sweeps the locusts away (10:19) |
33.9 the heart hardened (10:20) | 36.8 dense darkness three days (10:21-22) | 41.5 light where Israel lived (10:23) | 44.9 Pharaoh: go, but leave your flocks (10:24) | 48.8 Moses: not a hoof (10:26) | 52.8 the LORD hardened his heart (10:27) |
55.0 never see my face again (10:28) | 57.9 Moses: as you say (10:29) | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose59_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 60 (Exodus 10, The Locusts and the Darkness) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the warning, tomorrow locusts (a1) -> the servants: Egypt is ruined (a2) -> who is to go, all of us, only the men (b1) -> the east wind, the swarm, the land eaten bare (b2) ->
I have sinned, the west wind, the heart hardened (c1) -> the darkness and the light in Goshen (c2) -> go but leave your flocks, not a hoof (d1) -> the heart hardened, never see my face again, as you say (d2) -> the reflection and question as before.
Outputs: out60/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out59', 'out60')
a = s.index("# ================================================================== 0 - 4.0  the LORD's hand on the livestock")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 4.3  Moses and Aaron warn Pharaoh (10:3-4): a still court at dawn, a hushed low weight
pad(0.0, 4.9, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 4.9, FQ('D1'), .13, att=.6, rel=1.2)
choir(0.2, 4.2, ['D3', 'F3', 'A3', 'D4'], .15, 'oo', att=.9)
bell(0.5, 'A6', .07, d=4.6); solo(1.3, 'F4', 2.2, .10, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 3.0, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 3.02, .10)
# ================================================================== 4.3 - 7.5  tomorrow, locusts will cover the land (10:4-5): a rising unease
pad(4.3, 8.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.6, bright=850)
trem_pad(4.6, 8.4, ['D3', 'A3', 'F4'], .06, 6.0)
solo(5.2, 'Bb4', 2.0, .09, att=.5, bright=900); pno(6.4, 'D5', 2.0, .05, .38)
# ================================================================== 7.5 - 12.7  the servants of Pharaoh: let them go, do you not see that Egypt is ruined (10:7): mournful, thin
pad(7.5, 13.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=850)
solo(8.0, 'Db5', 2.2, .09, att=.6, bright=800); solo(10.2, 'F4', 2.0, .09, att=.5, bright=800)
trem_pad(10.4, 12.9, ['F3', 'Bb3', 'Db4'], .05, 5.2)
bell(11.0, 'Db6', .05, d=4.6)
# ================================================================== 12.7 - 14.6  Pharaoh asks who is to go (10:8): a pause, a low breath
pad(12.7, 15.0, ['D2', 'A2', 'D3', 'F3'], .30, att=.5, bright=950)
drone(12.7, 15.0, FQ('D1'), .12, att=.5, rel=1.0)
# ================================================================== 14.6 - 18.4  Moses: with our young and our old, with our flocks and herds (10:9): warm, brief hope
pad(14.6, 18.8, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1300)
choir(14.8, 18.2, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.9)
solo(15.2, 'C5', 2.2, .11, att=.5, bright=1300); bell(16.0, 'F6', .07, d=4.6); pno(17.0, 'A5', 2.0, .06, .42)
# ================================================================== 18.4 - 21.0  Pharaoh: only the men (10:11): the warmth is shut, cold low brass
pad(18.4, 21.4, ['G2', 'D3', 'G3', 'Bb3'], .30, att=.4, bright=800)
drone(18.4, 21.4, FQ('G1'), .13, att=.4, rel=1.2)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 2.4, att=.3, rel=1.2, peak=1200), 18.7, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('G1'), 2.2, .9), 19.0, .12); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 19.02, .12)
solo(19.6, 'Bb4', 2.0, .08, att=.6, bright=800)
# ================================================================== 21.0 - 24.7  the east wind all that day and all that night (10:13): wind, a swelling tremolo, a rising night
pad(21.0, 25.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.8, bright=900)
trem_pad(21.2, 25.0, ['D3', 'A3', 'F4'], .07, 6.6)
drone(21.0, 25.0, FQ('Bb1'), .12, att=.8, rel=1.0)
solo(22.4, 'Db5', 2.0, .08, att=.6, bright=800)
# ================================================================== 24.7 - 27.9  the locusts ate every plant and all the fruit (10:15): dissonant, relentless, the land bare
pad(24.7, 28.3, ['Bb1', 'F2', 'Bb2', 'Db3', 'E3'], .40, att=.3, bright=1500)
trem_pad(24.8, 28.3, ['Db3', 'F3', 'A3', 'E4'], .09, 8.2)
for k_, tt_ in enumerate((25.1, 25.9, 26.7, 27.5)): B['timp'].add(S.timpani(FQ('Bb1' if k_ % 2 == 0 else 'F1'), 1.6, .8), tt_, .08)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 2.6, att=.3, rel=1.0, peak=1500), 25.2, .08, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 27.9 - 31.2  Pharaoh: I have sinned, forgive my sin just this once (10:16-17): a fragile admission
pad(27.9, 31.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=1000)
trem_pad(28.2, 31.2, ['D3', 'A3', 'F4'], .05, 5.2)
solo(28.8, 'F4', 2.0, .10, att=.5, bright=950); pno(30.0, 'A4', 2.0, .06, .38); bell(30.6, 'D6', .05, d=4.6)
# ================================================================== 31.2 - 33.9  a very strong west wind lifted the locusts and drove them into the sea (10:19): a release, a clearing
pad(31.2, 34.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=.4, bright=1700)
choir(31.4, 34.0, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.5)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 31.6, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 31.62, .10)
solo(32.0, 'C5', 2.2, .11, att=.4, bright=1500); bell(32.8, 'F6', .08, d=4.6); pno(33.4, 'A5', 2.0, .07, .44)
# ================================================================== 33.9 - 36.8  but the LORD hardened Pharaoh's heart (10:20): the weight returns
pad(33.9, 37.2, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(33.9, 37.2, FQ('D1'), .15, att=.5, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 34.5, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 34.52, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.2, peak=900), 35.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 36.8 - 41.5  dense darkness over Egypt for three days (10:21-22): almost nothing, a very low held weight, a distant cluster
pad(36.8, 41.9, ['Bb1', 'F2', 'Bb2'], .34, att=1.4, bright=500)
drone(36.8, 41.9, FQ('Bb1'), .16, att=1.2, rel=1.6)
drone(37.2, 41.9, FQ('F1'), .10, att=1.5, rel=1.6)
trem_pad(38.0, 41.6, ['Db3', 'E3', 'A3'], .04, 4.2)
B['timp'].add(S.timpani(FQ('Bb1'), 3.0, .9), 37.4, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 3.0), 37.42, .13)
solo(40.0, 'E4', 2.0, .05, att=.9, bright=600)
# ================================================================== 41.5 - 44.9  but all the Israelites had light where they lived (10:23): warm light opens in the dark: the peak of warmth
pad(41.5, 45.3, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=1.0, bright=1600)
choir(41.7, 45.1, ['F3', 'A3', 'C4', 'F4'], .26, 'ah', att=1.0)
solo(42.2, 'C5', 2.2, .12, att=.5, bright=1500); bell(43.1, 'F6', .09, d=4.6); bell(43.9, 'A6', .06, d=4.6); pno(44.0, 'A5', 2.0, .07, .44)
# ================================================================== 44.9 - 48.8  Pharaoh: go, even your children, but leave your flocks and herds (10:24): a bargain, tentative
pad(44.9, 49.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.7, bright=1000)
trem_pad(45.1, 48.6, ['D3', 'A3', 'F4'], .05, 5.4)
solo(45.9, 'Bb4', 2.0, .09, att=.5, bright=950); pno(47.3, 'D5', 2.0, .05, .40)
# ================================================================== 48.8 - 52.8  Moses: not a hoof shall be left behind (10:26): firm, a rising line
pad(48.8, 53.2, ['F2', 'C3', 'F3', 'A3'], .36, att=.4, bright=1500)
choir(49.0, 52.6, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .9), 49.0, .12); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 49.02, .12)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.8, att=.4, rel=1.0, peak=1700), 49.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
solo(50.2, 'C5', 2.2, .11, att=.4, bright=1500); bell(51.0, 'F6', .08, d=4.6)
# ================================================================== 52.8 - 55.0  the LORD hardened Pharaoh's heart (10:27): a low weight
pad(52.8, 55.4, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(52.8, 55.4, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 53.3, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 53.32, .14)
# ================================================================== 55.0 - 57.9  never see my face again (10:28): cold and final
pad(55.0, 58.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.5, bright=800)
drone(55.0, 58.2, FQ('Bb1'), .13, att=.7, rel=1.2)
for m_ in ('Bb2', 'D3', 'F3'): B['brass'].add(horn(M(m_), 2.8, att=.5, rel=1.2, peak=1100), 55.5, .08, pan=-.1 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .9), 56.3, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 56.32, .13)
# ================================================================== 57.9 - 60.6  Moses: just as you say (10:29): quiet, resigned, into the reflection
pad(57.9, 61.0, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(57.9, 61.0, FQ('D1'), .12, att=.7, rel=1.4)
solo(58.6, 'F4', 2.0, .09, att=.6, bright=800)
choir(59.4, 61.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.0); bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
open(M + 'compose60_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose59_sfx.py').read()
s = s.replace('out59', 'out60')
s = s.replace('Episode 59 ambience', 'Episode 60 ambience').replace('world59.js, main59.js, reflect59.js', 'world60.js, main60.js, reflect60.js')
a = s.index('# ---- Episode 59 palette: hail')
b = s.index('# the reflection (shared set, re-timed to the Ep59 narration)')
palette = r'''# ---- Episode 60 palette: the swarm of locusts (a dry buzz and rustle of many wings), a hard east and west wind
def locust_bed(t0, t1, keys, fade=.6):
    """a swarm: a band of wing buzz (about 70-90 Hz amplitude flutter) over a dry rustle; the level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); tt = np.arange(n) / SR; out = []
    for c in range(2):
        fl = 72.0 + 14.0 * smooth_noise(n, 1.5) + 6.0 * c
        flut = .55 + .45 * np.sin(2 * np.pi * np.cumsum(fl) / SR)
        buzz = bp(nz(n), 1300, 5200, 2) * flut * (.7 + .3 * smooth_noise(n, 2.5))
        rus = hp(nz(n), 3500, 1) * (.4 + .6 * np.abs(smooth_noise(n, 11.0))) * .5
        out.append(((buzz * .22 + rus * .10) * lv).astype(np.float32))
    e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((out[0] * e).astype(np.float32), (out[1] * e).astype(np.float32), t0)

'''
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 10). Times follow world60.js / main60.js / reflect60.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 67.8, 73.6, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep60 narration (h1 61.8, h2 67.8, h3 73.6, h4 78.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(20.8, 28.6, .10, 1.2)                                                                                                    # the east wind (10:13)
wind_bed(30.8, 34.8, .11, .8)                                                                                                     # the strong west wind (10:19)
bird_bed(0.2, 12.5, .03, .018, 5)                                                                                                  # the court in the morning
bird_bed(12.7, 20.8, .02, .012, 9)
murmur_bed(7.5, 13.0, .02, .8)                                                                                                     # the servants of Pharaoh
locust_bed(22.0, 34.0, [(0, 0), (.3, 0), (1.6, .06), (5.4, .06), (5.9, .025), (9.2, .025), (9.8, .06), (10.8, .06), (12.0, 0)], .5)  # the swarm: it arrives (22.3), covers the land (23.6-27.4), thins (27.9-31.2), the west wind lifts it (31.8-33.9)
wind_bed(36.0, 42.0, .02, 1.5)                                                                                                     # the dark: only a faint air
cricket_bed(41.3, 45.4, [(0, 0), (1.2, .012), (3.0, .012), (4.1, 0)], 1.0)                                                         # the night in Goshen
murmur_bed(41.5, 45.2, .02, 1.0)                                                                                                   # Israel at home in the light
bird_bed(44.9, 60.6, .025, .014, 13)                                                                                               # the court again
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 4.3  Moses and Aaron warn Pharaoh (10:3-4): cloth, steps, a low breath
SFX.add(sfx_cloth(.9), 0.6, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_cloth(.9), 2.4, .02, .1); SFX.add(sfx_riser(1.6), 3.2, .03, 0)
# 4.3 - 7.5  tomorrow, locusts (10:4): a distant dry hum, a thunder-less swell
locust_bed(5.2, 8.6, [(0, 0), (1.2, .02), (2.4, .02), (3.4, 0)], .7)
SFX.add(sfx_low(), 5.6, .03, 0); SFX.add(sfx_cloth(.9), 6.6, .02, -.1)
# 7.5 - 12.7  the servants speak to Pharaoh (10:7): cloth, a low breath, a stone shifted
SFX.add(sfx_cloth(.9), 7.9, .02, -.2); SFX.add(sfx_cloth(.9), 9.3, .02, .2); SFX.add(sfx_low(), 10.4, .03, 0); SFX.add(sfx_stone(), 11.4, .01, .1)
# 12.7 - 21.0  who is to go (10:8-11): cloth; the flock mentioned, bleats and a low; Pharaoh's 'only the men', a heavy beat
SFX.add(sfx_cloth(.9), 12.9, .02, 0); SFX.add(sfx_cloth(.9), 14.8, .02, -.1)
SFX.add(sfx_bleat(), 16.2, .014, -.3); SFX.add(sfx_moo(), 16.8, .018, .2); SFX.add(sfx_bleat(), 17.4, .014, .1)
SFX.add(sfx_low(), 18.6, .04, 0); SFX.add(sfx_thump(52, 1.4, .6), 19.0, .05, 0); SFX.add(sfx_cloth(.9), 19.7, .02, 0)
# 21.0 - 24.7  the east wind (10:13): a rising swell through the night, the morning and the swarm arriving
SFX.add(sfx_riser(2.2), 21.2, .04, 0); SFX.add(sfx_creak(1.6), 22.6, .012, .2); SFX.add(sfx_riser(1.6), 23.2, .03, 0)
# 24.7 - 27.9  the locusts ate everything green (10:15): the dry crunch of many jaws
for k_, tf_ in enumerate((25.0, 25.4, 25.8, 26.2, 26.6, 27.0, 27.4)): SFX.add(sfx_crunch(), tf_, .016 + .002 * (k_ % 3), -.5 + .17 * k_)
SFX.add(sfx_low(), 25.2, .03, 0)
# 27.9 - 31.2  Pharaoh: I have sinned (10:16-17): cloth, a low breath, a soft chime on 'forgive me'
SFX.add(sfx_cloth(.9), 28.2, .02, 0); SFX.add(sfx_low(), 29.0, .03, 0); SFX.add(sfx_chime(), 30.1, .03, 0)
# 31.2 - 33.9  the west wind lifts the swarm and drives it away (10:19): a swell and a release
SFX.add(sfx_riser(1.8), 31.0, .05, 0); SFX.add(sfx_burst(.8), 31.6, .03, 0); SFX.add(sfx_grow(2.0), 32.8, .03, 0)
# 33.9 - 36.8  the LORD hardened Pharaoh's heart (10:20): a heavy beat, a stone
SFX.add(sfx_thump(50, 1.8, .9), 34.5, .06, 0); SFX.add(sfx_low(), 35.0, .04, 0); SFX.add(sfx_cloth(.9), 35.7, .02, 0)
# 36.8 - 41.5  dense darkness (10:21-22): a deep low, a distant thump, hands feeling in the dark: cloth, a stone, a shuffle
SFX.add(sfx_low(), 37.0, .06, 0); SFX.add(sfx_thump(46, 2.0, .8), 37.3, .06, 0)
for k_, tf_ in enumerate((38.2, 39.0, 39.6, 40.1, 40.6, 41.1)): SFX.add(sfx_cloth(.9), tf_, .016, -.4 + .16 * k_)
SFX.add(sfx_stone(), 39.8, .01, .2); SFX.add(sfx_stone(), 40.7, .01, -.2)
# 41.5 - 44.9  there was light in Goshen (10:23): the light grows, a chime on 'there was light' (43.1), bleats and a low, calm
SFX.add(sfx_grow(2.4), 41.5, .05, 0); SFX.add(sfx_chime(), 43.1, .05, 0); SFX.add(sparkle(1.0, 5640), 43.4, .035, 0)
SFX.add(sfx_bleat(), 42.4, .014, -.2); SFX.add(sfx_moo(), 43.8, .018, .2)
# 44.9 - 48.8  Pharaoh: go, but leave your flocks (10:24): cloth, a low breath, a stone
SFX.add(sfx_cloth(.9), 45.2, .02, 0); SFX.add(sfx_low(), 46.2, .03, 0); SFX.add(sfx_stone(), 47.5, .01, .1)
# 48.8 - 52.8  Moses: not a hoof (10:26): a firm beat, then the flock: bleats and lows
SFX.add(sfx_thump(56, 1.6, .9), 49.0, .06, 0); SFX.add(sfx_low(), 49.1, .04, 0); SFX.add(sfx_cloth(.9), 50.2, .02, 0)
SFX.add(sfx_bleat(), 50.8, .016, -.2); SFX.add(sfx_moo(), 51.5, .02, .1); SFX.add(sfx_bleat(), 52.1, .014, .3)
# 52.8 - 55.0  the LORD hardened Pharaoh's heart (10:27): a heavy beat
SFX.add(sfx_low(), 53.1, .05, 0); SFX.add(sfx_thump(52, 1.8, .9), 53.4, .07, 0)
# 55.0 - 57.9  never see my face again (10:28): cold, final
SFX.add(sfx_low(), 55.6, .05, 0); SFX.add(sfx_thump(46, 2.0, .9), 56.3, .07, 0); SFX.add(sfx_cloth(.9), 57.0, .02, 0)
# 57.9 - 60.6  Moses: as you say (10:29): quiet; a low breath and a chime into the reflection
SFX.add(sfx_cloth(.9), 58.3, .02, 0); SFX.add(sfx_low(), 59.0, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + palette + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep59 narration)', '# the reflection (shared set, re-timed to the Ep60 narration)')
open(M + 'compose60_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix59.py').read()
s = s.replace('Episode 59 final mix', 'Episode 60 final mix').replace('out59', 'out60').replace('out_ep59', 'out_ep60').replace('ep59_', 'ep60_').replace('(Ep59, first pass', '(Ep60, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.5, 'b1': 12.7, 'b2': 21.0, 'c1': 27.9, 'c2': 36.8, 'd1': 44.9, 'd2': 52.8, 'h1': 61.8, 'h2': 67.8, 'h3': 73.6, 'h4': 78.4, 'i': 85.3}\n"
s = s.replace(old, new)
# extra dips while h3 (73.6-76.5), h4 (78.4-80.8) and the question (85.3-87.1) speak
xm = "_XM = [(0, 0), (73.3, 0), (73.7, -4.0), (76.8, -4.0), (77.4, 0), (78.1, 0), (78.5, -4.5), (81.1, -4.5), (81.8, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
xs = "_XS = [(0, 0), (73.3, 0), (73.7, -4.5), (76.8, -4.5), (77.4, 0), (78.1, 0), (78.5, -4.0), (81.1, -4.0), (81.8, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
open(M + 'mix60.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp59.py').read().replace('Ep59 (script unchanged', 'Ep60 (script unchanged', 1)
open(M + 'lowtp60.py', 'w').write(s)
print('ok')
