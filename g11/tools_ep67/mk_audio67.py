"""Derive the Episode 67 audio scripts from Episode 66's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose67_music.py, compose67_sfx.py, mix67.py and lowtp67.py.  Run from anywhere:  python3 mk_audio67.py
Timeline (g11/src/world67.js, cams67.py, acts67.js): 0 no water at Rephidim (17:1) | 4.3 the people quarrel with Moses (17:2-3) | 7.2 Moses cries out (17:4) | 9.4 "they are almost ready to stone me" |
12.3 the LORD: take your staff (17:5) | 15.8 the rock at Horeb; the staff strikes at 17.1 (17:6) | 17.8 water comes out | 20.6 Massah and Meribah (17:7) | 23.6 "is the LORD among us or not?" |
26.1 Amalek attacks (17:8) | 27.6 Moses to Joshua: choose men (17:9) | 33.9 Joshua fights; Moses, Aaron and Hur climb the hill (17:10) | 38.0 hands raised, Israel prevails (17:11) |
41.2 hands lowered, Amalek prevails | 44.2 his arms grow tired (17:12) | 48.0 Aaron and Hur hold up his hands | 52.4 Joshua defeats Amalek (17:13) | 55.4 the altar (17:15) | 60.6 reflection.
Narration (placed starts): a1 0.4 | a2 7.4 | b1 12.4 | b2 17.8 | c1 26.2 | c2 34.0 | d1 44.2 | d2 53.0 | h1 61.8 | h2 66.9 | h3 71.3 | h4 77.7 | question 85.3.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose66_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 67 (Exodus 17, Hands Held Up) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the dry D-minor waste of Rephidim, a Bb-minor quarrel, a lone string for Moses' cry, an E/F pad for "ready to stone me", a hush and a warm F-major light for the LORD's word,
one timpani stroke when the staff strikes the rock and bells running down with the water, a questioning suspended chord for Massah and Meribah, sudden E/F drums for Amalek, a firm D-minor march for Joshua's men,
a swell when the hands are raised and a fall when they drop, a weary lone string for the tired arms, a patient warm F major for Aaron and Hur holding up his hands, a measured resolve for the defeat of Amalek,
and a solemn Bb-to-F calm for the altar -> the reflection and question as before.
Outputs: out67/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out66', 'out67')
a = s.index('# ================================================================== 0 - 5.2  the wilderness of Sin')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 4.3  no water at Rephidim (17:1): dry D minor, a low drone, one lone string
pad(0.0, 4.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(0.0, 5.0, FQ('D1'), .13, att=.9, rel=1.2)
solo(0.9, 'F4', 2.6, .08, att=.7, bright=800); trem_pad(1.4, 4.6, ['F3', 'A3', 'D4'], .045, 5.4); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.4, .07)
# ================================================================== 4.3 - 7.2  the people quarrel with Moses: did you bring us here to die of thirst? (17:2-3): a Bb-minor lament, a restless beat
pad(4.3, 9.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.6, bright=700)
drone(4.3, 10.0, FQ('Bb1'), .14, att=.6, rel=1.0)
trem_pad(4.6, 9.4, ['Db3', 'F3', 'Bb3'], .06, 5.8)
for tt_ in (4.6, 5.5, 6.4, 7.3): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 7.2 - 9.4  Moses cried out to the LORD (17:4): one lone string, a held note
solo(7.4, 'Db5', 2.4, .08, att=.5, bright=700); solo(8.8, 'C5', 2.2, .07, att=.5, bright=700)
# ================================================================== 9.4 - 12.3  "they are almost ready to stone me" (17:4): a dissonant E/F pad, a heavy beat
pad(9.4, 12.7, ['E2', 'B2', 'E3', 'F3'], .30, att=.4, bright=800)
drone(9.4, 12.8, FQ('E1'), .13, att=.4, rel=1.0)
trem_pad(9.6, 12.3, ['F3', 'Bb3', 'E4'], .06, 6.2)
B['timp'].add(S.timpani(FQ('E1'), 2.2, .8), 9.5, .08); B['sub'].add(S.sub_boom(FQ('E1'), 2.2), 9.52, .06)
for tt_ in (10.5, 11.3): B['timp'].add(S.timpani(FQ('E1'), 1.4, .8), tt_, .06)
solo(10.0, 'F5', 2.0, .07, att=.5, bright=850)
# ================================================================== 12.3 - 15.8  the LORD: take your staff and some elders (17:5): a hush, then a warm F major
pad(12.3, 16.2, ['F2', 'C3', 'F3', 'Bb3'], .26, att=1.2, bright=900)
drone(12.3, 17.2, FQ('F1'), .11, att=1.0, rel=1.0)
choir(12.6, 15.8, ['F3', 'Bb3', 'C4'], .11, 'oo', att=1.2)
bell(13.1, 'F6', .05, d=4.6); solo(13.5, 'C5', 2.4, .08, att=.5, bright=1000)
# ================================================================== 15.8 - 17.8  to the rock at Horeb; the staff strikes it at 17.1 (17:6): a rising tension, a single timpani stroke, then bells running down with the water
pad(15.8, 17.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
for tt_, g_ in ((16.2, .04), (16.6, .05), (16.9, .06)): B['timp'].add(S.timpani(FQ('F1'), 1.4, .8), tt_, g_)
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 17.08, .13); B['sub'].add(S.sub_boom(FQ('F1'), 2.6), 17.1, .10)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.4, peak=1400), 17.3, .06, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 17.4 - 20.6  water came out (17:6): a bright F major, rising bells, a choir, a rolling piano figure
pad(17.4, 21.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1900)
drone(17.4, 21.2, FQ('F1'), .14, att=.5, rel=1.0)
choir(17.5, 20.9, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
bell(17.5, 'F6', .07, d=4.6); bell(18.0, 'A6', .06, d=4.6); bell(18.6, 'C7', .06, d=4.6); bell(19.4, 'F6', .05, d=4.6); bell(20.0, 'A6', .05, d=4.6)
arp(18.0, 20.6, 41, 4, .08, .55)
# ================================================================== 20.6 - 23.6  the place was named Massah and Meribah, because Israel tested the LORD (17:7): a Bb suspended chord, a lone string
pad(20.6, 24.0, ['Bb1', 'F2', 'Bb2', 'Eb3', 'F3'], .26, att=.8, bright=1100)
drone(20.6, 24.2, FQ('Bb1'), .10, att=.8, rel=1.0)
solo(20.9, 'D5', 2.2, .07, att=.5, bright=1100); solo(22.4, 'C5', 2.2, .07, att=.5, bright=1100); bell(21.8, 'F6', .04, d=4.6)
# ================================================================== 23.6 - 26.1  "is the LORD among us or not?" (17:7): a suspended chord that does not resolve, a questioning lone string
pad(23.6, 26.4, ['F2', 'C3', 'G3', 'Bb3'], .26, att=.6, bright=1100)
drone(23.6, 26.4, FQ('F1'), .10, att=.6, rel=1.0)
solo(23.8, 'G4', 2.0, .08, att=.5, bright=1100); solo(24.9, 'Bb4', 1.8, .07, att=.5, bright=1100); bell(25.4, 'C6', .05, d=4.6)
# ================================================================== 26.1 - 27.6  Amalek attacked (17:8): sudden E/F drums and a low pad
pad(26.1, 28.2, ['E2', 'B2', 'E3', 'F3'], .32, att=.15, bright=900)
drone(26.1, 28.4, FQ('E1'), .15, att=.15, rel=1.0)
B['timp'].add(S.timpani(FQ('E1'), 2.4, .8), 26.15, .11); B['sub'].add(S.sub_boom(FQ('E1'), 2.4), 26.17, .08)
for tt_ in (26.7, 27.15): B['timp'].add(S.timpani(FQ('E1'), 1.4, .8), tt_, .07)
# ================================================================== 27.6 - 33.9  Moses to Joshua: choose men and fight; I will stand on the hill with the staff of God (17:9): a firm D-minor march, low brass fifths
pad(27.6, 34.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.6, bright=1200)
drone(27.6, 34.4, FQ('D1'), .13, att=.6, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.2, peak=1300), 28.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1300), 31.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
for tt_ in (28.2, 29.1, 30.0, 30.9, 31.8, 32.7, 33.4): B['timp'].add(S.timpani(FQ('D1'), 1.4, .8), tt_, .05)
solo(29.0, 'A4', 2.2, .07, att=.5, bright=1300); solo(32.2, 'F4', 2.0, .07, att=.5, bright=1300)
# ================================================================== 33.9 - 38.0  Joshua fought; Moses, Aaron and Hur went up to the top of the hill (17:10): denser drums, a climbing piano line
pad(33.9, 38.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.3, bright=1300)
drone(33.9, 38.4, FQ('D1'), .14, att=.3, rel=1.0)
for tt_ in (34.0, 34.6, 35.2, 35.8, 36.4, 37.0, 37.6): B['timp'].add(S.timpani(FQ('D1'), 1.2, .8), tt_, .05)
for tt_, n_ in ((35.3, 'D5'), (35.9, 'E5'), (36.5, 'F5'), (37.1, 'G5'), (37.7, 'A5')): pno(tt_, n_, 2.2, .05, .45)
solo(35.4, 'A4', 2.4, .08, att=.4, bright=1400)
# ================================================================== 38.0 - 41.2  Moses held up his hand and Israel prevailed (17:11): a swell, F major, brass and choir
pad(38.0, 41.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.3, bright=2000)
drone(38.0, 41.8, FQ('F1'), .15, att=.3, rel=1.0)
choir(38.1, 41.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.4, rel=1.4, peak=1900), 38.1, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 38.1, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 38.12, .08)
bell(38.4, 'F6', .06, d=4.6); bell(39.4, 'A6', .05, d=4.6); bell(40.4, 'C7', .05, d=4.6)
# ================================================================== 41.2 - 44.2  whenever he lowered his hand, Amalek prevailed (17:11): a fall to Bb minor, a dark pad, a heavy beat
pad(41.2, 44.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.3, bright=800)
drone(41.2, 44.7, FQ('Bb1'), .14, att=.3, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 41.3, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 41.32, .06)
for tt_ in (42.3, 43.1): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), tt_, .05)
solo(41.8, 'Db5', 2.2, .07, att=.4, bright=800)
# ================================================================== 44.2 - 48.0  Moses' hands grew heavy; they took a stone and put it under him (17:12): a weary lone string falling, a slow heartbeat
pad(44.2, 48.4, ['D2', 'A2', 'D3', 'F3'], .24, att=1.0, bright=700)
drone(44.2, 48.6, FQ('D1'), .11, att=1.0, rel=1.0)
trem_pad(44.6, 48.0, ['F3', 'A3', 'D4'], .045, 5.0)
solo(44.5, 'F5', 2.0, .08, att=.6, bright=800); solo(46.0, 'D5', 2.0, .07, att=.6, bright=800); solo(47.2, 'C5', 1.8, .06, att=.6, bright=800)
for tt_ in (44.8, 46.0, 47.2): B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), tt_, .045)
# ================================================================== 48.0 - 52.4  Aaron and Hur held up his hands, one on each side, until sunset (17:12): patient, warm, a steady F major, a choir and a slow piano figure
pad(48.0, 52.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.2, bright=1500)
drone(48.0, 53.0, FQ('F1'), .12, att=1.2, rel=1.2)
choir(48.4, 52.4, ['A3', 'C4', 'F4'], .14, 'oo', att=1.4)
arp(48.4, 52.4, 41, 4, .07, .48)
bell(49.0, 'A6', .05, d=4.6); bell(50.4, 'C7', .05, d=4.6); bell(51.6, 'F6', .05, d=4.6)
# ================================================================== 52.4 - 55.4  Joshua defeated Amalek with the sword (17:13): a measured resolve, brass and a timpani, no triumph
pad(52.4, 55.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1700)
drone(52.4, 56.0, FQ('F1'), .13, att=.5, rel=1.2)
choir(52.6, 55.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.7, rel=1.4, peak=1500), 52.6, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 52.6, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 52.62, .06)
bell(53.2, 'A6', .05, d=4.6); bell(54.2, 'C7', .05, d=4.6)
# ================================================================== 55.4 - 60.6  Moses built an altar and called it The LORD is my banner (17:15): solemn Bb to a calm F, a soft choir and bells, into the reflection
pad(55.4, 58.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.8, bright=1200)
pad(58.0, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1400)
drone(55.4, 58.6, FQ('Bb1'), .11, att=.8, rel=1.2); drone(58.0, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(55.6, 58.3, ['D4', 'F4', 'Bb4'], .11, 'oo', att=1.0); choir(58.2, 60.6, ['F4', 'A4', 'C5'], .12, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 56.0, .06); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 56.02, .05)
bell(56.6, 'D6', .06, d=4.6); bell(57.5, 'F6', .06, d=4.6); bell(58.4, 'A6', .06, d=4.6); bell(59.4, 'C7', .06, d=4.4)
solo(58.3, 'C5', 2.4, .08, att=.7, bright=1300); pno(58.8, 'F5', 2.2, .05, .42)

'''
s = s[:a] + story + s[b:]
for bad in ('out66', 'Episode 66', 'Exodus 16'):
    assert bad not in s, bad
open(M + 'compose67_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose66_sfx.py').read()
s = s.replace('out66', 'out67')
s = rep(s, 'Episode 66 ambience', 'Episode 67 ambience')
s = rep(s, 'world66.js, main66.js, reflect66.js)', 'world67.js, main67.js, reflect67.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 17). Times follow world67.js / main67.js / reflect67.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.9, 71.3, 77.7, 85.3, 90.0]))   # shared reflection timings -> Ep67 narration (h1 61.8, h2 66.9, h3 71.3, h4 77.7)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 17.0, .06, 2.0)                                                                                                     # the dry wind of Rephidim
wind_bed(17.0, 61.0, .04, 2.0)                                                                                                    # the wind over the camp and the hill
murmur_bed(2.8, 12.3, .05, .6)                                                                                                     # the people quarrel with Moses (17:2-3)
murmur_bed(12.3, 17.3, .012, .8)                                                                                                   # a hush while the LORD speaks
murmur_bed(17.3, 26.1, .03, .8)                                                                                                    # the people at the water
murmur_bed(55.4, 60.6, .012, .9)                                                                                                   # the quiet after the battle
crowd_shout(26.3, 52.4, .045, 7)                                                                                                   # the battle on the plain (men's voices, no words)
stream_bed(17.2, 57.0, [(0, 0), (.8, .10), (8, .07), (30, .05), (39.8, 0)], 1.0)                                                  # the water from the rock
light_hum(12.5, 17.5, [(0, 0), (1.0, .05), (4.0, .05), (5.0, 0)], 1.0)                                                           # the word of the LORD
light_hum(37.8, 41.6, [(0, 0), (1.0, .03), (2.8, .03), (3.8, 0)], 1.0)                                                           # the hands raised
light_hum(55.4, 60.6, [(0, 0), (1.0, .04), (4.2, .04), (5.2, 0)], 1.0)                                                           # the banner of the LORD
fire_bed(57.2, 61.0, [(0, 0), (.8, .03), (3.0, .03), (3.8, 0)], 1.0)                                                               # the altar fire
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 4.3  no water at Rephidim (17:1): cloth, a low breath, a column of steps, a far bleat and a child's cry
SFX.add(sfx_cloth(.9), 0.8, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 2.4, .03, 0)
for k_ in range(8): SFX.add(sfx_step(), 1.2 + .4 * k_, .010, -.3 + .07 * k_)
SFX.add(sfx_baby_cry(.5, 470), 3.2, .012, -.2); SFX.add(sfx_bleat(), 3.7, .008, .2)
# 4.3 - 7.2  the people quarrel (17:2-3): stamping, cloth, a low thump
for k_ in range(5): SFX.add(sfx_thump(80, .6, .5), 4.6 + .55 * k_, .016, -.3 + .15 * k_)
SFX.add(sfx_cloth(.9), 5.2, .02, 0); SFX.add(sfx_cloth(.9), 6.4, .02, .2)
# 7.2 - 9.4  Moses cried out to the LORD (17:4): a breath, a low note, a riser
SFX.add(sfx_breath(1.4), 7.5, .014, -.1); SFX.add(sfx_low(), 7.6, .03, 0); SFX.add(sfx_riser(1.6), 8.0, .03, 0)
# 9.4 - 12.3  almost ready to stone me (17:4): a heartbeat, pebbles, a low note
SFX.add(sfx_heartbeat(3.0), 9.6, .018, 0); SFX.add(sfx_low(), 9.8, .04, 0)
for t_ in (10.4, 10.9, 11.5): SFX.add(sfx_stone(), t_, .008, (t_ - 10.9) / 1.5)
# 12.3 - 15.8  the LORD: take your staff (17:5): a swell, a chime, a sparkle, the staff taken up
SFX.add(sfx_grow(2.8), 12.6, .05, 0); SFX.add(sfx_chime(), 12.9, .04, 0); SFX.add(sparkle(1.0, 13), 13.4, .08, 0); SFX.add(sfx_clack(0), 14.3, .02, 0); SFX.add(sfx_cloth(.9), 14.6, .015, 0)
# 15.8 - 17.8  to the rock; the strike at 17.1; the water breaks out
for k_ in range(5): SFX.add(sfx_step(), 15.9 + .3 * k_, .010, -.1 + .05 * k_)
SFX.add(sfx_stone(), 17.08, .10, 0); SFX.add(sfx_thump(60, 1.6, .9), 17.08, .05, 0); SFX.add(sfx_snap(), 17.1, .03, 0)
SFX.add(sfx_pour(1.6), 17.4, .08, .2); SFX.add(sparkle(1.0, 17), 17.45, .10, 0); SFX.add(sfx_grow(2.4), 17.5, .05, 0); SFX.add(sfx_chime(), 17.6, .05, 0)
# 17.8 - 20.6  water came out: a gentle pour, a sparkle, a chime
SFX.add(sfx_pour(1.6), 18.6, .04, .3); SFX.add(sparkle(1.0, 18), 18.8, .07, 0); SFX.add(sfx_chime(), 19.2, .04, 0); SFX.add(sfx_cloth(.9), 19.8, .015, -.1)
# 20.6 - 23.6  Massah and Meribah (17:7): a low note, cloth, a breath
SFX.add(sfx_low(), 21.0, .03, 0); SFX.add(sfx_cloth(.9), 22.0, .015, 0); SFX.add(sfx_breath(1.2), 22.8, .012, .1)
# 23.6 - 26.1  is the LORD among us or not? (17:7): a low note and a riser into the attack
SFX.add(sfx_low(), 23.8, .03, 0); SFX.add(sfx_riser(1.6), 24.4, .03, 0); SFX.add(sfx_breath(1.2), 25.0, .012, -.1)
# 26.1 - 27.6  Amalek attacked (17:8): a heavy beat, a column of running steps, spear shafts knocking
SFX.add(sfx_thump(52, 1.4, .8), 26.15, .06, 0)
for k_ in range(8): SFX.add(sfx_step(), 26.3 + .18 * k_, .012, -.3 + .08 * k_)
SFX.add(sfx_clack(1), 26.8, .015, .3); SFX.add(sfx_clack(2), 27.1, .015, -.2)
# 27.6 - 33.9  Moses to Joshua (17:9): cloth, men gathering, spears, the staff tapped on stone
SFX.add(sfx_cloth(.9), 28.0, .015, 0)
for k_ in range(6): SFX.add(sfx_step(), 29.0 + .45 * k_, .010, -.3 + .1 * k_)
SFX.add(sfx_clack(0), 30.6, .015, .2); SFX.add(sfx_low(), 32.4, .03, 0); SFX.add(sfx_clack(2), 32.7, .02, 0)
# 33.9 - 38.0  Joshua fought; the three climb the hill (17:10): spear and shield knocks in bursts, steps up the slope
for k_ in range(10): SFX.add(sfx_clack(k_ % 3), 34.2 + .36 * k_, .014, ((k_ * 7) % 9 - 4) / 6.0)
for k_ in range(6): SFX.add(sfx_step(), 36.0 + .32 * k_, .010, .1 - .05 * k_)
SFX.add(sfx_cloth(.9), 36.4, .015, 0)
# 38.0 - 41.2  the hands are raised, Israel prevails (17:11): a swell, a chime, a sparkle; the clashes grow quicker
SFX.add(sfx_grow(2.6), 38.1, .06, 0); SFX.add(sfx_chime(), 38.3, .04, 0); SFX.add(sparkle(1.0, 38), 38.5, .08, 0)
for k_ in range(7): SFX.add(sfx_clack(k_ % 3), 38.6 + .38 * k_, .012, ((k_ * 5) % 9 - 4) / 6.0)
# 41.2 - 44.2  the hands lowered, Amalek prevails (17:11): a low note, a heavy beat, a few clashes
SFX.add(sfx_low(), 41.2, .05, 0); SFX.add(sfx_thump(52, 1.4, .8), 41.4, .04, 0)
for k_ in range(4): SFX.add(sfx_clack(k_ % 3), 41.8 + .6 * k_, .012, ((k_ * 7) % 9 - 4) / 6.0)
# 44.2 - 48.0  his arms grew tired (17:12): breaths, a heartbeat, the stone put under him, cloth
SFX.add(sfx_breath(1.4), 44.6, .016, -.1); SFX.add(sfx_breath(1.4), 45.5, .014, .1); SFX.add(sfx_heartbeat(3.0), 45.0, .014, 0)
SFX.add(sfx_stone(), 46.3, .06, 0); SFX.add(sfx_cloth(.9), 46.8, .02, 0)
# 48.0 - 52.4  Aaron and Hur held up his hands (17:12): cloth, a swell, a chime, a sparkle, a slow breath; far clashes
SFX.add(sfx_cloth(.9), 48.3, .02, 0); SFX.add(sfx_grow(2.8), 48.4, .05, 0); SFX.add(sfx_chime(), 48.8, .04, 0); SFX.add(sparkle(1.0, 49), 49.0, .07, 0)
SFX.add(sfx_breath(1.4), 50.0, .012, 0); SFX.add(sfx_low(), 50.5, .03, 0)
for t_ in (49.6, 50.8, 51.6): SFX.add(sfx_clack(1), t_, .008, -.3)
# 52.4 - 55.4  Joshua defeated Amalek with the sword (17:13): a last clash, running steps, a swell, a chime
SFX.add(sfx_clack(2), 52.5, .03, 0); SFX.add(sfx_thump(52, 1.4, .8), 52.6, .04, 0)
for k_ in range(8): SFX.add(sfx_step(), 52.8 + .2 * k_, .010, .4 - .1 * k_)
SFX.add(sfx_grow(2.6), 53.8, .05, 0); SFX.add(sfx_chime(), 54.2, .05, 0)
# 55.4 - 60.6  the altar (17:15): stones set one on another, the fire, the banner unfurled, a chime into the reflection
for t_ in (55.9, 56.5, 57.0): SFX.add(sfx_stone(), t_, .05, 0)
SFX.add(sfx_riser(1.0), 57.0, .03, 0); SFX.add(sfx_cloth(1.2), 57.5, .03, 0); SFX.add(sfx_chime(), 58.0, .06, 0); SFX.add(sparkle(1.0, 58), 58.2, .08, 0)
SFX.add(sfx_low(), 59.0, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep66 narration)', '# the reflection (shared set, re-timed to the Ep67 narration)')
for bad in ('Ep66', 'out66', 'world66', 'reflect66', 'Episode 66'):
    assert bad not in s, bad
open(M + 'compose67_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix66.py').read()
s = rep(s, 'Episode 66 final mix', 'Episode 67 final mix')
s = s.replace('out66', 'out67').replace('out_ep66', 'out_ep67').replace('ep66_', 'ep67_').replace('(Ep66, first pass', '(Ep67, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.4, 'a2': 7.4, 'b1': 12.4, 'b2': 17.8, 'c1': 26.2, 'c2': 34.0, 'd1': 44.2, 'd2': 53.0, 'h1': 61.8, 'h2': 66.9, 'h3': 71.3, 'h4': 77.7, 'i': 85.3}\n"
s = s.replace(old, new)
old = re.search(r"_XM = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XM = [(0, 0), (71.3, 0), (71.7, -4.0), (76.0, -4.0), (76.6, 0), (77.0, 0), (77.7, -4.5), (81.7, -4.5), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XS = [(0, 0), (71.3, 0), (71.7, -4.5), (76.0, -4.5), (76.6, 0), (77.0, 0), (77.7, -4.0), (81.7, -4.0), (82.4, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n")
assert 'ep66' not in s and 'out66' not in s and 'Ep66' not in s, [m for m in ('ep66', 'out66', 'Ep66') if m in s]
open(M + 'mix67.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp66.py').read().replace('Ep66 (script unchanged', 'Ep67 (script unchanged', 1)
s = s.replace('out66', 'out67').replace('ep66_', 'ep67_')
assert 'out66' not in s and 'ep66' not in s, 'lowtp66 has Ep66-specific paths'
open(M + 'lowtp67.py', 'w').write(s)
print('ok')
