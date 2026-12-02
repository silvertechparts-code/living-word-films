"""Derive the Episode 58 audio scripts from Episode 57's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose58_music.py, compose58_sfx.py, mix58.py and lowtp58.py.  Run from anywhere:  python3 mk_audio58.py
Timeline (g11/src/world58.js, cams58.py): 0 the LORD's light over the Nile, a lone frog (7:26) | 2.9 Pharaoh's court: let my people go (7:26) | 5.0 frogs in your house and bed; Pharaoh refuses |
9.3 Aaron stretches out his hand over the waters (8:2) | 11.0 the frogs cover Egypt | 12.8 the magicians do the same (8:3) | 14.8 Pharaoh asks for prayer (8:4) | 18.9 Moses: when? | 20.6 tomorrow (8:6) |
22.3 the frogs die 22.45-23.3 (8:9-10) | 24.9 Pharaoh sees relief | 27.7 he hardens his heart (8:11) | strike of the dust 28.45-28.75, the gnats (8:12-13) | 30.2 the magicians cannot (8:14) | 33.6 the finger of God (8:15) |
35.6 Pharaoh will not listen | 37.4 the flies (8:20-21) | 40.0 but not Goshen (8:22) | 43.0 sacrifice here (8:25) | 48.2 three days into the wilderness (8:27) | 51.6 Pharaoh agrees, not too far (8:28) | 56.1 the flies leave (8:31) | 57.6 he hardens his heart again (8:32) | 60.6 reflection.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose57_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 58 (Exodus 8, Pharaoh's Promises) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD's light over the Nile, Pharaoh in his court, let my people go, he refuses (a1) -> Aaron stretches out his hand, the frogs, the magicians do the same (a2) ->
Pharaoh asks for prayer, 'when?', 'tomorrow' (b1) -> the frogs die, the stench, relief, the heart hardens (b2) -> the dust, the gnats, the finger of God (c1, c2) -> he will not listen, the flies, Goshen is spared (c2, d1) ->
sacrifice here, three days, the promise (d1, d2) -> the flies leave, the heart hardens again (d2) -> the reflection and question as before.
Outputs: out58/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out57', 'out58')
a = s.index("# ================================================================== 0 - 1.9  the LORD's light over the Nile")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 2.9  the LORD's light over the Nile (7:26): a hushed, sacred opening
pad(0.0, 3.2, ['F2', 'C3', 'F3', 'A3'], .30, att=.5, bright=1000)
choir(0.1, 3.0, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.8)
bell(0.5, 'F6', .09, d=4.6); solo(1.0, 'C5', 2.0, .10, att=.4, bright=1100)
# ================================================================== 2.9 - 5.0  let my people go (7:26): Pharaoh's court, low brass and a drum
pad(2.9, 5.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=850)
drone(2.9, 5.4, FQ('D1'), .16, att=.3, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 3.0, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 3.02, .13)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.2, att=.4, rel=1.2, peak=1000), 3.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(4.0, 'A4', 1.8, .10, att=.5, bright=900)
# ================================================================== 5.0 - 9.3  frogs in your house and your bed (7:27-28); Pharaoh refuses: cold, low brass
pad(5.0, 9.7, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.6, bright=800)
drone(5.0, 9.7, FQ('G1'), .13, att=.6, rel=1.4)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=950), 6.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(7.2, 'Bb4', 2.0, .09, att=.6, bright=800); pno(8.2, 'D4', 1.8, .05, .36)
B['timp'].add(S.timpani(FQ('G1'), 2.0, .7), 8.5, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.0), 8.52, .11)
# ================================================================== 9.3 - 14.8  Aaron stretches out his hand over the waters (8:2): a held breath, the swell, the frogs; the magicians do the same (12.8)
pad(9.3, 10.6, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.4, bright=850)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 9.5, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 9.52, .11)
trem_pad(10.0, 15.0, ['D3', 'A3', 'F4'], .08, 6.2)
pad(10.4, 15.1, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.6, bright=1100)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 11.0, .14); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 11.02, .15)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 2.6, att=.25, rel=1.2, peak=1500), 11.0, .10, pan=-.2 + .1 * (nn(m_) % 4))
bell(11.1, 'Db6', .06, d=4.6); solo(11.8, 'Db5', 1.8, .10, att=.4, bright=1000)
for t_, nm in ((12.9, 'F5'), (13.4, 'A5'), (13.9, 'Db6')): bell(t_, nm, .06, d=3.6)
solo(13.0, 'F5', 1.8, .08, att=.4, bright=1100)
# ================================================================== 14.8 - 22.3  Pharaoh: pray to the LORD (8:4); Moses: when? (8:5); tomorrow (8:6): uneasy hope, a held chord
pad(14.8, 19.2, ['F2', 'C3', 'F3', 'A3'], .28, att=1.0, bright=1100)
solo(15.2, 'F4', 2.0, .10, att=.5, bright=1100); pno(16.3, 'C5', 2.0, .06, .40); bell(17.0, 'A6', .06, d=4.6)
solo(17.8, 'A4', 1.8, .08, att=.5, bright=1000)
pad(18.9, 22.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1200)
choir(19.2, 22.2, ['F3', 'Bb3', 'D4'], .16, 'oo', att=.9)
solo(19.8, 'D5', 2.0, .10, att=.5, bright=1200); pno(20.8, 'Bb4', 2.0, .06, .42); bell(21.0, 'F6', .06, d=4.6)
# ================================================================== 22.3 - 27.7  the frogs die (8:9-10): a silence, then a heavy hit; the stench; relief; the heart hardens (8:11)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 22.5, .15); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 22.5, .16)
pad(22.5, 25.0, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(22.5, 25.2, FQ('D1'), .15, att=.5, rel=1.2)
trem_pad(23.0, 25.2, ['D3', 'A3', 'F4'], .06, 5.6)
solo(24.0, 'F4', 2.0, .09, att=.6, bright=800)
pad(24.9, 27.2, ['F2', 'C3', 'F3', 'A3'], .24, att=.8, bright=1000)
solo(25.2, 'C5', 1.8, .09, att=.5, bright=1000); pno(25.9, 'A4', 1.8, .05, .36)
pad(26.3, 28.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.4, bright=800)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.6, att=.6, rel=1.2, peak=950), 26.6, .08, pan=-.1 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('G1'), 2.0, .8), 27.0, .11); B['sub'].add(S.sub_boom(FQ('G1'), 2.0), 27.02, .12)
# ================================================================== 27.7 - 35.6  Aaron strikes the dust (28.45, 8:12-13): a rise, a great hit, the gnats; the magicians cannot (8:14); the finger of God (33.6, 8:15)
pad(27.7, 28.5, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=1000)
B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 28.5, .16); B['sub'].add(S.sub_boom(FQ('D1'), 3.2), 28.5, .18)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.1, rel=1.4, peak=2000), 28.5, .11, pan=-.2 + .1 * (nn(m_) % 4))
bell(28.55, 'D6', .09, d=4.6)
trem_pad(28.8, 33.9, ['D3', 'A3', 'F4'], .08, 6.4)
pad(28.8, 33.9, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.6, bright=1000)
solo(30.0, 'Db5', 2.0, .09, att=.5, bright=950); solo(31.8, 'F5', 1.8, .08, att=.4, bright=1100)
for t_, nm in ((31.0, 'Db6'), (32.0, 'F6'), (32.9, 'Ab5' if False else 'A5')): bell(t_, nm, .06, d=3.6)
pad(33.5, 36.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .42, att=.3, bright=1800)
choir(33.7, 35.9, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.5)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .9), 33.7, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 1.8), 33.72, .13)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=1.0, peak=1900), 33.7, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(33.9, 'F6', .08, d=4.6); solo(34.2, 'D5', 2.0, .12, att=.3, bright=1600)
# ================================================================== 35.6 - 40.0  Pharaoh will not listen; the flies swarm his house (8:15, 8:20-21): cold, low brass, an uneasy shimmer
pad(35.6, 40.2, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.6, bright=800)
drone(35.6, 40.2, FQ('G1'), .13, att=.6, rel=1.4)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=950), 36.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
trem_pad(37.4, 40.3, ['D3', 'A3', 'F4'], .06, 5.8)
solo(38.0, 'Bb4', 2.0, .09, att=.6, bright=800)
# ================================================================== 40.0 - 43.0  but not Goshen (8:22): a warm, safe light
pad(40.0, 43.4, ['F2', 'C3', 'F3', 'A3'], .32, att=.9, bright=1300)
choir(40.2, 43.1, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.9)
solo(40.5, 'C5', 2.2, .11, att=.5, bright=1300); bell(41.0, 'F6', .07, d=4.6); pno(42.0, 'A5', 2.0, .06, .42)
# ================================================================== 43.0 - 48.2  sacrifice here in the land (8:25); Moses: not so (8:26); 48.2 - 51.6  three days into the wilderness (8:27): sparse, aged
pad(43.0, 48.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=900)
solo(43.6, 'A4', 2.0, .10, att=.5, bright=900); pno(44.8, 'F4', 2.0, .06, .38); solo(46.0, 'G4', 1.8, .09, att=.5, bright=900); bell(47.2, 'D6', .05, d=4.6)
pad(48.2, 51.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
choir(48.4, 51.6, ['F3', 'Bb3', 'D4'], .16, 'oo', att=.9)
solo(48.8, 'D5', 2.2, .10, att=.5, bright=1300); pno(50.0, 'Bb4', 2.0, .06, .42)
# ================================================================== 51.6 - 56.1  Pharaoh agrees, not too far; pray for me (8:28); do not deceive us again (8:29): a fragile hope with a small unease
pad(51.6, 56.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=1200)
choir(51.9, 55.0, ['F3', 'A3', 'C4', 'F4'], .18, 'ah', att=.9)
solo(52.2, 'C5', 2.2, .11, att=.5, bright=1300); bell(52.8, 'F6', .07, d=4.6); pno(53.6, 'A5', 2.0, .07, .44)
pad(54.1, 56.6, ['D2', 'A2', 'D3', 'F3'], .26, att=.4, bright=800)
solo(54.4, 'F4', 2.0, .09, att=.5, bright=850)
# ================================================================== 56.1 - 60.6  the flies leave (8:31); he hardens his heart again (8:32): relief, then a low weight into the reflection
pad(56.1, 57.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.5, bright=1200)
solo(56.4, 'D5', 1.8, .09, att=.4, bright=1200); bell(57.0, 'F6', .06, d=4.6)
pad(57.6, 61.0, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(57.6, 61.0, FQ('D1'), .15, att=.5, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 58.2, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 58.22, .14)
solo(58.7, 'F4', 2.0, .09, att=.6, bright=800)
choir(59.4, 61.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.0); bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
open(M + 'compose58_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose57_sfx.py').read()
s = s.replace('out57', 'out58')
s = rep(s, '(g11/src/world57.js, main57.js, reflect57.js)', '(g11/src/world58.js, main58.js, reflect58.js)') if '(g11/src/world57.js, main57.js, reflect57.js)' in s else s
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 7)')
b = s.index('# the reflection (shared set, re-timed to the Ep57 narration)')
palette = r'''# ---- Episode 58 palette: frogs (a lone ribbit, a chorus), gnats, a staff striking dust
def sfx_ribbit(d=.5, f0=170.0, g=1.0):
    """one frog call: a pulsed, throaty buzz with a small pitch arch, band-limited like a small body"""
    n = int(d * SR); t = np.arange(n) / SR; u = np.clip(t / d, 0, 1)
    f = f0 * (1 + .22 * np.sin(np.pi * u)); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) + .6 * np.sin(2 * ph) + .45 * np.sin(3 * ph) + .3 * np.sin(4 * ph)
    am = (.55 + .45 * np.sin(2 * np.pi * (24 + 10 * r_.random()) * t)) ** 2 * np.sin(np.pi * u) ** .6
    y = bp(w * am + bp(nz(n), 600, 2400, 1) * .05 * am, 260, 2300, 2)
    return (y * g * .5).astype(np.float32)
def frog_bed(t0, t1, keys, fade=.4, rate=12.0, seed_off=0):
    """a chorus of frogs: random calls (rate per second at full level) with random pitch and pan; level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    cnt = int((t1 - t0) * rate * 1.4)
    for _ in range(cnt):
        ti = r_.uniform(0, t1 - t0 - .3); i = int(ti * SR); a = lv[min(i, n - 1)]
        if r_.random() > min(1.0, a / .05): continue
        d = r_.uniform(.18, .55); y = sfx_ribbit(d, r_.uniform(115, 270)) * a * r_.uniform(.5, 1.0); m = min(len(y), n - i)
        pan = r_.uniform(-.8, .8); L[i:i + m] += y[:m] * (1 - pan) / 2 * 1.6; R[i:i + m] += y[:m] * (1 + pan) / 2 * 1.6
    tt = np.arange(n) / SR; e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((L * e).astype(np.float32), (R * e).astype(np.float32), t0)
