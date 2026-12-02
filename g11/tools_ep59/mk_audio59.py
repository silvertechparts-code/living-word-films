"""Derive the Episode 59 audio scripts from Episode 58's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose59_music.py, compose59_sfx.py, mix59.py and lowtp59.py.  Run from anywhere:  python3 mk_audio59.py
Timeline (g11/src/world59.js, cams59.py): 0 the LORD's hand on Egypt's livestock, a shaft of light (9:3) | 4.0 Israel's flock is untouched (9:4-6) | 7.5 Moses takes soot from the kiln (9:8) 9.0 throws it toward heaven |
10.2 boils on people and animals (9:9-10) | 13.4 the LORD hardened Pharaoh's heart (9:12) | 16.3 the warning: tomorrow, hail (9:18-19) | 19.0 the sky darkens | 21.0 servants who feared the word hurry their animals in (9:20) |
24.2 the barn | 28.1 others ignore it (9:21) | 30.5 Moses stretches out his staff (9:22-23) | 32.6 thunder, hail and lightning (flashes 32.9 33.7 34.7 36.0 37.0), everything in the open struck down (9:23-25) |
38.4 Goshen was spared (9:26) | 40.0 Pharaoh: I have sinned (9:27) | 42.2 pray, I will let you go (9:28) | 46.1 Moses: you do not yet fear the LORD God (9:30) | 53.9 Moses spreads out his hands, the hail stops (9:33) |
57.1 Pharaoh sins again, hardens his heart (9:34-35) | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose58_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 59 (Exodus 9, The Hail) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the shaft of light over the still herd, Israel's flock untouched (a1) -> the soot from the kiln, the boils, the heart hardened (a2) -> the warning of hail (b1) -> the servants who hurry their animals in, the others who do not (b2) ->
the staff, thunder, hail and lightning (c1) -> Goshen spared, Pharaoh: I have sinned (c2) -> pray, I will let you go; you do not yet fear the LORD God (d1) -> the hands spread, the hail stops, Pharaoh sins again (d2) -> the reflection and question as before.
Outputs: out59/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out58', 'out59')
a = s.index("# ================================================================== 0 - 2.9  the LORD's light over the Nile")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 4.0  the LORD's hand on the livestock of Egypt (9:3): a shaft of light over a still field, hushed and heavy
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 4.6, FQ('D1'), .13, att=.6, rel=1.2)
choir(0.2, 4.1, ['D3', 'F3', 'A3', 'D4'], .16, 'oo', att=.9)
bell(0.5, 'A6', .08, d=4.6); solo(1.2, 'F4', 2.2, .10, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 2.6, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 2.62, .11)
# ================================================================== 4.0 - 7.5  not one of Israel's animals died (9:4-7): warm, safe
pad(4.0, 8.0, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1200)
choir(4.2, 7.7, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.9)
solo(4.6, 'C5', 2.2, .11, att=.5, bright=1300); bell(5.2, 'F6', .07, d=4.6); pno(6.2, 'A5', 2.0, .06, .42)
# ================================================================== 7.5 - 10.2  Moses takes soot from the kiln and throws it toward heaven (9:8, thrown at 9.0): a low gathering, a rise, a hit
pad(7.5, 9.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.5, bright=800)
drone(7.5, 9.5, FQ('G1'), .12, att=.5, rel=1.0)
trem_pad(8.0, 10.6, ['D3', 'A3', 'F4'], .06, 5.8)
B['timp'].add(S.timpani(FQ('G1'), 2.4, 1.0), 9.0, .15); B['sub'].add(S.sub_boom(FQ('G1'), 2.4), 9.02, .16)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 2.4, att=.15, rel=1.2, peak=1500), 9.0, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(9.1, 'D6', .07, d=4.6)
# ================================================================== 10.2 - 13.4  boils on people and animals (9:9-10): thin and uneasy, a held dissonance
pad(10.2, 13.9, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.6, bright=850)
trem_pad(10.4, 13.9, ['F3', 'Bb3', 'Db4'], .05, 5.2)
solo(10.6, 'Db5', 2.2, .08, att=.6, bright=800); solo(12.0, 'F4', 1.8, .08, att=.5, bright=800)
# ================================================================== 13.4 - 16.3  the LORD hardened the heart of Pharaoh (9:12): a low weight
pad(13.4, 16.9, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(13.4, 16.9, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 13.9, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 13.92, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.2, peak=950), 14.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(15.0, 'A4', 2.0, .09, att=.6, bright=800)
# ================================================================== 16.3 - 21.0  the warning, tomorrow hail (9:18-19): a hush, a rising unease; the sky darkens (19.0)
pad(16.3, 19.5, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.6, bright=850)
drone(16.3, 19.5, FQ('G1'), .12, att=.5, rel=1.2)
solo(17.0, 'Bb4', 2.0, .09, att=.5, bright=900); pno(18.0, 'D5', 2.0, .05, .38)
trem_pad(18.6, 22.0, ['D3', 'A3', 'F4'], .06, 5.6)
pad(19.0, 22.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=950)
# ================================================================== 21.0 - 28.1  the servants who feared the word of the LORD hurry their animals in (9:20): urgent, a soft pulse
pad(21.0, 24.5, ['F2', 'C3', 'F3', 'A3'], .26, att=.5, bright=1100)
choir(21.4, 24.3, ['F3', 'A3', 'C4'], .13, 'oo', att=.8)
solo(21.6, 'C5', 1.8, .10, att=.4, bright=1100); bell(22.2, 'F6', .06, d=4.6)
for k_, tt_ in enumerate((24.4, 25.3, 26.2, 27.1)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C2'), 1.2, .5), tt_, .06)
pad(24.2, 28.5, ['D2', 'A2', 'D3', 'F3'], .28, att=.5, bright=950)
solo(25.0, 'A4', 1.8, .09, att=.4, bright=1000); pno(26.2, 'F4', 1.8, .06, .40)
# ================================================================== 28.1 - 30.5  the others do not take it to heart (9:21): cold, low brass
pad(28.1, 31.0, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.5, bright=800)
drone(28.1, 30.8, FQ('G1'), .12, att=.5, rel=1.2)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.0, peak=950), 28.6, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(29.2, 'Bb4', 2.0, .08, att=.6, bright=800)
# ================================================================== 30.5 - 32.6  Moses stretches out his staff toward heaven (9:22-23): a held breath, then a rise
pad(30.4, 33.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .36, att=.5, bright=1100)
trem_pad(30.6, 33.3, ['D3', 'A3', 'F4'], .08, 6.4)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 31.4, .13); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 31.42, .13)
# ================================================================== 32.6 - 38.4  thunder, hail and lightning; the hail struck down everything in the open (9:23-25): the peak
pad(32.6, 38.9, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .50, att=.2, bright=2200)
choir(32.8, 38.7, ['F3', 'Bb3', 'Db4', 'F4'], .26, 'ah', att=.4)
for tf_, nm_ in ((32.9, 'Bb1'), (33.7, 'F1'), (34.7, 'Bb1'), (36.0, 'F1'), (37.0, 'Bb1')):
    B['timp'].add(S.timpani(FQ(nm_), 2.0, 1.0), tf_ + .02, .15); B['sub'].add(S.sub_boom(FQ(nm_), 2.0), tf_ + .04, .14)
for tt_, ch_ in ((33.0, ('Bb2', 'Db3', 'F3')), (34.8, ('F3', 'Bb3', 'Db4')), (36.0, ('Bb2', 'Db3', 'F3'))):
    for m_ in ch_: B['brass'].add(horn(M(m_), 2.6, att=.2, rel=1.2, peak=1900), tt_, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(34.2, 'Db5', 2.0, .12, att=.3, bright=1600); bell(34.0, 'F6', .07, d=4.6); bell(36.2, 'Db6', .06, d=4.6)
# ================================================================== 38.4 - 40.0  Goshen was spared (9:26): sudden warm light in the storm
pad(38.3, 41.7, ['F2', 'C3', 'F3', 'A3'], .36, att=.35, bright=1500)
choir(38.4, 41.5, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.5)
solo(38.7, 'C5', 2.0, .12, att=.4, bright=1400); bell(39.0, 'F6', .08, d=4.6); pno(40.0, 'A5', 2.0, .06, .42)
# ================================================================== 40.0 - 46.1  Pharaoh: this time I have sinned; the LORD is in the right (9:27); pray, and I will let you go (9:28): a fragile admission
pad(40.8, 46.4, ['D2', 'A2', 'D3', 'F3'], .30, att=.8, bright=1000)
trem_pad(41.0, 44.0, ['D3', 'A3', 'F4'], .05, 5.2)
solo(41.8, 'F4', 2.0, .10, att=.5, bright=950); pno(43.2, 'A4', 2.0, .06, .38); solo(44.6, 'G4', 1.8, .08, att=.5, bright=900); bell(45.2, 'D6', .05, d=4.6)
# ================================================================== 46.1 - 49.7  the promise (9:28): a fragile hope
pad(46.1, 50.0, ['F2', 'C3', 'F3', 'A3'], .28, att=.9, bright=1200)
choir(46.4, 49.6, ['F3', 'A3', 'C4', 'F4'], .16, 'oo', att=.9)
solo(46.8, 'C5', 2.0, .10, att=.5, bright=1200); bell(47.6, 'F6', .06, d=4.6); pno(48.6, 'A5', 2.0, .06, .42)
# ================================================================== 49.7 - 53.9  Moses: you do not yet fear the LORD God (9:30): somber, stern
pad(49.7, 54.3, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.6, bright=1000)
drone(49.7, 54.3, FQ('Bb1'), .12, att=.7, rel=1.2)
choir(50.4, 53.7, ['F3', 'Bb3', 'D4'], .14, 'oo', att=.9)
solo(51.0, 'D5', 2.0, .09, att=.5, bright=1000); pno(52.4, 'Bb4', 2.0, .06, .40)
# ================================================================== 53.9 - 57.1  Moses spreads out his hands; the hail stops (9:33): a release, the storm clears
pad(53.8, 57.5, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.5, bright=1600)
choir(54.0, 57.3, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 54.2, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 54.22, .10)
solo(54.6, 'C5', 2.2, .11, att=.4, bright=1500); bell(55.4, 'F6', .08, d=4.6); pno(56.2, 'A5', 2.0, .07, .44)
# ================================================================== 57.1 - 60.6  Pharaoh sins again and hardens his heart (9:34-35): the weight returns, into the reflection
pad(57.0, 61.0, ['D2', 'A2', 'D3', 'F3'], .38, att=.3, bright=750)
drone(57.0, 61.0, FQ('D1'), .15, att=.5, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 57.8, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 57.82, .14)
solo(58.5, 'F4', 2.0, .09, att=.6, bright=800)
choir(59.4, 61.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.0); bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
open(M + 'compose59_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose58_sfx.py').read()
s = s.replace('out58', 'out59')
s = s.replace('Episode 57 ambience', 'Episode 59 ambience').replace('world58.js, main58.js, reflect58.js', 'world59.js, main59.js, reflect59.js')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 8)')
b = s.index('# the reflection (shared set, re-timed to the Ep58 narration)')
palette = r'''# ---- Episode 59 palette: hail (a roar and many small stone-on-earth impacts), a body falling
def hail_bed(t0, t1, keys, fade=.4, rate=210.0):
    """hail on a field: a bright roar with many small hard ticks; the level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    for c, Y in enumerate((L, R)):
        Y += (bp(nz(n), 1100, 7500, 2) * (.7 + .3 * smooth_noise(n, 3.0)) * .22 * lv + lp(nz(n), 260, 2) * .08 * lv).astype(np.float32)
    cnt = int((t1 - t0) * rate)
    for _ in range(cnt):
        ti = r_.uniform(0, t1 - t0 - .05); i = int(ti * SR); a = float(lv[min(i, n - 1)])
        if r_.random() > min(1.0, a / .08): continue
        m = int(r_.uniform(.006, .028) * SR); tt = np.arange(m) / SR; f = r_.uniform(900, 3600)
        y = (np.sin(2 * np.pi * f * tt) * np.exp(-tt / .004) * .55 + hp(nz(m), 2400, 1) * np.exp(-tt / .0025) * .6) * a * r_.uniform(.3, 1.0) * 2.4
        pan = r_.uniform(-.9, .9); L[i:i + m] += (y * (1 - pan) / 2 * 1.4).astype(np.float32); R[i:i + m] += (y * (1 + pan) / 2 * 1.4).astype(np.float32)
    tt = np.arange(n) / SR; e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((L * e).astype(np.float32), (R * e).astype(np.float32), t0)

