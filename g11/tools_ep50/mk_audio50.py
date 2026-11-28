"""Derive the Episode 50 audio scripts from Episode 49's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose50_music.py, compose50_sfx.py and mix50.py.  Run from anywhere:  python3 mk_audio50.py
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose49_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 50 (Genesis 50, God Meant It for Good) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the low mourning hush at Jacob's bed (a1) -> Pharaoh's leave, a hopeful hush (a2) -> the great company goes up, a slow solemn march with timpani and brass (b1) -> the burial at Machpelah, a solemn choir (b2) ->
the brothers' fear, tremolo tension (c1) -> Joseph weeps, tender (c2) -> 'you meant evil, God meant it for good', the warm peak of the story (d1) -> 'I will provide for you', warm (d2) -> Joseph's last words, settling, soft and hopeful (e1) -> the reflection and question as before.
Outputs: out50/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out49', 'out50')
a = s.index("# ================================================================== 0 - 6.7  the twelve sons come to the old man's bed")
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 6.8  Joseph falls on his father's face, weeps and kisses him; Egypt mourns (50:1-3): a low mourning hush
drone(0, 7.2, FQ('D1'), .15, att=1.2, rel=1.8)
pad(0.2, 7.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=1.2, bright=800)
solo(0.9, 'A4', 2.6, .13, att=.7, bright=900); bell(1.6, 'D6', .08, d=4.8); pno(3.2, 'F5', 2.2, .07, .40); solo(4.0, 'D5', 2.4, .12, att=.6, bright=900); bell(5.2, 'A6', .07, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 2.4, .07)
# ================================================================== 6.9 - 13.7  Joseph asks Pharaoh's leave to bury his father as he swore; Pharaoh says: go up (50:4-6): a hopeful hush
pad(6.9, 14.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.9, bright=1200)
choir(8.0, 13.4, ['F3', 'A3', 'C4'], .16, 'oo', att=1.4)
solo(7.6, 'D5', 2.4, .13, att=.5, bright=1200); pno(9.0, 'A4', 2.2, .08, .42); bell(10.0, 'F6', .09, d=4.6); solo(11.4, 'C5', 2.4, .13, att=.5, bright=1300); pno(12.4, 'F5', 2.2, .08, .44)
# ================================================================== 13.7 - 19.4  the great company goes up, with chariots and horsemen; they mourn seven days (50:7-10): a slow solemn march
pad(13.7, 19.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.6, bright=900)
drone(13.7, 19.8, FQ('D1'), .15, att=.8, rel=1.4)
for k_, t_ in enumerate((13.9, 14.9, 15.9, 16.9, 17.9, 18.9)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * (k_ % 3))
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.7, rel=1.5, peak=1300), 14.2, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(14.6, 'A4', 2.4, .13, att=.5, bright=1000); pno(16.2, 'F5', 2.2, .07, .40); bell(17.2, 'D6', .08, d=4.6); solo(17.8, 'F4', 2.4, .12, att=.6, bright=950)
# ================================================================== 19.4 - 24.2  they bury Jacob in the cave of Machpelah and return to Egypt (50:13-14): a solemn choir, then a soft turn homeward
pad(19.4, 24.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.9, bright=1000)
choir(19.6, 24.0, ['D3', 'F3', 'A3', 'D4'], .26, 'oo', att=1.2)
bell(20.2, 'A6', .10, d=4.6); solo(20.6, 'D5', 2.4, .13, att=.6, bright=1000); pno(21.6, 'F5', 2.2, .08, .42); B['timp'].add(S.timpani(FQ('D1'), 2.4, .6), 21.0, .08)
solo(22.6, 'A4', 2.2, .12, att=.6, bright=1000); bell(23.2, 'F6', .08, d=4.4)
# ================================================================== 24.25 - 32.5  the brothers fear Joseph will repay them and send word (50:15-17): tremolo tension
pad(24.2, 32.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=800)
drone(24.2, 32.9, FQ('D1'), .14, att=1.0, rel=1.4)
trem_pad(24.6, 32.2, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((25.0, 26.4, 27.8, 29.2, 30.6)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .012 * k_)
solo(25.6, 'F4', 2.4, .12, att=.5, bright=850); pno(27.4, 'A4', 2.2, .07, .40); bell(29.0, 'D6', .08, d=4.6); pno(30.8, 'F4', 2.2, .06, .38)
# ================================================================== 32.5 - 37.5  Joseph weeps when they speak; they fall before him (50:17-18): tender
pad(32.5, 38.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1100)
choir(33.0, 37.6, ['F3', 'A3', 'C4'], .20, 'oo', att=1.3)
solo(33.4, 'C5', 2.4, .13, att=.6, bright=1100); bell(34.2, 'A6', .09, d=4.6); pno(35.4, 'F5', 2.2, .07, .42); solo(36.0, 'A4', 2.4, .12, att=.6, bright=1100)
# ================================================================== 37.55 - 46.1  do not be afraid; you meant evil, God meant it for good, to save many lives (50:19-20): the warm peak of the story
pad(37.55, 46.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .46, att=.5, bright=1900)
choir(37.8, 45.8, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .32, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 38.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 37.6, .14); bell(38.2, 'F6', .12, d=4.4); solo(38.6, 'D5', 2.4, .16, att=.4, bright=1800); arp(39.4, 43.0, 41, 4, .08, .46)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=2000), 41.4, .14, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.8, .85), 41.3, .16); bell(41.5, 'A6', .13, d=4.4); solo(41.8, 'C5', 2.4, .18, att=.4, bright=1900); pno(43.0, 'A5', 2.2, .10, .5); bell(43.8, 'C7', .10, d=4.4); solo(44.4, 'F5', 2.4, .14, att=.4, bright=1800)
# ================================================================== 46.1 - 50.25  I will provide for you and your little ones; he spoke kindly (50:21): warm
pad(46.1, 50.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=1600)
choir(46.4, 50.4, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=1.0)
bell(46.8, 'F6', .10, d=4.6); solo(47.2, 'A4', 2.4, .14, att=.5, bright=1500); pno(48.4, 'C6', 2.0, .08, .44); bell(49.0, 'A6', .08, d=4.6)
# ================================================================== 50.25 - 60.6  Joseph lived 110 years; God will bring you up to the land he swore; carry up my bones (50:22-25): settling, soft, a hopeful dawn
pad(50.25, 61.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1300)
choir(50.6, 60.4, ['F3', 'A3', 'C4', 'F4'], .22, 'oo', att=1.4)
solo(51.0, 'C5', 2.6, .13, att=.7, bright=1200); pno(52.6, 'A5', 2.2, .08, .44); bell(53.6, 'F6', .10, d=4.6); solo(54.6, 'A4', 2.6, .12, att=.7, bright=1200)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.7, rel=1.5, peak=1500), 55.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, .7), 57.2, .10); bell(58.0, 'C7', .10, d=4.6); solo(58.4, 'F5', 2.4, .12, att=.7, bright=1300); bell(59.6, 'F6', .10, d=4.6)

'''
s = s[:a] + story + s[b:]
open(M + 'compose50_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose49_sfx.py').read()
s = s.replace('Episode 49 ambience', 'Episode 50 ambience').replace('out49', 'out50')
s = s.replace('(g11/src/world49.js, main49.js, reflect49.js)', '(g11/src/world50.js, main50.js, reflect50.js)')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 49)')
b = s.index('# the reflection (shared set, re-timed to the Ep49 narration)')
scene = r'''# ------------------------------------------------------------------ ambience and effects, scene by scene (Genesis 50). Times follow world50.js / main50.js / reflect50.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 91.1], [60, 61.8, 66.8, 72.6, 79.0, 85.0, 90.0]))   # shared reflection timings -> Ep50 narration (h1 61.8, h2 66.8, h3 72.6, h4 79.0)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8); bird_bed(6.8, 60.0, .035, .02, 5)                                   # a quiet night, then the daylight of Egypt and Goshen
cricket_bed(0.0, 8.0, [(0, 0), (1.0, .03), (5.6, .03), (8.0, 0)], 1.5)                             # dusk crickets at the bed
fire_bed(0.0, 7.4, [(0, 0), (1.0, .018), (6.0, .018), (7.4, 0)], 1.0)                              # the lamps by Jacob's bed
murmur_bed(3.2, 7.0, .035, 1.0)                                                                 # Egypt mourns
stream_bed(13.6, 17.4, [(0, 0), (.8, .03), (3.0, .03), (3.8, 0)], .8); stream_bed(21.9, 24.8, [(0, 0), (.8, .028), (2.2, .028), (2.9, 0)], .8)   # the ford
murmur_bed(16.8, 19.4, .03, 1.0); murmur_bed(24.3, 28.2, .028, 1.0)                              # the mourning at the halt; the brothers whisper
stream_bed(24.0, 50.4, [(0, 0), (1.5, .012), (25.0, .012), (26.4, 0)], 1.2)                      # the river bank
wind_bed(50.2, 60.6, .045, 2.0); bird_bed(50.0, 60.0, .06, .03, 9)                                # dawn
wind_bed(60.5, 90.4, .07, 2.0)                                                                  # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)   # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                             # a calm evening
# 0 - 6.8  Joseph falls on his father's face (50:1); Egypt mourns (50:3)
SFX.add(sfx_cloth(1.4), 1.3, .04, 0); SFX.add(sfx_creak(1.0), 1.8, .025, 0); SFX.add(sfx_heartbeat(3.0), 2.0, .014, 0)
for k_ in range(10): SFX.add(sfx_step(), 3.3 + .12 * k_, .008, -.5 + .1 * k_)
SFX.add(sfx_cloth(1.0), 4.4, .03, .2); SFX.add(sfx_low(), 6.0, .035, 0)
# 6.9 - 13.7  Pharaoh's court (50:4-6)
SFX.add(sfx_cloth(.9), 8.0, .03, .1); SFX.add(sfx_stone(), 9.2, .02, -.2); SFX.add(sfx_cloth(.9), 12.8, .03, 0); SFX.add(sfx_chime(), 12.2, .05, 0)
# 13.7 - 19.4  the company goes up (50:7-10); the halt
for k_ in range(22): SFX.add(sfx_step(), 13.8 + .14 * k_, .008, -.5 + .05 * k_)
for k_ in range(8): SFX.add(hoof(k_), 13.9 + .4 * k_, .018, .3 - .08 * k_)
SFX.add(sfx_planks(2.8), 14.0, .03, 0); SFX.add(sfx_roll(3.0), 13.9, .03, 0)
SFX.add(sfx_low(), 16.7, .05, 0); SFX.add(sfx_cloth(1.0), 17.8, .03, 0); SFX.add(sfx_chime(), 18.8, .05, 0)
# 19.4 - 24.3  the cave of Machpelah (50:13); they return (50:14)
SFX.add(sfx_stone(), 20.2, .04, 0); SFX.add(sfx_thump(60, 1.2, .4), 21.3, .03, 0); SFX.add(sfx_low(), 21.0, .04, 0); SFX.add(sfx_chime(), 21.6, .05, 0)
for k_ in range(10): SFX.add(sfx_step(), 22.0 + .22 * k_, .007, .3 - .06 * k_)
for k_ in range(3): SFX.add(hoof(k_), 22.2 + .5 * k_, .012, .2)
# 24.3 - 32.5  the brothers fear (50:15) and send word (50:16-17)
SFX.add(sfx_heartbeat(3.5), 24.4, .02, 0); SFX.add(sfx_cloth(.9), 26.0, .03, 0); SFX.add(sfx_low(), 27.6, .04, 0)
for k_ in range(4): SFX.add(sfx_step(), 28.6 + .3 * k_, .008, 0)
SFX.add(sfx_low(), 32.4, .04, 0)
# 32.5 - 37.5  Joseph weeps; they fall before him (50:17-18)
for k_ in range(10): SFX.add(sfx_step(), 34.0 + .12 * k_, .007, -.4 + .08 * k_)
SFX.add(sfx_cloth(1.0), 35.5, .04, -.2); SFX.add(sfx_cloth(1.0), 35.8, .035, .2); SFX.add(sfx_thump(80, .5, .25), 35.8, .012, 0); SFX.add(sfx_thump(80, .5, .25), 36.1, .010, 0)
# 37.55 - 46.1  do not be afraid; God meant it for good (50:19-20): the warm peak
SFX.add(sfx_chime(), 37.7, .06, 0); SFX.add(sfx_cloth(.9), 38.2, .03, 0)
SFX.add(sfx_grow(2.6), 41.3, .10, 0); SFX.add(sfx_chime(), 41.5, .10, 0); SFX.add(sparkle(1.0, 501), 41.7, .08, 0); SFX.add(sfx_chime(), 43.6, .07, 0); SFX.add(sparkle(1.0, 502), 44.3, .06, 0)
# 46.1 - 50.25  I will provide for you; he spoke kindly (50:21)
for k_ in range(6): SFX.add(sfx_step(), 46.8 + .3 * k_, .006, .3 - .1 * k_)
SFX.add(sfx_cloth(.9), 47.6, .03, 0); SFX.add(sfx_chime(), 48.6, .05, 0)
# 50.25 - 60.6  Joseph's last words (50:22-25)
SFX.add(sfx_chime(), 50.4, .05, 0); SFX.add(sfx_cloth(.9), 52.5, .03, 0); SFX.add(sfx_creak(1.0), 56.7, .02, 0); SFX.add(sfx_chime(), 55.2, .05, 0)
SFX.add(sfx_thump(120, .5, .3), 57.0, .014, 0); SFX.add(sfx_chime(), 58.6, .07, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = s.replace('# the reflection (shared set, re-timed to the Ep49 narration)', '# the reflection (shared set, re-timed to the Ep50 narration)')
open(M + 'compose50_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix49.py').read()
s = s.replace('Episode 49 final mix', 'Episode 50 final mix').replace('out49', 'out50').replace('out_ep49', 'out_ep50').replace('ep49_', 'ep50_').replace('(Ep49, first pass', '(Ep50, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.6, 'a2': 6.9, 'b1': 13.7, 'b2': 19.4, 'c1': 24.25, 'c2': 32.5, 'd1': 37.55, 'd2': 46.1, 'e1': 50.25, 'h1': 61.8, 'h2': 66.8, 'h3': 72.6, 'h4': 79.0, 'i': 85.3}\n"
s = s.replace(old, new)
open(M + 'mix50.py', 'w').write(s)
print('ok')