def buzz_bed(t0, t1, keys, fade=1.2, flo=520, fhi=1100, voices=10, amp=.08):
    """gnats: thin, high, wavering whines that drift in and out"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = np.zeros(n)
        for _ in range(voices):
            f0 = r_.uniform(flo, fhi); ph = np.cumsum(f0 * (1 + .05 * smooth_noise(n, r_.uniform(1.5, 4.0))) / SR) * 2 * np.pi
            ampv = np.clip(.5 + 1.1 * smooth_noise(n, r_.uniform(.3, .9)), 0, 2) ** 2
            y += (np.sin(ph) + .3 * np.sin(2 * ph)) * ampv * amp
        y = bp(y + bp(nz(n), 2000, 6500, 1) * .01, 400, 5200, 2)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)

'''
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 8). Times follow world58.js / main58.js / reflect58.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 68.2, 73.6, 78.6, 85.0, 90.0]))   # shared reflection timings -> Ep58 narration (h1 61.8, h2 68.2, h3 73.6, h4 78.6)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
cricket_bed(0.0, 3.0, [(0, .004), (1.0, .014), (2.0, .01), (3.0, 0)], 1.0)                                                         # the last of the night, the hook
stream_bed(0.0, 4.4, [(0, 0), (.8, .016), (3.4, .016), (4.4, 0)], .8)                                                              # the Nile under the shaft of light
frog_bed(0.2, 3.2, [(0, 0), (1.0, .03), (2.0, .03), (3.0, 0)], .6, 6.0)                                                            # a lone frog calling
bird_bed(2.9, 9.3, .02, .012, 5)                                                                                                   # the court in daylight
stream_bed(8.8, 15.6, [(0, 0), (1.0, .024), (5.6, .024), (6.8, 0)], 1.0)                                                           # the Nile at the staff's stretch
frog_bed(9.4, 22.5, [(0, 0), (2.5, .06), (5.5, .085), (8.5, .09), (12.9, .09), (13.1, 0)], .12, 13.0)                              # the frogs: they swarm out of the river, fill the court, and are silent when they die (22.5)
bird_bed(14.8, 22.3, .015, .01, 9)                                                                                                 # the court, a little birdsong under the talk
murmur_bed(23.6, 27.7, .035, 1.0)                                                                                                  # the Egyptians gathering the dead frogs
bird_bed(24.9, 28.0, .02, .012, 3)                                                                                                 # the relief
buzz_bed(28.7, 37.0, [(0, 0), (2.2, .03), (6.0, .042), (7.2, .03), (8.3, 0)], 1.0)                                                # the gnats
flies_bed(37.0, 58.6, [(0, 0), (1.5, .04), (6.0, .05), (19.2, .04), (20.9, 0), (21.6, 0)], 1.0)                                    # the flies on the house, gone at 56.2-57.9
bird_bed(39.9, 43.3, .03, .02, 7)                                                                                                  # Goshen
bird_bed(43.0, 56.5, .02, .012, 11)                                                                                                # the court at the end
cricket_bed(56.0, 62.0, [(0, 0), (2.0, .014), (5.0, .018)], 1.5)                                                                    # dusk
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.9  the LORD's light over the Nile: the voice of light swells, a chime
SFX.add(sfx_grow(2.0), 0.0, .05, 0); SFX.add(sfx_chime(), 0.5, .05, 0); SFX.add(sparkle(1.0, 570), 1.0, .04, 0)
# 2.9 - 5.0  let my people go (8:1): a low beat, cloth
SFX.add(sfx_low(), 3.0, .04, 0); SFX.add(sfx_thump(52, 1.6, .7), 3.1, .05, 0); SFX.add(sfx_cloth(.9), 4.0, .025, 0)
# 5.0 - 9.3  frogs in your house and your bed; Pharaoh refuses (8:2-4): cloth, a low breath, a stone
SFX.add(sfx_cloth(.9), 6.0, .025, 0); SFX.add(sfx_low(), 7.4, .03, 0); SFX.add(sfx_stone(), 8.4, .012, .1)
# 9.3 - 14.8  Aaron stretches out his hand over the waters (9.4-13.3): a lift, a rising swell, splashes as the frogs come up (from 9.5); the magicians do the same (12.8): cloth, a smaller shimmer
SFX.add(sfx_cloth(.9), 9.3, .025, 0); SFX.add(sfx_riser(1.4), 9.8, .05, 0); SFX.add(sfx_burst(1.0), 11.0, .05, 0); SFX.add(sfx_chime(), 11.1, .05, 0)
for k_, t_ in enumerate((10.1, 10.5, 10.9, 11.4, 11.9, 12.3)): SFX.add(sfx_splash(.9 + .2 * (k_ % 3), .6), t_, .02, -.4 + .16 * k_)
for k_, t_ in enumerate((12.9, 13.4, 13.9)): SFX.add(sfx_cloth(.5), t_, .015, -.3 + .3 * k_); SFX.add(sparkle(1.0, 6280 + 20 * k_), t_ + .1, .025, -.3 + .3 * k_)
# 14.8 - 22.3  pray to the LORD (8:4); when? (8:5); tomorrow (8:6): cloth, a low beat
SFX.add(sfx_cloth(.9), 15.2, .02, 0); SFX.add(sfx_low(), 16.0, .03, 0); SFX.add(sfx_cloth(.9), 19.0, .02, 0); SFX.add(sfx_chime(), 21.0, .03, 0); SFX.add(sfx_low(), 21.2, .03, 0)
# 22.3 - 27.7  the frogs die (22.45-23.3, 8:9-10): the chorus stops, a great low hit, a rattle of small bodies; the stench; the Egyptians gather them; relief (24.9); the heart hardens (27.7)
SFX.add(sfx_thump(48, 2.2, 1.0), 22.5, .09, 0); SFX.add(sfx_low(), 22.6, .06, 0)
for k_ in range(14): SFX.add(sfx_thump(160 - 4 * k_, .35, .35), 22.6 + .06 * k_ * (1 + .1 * k_), .014, -.5 + .08 * k_)
SFX.add(sfx_earth(.8), 23.6, .012, .1); SFX.add(sfx_earth(.8), 24.4, .012, -.1); SFX.add(sfx_cloth(.9), 25.0, .02, 0)
SFX.add(sfx_chime(), 25.3, .03, 0); SFX.add(sfx_low(), 26.4, .035, 0); SFX.add(sfx_thump(50, 1.6, .7), 27.0, .05, 0)
# 27.7 - 35.6  Aaron raises the staff (27.75), strikes the dust (28.45): a lift, a crack, a great low hit and a puff of earth, a flash; the gnats (from 28.8); the magicians cannot (30.2); the finger of God (33.6): a glow
SFX.add(sfx_cloth(.9), 27.8, .025, 0); SFX.add(sfx_riser(.8), 27.7, .045, 0)
SFX.add(sfx_clack(0), 28.45, .012, -.1); SFX.add(sfx_thump(70, 1.4, .9), 28.5, .075, 0); SFX.add(sfx_earth(1.2), 28.55, .02, .1); SFX.add(sfx_burst(1.0), 28.7, .05, 0); SFX.add(sfx_low(), 28.6, .05, 0)
for k_, t_ in enumerate((30.6, 31.4, 32.2)): SFX.add(sfx_cloth(.6), t_, .015, -.3 + .3 * k_); SFX.add(sfx_stone(), t_ + .2, .008, .1)
SFX.add(sfx_grow(2.2), 33.5, .05, 0); SFX.add(sfx_chime(), 33.9, .05, 0); SFX.add(sparkle(1.0, 5330), 34.3, .04, 0); SFX.add(sfx_low(), 34.6, .04, 0)
# 35.6 - 40.0  Pharaoh will not listen; the flies swarm his house (37.4): a low beat, stone, the swarm closing
SFX.add(sfx_low(), 35.8, .04, 0); SFX.add(sfx_thump(52, 1.6, .7), 35.9, .05, 0); SFX.add(sfx_stone(), 36.4, .012, .1); SFX.add(sfx_cloth(.9), 38.2, .02, 0)
# 40.0 - 43.0  but not Goshen (8:22): a quiet glow
SFX.add(sfx_grow(2.0), 40.1, .035, 0); SFX.add(sfx_chime(), 40.8, .035, 0); SFX.add(sparkle(1.0, 6020), 41.3, .03, 0)
# 43.0 - 56.1  sacrifice here (8:25), three days into the wilderness (8:27), not too far (8:28), do not deceive us again (8:29): cloth, steps, a low breath, a soft chime on the agreement
SFX.add(sfx_cloth(.9), 43.4, .02, 0); SFX.add(sfx_low(), 44.6, .03, 0); SFX.add(sfx_stone(), 46.0, .01, .1); SFX.add(sfx_cloth(.9), 47.6, .02, 0)
SFX.add(sfx_cloth(.9), 48.6, .02, 0); SFX.add(sfx_chime(), 49.4, .03, 0); SFX.add(sfx_cloth(.9), 50.6, .02, 0)
SFX.add(sfx_cloth(.9), 52.0, .02, 0); SFX.add(sfx_chime(), 52.8, .03, 0); SFX.add(sfx_low(), 54.3, .035, 0); SFX.add(sfx_thump(50, 1.4, .6), 54.5, .045, 0)
# 56.1 - 60.6  the flies leave (56.2-57.9, 8:31): a soft lift; he hardens his heart again (8:32): a heavy beat, a low breath into the reflection
SFX.add(sfx_grow(1.8), 56.3, .03, 0); SFX.add(sfx_chime(), 57.0, .03, 0)
SFX.add(sfx_low(), 57.8, .05, 0); SFX.add(sfx_thump(50, 1.8, .9), 58.3, .07, 0); SFX.add(sfx_cloth(.9), 59.0, .02, 0); SFX.add(sfx_thump(46, 1.6, .7), 59.5, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + palette + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep57 narration)', '# the reflection (shared set, re-timed to the Ep58 narration)')
open(M + 'compose58_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix57.py').read()
s = s.replace('Episode 57 final mix', 'Episode 58 final mix').replace('out57', 'out58').replace('out_ep57', 'out_ep58').replace('ep57_', 'ep58_').replace('(Ep57, first pass', '(Ep58, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.67, 'b1': 14.8, 'b2': 22.4, 'c1': 27.8, 'c2': 35.7, 'd1': 43.0, 'd2': 51.7, 'h1': 61.8, 'h2': 68.2, 'h3': 73.6, 'h4': 78.6, 'i': 85.3}\n"
s = s.replace(old, new)
# extra dips while h3 (73.6-75.9), h4 (78.6-80.9) and the question (85.3-87.2) speak
xm = "_XM = [(0, 0), (73.3, 0), (73.7, -4.0), (76.0, -4.0), (76.6, 0), (78.3, 0), (78.7, -4.5), (81.0, -4.5), (81.7, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
xs = "_XS = [(0, 0), (73.3, 0), (73.7, -4.5), (76.0, -4.5), (76.6, 0), (78.3, 0), (78.7, -4.0), (81.0, -4.0), (81.7, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
open(M + 'mix58.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp57.py').read().replace('Ep57 (script unchanged', 'Ep58 (script unchanged', 1)
open(M + 'lowtp58.py', 'w').write(s)
print('ok')
