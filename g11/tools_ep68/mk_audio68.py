"""Derive the Episode 68 audio scripts from Episode 67's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose68_music.py, compose68_sfx.py, mix68.py and lowtp68.py.  Run from anywhere:  python3 mk_audio68.py
Timeline (g11/src/world68.js, cams68.py, acts68.js): 0 Jethro on the hill hears what God had done (18:1) | 4.1 all that God had done for Israel | 6.85 he comes down with Moses' wife and sons (18:5-6) |
11.3 Moses bows and kisses him (18:7) | 14.2 Moses tells him all (18:8) | 17.45 Jethro rejoices: the LORD is greater than all gods (18:9-11) | 22.36 the burnt offering (18:12) | 24.6 Aaron and the elders eat before God (18:12) |
27.35 next day Moses judges from morning (18:13) | 29.6 until evening | 31.22 Jethro asks: why do you sit alone? (18:14) | 34.45 Moses answers (18:15-16) | 39.0 this is not wise; too heavy for you alone (18:17-18) |
43.9 teach them; choose able men (18:19-21) | 49.5 leaders of thousands, hundreds, fifties and tens | 52.85 they judge the small cases (18:22) | 56.7 Moses listened and did all Jethro said (18:24) | 60.6 reflection.
Narration (placed starts): a1 0.4 | a2 6.95 | b1 12.1 | b2 17.5 | c1 27.4 | c2 34.6 | d1 44.0 | d2 52.9 | h1 61.8 | h2 66.9 | h3 71.7 | h4 78.0 | question 85.3.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose67_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 68 (Exodus 18, Jethro's Advice) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a dawn hush on the hill where Jethro hears, a F-major opening for what God had done, a gentle walking figure as he comes down with the family, the warmest moment at the embrace,
a steady narrating D minor while Moses tells him all, a swell of praise (F major, choir, brass, bells) for "the LORD is greater than all gods", a solemn Bb for the burnt offering and a calm F for the meal before God,
a patient D minor morning and a heavy Bb evening while Moses judges alone, a suspended question for "why do you sit alone?", an earnest D minor for Moses' answer, a tense Bb minor for "too heavy for you alone",
then the brightening answer (F major, low brass fifths, choir), an ordered rising piano line for the four ranks of leaders, a light confident F for the small cases and a golden release for "Moses listened and did all that Jethro said"
-> the reflection and question as before.
Outputs: out68/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out67', 'out68')
a = s.index('# ================================================================== 0 - 4.3  no water at Rephidim')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 4.1  Jethro on the hill hears (18:1): a dawn hush, D minor, a lone string, one far bell
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=900)
drone(0.0, 4.8, FQ('D1'), .11, att=1.2, rel=1.2)
solo(0.8, 'A4', 2.6, .08, att=.7, bright=900); bell(1.6, 'D6', .04, d=4.6)
# ================================================================== 4.1 - 6.85  he heard all that God had done for Israel (18:1): the pad opens to F major, a soft choir, a bell run
pad(4.1, 7.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1300)
drone(4.1, 7.4, FQ('F1'), .12, att=.9, rel=1.0)
choir(4.4, 7.0, ['F3', 'A3', 'C4'], .12, 'oo', att=1.0)
bell(4.6, 'F6', .05, d=4.6); bell(5.6, 'A6', .05, d=4.6); solo(5.0, 'C5', 2.0, .07, att=.5, bright=1100)
# ================================================================== 6.85 - 11.3  he comes down to the mountain of God with Moses' wife and sons (18:5-6): golden light, a gentle walking figure
pad(6.85, 11.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.8, bright=1500)
drone(6.85, 11.8, FQ('F1'), .12, att=.8, rel=1.0)
arp(7.0, 11.3, 41, 4, .08, .5); choir(7.4, 11.2, ['A3', 'C4', 'F4'], .12, 'oo', att=1.0)
bell(8.0, 'C6', .05, d=4.6); bell(9.6, 'A6', .05, d=4.6); solo(8.4, 'F5', 2.4, .07, att=.6, bright=1300)
# ================================================================== 11.3 - 14.2  Moses bowed and kissed him (18:7): the warmest moment, a rising F, a soft choir, bells at the embrace
pad(11.3, 14.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1900)
drone(11.3, 14.8, FQ('F1'), .13, att=.5, rel=1.0)
choir(11.5, 14.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.6)
bell(12.9, 'F6', .07, d=4.6); bell(13.3, 'A6', .06, d=4.6); bell(13.8, 'C7', .05, d=4.6); pno(12.6, 'F5', 2.4, .05, .45); pno(13.1, 'A5', 2.4, .05, .45)
# ================================================================== 14.2 - 17.45  Moses told him all the LORD had done to Egypt (18:8): a steady, narrating D minor, tremolo strings, a lone string
pad(14.2, 17.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=1100)
drone(14.2, 18.0, FQ('D1'), .12, att=.7, rel=1.0)
trem_pad(14.5, 17.6, ['F3', 'A3', 'D4'], .045, 5.0)
solo(14.8, 'D5', 2.6, .07, att=.5, bright=1100); solo(16.2, 'F5', 2.2, .06, att=.5, bright=1100)
# ================================================================== 17.45 - 22.36  Jethro rejoiced: the LORD is greater than all gods (18:9-11): a swell of praise, F major, choir, brass and bells, a peak at 19.3
pad(17.45, 22.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=2000)
drone(17.45, 22.9, FQ('F1'), .15, att=.8, rel=1.0)
choir(17.6, 22.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.4, peak=1900), 19.3, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 19.3, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 19.32, .07)
bell(18.0, 'F6', .05, d=4.6); bell(19.4, 'A6', .06, d=4.6); bell(20.4, 'C7', .06, d=4.6); bell(21.4, 'F6', .05, d=4.6)
arp(18.2, 22.2, 41, 4, .07, .5)
# ================================================================== 22.36 - 24.6  he offered a burnt offering and sacrifices to God (18:12): a solemn Bb, a soft choir, a sub boom when the fire takes
pad(22.36, 25.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.5, bright=1200)
drone(22.36, 25.2, FQ('Bb1'), .12, att=.5, rel=1.0)
choir(22.6, 25.0, ['D4', 'F4', 'Bb4'], .12, 'oo', att=.8)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 22.9, .07); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 22.92, .06)
bell(23.2, 'D6', .05, d=4.6); bell(24.0, 'F6', .05, d=4.6)
# ================================================================== 24.6 - 27.35  Aaron and all the elders ate with him before God (18:12): calm and warm, F major, a gentle figure
pad(24.6, 27.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(24.6, 27.8, FQ('F1'), .11, att=.7, rel=1.0)
arp(24.8, 27.3, 41, 4, .07, .46); choir(24.9, 27.4, ['A3', 'C4', 'F4'], .11, 'oo', att=1.0)
bell(25.6, 'C6', .05, d=4.6); bell(26.5, 'A6', .05, d=4.6)
# ================================================================== 27.35 - 29.6  next day Moses sat to judge the people (18:13): a patient D-minor morning, a lone string, a slow beat
pad(27.35, 30.0, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=1000)
drone(27.35, 30.2, FQ('D1'), .12, att=.8, rel=1.0)
solo(27.9, 'F4', 2.4, .08, att=.6, bright=1000); trem_pad(28.0, 29.8, ['F3', 'A3', 'D4'], .04, 5.0)
for tt_ in (28.4, 29.1): B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), tt_, .04)
# ================================================================== 29.6 - 31.22  from morning until evening (18:13): the sun sets on a long line, a heavy Bb minor
pad(29.6, 31.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=800)
drone(29.6, 32.0, FQ('Bb1'), .13, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .8), 29.7, .07); solo(30.0, 'Db5', 2.0, .07, att=.5, bright=800)
# ================================================================== 31.22 - 34.45  Jethro asked: why do you sit alone? (18:14): a suspended chord, a questioning lone string
pad(31.22, 34.8, ['F2', 'C3', 'G3', 'Bb3'], .26, att=.6, bright=1100)
drone(31.22, 35.0, FQ('F1'), .10, att=.6, rel=1.0)
solo(31.9, 'G4', 2.0, .08, att=.5, bright=1100); solo(33.0, 'Bb4', 1.8, .07, att=.5, bright=1100); bell(33.6, 'C6', .05, d=4.6)
# ================================================================== 34.45 - 39.0  Moses: the people come to seek God's will; I settle their disputes (18:15-16): earnest D minor, a soft figure
pad(34.45, 39.4, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.8, bright=1100)
drone(34.45, 39.6, FQ('D1'), .11, att=.8, rel=1.0)
arp(34.8, 39.0, 38, 3, .06, .46); solo(35.4, 'A4', 2.4, .07, att=.5, bright=1100); solo(37.4, 'F4', 2.0, .06, att=.5, bright=1100)
# ================================================================== 39.0 - 43.9  Jethro: this is not wise; the task is too heavy for you alone (18:17-18): tension, Bb minor, a heartbeat of drums, rising
pad(39.0, 44.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.5, bright=900)
drone(39.0, 44.4, FQ('Bb1'), .14, att=.5, rel=1.0)
trem_pad(39.4, 43.9, ['Db3', 'F3', 'Bb3'], .055, 6.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 39.1, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 39.12, .06)
for tt_ in (40.5, 41.7, 42.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), tt_, .05)
solo(40.0, 'F5', 2.2, .07, att=.5, bright=900); solo(42.0, 'Db5', 2.0, .07, att=.5, bright=900)
# ================================================================== 43.9 - 49.5  teach them the statutes; choose able, God-fearing, trustworthy men (18:19-21): the answer, brightening to F major, low brass fifths, choir
pad(43.9, 49.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.9, bright=1400)
drone(43.9, 50.0, FQ('F1'), .13, att=.9, rel=1.0)
for m_ in ('F3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.6, rel=1.2, peak=1400), 45.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
choir(44.4, 49.6, ['A3', 'C4', 'F4'], .14, 'oo', att=1.2); arp(44.6, 49.4, 41, 4, .07, .48)
bell(45.9, 'A6', .05, d=4.6); bell(47.6, 'C7', .05, d=4.6)
# ================================================================== 49.5 - 52.85  leaders of thousands, hundreds, fifties and tens (18:21): an ordered ascent, one rising note for each rank (49.45, 50.4, 51.0, 51.65)
pad(49.5, 53.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.4, bright=1800)
drone(49.5, 53.4, FQ('F1'), .14, att=.4, rel=1.0)
choir(49.6, 52.9, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.6)
for t_, n_ in ((49.45, 'F5'), (50.4, 'A5'), (51.0, 'C6'), (51.65, 'F6')): pno(t_, n_, 2.2, .07, .5); bell(t_ + .05, n_, .045, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 49.5, .08)
# ================================================================== 52.85 - 56.7  let them judge the small cases; the hard ones come to Moses (18:22): light, confident F major, a steady figure, soft brass
pad(52.85, 57.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.6, bright=1700)
drone(52.85, 57.2, FQ('F1'), .13, att=.6, rel=1.0)
choir(53.0, 56.7, ['A3', 'C4', 'F4'], .14, 'ah', att=.8); arp(53.0, 56.7, 41, 4, .08, .5)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 55.2, .05, pan=-.2 + .1 * (nn(m_) % 4))
bell(53.6, 'A6', .05, d=4.6); bell(55.0, 'C7', .05, d=4.6)
# ================================================================== 56.7 - 60.6  Moses listened and did all that Jethro said (18:24): a golden sunset, a warm release, choir and bells, into the reflection
pad(56.7, 58.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.7, bright=1300)
pad(58.3, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(56.7, 58.9, FQ('Bb1'), .11, att=.7, rel=1.2); drone(58.3, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(56.9, 58.8, ['D4', 'F4', 'Bb4'], .12, 'oo', att=1.0); choir(58.4, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(57.3, 'D6', .06, d=4.6); bell(58.2, 'F6', .06, d=4.6); bell(59.0, 'A6', .06, d=4.6); bell(59.8, 'C7', .06, d=4.4)
solo(58.4, 'C5', 2.4, .08, att=.7, bright=1300); pno(58.9, 'F5', 2.2, .05, .42)

'''
s = s[:a] + story + s[b:]
for bad in ('out67', 'Episode 67', 'Exodus 17'):
    assert bad not in s, bad
open(M + 'compose68_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose67_sfx.py').read()
s = s.replace('out67', 'out68')
s = rep(s, 'Episode 67 ambience', 'Episode 68 ambience')
s = rep(s, 'world67.js, main67.js, reflect67.js).', 'world68.js, main68.js, reflect68.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 18). Times follow world68.js / main68.js / reflect68.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.9, 71.7, 78.0, 85.3, 90.0]))   # shared reflection timings -> Ep68 narration (h1 61.8, h2 66.9, h3 71.7, h4 78.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 11.3, .05, 2.0)                                                                                                      # the wind on the hill
wind_bed(11.3, 61.0, .035, 2.0)                                                                                                    # the wind over the camp
bird_bed(0.5, 11.0, .12, .035, 3)                                                                                                  # morning birds on the hill
bird_bed(27.4, 29.6, .15, .035, 4)                                                                                                 # the next morning
murmur_bed(0.0, 6.9, .015, 1.0)                                                                                                    # the camp far below
murmur_bed(27.35, 43.9, .04, 1.0)                                                                                                  # the people waiting to be judged
murmur_bed(43.9, 60.6, .03, 1.0)                                                                                                   # the people, the new leaders
fire_bed(21.9, 27.6, [(0, 0), (.8, .04), (4.9, .04), (5.7, 0)], 1.0)                                                               # the altar fire
light_hum(17.45, 22.4, [(0, 0), (1.0, .04), (3.9, .04), (4.95, 0)], 1.0)                                                           # the praise
light_hum(56.7, 60.6, [(0, 0), (1.0, .04), (2.9, .04), (3.9, 0)], 1.0)                                                             # the sunset peace
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 6.85  Jethro on the hill hears (18:1): cloth, a low breath, a far bleat, a riser, a chime and a sparkle when he hears what God had done
SFX.add(sfx_cloth(.9), 0.8, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_bleat(), 2.2, .008, .2); SFX.add(sfx_riser(1.6), 3.0, .03, 0)
SFX.add(sfx_chime(), 4.6, .04, 0); SFX.add(sparkle(1.0, 4), 4.8, .06, 0)
# 6.85 - 11.3  he comes down with Moses' wife and sons (18:5-6): a column of steps, a bleat, cloth
for k_ in range(10): SFX.add(sfx_step(), 7.0 + .4 * k_, .010, -.2 + .04 * k_)
SFX.add(sfx_bleat(), 8.4, .008, .2); SFX.add(sfx_cloth(.9), 9.0, .015, 0); SFX.add(sfx_cloth(.9), 10.4, .015, .1)
# 11.3 - 14.2  Moses bowed and kissed him (18:7): the last steps, cloth for the bow and the embrace, a soft thump, a chime and a sparkle
for t_ in (11.4, 11.7, 12.0): SFX.add(sfx_step(), t_, .010, 0)
SFX.add(sfx_cloth(.9), 12.4, .025, 0); SFX.add(sfx_cloth(.9), 12.9, .03, 0); SFX.add(sfx_thump(60, .8, .3), 12.95, .02, 0)
SFX.add(sfx_chime(), 13.1, .05, 0); SFX.add(sparkle(1.0, 13), 13.2, .07, 0); SFX.add(sfx_grow(2.4), 13.2, .04, 0)
# 14.2 - 17.45  Moses told him all the LORD had done (18:8): a low note, cloth, a breath
SFX.add(sfx_low(), 14.6, .02, 0); SFX.add(sfx_cloth(.9), 15.0, .015, 0); SFX.add(sfx_breath(1.4), 15.8, .012, .1)
# 17.45 - 22.36  Jethro rejoiced (18:9-11): a riser, a swell, a chime and a sparkle at "the LORD is greater than all gods"
SFX.add(sfx_riser(1.6), 17.8, .03, 0); SFX.add(sfx_grow(2.6), 18.8, .05, 0); SFX.add(sfx_chime(), 19.4, .05, 0); SFX.add(sparkle(1.0, 19), 19.6, .08, 0)
SFX.add(sfx_cloth(.9), 20.0, .02, 0); SFX.add(sfx_chime(), 20.6, .04, 0)
# 22.36 - 24.6  the burnt offering (18:12): stones, a swell as the fire takes, a heavy beat, a sparkle
SFX.add(sfx_stone(), 22.5, .04, 0); SFX.add(sfx_grow(1.6), 22.8, .05, 0); SFX.add(sfx_thump(52, 1.4, .8), 22.9, .04, 0); SFX.add(sparkle(1.0, 22), 23.0, .08, 0); SFX.add(sfx_cloth(.9), 24.0, .015, 0)
# 24.6 - 27.35  the meal before God (18:12): cups and bowls, cloth, a soft chime
for k_, t_ in enumerate((25.0, 25.5, 26.1, 26.8)): SFX.add(sfx_clink(k_ % 3), t_, .012, -.3 + .2 * k_)
SFX.add(sfx_cloth(.9), 25.8, .012, 0); SFX.add(sfx_chime(), 26.9, .03, 0)
# 27.35 - 29.6  next day Moses sat to judge (18:13): the people shuffling into a line, a low note
for k_ in range(12): SFX.add(sfx_step(), 27.8 + .17 * k_, .008, -.4 + .07 * k_)
SFX.add(sfx_cloth(.9), 28.6, .015, 0); SFX.add(sfx_low(), 28.0, .02, 0)
# 29.6 - 31.22  until evening (18:13): a low note, a breath, a slow heartbeat
SFX.add(sfx_low(), 29.7, .04, 0); SFX.add(sfx_breath(1.4), 30.3, .012, 0); SFX.add(sfx_heartbeat(3.0), 30.2, .012, 0)
# 31.22 - 34.45  Jethro asks: why do you sit alone? (18:14): a riser, cloth, a chime
SFX.add(sfx_riser(1.6), 32.0, .02, 0); SFX.add(sfx_cloth(.9), 32.4, .015, 0); SFX.add(sfx_chime(), 33.4, .03, 0)
# 34.45 - 39.0  Moses answers (18:15-16): gestures, a breath
SFX.add(sfx_cloth(.9), 35.0, .015, 0); SFX.add(sfx_cloth(.9), 36.0, .015, .1); SFX.add(sfx_breath(1.4), 37.6, .012, 0)
# 39.0 - 43.9  this is not wise; too heavy for you alone (18:17-18): a low note, a heavy beat, a heartbeat, a breath, a riser into the teaching
SFX.add(sfx_low(), 39.1, .04, 0); SFX.add(sfx_thump(52, 1.4, .8), 39.2, .04, 0); SFX.add(sfx_heartbeat(3.0), 40.2, .016, 0); SFX.add(sfx_breath(1.4), 41.0, .014, 0); SFX.add(sfx_riser(1.6), 42.4, .03, 0)
# 43.9 - 49.5  teach them; choose able men (18:19-21): cloth, men gathering, a swell, a chime, a sparkle, a staff knocked
SFX.add(sfx_cloth(.9), 44.5, .015, 0)
for k_ in range(6): SFX.add(sfx_step(), 46.0 + .35 * k_, .010, -.3 + .1 * k_)
SFX.add(sfx_grow(2.8), 46.8, .05, 0); SFX.add(sfx_chime(), 47.2, .04, 0); SFX.add(sparkle(1.0, 47), 47.4, .06, 0); SFX.add(sfx_clack(0), 48.4, .01, 0)
# 49.5 - 52.85  leaders of thousands, hundreds, fifties and tens (18:21): a chime for each rank, a swell, a last sparkle
SFX.add(sfx_grow(2.6), 49.6, .05, 0)
for t_ in (49.45, 50.4, 51.0, 51.65): SFX.add(sfx_chime(), t_, .04, 0)
SFX.add(sparkle(1.0, 50), 51.7, .08, 0)
# 52.85 - 56.7  the small cases (18:22): staffs knocked, cloth, a few steps, a chime
for t_ in (53.6, 54.5, 55.4): SFX.add(sfx_clack(1), t_, .008, -.2)
SFX.add(sfx_cloth(.9), 54.0, .015, 0)
for k_ in range(6): SFX.add(sfx_step(), 55.6 + .17 * k_, .008, .1)
SFX.add(sfx_chime(), 56.2, .03, 0)
# 56.7 - 60.6  Moses listened and did all that Jethro said (18:24): cloth, a breath, a low note, a chime and a sparkle, a long chime into the reflection
SFX.add(sfx_cloth(.9), 57.2, .02, 0); SFX.add(sfx_breath(1.4), 57.8, .012, 0); SFX.add(sfx_low(), 58.0, .02, 0)
SFX.add(sfx_chime(), 58.4, .05, 0); SFX.add(sparkle(1.0, 58), 58.6, .08, 0); SFX.add(sfx_low(), 59.2, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep67 narration)', '# the reflection (shared set, re-timed to the Ep68 narration)')
for bad in ('Ep67', 'out67', 'world67', 'reflect67', 'Episode 67'):
    assert bad not in s, bad
open(M + 'compose68_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix67.py').read()
s = rep(s, 'Episode 67 final mix', 'Episode 68 final mix')
s = s.replace('out67', 'out68').replace('out_ep67', 'out_ep68').replace('ep67_', 'ep68_').replace('(Ep67, first pass', '(Ep68, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 6.95, 'b1': 12.1, 'b2': 17.5, 'c1': 27.4, 'c2': 34.6, 'd1': 44.0, 'd2': 52.9, 'h1': 61.8, 'h2': 66.9, 'h3': 71.7, 'h4': 78.0, 'i': 85.3}\n")
old = re.search(r"_XM = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XM = [(0, 0), (71.7, 0), (72.1, -4.0), (76.5, -4.0), (77.1, 0), (77.4, 0), (78.0, -4.5), (81.7, -4.5), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XS = [(0, 0), (71.7, 0), (72.1, -4.5), (76.5, -4.5), (77.1, 0), (77.4, 0), (78.0, -4.0), (81.7, -4.0), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.6, -6.5), (88.4, 0), (90, 0)]\n")
for bad in ('ep67', 'out67', 'Ep67'):
    assert bad not in s, bad
open(M + 'mix68.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp67.py').read().replace('Ep67 (script unchanged', 'Ep68 (script unchanged', 1)
s = s.replace('out67', 'out68').replace('ep67_', 'ep68_')
assert 'out67' not in s and 'ep67' not in s, 'lowtp67 has Ep67-specific paths'
open(M + 'lowtp68.py', 'w').write(s)
print('ok')
