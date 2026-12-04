"""Derive the Episode 66 audio scripts from Episode 65's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose66_music.py, compose66_sfx.py, mix66.py and lowtp66.py.  Run from anywhere:  python3 mk_audio66.py
Timeline (g11/src/world66.js, cams66.py): 0 the wilderness of Sin (16:1) | 5.2 the grumbling and the empty pots (16:2-3) | 12.2 the LORD promises bread from heaven (16:4) | 19.8 evening, the quail (16:13) |
24.3 the dew (16:13) | 28.4 fine flakes like frost (16:14) | 30.6 "what is it?" (16:15) | 32.7 "it is the bread the LORD has given you" (16:15) | 37.4 gather what each needs (16:16-18) |
41.0 kept till morning, it bred worms and stank (16:19-20) | 44.4 the sixth day, twice as much (16:22) | 48.0 the seventh day, nothing found (16:27) | 51.6 called it manna (16:31) |
55.0 a jar kept for the generations (16:33-34) | 57.7 forty years (16:35) | 60.6 reflection.
Narration (placed starts): a1 0.4 | a2 6.4 | b1 13.0 | b2 21.0 | c1 26.8 | c2 37.4 | d1 45.6 | d2 53.4 | h1 61.8 | h2 67.4 | h3 72.2 | h4 78.3 | question 85.3.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose65_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 66 (Exodus 16, Bread from Heaven) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the dry D-minor wilderness of Sin, a Bb-minor lament over the empty pots, a rising F-major promise of bread from heaven, a fluttering evening for the quail,
a shimmering dawn for the dew and the flakes, a warm F-major lift for "the bread the LORD has given you", gentle piano for the gathering, a dissonant E/F pad for the spoiled manna, warm for the sixth day,
hollow fifths for the empty seventh-day field, sweet bells for the manna, a solemn Bb for the jar, and a calm resolve for the forty years -> the reflection and question as before.
Outputs: out66/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out65', 'out66')
a = s.index('# ================================================================== 0 - 3.9  the sea after the crossing')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 5.2  the wilderness of Sin (16:1): dry D minor, a low drone, one lone string
pad(0.0, 5.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(0.0, 6.0, FQ('D1'), .13, att=.9, rel=1.4)
solo(0.9, 'F4', 2.6, .08, att=.7, bright=800); trem_pad(1.6, 5.4, ['F3', 'A3', 'D4'], .045, 5.4); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.4, .07)
# ================================================================== 5.2 - 12.2  the people grumble; if only we had died in Egypt, the pots of meat (16:2-3): a Bb-minor lament
pad(5.2, 12.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.7, bright=700)
drone(5.2, 12.8, FQ('Bb1'), .14, att=.7, rel=1.2)
trem_pad(5.6, 12.2, ['Db3', 'F3', 'Bb3'], .06, 5.8)
solo(6.0, 'Db5', 2.4, .08, att=.5, bright=700); solo(8.2, 'C5', 2.4, .07, att=.5, bright=700); solo(10.4, 'Bb4', 2.2, .07, att=.5, bright=700)
for tt_ in (6.0, 7.2, 8.4, 9.6, 10.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 12.2 - 19.8  the LORD: I will rain bread from heaven for you (16:4): a hush, then a rising F major
pad(12.2, 16.4, ['F2', 'C3', 'F3', 'Bb3'], .26, att=1.4, bright=900)
drone(12.2, 20.4, FQ('F1'), .11, att=1.2, rel=1.2)
choir(12.6, 15.8, ['F3', 'Bb3', 'C4'], .11, 'oo', att=1.4)
bell(13.4, 'F6', .05, d=4.6); solo(13.8, 'C5', 2.6, .08, att=.5, bright=1000)
pad(15.6, 20.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.8, bright=1700)
choir(15.8, 20.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.8)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.4, peak=1500), 16.0, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 16.0, .07); bell(16.2, 'A6', .06, d=4.6); bell(17.6, 'C7', .05, d=4.6)
pno(18.0, 'C6', 2.4, .05, .42); pno(19.0, 'A5', 2.4, .05, .40)
# ================================================================== 19.8 - 24.3  in the evening quail came up and covered the camp (16:13): a fluttering piano figure, Bb then C
pad(19.8, 22.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .24, att=.6, bright=1500)
pad(22.4, 24.9, ['C2', 'G2', 'C3', 'E3', 'G3'], .24, att=.5, bright=1600)
drone(19.8, 24.8, FQ('Bb1'), .10, att=.6, rel=1.2)
arp(19.8, 22.4, 34, 4, .09, .55); arp(22.4, 24.4, 36, 4, .09, .60)
trem_pad(20.0, 24.2, ['D4', 'F4', 'Bb4'], .04, 8.0)
solo(20.4, 'D5', 2.0, .07, att=.4, bright=1700); solo(22.6, 'E5', 2.0, .07, att=.4, bright=1700); bell(21.2, 'D6', .05, d=4.6); bell(23.0, 'G6', .05, d=4.6)
# ================================================================== 24.3 - 28.4  in the morning there was a layer of dew round the camp (16:13): a shimmering dawn, bells, a high pad
pad(24.3, 28.8, ['F2', 'C3', 'A3', 'E4'], .24, att=1.2, bright=1500)
drone(24.3, 28.8, FQ('F1'), .10, att=1.2, rel=1.2)
choir(24.8, 28.4, ['A3', 'C4', 'F4'], .10, 'oo', att=1.4)
bell(24.8, 'A6', .07, d=4.6); bell(25.8, 'C7', .06, d=4.6); bell(26.8, 'F6', .06, d=4.6); bell(27.6, 'A6', .05, d=4.6); solo(25.2, 'C5', 2.6, .08, att=.7, bright=1400)
# ================================================================== 28.4 - 30.6  when the dew lifted, fine flakes like frost on the ground (16:14)
pad(28.4, 31.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=.9, bright=1500)
bell(28.8, 'D6', .06, d=4.6); bell(29.6, 'F6', .05, d=4.6); bell(30.2, 'A6', .05, d=4.6)
pno(29.0, 'F5', 2.4, .05, .40); pno(29.8, 'D5', 2.4, .05, .40); pno(30.4, 'C5', 2.4, .05, .40)
# ================================================================== 30.6 - 32.7  "what is it?" (16:15): a suspended chord, a questioning lone string
pad(30.6, 33.2, ['F2', 'C3', 'G3', 'Bb3'], .26, att=.6, bright=1100)
drone(30.6, 33.2, FQ('F1'), .10, att=.6, rel=1.0)
solo(30.8, 'G4', 2.2, .08, att=.5, bright=1100); solo(31.8, 'Bb4', 2.0, .07, att=.5, bright=1100); bell(32.2, 'C6', .05, d=4.6)
# ================================================================== 32.7 - 37.4  Moses: it is the bread the LORD has given you to eat (16:15): a warm F-major lift
pad(32.7, 37.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1900)
drone(32.7, 38.0, FQ('F1'), .14, att=.5, rel=1.2)
choir(32.8, 37.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1800), 33.0, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 33.0, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 33.02, .08)
bell(33.2, 'F6', .07, d=4.6); bell(34.4, 'A6', .06, d=4.6); bell(35.6, 'C7', .06, d=4.6); arp(34.0, 37.4, 41, 4, .08, .55)
# ================================================================== 37.4 - 41.0  gather as much as each needs (16:16-18): a gentle piano figure in Bb, a soft choir
pad(37.4, 41.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.9, bright=1400)
drone(37.4, 41.6, FQ('Bb1'), .11, att=.9, rel=1.2)
arp(37.6, 41.0, 34, 4, .08, .50); choir(38.0, 41.0, ['D4', 'F4', 'Bb4'], .10, 'oo', att=1.0); solo(38.2, 'D5', 2.4, .07, att=.6, bright=1300)
# ================================================================== 41.0 - 44.4  some kept it till morning: it bred worms and stank (16:19-20): a dissonant E/F pad, a heavy beat
pad(41.0, 44.8, ['E2', 'B2', 'E3', 'F3'], .30, att=.5, bright=800)
drone(41.0, 44.8, FQ('E1'), .13, att=.5, rel=1.0)
trem_pad(41.4, 44.4, ['F3', 'Bb3', 'E4'], .06, 6.2)
solo(41.6, 'F5', 2.2, .07, att=.5, bright=850); B['timp'].add(S.timpani(FQ('E1'), 2.2, .8), 41.2, .08); B['sub'].add(S.sub_boom(FQ('E1'), 2.2), 41.22, .06)
for tt_ in (42.6, 43.4): B['timp'].add(S.timpani(FQ('E1'), 1.4, .8), tt_, .06)
# ================================================================== 44.4 - 48.0  on the sixth day they gathered twice as much (16:22): warm F major, a soft piano
pad(44.4, 48.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.8, bright=1500)
drone(44.4, 48.6, FQ('F1'), .12, att=.8, rel=1.2)
choir(44.8, 48.0, ['A3', 'C4', 'F4'], .12, 'oo', att=1.2)
arp(45.0, 48.0, 41, 4, .08, .50); bell(45.4, 'A6', .05, d=4.6); bell(46.6, 'C7', .05, d=4.6); bell(47.4, 'F6', .05, d=4.6)
# ================================================================== 48.0 - 51.6  on the seventh day some went out to gather and found none (16:27): hollow fifths, a lone string
pad(48.0, 52.0, ['D2', 'A2', 'D3'], .24, att=1.0, bright=700)
drone(48.0, 52.2, FQ('D1'), .11, att=1.0, rel=1.2)
solo(48.6, 'A4', 2.6, .08, att=.7, bright=800); solo(50.4, 'F4', 2.4, .07, att=.7, bright=800); trem_pad(49.0, 51.6, ['A3', 'D4'], .04, 5.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 48.2, .06)
# ================================================================== 51.6 - 55.0  the house of Israel called it manna (16:31): sweet and warm, bells and a choir
pad(51.6, 55.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1700)
drone(51.6, 55.6, FQ('F1'), .12, att=.6, rel=1.2)
choir(51.8, 55.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.4, att=.8, rel=1.4, peak=1500), 52.0, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 52.0, .06); bell(52.2, 'F6', .06, d=4.6); bell(53.2, 'A6', .05, d=4.6); bell(54.2, 'C7', .05, d=4.6)
pno(52.6, 'C6', 2.4, .06, .42); pno(53.6, 'A5', 2.4, .05, .40); pno(54.4, 'F5', 2.4, .05, .40)
# ================================================================== 55.0 - 57.7  a jar of manna kept before the LORD for the generations (16:33-34): solemn Bb, a soft low brass, a timpani as the jar is set down
pad(55.0, 58.1, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.8, bright=1200)
drone(55.0, 58.2, FQ('Bb1'), .11, att=.8, rel=1.2)
choir(55.2, 57.8, ['D4', 'F4', 'Bb4'], .11, 'oo', att=1.0)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 2.6, att=.9, rel=1.2, peak=1300), 55.6, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 56.3, .07); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 56.32, .05); bell(56.4, 'D6', .06, d=4.6)
# ================================================================== 57.7 - 60.6  the Israelites ate manna for forty years (16:35): a calm resolve, a soft marching pulse, into the reflection
pad(57.9, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1300)
drone(57.9, 61.0, FQ('F1'), .10, att=1.0, rel=1.2)
choir(58.0, 60.6, ['F4', 'A4', 'C5'], .12, 'ah', att=1.0)
solo(58.2, 'C5', 2.4, .08, att=.7, bright=1300); pno(58.6, 'F5', 2.2, .05, .42); bell(59.0, 'A6', .06, d=4.6); bell(60.0, 'C7', .06, d=4.4)
for tt_ in (58.0, 58.8, 59.6): B['timp'].add(S.timpani(FQ('F1'), 1.4, .8), tt_, .04)

'''
s = s[:a] + story + s[b:]
for bad in ('out65', 'Episode 65', 'Exodus 15'):
    assert bad not in s, bad
open(M + 'compose66_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose65_sfx.py').read()
s = s.replace('out65', 'out66')
s = rep(s, 'Episode 65 ambience', 'Episode 66 ambience')
s = rep(s, 'world65.js, main65.js, reflect65.js)', 'world66.js, main66.js, reflect66.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 16). Times follow world66.js / main66.js / reflect66.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 67.4, 72.2, 78.3, 85.3, 90.0]))   # shared reflection timings -> Ep66 narration (h1 61.8, h2 67.4, h3 72.2, h4 78.3)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 41.0, .05, 2.0)                                                                                                     # the dry wind of the wilderness of Sin
wind_bed(44.0, 61.0, .035, 2.0)                                                                                                   # the same wind over the quiet camp
bird_bed(24.3, 41.0, .05, .03, 7)                                                                                                  # morning birds
cricket_bed(19.8, 24.4, [(0, 0), (1.0, .03), (3.0, .03), (4.6, 0)], 1.2)                                                         # the evening crickets
murmur_bed(2.6, 12.2, .05, .6)                                                                                                     # the people grumble (16:2-3)
murmur_bed(12.2, 19.8, .012, .8)                                                                                                   # a hush while the LORD speaks
murmur_bed(19.8, 24.3, .02, .8)                                                                                                    # the evening
murmur_bed(24.3, 32.7, .012, .8)                                                                                                   # the morning
murmur_bed(32.7, 41.0, .02, .8)                                                                                                    # the gathering
murmur_bed(41.0, 44.4, .03, .6)                                                                                                    # unrest over the spoiled manna
murmur_bed(44.4, 55.0, .016, .9)                                                                                                   # the camp
murmur_bed(55.0, 60.6, .012, .9)
light_hum(12.9, 20.0, [(0, 0), (1.0, .05), (6.0, .05), (7.1, 0)], 1.0)                                                           # the glory of the LORD (16:7, 16:10)
flies_bed(41.0, 48.0, [(0, 0), (1.0, .04), (5.5, .04), (7.0, 0)], 1.0)                                                           # the spoiled basket
light_hum(51.4, 56.4, [(0, 0), (1.0, .03), (4.0, .03), (5.0, 0)], 1.0)                                                           # the manna, a faint light
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 5.2  the wilderness of Sin (16:1): cloth, a low breath, a long column of steps, a held riser
SFX.add(sfx_cloth(.9), 0.8, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 2.4, .03, 0)
for k_ in range(10): SFX.add(sfx_step(), 1.2 + .45 * k_, .010, -.3 + .06 * k_)
SFX.add(sfx_cloth(.9), 3.2, .02, .1); SFX.add(sfx_baby_cry(.5, 470), 4.0, .012, -.2); SFX.add(sfx_bleat(), 4.6, .008, .2)
# 5.2 - 12.2  the people grumble; the empty pots (16:2-3): cloth, a heartbeat, a low breath, a clink of clay
SFX.add(sfx_cloth(.9), 5.8, .02, 0); SFX.add(sfx_heartbeat(3.0), 8.4, .016, 0); SFX.add(sfx_low(), 9.0, .03, 0); SFX.add(sfx_clink(0), 9.6, .010, .2); SFX.add(sfx_breath(1.4), 10.0, .014, -.2)
# 12.2 - 19.8  the LORD promises bread from heaven (16:4): a swell, a chime, a sparkle, a low breath
SFX.add(sfx_grow(2.8), 12.9, .05, 0); SFX.add(sfx_chime(), 13.2, .04, 0); SFX.add(sparkle(1.0, 13), 13.9, .08, 0); SFX.add(sfx_low(), 15.2, .03, 0); SFX.add(sfx_chime(), 16.0, .04, 0); SFX.add(sfx_grow(2.4), 17.2, .04, 0)
# 19.8 - 24.3  the quail come up from the sea and cover the camp (16:13): wings in flights, soft coos, a rustle of cloth
SFX.add(sfx_riser(1.2), 19.5, .03, 0)
for k_ in range(14): SFX.add(sfx_flutter(1.2, 8.0 + k_ % 5), 19.9 + .31 * k_, .014, ((k_ * 5) % 9 - 4) / 6.0)
for t_ in (21.4, 22.2, 23.0): SFX.add(sfx_coo(), t_, .010, (t_ - 22.2) / 2.0)
SFX.add(sfx_cloth(.9), 22.0, .015, 0)
# 24.3 - 28.4  the dew (16:13): a sparkle, a low breath, a chime, a swell
SFX.add(sparkle(1.0, 24), 24.5, .08, 0); SFX.add(sfx_low(), 25.0, .02, 0); SFX.add(sfx_chime(), 26.0, .03, 0); SFX.add(sfx_grow(2.4), 26.2, .03, 0); SFX.add(sparkle(1.0, 27), 27.0, .06, 0)
# 28.4 - 30.6  fine flakes like frost (16:14): a light patter, cloth, a breath
seed_patter(28.6, 30.0, .014, 12); SFX.add(sfx_cloth(.9), 29.4, .015, 0); SFX.add(sfx_breath(1.2), 29.9, .012, .1)
# 30.6 - 32.7  "what is it?" (16:15): a low breath, cloth, a murmur of breath, a few steps
SFX.add(sfx_low(), 30.8, .03, 0); SFX.add(sfx_cloth(.9), 31.2, .015, -.1); SFX.add(sfx_breath(1.2), 31.8, .014, .2)
for k_ in range(4): SFX.add(sfx_step(), 31.0 + .5 * k_, .010, -.2 + .12 * k_)
# 32.7 - 37.4  "it is the bread the LORD has given you" (16:15): a swell, a chime, a sparkle, cloth
SFX.add(sfx_grow(2.8), 33.0, .05, 0); SFX.add(sfx_chime(), 33.2, .05, 0); SFX.add(sparkle(1.0, 33), 33.6, .10, 0); SFX.add(sfx_cloth(.9), 35.0, .015, 0)
# 37.4 - 41.0  gather what each needs (16:16-18): kneeling cloth, baskets and clay
for k_ in range(8): SFX.add(sfx_cloth(.6), 37.8 + .4 * k_, .008, -.4 + .11 * k_)
for k_ in range(5): SFX.add(sfx_clink(k_ % 3), 38.4 + .55 * k_, .008, -.3 + .15 * k_)
# 41.0 - 44.4  it bred worms and stank (16:20): a riser, a slither, a heavy beat for Moses' anger, a low breath
SFX.add(sfx_riser(1.0), 41.0, .03, 0); SFX.add(sfx_slither(1.3, .7), 41.8, .02, .1); SFX.add(sfx_low(), 42.0, .04, 0); SFX.add(sfx_thump(52, 1.4, .8), 42.6, .04, 0); SFX.add(sfx_breath(1.2), 43.4, .014, -.1)
# 44.4 - 48.0  the sixth day, twice as much (16:22): steps and baskets
for k_ in range(10): SFX.add(sfx_step(), 44.2 + .35 * k_, .010, -.3 + .06 * k_)
for k_ in range(4): SFX.add(sfx_clink(k_ % 3), 45.4 + .6 * k_, .008, -.2 + .12 * k_)
SFX.add(sfx_cloth(.9), 46.4, .015, 0)
# 48.0 - 51.6  the seventh day, nothing found (16:27): a low breath, the steps of the three, a sigh
SFX.add(sfx_low(), 48.6, .04, 0)
for k_ in range(6): SFX.add(sfx_step(), 49.0 + .6 * k_, .010, .1 - .06 * k_)
SFX.add(sfx_breath(1.4), 50.4, .014, 0); SFX.add(sfx_cloth(.9), 51.0, .015, .1)
# 51.6 - 55.0  the manna (16:31): a swell, a chime, a sparkle, a low breath
SFX.add(sfx_grow(2.6), 51.8, .05, 0); SFX.add(sfx_chime(), 52.4, .05, 0); SFX.add(sparkle(1.0, 52), 52.6, .10, 0); SFX.add(sfx_low(), 53.0, .03, 0); SFX.add(sfx_chime(), 54.0, .03, 0)
# 55.0 - 57.7  the jar of manna kept for the generations (16:33-34): cloth, the jar set down on the stone, a chime
SFX.add(sfx_cloth(.9), 55.6, .02, 0); SFX.add(sfx_stone(), 56.3, .05, 0); SFX.add(sfx_chime(), 56.6, .04, 0)
# 57.7 - 60.6  forty years (16:35): the column sets out, a low breath, a chime into the reflection
for k_ in range(7): SFX.add(sfx_step(), 57.9 + .42 * k_, .010, .3 - .08 * k_)
SFX.add(sfx_cloth(.9), 58.8, .02, 0); SFX.add(sfx_low(), 59.4, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep65 narration)', '# the reflection (shared set, re-timed to the Ep66 narration)')
s = rep(s, '# ---- Episode 65 palette: a tambourine', '# ---- the earlier palette (kept for the shared helpers): a tambourine')
for bad in ('Ep65', 'out65', 'world65', 'reflect65', 'Episode 65'):
    assert bad not in s, bad
open(M + 'compose66_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix65.py').read()
s = rep(s, 'Episode 65 final mix', 'Episode 66 final mix')
s = s.replace('out65', 'out66').replace('out_ep65', 'out_ep66').replace('ep65_', 'ep66_').replace('(Ep65, first pass', '(Ep66, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.4, 'a2': 6.4, 'b1': 13.0, 'b2': 21.0, 'c1': 26.8, 'c2': 37.4, 'd1': 45.6, 'd2': 53.4, 'h1': 61.8, 'h2': 67.4, 'h3': 72.2, 'h4': 78.3, 'i': 85.3}\n"
s = s.replace(old, new)
assert 'ep65' not in s and 'out65' not in s and 'Ep65' not in s, [m for m in ('ep65', 'out65', 'Ep65') if m in s]
open(M + 'mix66.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp65.py').read().replace('Ep65 (script unchanged', 'Ep66 (script unchanged', 1)
assert 'out65' not in s and 'ep65' not in s, 'lowtp65 has Ep65-specific paths'
open(M + 'lowtp66.py', 'w').write(s)
print('ok')
