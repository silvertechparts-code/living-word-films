"""Derive the Episode 48 audio scripts from Episode 47's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose48_music.py, compose48_sfx.py and mix48.py.  Run from anywhere:  python3 mk_audio48.py
"""
import re
M47 = '/home/claude/music/'

# ---------------------------------------------------------------- music
s = open(M47 + 'compose47_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 48 (Genesis 48, Jacob Blesses Two Boys) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): Joseph brings his two sons to the sick father at golden hour; Jacob gathers his strength and sits up (a1, tender, a lift as he rises) -> 'your two sons are mine' (a2, warm) -> his eyes are dim, 'who are these?' and 'my sons, whom God gave me' (b1, a hush then a lift) -> 'I never thought to see your face again, and God has shown me your children too' (b2, the emotional peak of the story) -> the firstborn at the right hand (soft expectancy) -> the hands cross (c1, a ritual suspense: tremolo strings, soft timpani) -> the prayer to the God who has been his shepherd (c2, reverent choir) -> Joseph objects (d1, tension) -> 'I know, my son' (resolving, brass) -> 'I am dying, but God will be with you' (d2, a hush, then a warm settle) -> the reflection (same hopeful rise as every episode) -> the question chord.
Outputs: out48/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out47', 'out48')
a = s.index('# ================================================================== 0 - 7.8')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 7.7  Joseph brings Manasseh and Ephraim to his sick father (48:1); Jacob gathers his strength and sits up (48:2): tender, a lift as he rises
drone(0, 8.0, FQ('F1'), .14, att=1.2, rel=1.8)
pad(0.2, 3.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1300)
bell(0.9, 'C6', .10, d=4.6); solo(1.6, 'A4', 2.6, .14, att=.6, bright=1200); arp(2.0, 3.9, 41, 4, .06, .42); B['timp'].add(S.timpani(FQ('F1'), 1.8, .6), 2.6, .09)
pad(3.7, 7.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .26, att=.8, bright=1000)
pad(5.2, 8.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.5, bright=1700)                 # he sits up
choir(4.4, 7.8, ['F3', 'A3', 'C4'], .18, 'oo', att=1.3); bell(5.4, 'F6', .11, d=4.4); solo(5.6, 'D5', 2.2, .14, att=.4, bright=1500)
# ================================================================== 7.6 - 12.8  'your two sons are mine, as Reuben and Simeon are' (48:5): warm
pad(7.6, 13.2, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .36, att=.6, bright=1800)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 2.8, att=.5, rel=1.3, peak=1700), 7.9, .11, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .7), 7.8, .12); bell(8.2, 'A6', .12, d=4.4); solo(8.4, 'C5', 2.4, .16, att=.4, bright=1700); pno(9.6, 'A5', 2.2, .10, .5)
choir(9.0, 12.9, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=1.0); bell(10.8, 'C7', .09, d=4.4); pno(11.2, 'F5', 2.2, .09, .46)
# ================================================================== 12.7 - 19.7  his eyes were dim: 'who are these?' (48:8); 'my sons, whom God has given me' (48:9): a hush, then a lift
pad(12.7, 16.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.9, bright=900)
drone(12.7, 16.2, FQ('D1'), .10, att=1.2, rel=1.6)
solo(13.2, 'A4', 2.6, .14, att=.5, bright=950); pno(14.0, 'D5', 2.2, .08, .42); bell(14.6, 'A6', .07, d=4.6)
pad(15.8, 19.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.7, bright=1700)
choir(16.4, 19.6, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.2); bell(17.0, 'F6', .12, d=4.4); solo(17.2, 'D5', 2.2, .16, att=.4, bright=1500); pno(18.2, 'F5', 2.2, .10, .48)
# ================================================================== 19.5 - 27.4  'I never thought I would see your face again, and God has shown me your children too' (48:11); Joseph bows (48:12): the warm peak
pad(19.5, 27.6, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .42, att=.6, bright=1900)
choir(19.8, 27.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'C4', 'F4', 'A4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1800), 20.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 19.8, .14); bell(20.2, 'A6', .12, d=4.4); solo(20.4, 'C5', 2.4, .17, att=.4, bright=1800); arp(21.2, 24.4, 41, 4, .08, .46)
pno(22.4, 'A5', 2.2, .10, .5); bell(23.0, 'C7', .10, d=4.4); solo(24.4, 'F5', 2.4, .14, att=.4, bright=1700); bell(25.2, 'F6', .09, d=4.4); pno(26.0, 'C6', 2.0, .08, .46)
# ================================================================== 27.2 - 31.2  Joseph sets Manasseh at Jacob's right hand and Ephraim at his left (48:13): soft expectancy
pad(27.2, 31.8, ['C2', 'G2', 'C3', 'E3', 'G3'], .28, att=.9, bright=1300)
solo(28.4, 'G4', 2.4, .12, att=.5, bright=1100); pno(28.0, 'E5', 2.2, .08, .44); bell(29.4, 'G6', .08, d=4.6)
# ================================================================== 31.0 - 35.7  he crossed his hands, his right on Ephraim the younger (48:14): a ritual suspense
pad(31.0, 36.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.8, bright=900)
drone(31.0, 36.0, FQ('D1'), .13, att=1.2, rel=1.6)
trem_pad(31.4, 35.6, ['D3', 'A3', 'F4'], .06, 5.4)
for k_, t_ in enumerate((31.2, 32.4, 33.6, 34.8)): B['timp'].add(S.timpani(FQ('D1'), 1.4, .5), t_, .07 + .01 * k_)
solo(32.6, 'F4', 2.6, .13, att=.5, bright=900); bell(33.2, 'D6', .09, d=4.6); pno(34.0, 'A4', 2.2, .07, .40); bell(35.0, 'F6', .10, d=4.4)
# ================================================================== 35.5 - 41.9  the prayer: 'the God who has been my shepherd all my life, bless the boys' (48:15-16): reverent
pad(35.5, 42.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.9, bright=1500)
choir(36.0, 41.8, ['F3', 'A3', 'C4', 'F4'], .30, 'oo', att=1.2)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.5, peak=1500), 38.0, .08, pan=-.2 + .1 * (nn(m_) % 4))
bell(36.4, 'F6', .12, d=4.4); pno(37.0, 'A5', 2.2, .09, .46); solo(37.6, 'C5', 2.4, .15, att=.5, bright=1500); bell(39.0, 'A6', .10, d=4.4); pno(40.0, 'F5', 2.2, .08, .44)
# ================================================================== 41.7 - 45.9  Joseph objects: 'this is the firstborn' (48:17-18): tension
pad(41.7, 46.1, ['D2', 'A2', 'D3', 'F3'], .30, att=.7, bright=800)
drone(41.7, 46.2, FQ('D1'), .15, att=1.0, rel=1.4)
trem_pad(42.0, 45.8, ['D3', 'A3', 'F4'], .06, 5.8)
for k_, t_ in enumerate((42.2, 43.2, 44.2, 45.2)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * k_)
solo(42.8, 'F4', 2.4, .13, att=.5, bright=850); pno(44.0, 'A4', 2.2, .07, .40)
# ================================================================== 45.7 - 51.7  'I know, my son': he too will be great, but his younger brother will be greater (48:19): resolving, brass
pad(45.7, 52.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.6, bright=1700)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1800), 46.0, .14, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 45.9, .14); choir(46.2, 51.6, ['F3', 'Bb3', 'D4', 'F4'], .28, 'ah', att=.9); bell(46.4, 'F6', .12, d=4.4)
solo(47.0, 'D5', 2.4, .16, att=.4, bright=1700); arp(47.8, 50.8, 34, 4, .08, .46); pno(49.0, 'F5', 2.2, .09, .48); bell(49.8, 'C7', .09, d=4.4)
# ================================================================== 51.5 - 58.3  'I am dying, but God will be with you and bring you back to the land of your fathers' (48:21): a hush, then a warm settle
pad(51.5, 55.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=1.0, bright=1000)
drone(51.5, 55.8, FQ('D1'), .11, att=1.4, rel=1.6)
solo(52.2, 'A4', 2.6, .14, att=.6, bright=1000); pno(53.0, 'D5', 2.2, .08, .42); solo(54.0, 'F4', 2.4, .13, att=.6, bright=1000); bell(54.4, 'D6', .09, d=4.6)
pad(55.6, 61.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=1500)
choir(55.8, 61.0, ['F3', 'A3', 'C4', 'F4'], .24, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 55.6, .14); bell(55.9, 'F6', .12, d=4.4); solo(56.2, 'C5', 2.4, .15, att=.5, bright=1400); pno(57.4, 'A5', 2.2, .09, .46); bell(58.4, 'C7', .10, d=4.4)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1600), 57.6, .09, pan=-.2 + .1 * (nn(m_) % 4))

