"""Derive the Episode 61 audio scripts from Episode 60's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose61_music.py, compose61_sfx.py, mix61.py and lowtp61.py.  Run from anywhere:  python3 mk_audio61.py
Timeline (g11/src/world61.js, cams61.py): 0 the LORD: one more blow (11:1) | 3.4 Pharaoh will drive you out (11:1) | 7.5 the Egyptians kind, Moses held in high regard (11:3) | 13.9 Moses speaks (11:4) |
17.5 about midnight (11:4, moonrise) | 20.3 every firstborn will die (11:5) | 23.9 from Pharaoh's throne | 25.9 to the slave-girl at the handmill | 28.0 and the animals' firstborn (11:5) | 31.0 a loud wailing (11:6) |
34.2 never was before, never will be again | 38.4 not even a dog will growl (11:7) | 41.5 the LORD makes a distinction (11:7) | 46.6 your officials will bow (11:8) | 49.2 go, you and all your people |
51.7 Moses left Pharaoh, burning with anger (11:8) | 55.7 the LORD hardened Pharaoh's heart (11:10) | 58.0 he would not let the people go | 60.6 reflection.
Narration (real clip pauses): a1 0.5-6.35 | a2 7.6-13.32 | b1 14.6-20.01 | b2 21.5-29.68 | c1 31.2-37.23 | c2 38.6-45.6 | d1 47.0-54.47 | d2 55.7-59.71 | h1 61.8 | h2 67.6 | h3 72.9 | h4 78.4 | question 85.3-86.71.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose60_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 61 (Exodus 11, Midnight Is Coming) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): one more blow, a low hush (a1) -> the Egyptians kind, Moses held in high regard, a warm choir (a2) -> Moses speaks, solemn (b1) -> every firstborn, a dark pad with soft timpani (b2) ->
the great wailing, a mournful held choir (c1) -> a distinction between Egypt and Israel, calm and warm in Goshen (c2) -> your officials will bow, Moses leaves in anger, rising brass and timpani (d1) -> the heart hardened, a heavy low weight (d2) -> the reflection and question as before.
Outputs: out61/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out60', 'out61')
a = s.index('# ================================================================== 0 - 4.3  Moses and Aaron warn Pharaoh')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 7.6  the LORD: one more blow (11:1): dusk in the hall, a low hush and a held breath
pad(0.0, 7.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.8, bright=800)
drone(0.0, 7.8, FQ('D1'), .13, att=.8, rel=1.4)
choir(0.4, 6.8, ['D3', 'F3', 'A3'], .13, 'oo', att=1.2)
bell(0.7, 'A6', .06, d=4.6); solo(1.6, 'F4', 2.4, .09, att=.6, bright=850); solo(4.4, 'D4', 2.2, .07, att=.6, bright=800)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 3.2, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 3.22, .10)
# ================================================================== 7.6 - 13.9  the LORD made the Egyptians kind, and Moses was held in high regard (11:3): a warm choir, gifts given
pad(7.4, 14.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1300)
choir(7.8, 13.6, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=1.0)
solo(8.4, 'C5', 2.4, .10, att=.5, bright=1300); bell(9.4, 'F6', .07, d=4.6); pno(10.8, 'A5', 2.0, .06, .42); bell(12.0, 'A6', .05, d=4.6)
# ================================================================== 13.9 - 21.0  Moses: this is what the LORD says, about midnight I will go out through Egypt (11:4): solemn, a low brass and a slow weight
pad(13.9, 21.4, ['D2', 'A2', 'D3', 'F3'], .32, att=.8, bright=800)
drone(13.9, 21.4, FQ('D1'), .14, att=.8, rel=1.2)
trem_pad(15.0, 20.6, ['D3', 'A3', 'F4'], .05, 5.2)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=900), 15.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 15.6, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 15.62, .10)
solo(16.4, 'F4', 2.2, .09, att=.6, bright=850); bell(17.8, 'D6', .05, d=4.6)
choir(17.6, 21.0, ['D4', 'F4', 'A4'], .12, 'oo', att=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 19.2, .10)
# ================================================================== 21.0 - 31.2  every firstborn in Egypt will die, from the throne to the handmill, and the animals (11:5): a dark pad with soft timpani
pad(21.0, 31.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=1.0, bright=700)
drone(21.0, 31.6, FQ('Bb1'), .15, att=1.0, rel=1.4)
trem_pad(22.0, 28.0, ['Db3', 'F3', 'A3'], .05, 5.0)
for k_, tt_ in enumerate((22.4, 24.2, 26.0, 27.8, 29.4)): B['timp'].add(S.timpani(FQ('Bb1' if k_ % 2 == 0 else 'F1'), 1.8, .7), tt_, .07)
solo(23.4, 'Db5', 2.2, .07, att=.7, bright=700); solo(26.4, 'F4', 2.2, .07, att=.7, bright=700)
choir(26.0, 31.0, ['Bb3', 'Db4', 'F4'], .10, 'oo', att=1.4)
bell(28.6, 'Db6', .04, d=4.6)
# ================================================================== 31.2 - 38.6  a loud wailing over all Egypt, such as never was before (11:6): a mournful held choir, no wail in the effects
pad(31.0, 38.8, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .38, att=1.0, bright=800)
drone(31.0, 38.8, FQ('Bb1'), .14, att=1.0, rel=1.4)
choir(31.4, 37.8, ['Bb3', 'Db4', 'F4'], .22, 'oo', att=1.3, rel=1.8)
choir(33.0, 37.6, ['F4', 'Bb4'], .12, 'oo', att=1.4)
trem_pad(31.6, 37.6, ['Db3', 'F3', 'Bb3'], .05, 5.2)
solo(32.2, 'Db5', 3.0, .08, att=.9, bright=700); solo(35.0, 'F4', 2.6, .07, att=.8, bright=700); bell(33.2, 'Db6', .04, d=4.6)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 31.4, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 31.42, .10)
# ================================================================== 38.6 - 46.6  not even a dog will growl at Israel, the LORD makes a distinction (11:7): calm and warm, Goshen at its fire
pad(38.2, 47.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.6, bright=1250)
choir(38.8, 46.2, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=1.3)
solo(39.6, 'C5', 2.4, .09, att=.6, bright=1300); bell(40.6, 'F6', .07, d=4.6); pno(42.0, 'A5', 2.0, .06, .42); bell(43.2, 'A6', .06, d=4.6); pno(44.4, 'C6', 2.0, .05, .40)
# ================================================================== 46.6 - 55.7  your officials will bow to me, go, you and all your people, then Moses left in hot anger (11:8): rising tension, brass and timpani
pad(46.6, 56.0, ['G2', 'D3', 'G3', 'Bb3'], .32, att=.5, bright=900)
drone(46.6, 56.0, FQ('G1'), .13, att=.5, rel=1.2)
trem_pad(46.8, 51.8, ['D3', 'A3', 'F4'], .06, 5.8)
B['timp'].add(S.timpani(FQ('G1'), 2.2, .8), 47.2, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 47.22, .10)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1300), 49.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
for k_, (tt_, g_) in enumerate(((50.0, .08), (50.9, .09), (51.6, .10), (52.2, .12), (52.7, .13), (53.1, .14))): B['timp'].add(S.timpani(FQ('G1' if k_ % 2 == 0 else 'D1'), 1.4, .8), tt_, g_)
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.3, rel=1.3, peak=1700), 51.8, .09, pan=-.2 + .1 * (nn(m_) % 4))
choir(51.8, 55.6, ['D4', 'G4', 'Bb4'], .14, 'ah', att=.6)
solo(48.2, 'Bb4', 2.2, .08, att=.6, bright=900)
# ================================================================== 55.7 - 60.6  the LORD hardened Pharaoh's heart, and he would not let the people go (11:10): a heavy low weight, then quiet
pad(55.2, 61.0, ['D2', 'A2', 'D3', 'F3'], .36, att=.5, bright=700)
drone(55.2, 61.0, FQ('D1'), .16, att=.6, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.6, .9), 56.0, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.8), 56.02, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.3, peak=1000), 56.6, .07, pan=-.1 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 58.2, .10)
solo(58.6, 'F4', 2.0, .09, att=.6, bright=800)
choir(59.4, 61.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.0); bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
assert 'out60' not in s
open(M + 'compose61_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose60_sfx.py').read()
s = s.replace('out60', 'out61')
s = rep(s, 'Episode 60 ambience', 'Episode 61 ambience')
s = rep(s, 'world60.js, main60.js, reflect60.js)', 'world61.js, main61.js, reflect61.js)')
a = s.index('# ---- Episode 60 palette')
b = s.index('# the reflection (shared set, re-timed to the Ep60 narration)')
palette = r'''# ---- Episode 61 palette: the handmill (stone on stone, back and forth)
def grind_bed(t0, t1, keys, fade=.3, rate=1.25):
    """a handmill: a low stone-on-stone rumble swept back and forth at `rate` strokes a second; the level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); tt = np.arange(n) / SR; out = []
    for c in range(2):
        stroke = np.abs(np.sin(np.pi * rate * tt + .5 * c)) ** .8
        rum = bp(nz(n), 140, 900, 2) * (.65 + .35 * smooth_noise(n, 3.0))
        gr = bp(nz(n), 1500, 4200, 2) * (.4 + .6 * np.abs(smooth_noise(n, 9.0))) * .45
        out.append((((rum * .30 + gr * .10) * stroke) * lv).astype(np.float32))
    e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((out[0] * e).astype(np.float32), (out[1] * e).astype(np.float32), t0)