'''
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 9). Times follow world59.js / main59.js / reflect59.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 69.8, 74.0, 79.2, 85.3, 90.0]))   # shared reflection timings -> Ep59 narration (h1 61.8, h2 69.8, h3 74.0, h4 79.2)
FLS = [32.9, 33.7, 34.7, 36.0, 37.0, 41.2, 43.9, 47.5, 50.8]                                                                          # the lightning (world59.js)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(30.0, 58.0, .06, 2.0)                                                                                                    # the storm wind
bird_bed(3.8, 10.0, .02, .012, 5)                                                                                                  # Goshen's morning, the court
fire_bed(7.0, 10.9, [(0, 0), (.8, .03), (3.0, .03), (3.9, 0)], .6)                                                                 # the kiln
murmur_bed(10.2, 14.4, .03, .8)                                                                                                    # the people with boils
bird_bed(13.4, 19.0, .015, .01, 9)                                                                                                 # the court
murmur_bed(21.0, 28.4, .025, 1.0)                                                                                                  # the servants at work
hail_bed(32.0, 57.0, [(0, 0), (.5, .02), (1.6, .09), (6.4, .09), (7.6, .06), (23.3, .06), (24.6, 0), (25.0, 0)], .4)              # the hail: it starts as the staff comes down (32.3), group B thins after 38.4, it stops at 55.3-56.6
bird_bed(38.3, 40.4, .03, .02, 7)                                                                                                  # Goshen, spared
bird_bed(56.4, 62.0, .03, .02, 13)                                                                                                 # birds return after the hail
cricket_bed(57.0, 62.0, [(0, 0), (2.0, .012), (5.0, .016)], 1.5)                                                                    # dusk
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 4.0  the LORD's hand on the livestock (9:3): the light grows, a chime; crows over the still field
SFX.add(sfx_grow(2.0), 0.0, .05, 0); SFX.add(sfx_chime(), 0.5, .05, 0); SFX.add(sparkle(1.0, 570), 1.0, .04, 0)
SFX.add(sfx_caw(), 1.5, .012, -.4); SFX.add(sfx_caw(), 2.7, .01, .4); SFX.add(sfx_low(), 2.5, .03, 0)
# 4.0 - 7.5  Israel's flock in Goshen (9:4-6): bleats, a low, a soft chime
SFX.add(sfx_bleat(), 4.5, .02, -.3); SFX.add(sfx_bleat(), 5.4, .018, .3); SFX.add(sfx_moo(), 5.9, .02, .1); SFX.add(sfx_bleat(), 6.6, .016, -.1); SFX.add(sfx_chime(), 5.4, .03, 0)
# 7.5 - 10.2  the kiln (9:8): cloth, a stone, Moses takes the soot (7.9-8.7), a lift and a puff as he throws it (9.0-9.25)
SFX.add(sfx_cloth(.9), 7.6, .02, 0); SFX.add(sfx_stone(), 8.0, .01, -.1); SFX.add(sfx_cloth(.9), 8.6, .02, 0)
SFX.add(sfx_riser(.7), 8.5, .04, 0); SFX.add(sfx_burst(1.0), 9.05, .05, 0); SFX.add(sfx_thump(60, 1.2, .8), 9.05, .06, 0); SFX.add(sfx_earth(.8), 9.2, .014, .1); SFX.add(sfx_low(), 9.1, .04, 0)
# 10.2 - 13.4  the boils (9:9-10): groans, cloth
SFX.add(sfx_low(), 10.5, .03, 0); SFX.add(sfx_cloth(.9), 11.0, .02, -.2); SFX.add(sfx_cloth(.9), 12.1, .02, .2); SFX.add(sfx_low(), 12.6, .03, 0)
# 13.4 - 16.3  the LORD hardened Pharaoh's heart (9:12): a heavy beat, a stone
SFX.add(sfx_low(), 13.8, .05, 0); SFX.add(sfx_thump(50, 1.8, .9), 14.0, .06, 0); SFX.add(sfx_stone(), 15.0, .012, .1); SFX.add(sfx_cloth(.9), 15.5, .02, 0)
# 16.3 - 21.0  the warning: tomorrow, hail (9:18-19): cloth, a low breath, a distant thunder under the last words
SFX.add(sfx_cloth(.9), 16.6, .02, 0); SFX.add(sfx_low(), 17.2, .03, 0); SFX.add(sfx_riser(2.0), 17.6, .03, 0); SFX.add(sfx_thunder(4.5), 19.2, .03, 0); SFX.add(sfx_cloth(.9), 19.6, .02, 0)
# 21.0 - 28.4  the servants hurry their animals in (9:20): a door opening (24.4), hooves, lows and bleats, the barn door shut (28.3)
SFX.add(sfx_creak(1.6), 24.2, .018, .2)
for k_ in range(14): SFX.add(hoof(k_), 24.7 + .22 * k_, .02, .15 + .02 * (k_ % 3))
SFX.add(sfx_moo(), 24.9, .02, .1); SFX.add(sfx_bleat(), 25.5, .016, -.1); SFX.add(sfx_moo(), 26.2, .018, .1); SFX.add(sfx_bleat(), 26.9, .016, 0)
SFX.add(sfx_door(), 28.3, .05, .15)
# 28.1 - 30.5  the others pay no heed (9:21): a bleat, a low breath, wind
SFX.add(sfx_bleat(), 29.0, .014, -.3); SFX.add(sfx_low(), 28.6, .03, 0); SFX.add(sfx_cloth(.9), 29.8, .02, 0)
# 30.5 - 32.6  the staff stretched toward heaven (9:22-23): cloth, a rising swell, the first low rumble
SFX.add(sfx_cloth(.9), 30.8, .025, 0); SFX.add(sfx_riser(1.8), 30.8, .05, 0); SFX.add(sfx_thunder(5.0), 32.1, .06, 0)
# 32.6 - 38.4  thunder with each flash (9:23-24): a crack and a long roll, the hail striking; the animals fall (36.0-37.0)
for k_, tf_ in enumerate(FLS[:5]): SFX.add(sfx_thunder(3.6 + .3 * (k_ % 3)), tf_ + .1, .16 - .01 * k_, -.3 + .15 * k_); SFX.add(sfx_burst(.5), tf_ + .02, .03, 0)
SFX.add(sfx_moo(), 36.0, .03, .1); SFX.add(sfx_bleat(), 36.2, .02, -.2); SFX.add(sfx_bleat(), 36.4, .02, .3)
for k_ in range(6): SFX.add(sfx_thump(88 + 8 * k_, .6, .5), 36.4 + .13 * k_, .03, -.4 + .16 * k_)
SFX.add(sfx_thump(70, .9, .6), 37.1, .035, .1); SFX.add(sfx_low(), 36.8, .035, 0)
# 38.4 - 40.0  Goshen was spared (9:26): a glow in the storm
SFX.add(sfx_grow(2.0), 38.4, .04, 0); SFX.add(sfx_chime(), 38.9, .04, 0); SFX.add(sparkle(1.0, 5640), 39.4, .035, 0)
SFX.add(sfx_bleat(), 39.1, .014, -.2)
# 40.0 - 53.9  Pharaoh sends for them (9:27): cloth, steps, a low breath; the thunder of the later flashes grows fainter (41.2 43.9 47.5 50.8)
for k_, tf_ in enumerate(FLS[5:]): SFX.add(sfx_thunder(3.4), tf_ + .1, .11 - .02 * k_, .3 - .2 * k_)
SFX.add(sfx_cloth(.9), 40.3, .02, 0); SFX.add(sfx_low(), 41.4, .035, 0); SFX.add(sfx_cloth(.9), 42.8, .02, 0); SFX.add(sfx_stone(), 44.0, .01, .1)
SFX.add(sfx_cloth(.9), 46.3, .02, 0); SFX.add(sfx_chime(), 47.0, .03, 0); SFX.add(sfx_low(), 48.2, .03, 0)
SFX.add(sfx_cloth(.9), 49.9, .02, 0); SFX.add(sfx_low(), 50.4, .04, 0); SFX.add(sfx_cloth(.9), 52.2, .02, 0); SFX.add(sfx_thump(52, 1.4, .6), 52.8, .04, 0)
# 53.9 - 57.1  Moses spreads out his hands (9:33): a lift, the thunder fades, the hail stops (55.3-56.6): a soft glow, a long breath
SFX.add(sfx_cloth(.9), 54.0, .025, 0); SFX.add(sfx_thunder(5.0), 54.3, .04, 0); SFX.add(sfx_grow(2.4), 54.4, .04, 0); SFX.add(sfx_chime(), 55.6, .04, 0); SFX.add(sparkle(1.0, 5930), 56.2, .03, 0)
# 57.1 - 60.6  Pharaoh sins again and hardens his heart (9:34-35): a heavy beat, a low breath into the reflection
SFX.add(sfx_low(), 57.8, .05, 0); SFX.add(sfx_thump(50, 1.8, .9), 58.3, .07, 0); SFX.add(sfx_cloth(.9), 59.0, .02, 0); SFX.add(sfx_thump(46, 1.6, .7), 59.5, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + palette + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep58 narration)', '# the reflection (shared set, re-timed to the Ep59 narration)')
open(M + 'compose59_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix58.py').read()
s = s.replace('Episode 58 final mix', 'Episode 59 final mix').replace('out58', 'out59').replace('out_ep58', 'out_ep59').replace('ep58_', 'ep59_').replace('(Ep58, first pass', '(Ep59, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.5, 'b1': 16.3, 'b2': 24.2, 'c1': 30.5, 'c2': 38.4, 'd1': 46.1, 'd2': 53.9, 'h1': 61.8, 'h2': 69.8, 'h3': 74.0, 'h4': 79.2, 'i': 85.3}\n"
s = s.replace(old, new)
# extra dips while h3 (74.0-77.7), h4 (79.2-80.8) and the question (85.3-87.2) speak
xm = "_XM = [(0, 0), (73.7, 0), (74.1, -4.0), (77.9, -4.0), (78.5, 0), (78.9, 0), (79.3, -4.5), (81.0, -4.5), (81.7, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
xs = "_XS = [(0, 0), (73.7, 0), (74.1, -4.5), (77.9, -4.5), (78.5, 0), (78.9, 0), (79.3, -4.0), (81.0, -4.0), (81.7, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
open(M + 'mix59.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp58.py').read().replace('Ep58 (script unchanged', 'Ep59 (script unchanged', 1)
open(M + 'lowtp59.py', 'w').write(s)
print('ok')