'''
s = s[:a] + story + s[b:]
open(M47 + 'compose48_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M47 + 'compose47_sfx.py').read()
s = s.replace('Episode 47 ambience', 'Episode 48 ambience').replace('out47', 'out48')
s = s.replace('(g11/src/world46.js, main46.js, reflect46.js)', '(g11/src/world48.js, main48.js, reflect48.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 47)')
b = s.index('# the reflection (shared set, re-timed to the Ep47 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 48). Times follow world48.js / main48.js / reflect48.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 66.8, 72.6, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep48 narration (h1 61.8, h2 66.8, h3 72.6, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8); bird_bed(0.2, 24.0, .04, .02, 5)                                    # Goshen at golden hour
cricket_bed(20.0, 62.0, [(0, 0), (6.0, .02), (24.0, .03), (40.0, .03), (41.0, .03)], 2.5)         # sunset to dusk
fire_bed(1.0, 59.8, [(0, 0), (3.0, .016), (55.0, .016), (58.8, 0)], 1.2)                           # the lamps by Jacob's bed
wind_bed(60.5, 90.4, .07, 2.0)                                                                  # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)   # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                             # a calm evening
# 0 - 7.7  Joseph brings his two sons (48:1); Jacob gathers his strength and sits up (48:2)
for k_ in range(8): SFX.add(sfx_step(), .5 + .27 * k_, .010 - .0003 * k_, -.5 + .12 * k_)
for k_ in range(6): SFX.add(sfx_step(), .8 + .31 * k_, .007, .3 - .1 * k_)
SFX.add(sfx_bleat(), .9, .008, -.4); SFX.add(sfx_bleat(), 2.3, .007, -.3)
SFX.add(sfx_cloth(1.4), 3.7, .04, 0); SFX.add(sfx_creak(1.2), 4.0, .03, 0); SFX.add(sfx_low(), 3.8, .04, 0); SFX.add(sfx_grow(2.2), 4.4, .06, 0); SFX.add(sfx_chime(), 5.3, .07, 0)
SFX.add(sfx_cloth(.9), 6.0, .03, .1)
# 7.6 - 12.8  'your two sons are mine' (48:5)
SFX.add(sfx_chime(), 8.1, .08, 0); SFX.add(sfx_cloth(.9), 8.6, .03, 0); SFX.add(sfx_low(), 10.4, .03, 0); SFX.add(sfx_cloth(.9), 11.2, .025, .1)
# 12.7 - 19.7  his eyes were dim; 'who are these?' (48:8); 'my sons, whom God gave me' (48:9)
SFX.add(sfx_low(), 12.9, .04, 0); SFX.add(sfx_cloth(.9), 13.4, .025, 0); SFX.add(sfx_cloth(.9), 15.2, .03, 0)
SFX.add(sfx_chime(), 17.1, .09, 0); SFX.add(sparkle(1.0, 481), 17.3, .07, 0)
# 19.5 - 27.4  'I never thought I would see your face again' (48:11); the embrace; Joseph bows (48:12)
SFX.add(sfx_grow(2.4), 20.0, .08, 0); SFX.add(sfx_cloth(1.2), 20.4, .04, 0); SFX.add(sfx_chime(), 20.4, .10, 0); SFX.add(sparkle(1.0, 482), 20.6, .09, 0)
SFX.add(sfx_cloth(.9), 24.2, .03, 0); SFX.add(sfx_chime(), 25.2, .08, 0)
# 27.2 - 31.2  the boys take their places (48:13)
for k_ in range(3): SFX.add(sfx_step(), 27.2 + .22 * k_, .008, -.1 + .1 * k_)
SFX.add(sfx_cloth(.9), 28.4, .03, 0); SFX.add(sfx_chime(), 29.5, .05, 0)
# 31.0 - 35.7  he crossed his hands (48:14)
SFX.add(sfx_low(), 31.2, .05, 0); SFX.add(sfx_heartbeat(3.0), 31.4, .018, 0); SFX.add(sfx_cloth(1.0), 32.0, .04, 0); SFX.add(sfx_cloth(1.0), 33.0, .04, 0)
SFX.add(sfx_chime(), 33.4, .08, 0); SFX.add(sparkle(1.0, 483), 33.6, .07, 0)
# 35.5 - 41.9  the prayer (48:15-16)
SFX.add(sfx_grow(2.6), 36.6, .10, 0); SFX.add(sfx_chime(), 36.8, .10, 0); SFX.add(sparkle(1.0, 484), 37.0, .08, 0); SFX.add(sfx_cloth(.9), 38.0, .02, 0); SFX.add(sfx_chime(), 39.4, .08, 0)
# 41.7 - 45.9  Joseph objects (48:17-18)
SFX.add(sfx_low(), 42.2, .05, 0); SFX.add(sfx_cloth(.9), 43.4, .03, 0); SFX.add(sfx_low(), 44.4, .04, 0)
# 45.7 - 51.7  'I know, my son' (48:19)
SFX.add(sfx_grow(2.4), 46.0, .09, 0); SFX.add(sfx_chime(), 46.2, .10, 0); SFX.add(sparkle(1.0, 485), 46.4, .08, 0); SFX.add(sfx_cloth(.9), 48.6, .03, 0); SFX.add(sfx_chime(), 49.4, .07, 0)
# 51.5 - 58.3  'I am dying, but God will be with you' (48:21)
SFX.add(sfx_low(), 51.8, .05, 0); SFX.add(sfx_cloth(1.4), 53.0, .04, 0); SFX.add(sfx_heartbeat(3.4), 52.8, .020, 0); SFX.add(sfx_chime(), 54.0, .07, 0)
SFX.add(sfx_cloth(.9), 54.0, .03, 0); SFX.add(sfx_thump(80, .6, .3), 54.4, .02, 0)
SFX.add(sfx_grow(2.4), 55.6, .08, 0); SFX.add(sfx_chime(), 55.8, .10, 0); SFX.add(sparkle(1.0, 486), 56.0, .09, 0); SFX.add(sfx_chime(), 58.6, .09, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep47 narration)', '# the reflection (shared set, re-timed to the Ep48 narration)')
open(M47 + 'compose48_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M47 + 'mix47.py').read()
s = s.replace('Episode 47 final mix', 'Episode 48 final mix').replace('out47', 'out48').replace('out_ep47', 'out_ep48').replace('ep47_', 'ep48_')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 7.6, 'b1': 12.8, 'b2': 19.6, 'c1': 26.4, 'c2': 36.6, 'd1': 42.2, 'd2': 51.8, 'h1': 61.8, 'h2': 66.8, 'h3': 72.6, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
# Ep48 level pass (h3 gap was 9.9 dB at the Ep47 dips): deeper dips under h3 (72.8-76.3 s)
s = s.replace("_XM = [(0, 0), (72.4, 0), (72.8, -2.0), (76.3, -2.0),", "_XM = [(0, 0), (72.4, 0), (72.8, -4.0), (76.3, -4.0),")
s = s.replace("_XS = [(0, 0), (72.4, 0), (72.8, -3.0), (76.3, -3.0),", "_XS = [(0, 0), (72.4, 0), (72.8, -4.5), (76.3, -4.5),")
assert "(72.8, -4.0)" in s and "(72.8, -4.5)" in s
open(M47 + 'mix48.py', 'w').write(s)
print('ok')