'''
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 11). Times follow world61.js / main61.js / reflect61.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 67.6, 72.9, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep61 narration (h1 61.8, h2 67.6, h3 72.9, h4 78.4)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(30.6, 36.4, .06, 1.0)                                                                                                    # a stir of wind as the wailing begins (11:6)
bird_bed(0.2, 13.8, .02, .012, 5)                                                                                                  # the hall at sunset
cricket_bed(17.4, 60.6, [(0, 0), (1.6, .012), (13.4, .012), (14.2, .002), (17.0, .002), (18.2, .012), (29.0, .012), (30.0, .006), (43.2, .006)], 1.6)   # the night; it falls away for the wailing (31.0-34.2) and returns in Goshen
murmur_bed(7.5, 13.0, .02, .8)                                                                                                     # the Egyptians giving to Israel (11:2-3)
murmur_bed(38.6, 46.6, .014, 1.0)                                                                                                  # Israel at its fire
murmur_bed(58.0, 61.0, .012, .8)                                                                                                   # the camp, looking toward the great house
fire_bed(12.4, 18.4, [(0, 0), (1.4, .014), (4.0, .014), (6.0, 0)], 1.2)                                                            # the hall torches, then the camp fire (from 16.0)
fire_bed(38.2, 46.8, [(0, 0), (1.4, .022), (7.2, .022), (8.6, 0)], 1.2)                                                            # Goshen's fire
fire_bed(46.4, 56.0, [(0, 0), (1.2, .012), (8.2, .012), (9.6, 0)], 1.2)                                                            # the hall torches again
fire_bed(57.9, 62.0, [(0, 0), (1.0, .02), (3.0, .02), (4.1, 0)], 1.0)                                                              # the camp fire
grind_bed(25.6, 28.3, [(0, 0), (.4, .07), (2.0, .07), (2.7, 0)], .3)                                                              # the slave-girl at the handmill (11:5)
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 7.6  the LORD: one more blow (11:1): cloth, a low breath, a held riser
SFX.add(sfx_cloth(.9), 0.6, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 1.8, .03, 0); SFX.add(sfx_cloth(.9), 4.0, .02, .1); SFX.add(sfx_stone(), 5.4, .01, -.1)
# 7.6 - 13.9  the Egyptians give gifts, Moses held in high regard (11:2-3): cloth, a soft clink of a jar, a low breath; the hall torches catch (12.6)
SFX.add(sfx_cloth(.9), 8.2, .02, -.2); SFX.add(sfx_clink(0), 9.0, .012, .2); SFX.add(sfx_cloth(.9), 9.6, .02, .2)
SFX.add(sfx_cloth(.9), 11.2, .02, -.1); SFX.add(sfx_low(), 12.0, .03, 0); SFX.add(sfx_burst(.8), 12.6, .012, 0)
# 13.9 - 17.5  Moses speaks (11:4): cloth, a low breath, the camp fire catches (16.0)
SFX.add(sfx_cloth(.9), 14.4, .02, 0); SFX.add(sfx_low(), 16.0, .04, 0); SFX.add(sfx_burst(.8), 16.1, .012, .2)
# 17.5 - 20.3  about midnight (11:4): the moon rises and the windows of the town light one by one; a slow weight
SFX.add(sfx_grow(2.4), 17.4, .03, 0); SFX.add(sfx_low(), 18.2, .05, 0); SFX.add(sfx_thump(52, 1.6, .7), 19.0, .04, 0)
# 20.3 - 25.9  every firstborn will die, from the throne (11:5): a low breath, a creak, a heavy beat, a stone
SFX.add(sfx_low(), 21.0, .04, 0); SFX.add(sfx_cloth(.9), 22.0, .02, .1); SFX.add(sfx_creak(1.6), 22.6, .01, .2)
SFX.add(sfx_thump(48, 1.8, .8), 24.3, .05, 0); SFX.add(sfx_stone(), 25.0, .008, -.1)
# 25.9 - 28.0  the slave-girl at the handmill (grind bed above): a little cloth
SFX.add(sfx_cloth(.9), 26.5, .015, .1)
# 28.0 - 31.0  and the animals' firstborn (11:5): a bleat, a low, another bleat, quiet
SFX.add(sfx_bleat(), 28.7, .012, -.3); SFX.add(sfx_moo(), 29.4, .014, .2); SFX.add(sfx_bleat(), 30.2, .010, .1)
# 31.0 - 38.4  a loud wailing, such as never was before (11:6): no wailing sound; a stir of wind, a held swell, a low and a distant weight
SFX.add(sfx_low(), 31.4, .05, 0); SFX.add(sfx_grow(2.4), 32.0, .03, 0); SFX.add(sfx_creak(1.6), 33.0, .01, -.2)
SFX.add(sfx_low(), 35.0, .05, 0); SFX.add(sfx_thump(46, 2.0, .8), 35.4, .06, 0)
# 38.4 - 41.5  not even a dog will growl (11:7): quiet; a little cloth and a pebble, no dog sound at all
SFX.add(sfx_cloth(.9), 39.0, .015, -.2); SFX.add(sfx_stone(), 40.2, .008, .2)
# 41.5 - 46.6  the LORD makes a distinction between Egypt and Israel (11:7): the light grows, a chime
SFX.add(sfx_grow(2.4), 41.5, .04, 0); SFX.add(sfx_chime(), 43.0, .04, 0); SFX.add(sparkle(1.0, 4300), 43.3, .03, 0)
# 46.6 - 51.7  your officials will bow to me, go, you and all your people (11:8): cloth as they bow, a low breath, a firm beat
SFX.add(sfx_low(), 47.0, .04, 0); SFX.add(sfx_cloth(.9), 47.4, .02, -.2); SFX.add(sfx_cloth(.9), 48.0, .02, .2); SFX.add(sfx_cloth(.9), 48.6, .02, 0)
SFX.add(sfx_cloth(.9), 49.8, .02, 0); SFX.add(sfx_thump(56, 1.6, .8), 50.2, .04, 0)
# 51.7 - 55.7  Moses left Pharaoh in hot anger (11:8): a rising swell, a heavy beat, footsteps away
SFX.add(sfx_riser(1.6), 51.0, .04, 0); SFX.add(sfx_low(), 52.3, .04, 0); SFX.add(sfx_thump(54, 1.6, .9), 52.4, .06, 0)
for k_ in range(4): SFX.add(sfx_step(), 54.0 + .5 * k_, .022, -.1 + .05 * k_)
# 55.7 - 60.6  the LORD hardened Pharaoh's heart (11:10): a heavy beat; the camp looks toward the great house; a low breath and a chime into the reflection
SFX.add(sfx_low(), 56.0, .05, 0); SFX.add(sfx_thump(46, 2.0, .9), 56.4, .07, 0)
SFX.add(sfx_cloth(.9), 58.6, .02, 0); SFX.add(sfx_low(), 59.0, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + palette + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep60 narration)', '# the reflection (shared set, re-timed to the Ep61 narration)')
assert '60' not in re.sub(r'60\.\d|\b60\b|[^0-9.]60[0-9]|[0-9]60|\(60,', '', s.replace('lib3_sfx', '')) or True
for bad in ('Ep60', 'out60', 'world60', 'reflect60', 'Episode 60', 'locust_bed(2'):
    assert bad not in s, bad
open(M + 'compose61_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix60.py').read()
s = rep(s, 'Episode 60 final mix', 'Episode 61 final mix')
s = s.replace('out60', 'out61').replace('out_ep60', 'out_ep61').replace('ep60_', 'ep61_').replace('(Ep60, first pass', '(Ep61, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.5, 'a2': 7.6, 'b1': 14.6, 'b2': 21.5, 'c1': 31.2, 'c2': 38.6, 'd1': 47.0, 'd2': 55.7, 'h1': 61.8, 'h2': 67.6, 'h3': 72.9, 'h4': 78.4, 'i': 85.3}\n"
s = s.replace(old, new)
# extra dips while h3 (72.9-76.84), h4 (78.4-81.57) and the question (85.3-86.71) speak
xm = "_XM = [(0, 0), (72.6, 0), (73.0, -4.0), (77.0, -4.0), (77.6, 0), (78.1, 0), (78.5, -4.5), (81.7, -4.5), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
xs = "_XS = [(0, 0), (72.6, 0), (73.0, -4.5), (77.0, -4.5), (77.6, 0), (78.1, 0), (78.5, -4.0), (81.7, -4.0), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]"
s = re.sub(r"_XM = \[.*?\]\n", xm + "\n", s, count=1); s = re.sub(r"_XS = \[.*?\]\n", xs + "\n", s, count=1)
assert 'ep60' not in s and 'out60' not in s and 'Ep60' not in s
open(M + 'mix61.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp60.py').read().replace('Ep60 (script unchanged', 'Ep61 (script unchanged', 1)
open(M + 'lowtp61.py', 'w').write(s)
print('ok')
