"""Derive the Episode 70 audio scripts from Episode 69's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose70_music.py, compose70_sfx.py, mix70.py and lowtp70.py.  Run from anywhere:  python3 mk_audio70.py
Timeline (g11/tools_ep70/data70.py, cams70.py; narration words from vo/align/ep70_words.json):
0.4 God spoke: I am the LORD your God (1.6), who brought you out of Egypt (3.0), out of slavery (4.6)  (20:1-2) | 6.9 no other gods besides me (20:3) | 9.4 make no idols, do not bow (20:4-5) |
13.4 do not invoke the LORD's name in vain (20:7) | 16.3 keep the sabbath holy, six days for work, the seventh for the LORD (20:8-10) | 22.0 honor your father and your mother (20:12) | 24.0 that you may live long in the land (20:12) |
28.2 do not kill (20:13) | 29.2 do not commit adultery | 30.9 do not steal | 32.2 do not bear false witness (20:16) | 36.2 do not covet your neighbor's house or wife, or anything that is his (20:17) |
42.0 the people saw thunder (42.7), lightning (43.6) and a smoking mountain (44.2), stood far off (45.5), afraid (46.6) (20:18) | 49.0 they told Moses: you speak to us, not God, or we will die (20:19) |
53.2 Moses said: do not be afraid (54.4) | 56.0 God has come to test you, so that you will not sin (20:20) | 60.6 reflection.
Lightning FLS (22 flashes): data70.py (God's voice is only light and sound over the mountain).  No horn, no rings.
Narration (placed starts): a1 0.4 | a2 6.9 | b1 13.4 | b2 22.0 | c1 28.2 | c2 36.2 | d1 42.0 | d2 49.0 | h1 61.8 | h2 67.6 | h3 72.4 | h4 78.4 | question 85.3.
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import PLACE, FLS, T_SAB, T_TENT, T_BACK
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
assert len(FLS) == 22 and FLS[0] == 0.55 and FLS[-1] == 56.5

# ---------------------------------------------------------------- music
s = open(M + 'compose69_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 70 (Exodus 20, the Ten Commandments) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): God speaks from the thunder and fire of Sinai: a deep D-minor hush with timpani at the first flash, brass fifths and a swelling choir for "I am the LORD your God",
the pad opening into F major for "who brought you out of Egypt, out of slavery"; a grave D minor for "no other gods", a tense Bb for the idols, a solemn Bb sus for the LORD's name, a calm, warm F sus2 for the sabbath,
a warm F major for father and mother that lifts at "the land God gives you"; a darker Bb/D minor with a timpani stroke on each "do not" (kill, adultery, steal, false witness), a hushed unease for coveting;
then the people at the foot of the mountain: thunder in D minor, a trembling Bb minor for the people standing far off, afraid, a thin D-minor hush as they speak to Moses, the pad turning to F major for "do not be afraid",
a full F-major peak with brass at "God has come to test you", and a warm release -> the reflection and question as before.
Outputs: out70/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out69', 'out70')
a = s.index('# ================================================================== 0 - 4.1  the third month')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.1  the hook (20:1): Sinai in storm, a deep D-minor hush, timpani and a sub boom at the first flash 0.55, a tremolo; "I am the LORD your God" (1.6): brass fifths and a rising choir
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 5.0, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 0.55, .12); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 0.57, .10)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 1.78, .07)
trem_pad(0.6, 3.4, ['D3', 'F3', 'A3'], .05, 6.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1400), 1.7, .07, pan=-.2 + .1 * (nn(m_) % 4))
choir(1.6, 4.4, ['D4', 'F4', 'A4'], .13, 'ah', att=.9)
# ================================================================== 3.0 - 6.9  who brought you out of Egypt, out of slavery (20:2): the pad opens to F major, a warm choir, bells for freedom
pad(3.0, 7.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.9, bright=1500)
drone(3.0, 7.5, FQ('F1'), .13, att=.8, rel=1.0)
choir(3.2, 7.2, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('F1'), 1.8, .8), 3.5, .06); B['timp'].add(S.timpani(FQ('F1'), 1.8, .8), 5.2, .05)
bell(3.6, 'C6', .05, d=4.6); bell(4.1, 'F6', .05, d=4.6); bell(4.8, 'A6', .06, d=4.6); bell(5.5, 'C7', .05, d=4.6); solo(4.6, 'C5', 2.0, .07, att=.5, bright=1300)
# ================================================================== 6.9 - 9.4  you shall have no other gods besides me (20:3): a grave D minor, a low brass fifth, a timpani stroke at the flash 7.2
pad(6.9, 9.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.5, bright=1000)
drone(6.9, 10.0, FQ('D1'), .14, att=.5, rel=1.0)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1200), 7.1, .06, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 7.2, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 7.22, .07)
solo(7.7, 'A4', 1.8, .07, att=.5, bright=1000)
# ================================================================== 9.4 - 12.7  make no idols; do not bow to them (20:4-5): a tense Bb minor, a stroke at 9.6, a lone string falling
pad(9.4, 13.1, ['Bb1', 'F2', 'Bb2', 'Db3'], .28, att=.5, bright=900)
drone(9.4, 13.2, FQ('Bb1'), .13, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, 1.0), 9.6, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 9.62, .06)
solo(10.2, 'F5', 1.8, .07, att=.5, bright=900); solo(11.1, 'Db5', 1.8, .06, att=.5, bright=900)
# ================================================================== 12.7 - 16.0  do not invoke the LORD's name in vain (20:7): a solemn Bb sus, a soft choir, a bell for the name, a stroke at 13.7
pad(12.7, 16.4, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .28, att=.7, bright=1100)
drone(12.7, 16.5, FQ('Bb1'), .12, att=.7, rel=1.0)
choir(13.0, 16.2, ['D4', 'F4', 'Bb4'], .10, 'oo', att=.9)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 13.7, .07)
bell(14.3, 'D6', .045, d=4.6); solo(14.8, 'F4', 1.6, .06, att=.5, bright=1000)
# ================================================================== 16.0 - 20.8  keep the sabbath holy: six days for work, the seventh for the LORD (20:8-10): a calm, warm F sus2, a piano figure, drops of bells, a lamp-lit peace
pad(16.0, 21.2, ['F2', 'C3', 'F3', 'G3', 'C4'], .26, att=1.0, bright=1500)
drone(16.0, 21.3, FQ('F1'), .10, att=1.0, rel=1.0)
choir(16.3, 21.0, ['F3', 'A3', 'C4'], .09, 'oo', att=1.2)
arp(16.4, 20.4, 41, 4, .055, .44)
bell(16.6, 'C6', .045, d=4.6); bell(17.1, 'A6', .04, d=4.6); bell(17.9, 'F6', .04, d=4.6); bell(18.6, 'C7', .04, d=4.6); bell(19.4, 'A6', .04, d=4.6)
solo(17.2, 'C5', 2.0, .06, att=.6, bright=1100); pno(18.4, 'F5', 2.4, .045, .42)
# ================================================================== 20.8 - 23.8  honor your father and your mother (20:12): a warm F major, a soft choir, a gentle figure
pad(20.8, 24.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.8, bright=1600)
drone(20.8, 24.3, FQ('F1'), .12, att=.8, rel=1.0)
choir(21.0, 24.0, ['F3', 'A3', 'C4'], .12, 'ah', att=.9)
arp(21.0, 23.8, 41, 4, .06, .46); bell(22.3, 'F6', .045, d=4.6); solo(22.6, 'A4', 1.8, .06, att=.5, bright=1200)
# ================================================================== 23.8 - 27.7  that you may live long in the land God gives you (20:12): the chord lifts, a rising choir, a brass chord at "the land" 25.3, bells, the swell fades into the commands
pad(23.8, 28.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .35, att=.9, bright=1900)
drone(23.8, 28.3, FQ('F1'), .14, att=.9, rel=1.0)
choir(24.0, 27.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1700), 25.3, .06, pan=-.2 + .1 * (nn(m_) % 4))
arp(24.0, 27.4, 41, 4, .07, .5)
bell(25.3, 'C6', .05, d=4.6); bell(25.8, 'A6', .06, d=4.6); bell(26.4, 'C7', .05, d=4.6)
# ================================================================== 27.7 - 30.7  do not kill; do not commit adultery (20:13-14): a darker Bb minor, a timpani stroke on each "do not" (28.3, 29.8), a tremolo, a lone string
pad(27.7, 31.1, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.5, bright=800)
drone(27.7, 31.2, FQ('Bb1'), .14, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, 1.0), 28.3, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 28.32, .08)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 29.8, .07)
trem_pad(28.6, 30.6, ['Db3', 'F3', 'Bb3'], .05, 6.5); solo(29.6, 'F5', 1.8, .06, att=.5, bright=900)
# ================================================================== 30.7 - 35.4  do not steal; do not bear false witness (20:15-16): D minor, strokes at 31.0 and 32.3, a falling lone string, a tremolo
pad(30.7, 35.8, ['D2', 'A2', 'D3', 'F3'], .30, att=.5, bright=900)
drone(30.7, 35.9, FQ('D1'), .13, att=.5, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 31.0, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 31.02, .07)
B['timp'].add(S.timpani(FQ('D1'), 2.0, 1.0), 32.3, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 32.32, .07)
trem_pad(32.4, 35.2, ['D3', 'F3', 'A3'], .05, 6.5)
solo(31.8, 'A4', 1.8, .06, att=.5, bright=900); solo(33.4, 'F4', 1.8, .06, att=.5, bright=900)
# ================================================================== 35.4 - 38.7  do not covet your neighbor's house or wife (20:17): a hushed unease, Bb sus, a stroke at 36.4, a high lone string
pad(35.4, 39.1, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.9, bright=900)
drone(35.4, 39.2, FQ('Bb1'), .11, att=.9, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), 36.4, .08)
solo(36.7, 'C5', 1.8, .06, att=.5, bright=900); solo(37.6, 'Db5', 1.6, .06, att=.5, bright=900)
# ================================================================== 38.7 - 41.8  or anything that is his (20:17): D minor, a stroke at 38.95, a lone string, a held hush before the third scene
pad(38.7, 42.2, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(38.7, 42.3, FQ('D1'), .12, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 38.95, .07)
solo(39.5, 'A4', 1.8, .06, att=.5, bright=900)
trem_pad(40.6, 42.2, ['D3', 'F3', 'A3'], .04, 6.0)
# ================================================================== 41.8 - 45.4  the people saw thunder, lightning and a smoking mountain (20:18): a D-minor storm, a deep boom at "thunder" 42.7, strokes at 43.75 and 44.55, brass for the lightning, a rising tremolo
pad(41.8, 45.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.4, bright=1100)
drone(41.8, 45.9, FQ('D1'), .16, att=.4, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 42.7, .14); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 42.72, .11)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 43.75, .09); B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 44.55, .09)
trem_pad(42.0, 45.3, ['D3', 'F3', 'A3'], .07, 7.5)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1500), 43.5, .07, pan=-.2 + .1 * (nn(m_) % 4))
choir(43.0, 45.6, ['D4', 'F4', 'A4'], .12, 'oo', att=.9)
# ================================================================== 45.4 - 48.8  they stood far off, afraid (20:18): a trembling Bb minor, fast tremolo strings, rolling timpani, booms at 46.0 and 47.3
pad(45.4, 49.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.4, bright=1000)
drone(45.4, 49.3, FQ('Bb1'), .15, att=.4, rel=1.0)
trem_pad(45.5, 48.7, ['Db3', 'F3', 'Bb3'], .07, 8.5)
for k_, t_ in enumerate(np.arange(45.6, 48.6, .35)): B['timp'].add(S.timpani(FQ('Bb1'), 1.0, .8), float(t_), .03 + .004 * k_)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 46.0, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 47.3, .10)
solo(46.6, 'F5', 1.8, .06, att=.4, bright=900); solo(47.6, 'Db5', 1.4, .06, att=.4, bright=900)
# ================================================================== 48.8 - 52.9  they told Moses: you speak to us, not God, or we will die (20:19): the tremble thins to a D-minor hush, lone strings, a stroke at 50.2, a low boom at "die" 52.2
pad(48.8, 53.3, ['D2', 'A2', 'D3', 'F3'], .28, att=1.0, bright=900)
drone(48.8, 53.4, FQ('D1'), .12, att=1.0, rel=1.0)
solo(49.6, 'A4', 1.8, .06, att=.5, bright=900); solo(50.4, 'F5', 1.8, .06, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 50.2, .06)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 52.2, .08); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 52.22, .07)
# ================================================================== 52.9 - 55.8  Moses said: do not be afraid (20:20): the pad turns to F major, a warm choir at "do not be afraid" 54.4, bells, a rolling figure
pad(52.9, 56.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.8, bright=1400)
drone(52.9, 56.3, FQ('F1'), .12, att=.8, rel=1.0)
choir(53.2, 54.5, ['F3', 'A3', 'C4'], .10, 'oo', att=.6); choir(54.4, 56.4, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=.5)
solo(53.7, 'C5', 1.8, .07, att=.5, bright=1200); arp(54.0, 55.8, 41, 4, .06, .48)
bell(54.6, 'C6', .05, d=4.6); bell(55.0, 'F6', .05, d=4.6); bell(55.4, 'A6', .05, d=4.6)
# ================================================================== 55.8 - 58.6  God has come to test you, so that you will not sin (20:20): a full F-major peak with brass, timpani and a sub boom at the last flash 56.5, bells
pad(55.8, 59.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1700)
drone(55.8, 59.1, FQ('F1'), .14, att=.5, rel=1.0)
choir(56.0, 59.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .21, 'ah', att=.6)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.6, peak=1900), 56.4, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 56.5, .12); B['sub'].add(S.sub_boom(FQ('F1'), 3.0), 56.52, .10)
bell(56.9, 'C6', .06, d=4.6); bell(57.5, 'F6', .06, d=4.6); bell(58.0, 'A6', .06, d=4.6)
# ================================================================== 58.6 - 60.6  the voice fades: a warm release into the reflection, choir and bells, a long F chord
pad(58.6, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(58.6, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(58.8, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(58.9, 'A6', .06, d=4.6); bell(59.6, 'C7', .06, d=4.6); bell(60.2, 'F6', .05, d=4.4)
solo(59.0, 'C5', 2.0, .08, att=.7, bright=1300); pno(59.2, 'F5', 2.2, .05, .42)

'''
s = s[:a] + story + s[b:]
for bad in ('out69', 'Episode 69', 'Exodus 19', "ram's horn", 'treasured'):
    assert bad not in s, bad
open(M + 'compose70_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose69_sfx.py').read()
s = s.replace('out69', 'out70')
s = rep(s, 'Episode 69 ambience', 'Episode 70 ambience')
s = rep(s, 'world69.js, main69.js, reflect69.js).', 'world70.js, main70.js, reflect70.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 20). Times follow data70.py (B, FLS) / world70.js / main70.js / reflect70.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 67.6, 72.4, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep70 narration (h1 61.8, h2 67.6, h3 72.4, h4 78.4)
FLS = @@FLS@@
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 41.8, .055, 2.0)                                                                                                     # the wind of the storm on Sinai
wind_bed(41.8, 61.0, .08, 2.0)                                                                                                     # the wind that rises while the people stand far off
fire_bed(3.3, 60.6, [(0, 0), (2.0, .035), (30.0, .04), (38.0, .06), (48.0, .08), (52.0, .06), (57.3, 0)], 1.2)                     # the fire on the mountain
fire_bed(16.0, 21.4, [(0, 0), (1.0, .02), (4.2, .02), (5.4, 0)], 1.0)                                                              # the camp lamps of the sabbath
murmur_bed(20.8, 41.6, .02, 1.0)                                                                                                   # the people listening
murmur_bed(41.8, 58.6, .035, 1.0)                                                                                                  # the people in fear
light_hum(23.8, 27.7, [(0, 0), (1.0, .03), (2.9, .03), (3.9, 0)], 1.0)                                                             # the promise of the land
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 6.9  God spoke (20:1-2): the first flash and a thunder roll that carries the voice, a low breath, a swell at "I am the LORD", a chime and a sparkle for "out of slavery"
SFX.add(sfx_low(), 0.5, .05, 0); SFX.add(sfx_grow(2.4), 1.5, .05, 0); SFX.add(sfx_cloth(.9), 2.4, .015, 0)
SFX.add(sfx_chime(), 3.6, .04, 0); SFX.add(sparkle(1.0, 4), 3.8, .06, 0); SFX.add(sfx_cloth(.9), 5.4, .012, .1)
# 6.9 - 13.4  no other gods (20:3), no idols, do not bow (20:4-5): a low note, stone, a breath
SFX.add(sfx_low(), 7.2, .04, 0); SFX.add(sfx_stone(), 10.0, .03, 0); SFX.add(sfx_low(), 11.0, .03, 0); SFX.add(sfx_cloth(.9), 11.4, .012, .1)
# 13.4 - 20.8  the LORD's name (20:7), the sabbath (20:8-10): a low note, a chime and a sparkle for the sabbath, a swell, chimes for the seventh day
SFX.add(sfx_low(), 13.7, .04, 0); SFX.add(sfx_chime(), 16.5, .04, 0); SFX.add(sparkle(1.0, 16), 16.7, .06, 0); SFX.add(sfx_grow(2.6), 17.6, .04, 0)
SFX.add(sfx_chime(), 18.6, .04, 0); SFX.add(sfx_chime(), 19.6, .05, 0); SFX.add(sparkle(1.0, 19), 19.8, .07, 0)
# 20.8 - 27.7  father and mother (20:12): cloth, a chime, a few steps, a swell, chimes and a sparkle at "the land"
SFX.add(sfx_cloth(.9), 21.2, .015, 0); SFX.add(sfx_chime(), 22.4, .03, 0)
for k_ in range(5): SFX.add(sfx_step(), 22.8 + .3 * k_, .009, -.3 + .15 * k_)
SFX.add(sfx_grow(2.8), 24.3, .05, 0); SFX.add(sfx_chime(), 25.3, .05, 0); SFX.add(sparkle(1.0, 25), 25.5, .07, 0); SFX.add(sfx_chime(), 26.4, .04, 0); SFX.add(sfx_cloth(.9), 27.0, .012, 0)
# 27.7 - 35.4  do not kill, adultery, steal, false witness (20:13-16): a heavy beat and a low note on each "do not", a slow heartbeat, a riser into the last command
for t_, f_ in ((28.5, 50), (29.8, 56), (31.1, 52), (32.4, 50), (33.3, 56)): SFX.add(sfx_thump(f_, 1.4, .8), t_, .045, 0)
SFX.add(sfx_low(), 28.4, .04, 0); SFX.add(sfx_low(), 31.0, .035, 0); SFX.add(sfx_low(), 32.3, .035, 0)
SFX.add(sfx_cloth(.9), 30.2, .015, .1); SFX.add(sfx_heartbeat(3.0), 33.4, .013, 0); SFX.add(sfx_riser(2.0), 34.0, .03, 0)
# 35.4 - 41.8  do not covet (20:17): a low note, a heavy beat, cloth, a heartbeat, a riser into the third scene
SFX.add(sfx_low(), 36.4, .04, 0); SFX.add(sfx_thump(48, 1.4, .8), 36.5, .04, 0); SFX.add(sfx_cloth(.9), 37.0, .015, 0); SFX.add(sfx_heartbeat(3.0), 37.4, .012, 0)
SFX.add(sfx_low(), 38.9, .035, 0); SFX.add(sfx_thump(52, 1.2, .8), 39.0, .035, 0); SFX.add(sfx_riser(2.0), 40.2, .035, 0); SFX.add(sfx_breath(1.4), 41.0, .012, 0)
# 0 - 60.6  the voice of God is thunder: a roll for every flash (22), the first one starts a hair before its light
TH = [(.10, 4.6, .20, -.2), (.10, 3.6, .14, .2), (.10, 3.4, .12, -.1), (.10, 3.4, .12, .1), (.10, 3.4, .11, -.2), (.10, 3.2, .11, .25), (.10, 3.4, .11, -.15), (.10, 3.0, .08, .15),
      (.10, 3.0, .09, -.25), (.10, 3.6, .13, .2), (.10, 3.2, .11, 0), (.10, 3.2, .11, -.2), (.10, 3.4, .11, .2), (.10, 3.2, .10, -.1), (.10, 4.6, .20, 0), (.10, 3.6, .15, .15),
      (.10, 3.4, .13, -.2), (.10, 3.8, .15, .2), (.10, 3.6, .14, -.1), (.10, 3.4, .12, .1), (.10, 3.0, .09, -.15), (.10, 4.6, .17, 0)]
assert len(TH) == len(FLS)
for tf_, (dl_, d_, g_, p_) in zip(FLS, TH):
    SFX.add(sfx_thunder(d_), tf_ + (-.1 if tf_ == FLS[0] else dl_), g_, p_)
    SFX.add(sfx_burst(.5), tf_ + .02, .03, 0)
# 41.8 - 48.8  the people saw thunder, lightning and a smoking mountain, and stood far off, afraid (20:18): a deep rumble at "thunder", the cloud and smoke gather, the people step back at 45.4
SFX.add(sfx_rumble(4.4), 42.8, .28, 0)
SFX.add(sfx_grow(2.4), 43.6, .06, 0); SFX.add(sfx_swirl(3.0), 44.0, .04, 0)
for k_ in range(8): SFX.add(sfx_step(), 45.5 + .22 * k_, .010, -.3 + .08 * k_)
for k_, t_ in enumerate((45.6, 46.3, 47.0, 47.8)): SFX.add(sfx_cloth(.9), t_, .022, -.3 + .2 * k_)
SFX.add(sfx_rumble(3.6), 46.1, .30, 0); SFX.add(sfx_earth(1.0), 46.2, .012, .1)
for k_, t_ in enumerate(np.arange(46.4, 48.6, .2)): SFX.add(sfx_clink(k_ % 3), float(t_), .006, -.5 + .1 * (k_ % 11))
SFX.add(sfx_stone(), 47.0, .03, -.2); SFX.add(sfx_stone(), 47.9, .03, .2); SFX.add(sfx_bleat(), 47.2, .010, .3); SFX.add(sfx_camel_grunt(), 48.2, .008, 0)
# 48.8 - 52.9  they told Moses (20:19): cloth, a few steps, a low note at "we will die"
SFX.add(sfx_cloth(.9), 49.2, .02, -.1); SFX.add(sfx_cloth(.9), 50.4, .015, .1)
for k_ in range(4): SFX.add(sfx_step(), 49.6 + .3 * k_, .008, .3 - .15 * k_)
SFX.add(sfx_low(), 52.2, .04, 0); SFX.add(sfx_thump(48, 1.6, .8), 52.3, .04, 0); SFX.add(sfx_breath(1.4), 52.6, .010, 0)
# 52.9 - 55.8  Moses said: do not be afraid (20:20): a low warm note, cloth, a breath, a chime and a sparkle at "do not be afraid"
SFX.add(sfx_low(), 53.2, .03, 0); SFX.add(sfx_cloth(.9), 53.6, .015, 0); SFX.add(sfx_breath(1.4), 54.0, .010, 0)
SFX.add(sfx_chime(), 54.6, .04, 0); SFX.add(sparkle(1.0, 54), 54.8, .05, 0)
# 55.8 - 60.6  God has come to test you, so that you will not sin (20:20): a swell, chimes and a sparkle, the voice fades
SFX.add(sfx_grow(2.4), 55.9, .05, 0); SFX.add(sfx_chime(), 57.0, .05, 0); SFX.add(sparkle(1.0, 57), 57.2, .06, 0); SFX.add(sfx_chime(), 58.0, .04, 0)
SFX.add(sfx_cloth(.9), 59.6, .02, 0); SFX.add(sfx_low(), 59.2, .03, 0); SFX.add(sfx_chime(), 59.0, .04, 0); SFX.add(sparkle(1.0, 59), 59.4, .06, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
scene = rep(scene, '@@FLS@@', repr(FLS))
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep69 narration)', '# the reflection (shared set, re-timed to the Ep70 narration)')
for bad in ('Ep69', 'out69', 'world69', 'reflect69', 'Episode 69', 'Exodus 19', 'RINGS'):
    assert bad not in s, bad
open(M + 'compose70_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix69.py').read()
s = rep(s, 'Episode 69 final mix', 'Episode 70 final mix')
s = s.replace('out69', 'out70').replace('out_ep69', 'out_ep70').replace('ep69_', 'ep70_').replace('(Ep69, first pass', '(Ep70, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = " + repr(PLACE) + "\n")
XM = "[(0, 0), (0.2, 0), (0.8, 1.5), (3.0, 1.5), (3.6, 0), (41.4, 0), (42.0, 1.0), (48.6, 1.0), (49.4, 0), (55.6, 0), (56.0, 2.5), (58.6, 2.5), (59.4, 0), (72.4, 0), (72.8, -4.0), (75.8, -4.0), (76.4, 0), (78.0, 0), (78.4, -4.5), (81.9, -4.5), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XS = "[(0, 0), (0.2, 0), (0.8, -3.0), (3.0, -3.0), (3.6, 0), (41.4, 0), (42.0, -8.5), (48.6, -8.5), (49.4, -2.5), (55.6, -2.5), (56.0, -7.0), (58.6, -7.0), (59.6, -3.0), (61.0, 0), (72.4, 0), (72.8, -4.5), (75.8, -4.5), (76.4, 0), (78.0, 0), (78.4, -4.0), (81.9, -4.0), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]"
XA = "[(0, 0), (41.4, 0), (42.0, -2.0), (48.6, -2.0), (49.4, 0), (55.6, 0), (56.0, -3.0), (58.6, -3.0), (59.6, 0), (90, 0)]"
old = re.search(r"_XM = \[.*?\]\n", s).group(0); s = s.replace(old, "_XM = " + XM + "\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0); s = s.replace(old, "_XS = " + XS + "\n")
old = re.search(r"_XA = \[.*?\]\n", s).group(0); s = s.replace(old, "_XA = " + XA + "\n")
for bad in ('ep69', 'out69', 'Ep69'):
    assert bad not in s, bad
open(M + 'mix70.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp69.py').read().replace('Ep69 (script unchanged', 'Ep70 (script unchanged', 1)
s = s.replace('out69', 'out70').replace('ep69_', 'ep70_')
assert 'out69' not in s and 'ep69' not in s and 'Ep69' not in s, 'lowtp69 has Ep69-specific paths'
open(M + 'lowtp70.py', 'w').write(s)
print('ok')
