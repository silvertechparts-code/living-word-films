"""Derive the Episode 69 audio scripts from Episode 68's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose69_music.py, compose69_sfx.py, mix69.py and lowtp69.py.  Run from anywhere:  python3 mk_audio69.py
Timeline (g11/tools_ep69/data69.py, cams69.py; narration words from vo/align/ep69_words.json):
0 the third month, Sinai (19:1) | 4.1 Israel camps before the mountain (19:2) | 6.2 Moses goes up to God, the LORD calls (19:3) | 9.5 "you saw what I did to Egypt, how I carried you" (19:4) | 13.8 if you obey and keep my covenant (19:5) |
16.2 my treasured possession | 18.3 a kingdom of priests | 19.9 a holy nation (19:6) | 22.0 Moses tells the elders (19:7) | 24.8 the people answer: we will do (19:8) | 28.8 wash your clothes, be ready for the third day (19:10-11) |
33.6 limits around the mountain: no one may touch it (19:12) | 37.3 only when the ram's horn sounds may they go up (19:13) | 41.8 the third morning: thunder, lightning (19:16) | 44.9 a thick cloud, a very loud horn (19:16) |
47.1 the whole camp trembled | 50.6 smoke covered Sinai, the LORD came down in fire (19:18) | 54.6 the mountain shook, the horn grew louder (19:18-19) | 55.6 Moses spoke | 56.9 God answered in thunder (19:19) | 60.6 reflection.
Lightning FLS and horn rings RINGS: data69.py.  Narration (placed starts): a1 0.4 | a2 6.2 | b1 13.8 | b2 22.0 | c1 28.8 | c2 33.6 | d1 41.8 | d2 50.6 | h1 61.8 | h2 68.2 | h3 72.4 | h4 78.4 | question 85.3.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose68_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 69 (Exodus 19, Sinai) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a dawn hush at the foot of Sinai in open D-minor fifths, a F-major opening for the camp, a climbing figure as Moses goes up and the golden light of the LORD's call,
a solemn Bb for the covenant that blooms into F major for "treasured possession", a swell of praise for "a kingdom of priests, a holy nation", a grounded D minor for the elders and a rising unison for "we will do",
a clean soft F for the washing, a tense Bb minor for the limits, a held suspended chord around the ram's horn, then the third morning: thunder in D minor, brass fifths and timpani for the thick cloud and the very loud horn,
a trembling Bb minor for the shaking camp, a hush and swell for the smoke and the fire, a pulled-back hush while Moses speaks, a full F-major peak when God answers in thunder, and a warm release
-> the reflection and question as before.
Outputs: out69/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out68', 'out69')
a = s.index('# ================================================================== 0 - 4.1  Jethro on the hill')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 4.1  the third month: a dawn hush at the foot of Sinai (19:1): D minor, open fifths, a lone string, far bells
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'A3'], .26, att=1.4, bright=850)
drone(0.0, 4.8, FQ('D1'), .12, att=1.4, rel=1.2)
solo(0.9, 'A4', 2.8, .08, att=.8, bright=850); bell(1.8, 'D6', .04, d=4.6); bell(3.1, 'A5', .035, d=4.6)
# ================================================================== 4.1 - 6.2  Israel camped before the mountain (19:2): the pad opens to F major, a soft choir, a bell run
pad(4.1, 6.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1300)
drone(4.1, 7.0, FQ('F1'), .12, att=.9, rel=1.0)
choir(4.3, 6.8, ['F3', 'A3', 'C4'], .12, 'oo', att=1.0)
bell(4.5, 'F6', .05, d=4.6); bell(5.4, 'A6', .05, d=4.6); solo(4.9, 'C5', 1.9, .07, att=.5, bright=1100)
# ================================================================== 6.2 - 9.5  Moses went up to God (19:3): a climbing D-minor figure, soft footfalls on timpani, a rising lone string
pad(6.2, 9.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.7, bright=1100)
drone(6.2, 10.0, FQ('D1'), .12, att=.7, rel=1.0)
arp(6.3, 9.5, 38, 3, .07, .48)
for t_ in (6.5, 7.3, 8.1, 8.9): B['timp'].add(S.timpani(FQ('D1'), 1.4, .8), t_, .035)
solo(6.6, 'D5', 1.8, .07, att=.5, bright=1100); solo(7.6, 'F5', 1.8, .07, att=.5, bright=1200); solo(8.5, 'A5', 1.6, .06, att=.5, bright=1300); bell(7.2, 'D6', .045, d=4.6)
# ================================================================== 9.5 - 13.8  the LORD called to him from the mountain: "you saw what I did to Egypt, how I carried you to myself" (19:3-4): golden light, F major, choir, a low brass fifth for the call
pad(9.5, 14.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.5, bright=1700)
drone(9.5, 14.2, FQ('F1'), .13, att=.5, rel=1.0)
choir(9.7, 13.9, ['F3', 'A3', 'C4', 'F4'], .14, 'ah', att=.8)
for m_ in ('F3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.2, peak=1300), 9.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 9.55, .06); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 9.57, .05)
bell(9.9, 'F6', .06, d=4.6); bell(10.6, 'A6', .05, d=4.6); bell(11.5, 'C7', .05, d=4.6); arp(10.4, 13.6, 41, 4, .07, .5)
# ================================================================== 13.8 - 16.1  if you obey me and keep my covenant (19:5): a solemn Bb, a soft choir, one bell for the covenant
pad(13.8, 16.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.6, bright=1200)
drone(13.8, 16.5, FQ('Bb1'), .12, att=.6, rel=1.0)
choir(14.0, 16.2, ['D4', 'F4', 'Bb4'], .12, 'oo', att=.9)
solo(14.6, 'F4', 1.8, .07, att=.5, bright=1100); bell(15.4, 'D6', .05, d=4.6)
# ================================================================== 16.1 - 18.2  you will be my treasured possession (19:5): the Bb blooms into F major, warm choir, bells on "treasured" and "possession"
pad(16.1, 18.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1900)
drone(16.1, 18.7, FQ('F1'), .13, att=.6, rel=1.0)
choir(16.3, 18.4, ['F3', 'A3', 'C4', 'F4'], .16, 'ah', att=.7)
bell(16.9, 'F6', .06, d=4.6); bell(17.35, 'A6', .06, d=4.6); pno(16.9, 'F5', 2.4, .05, .45)
# ================================================================== 18.2 - 22.0  a kingdom of priests, a holy nation (19:6): a swell of praise, F major, choir, brass and bells, the peak at "holy nation" 19.9
pad(18.2, 22.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=2000)
drone(18.2, 22.6, FQ('F1'), .15, att=.8, rel=1.0)
choir(18.3, 22.1, ['F3', 'A3', 'C4', 'F4', 'A4'], .19, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.4, peak=1900), 19.9, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 19.9, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 19.92, .07)
bell(18.4, 'C6', .05, d=4.6); bell(18.9, 'F6', .05, d=4.6); bell(20.0, 'A6', .06, d=4.6); bell(20.4, 'C7', .06, d=4.6); bell(21.4, 'F6', .05, d=4.6)
arp(18.4, 21.8, 41, 4, .07, .5)
# ================================================================== 22.0 - 24.8  Moses told the elders (19:7): grounded D minor, a gentle figure, a lone string
pad(22.0, 25.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.8, bright=1100)
drone(22.0, 25.4, FQ('D1'), .11, att=.8, rel=1.0)
arp(22.2, 24.8, 38, 3, .06, .46); solo(22.6, 'A4', 2.2, .07, att=.5, bright=1100); solo(24.0, 'F4', 1.8, .06, att=.5, bright=1100)
# ================================================================== 24.8 - 28.8  the people answered together: everything the LORD has said, we will do (19:8): a rising unison, F major, choir, the peak at "we will do" 27.1
pad(24.8, 29.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=1.0, bright=1700)
drone(24.8, 29.4, FQ('F1'), .13, att=1.0, rel=1.0)
choir(25.0, 28.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=1.0); arp(25.2, 28.4, 41, 4, .07, .5)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.3, peak=1700), 27.0, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 27.0, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 27.02, .06)
bell(26.2, 'C6', .05, d=4.6); bell(27.1, 'A6', .06, d=4.6); bell(27.6, 'C7', .06, d=4.6)
# ================================================================== 28.8 - 33.6  the LORD said: wash your clothes and be ready for the third day (19:10-11): clean and soft, a sus2 F, drops of bells, a quiet heartbeat to the third day
pad(28.8, 33.9, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1500)
drone(28.8, 34.0, FQ('F1'), .10, att=1.0, rel=1.0)
arp(29.0, 32.2, 41, 4, .055, .44)
bell(30.1, 'C6', .045, d=4.6); bell(30.5, 'A6', .04, d=4.6); bell(31.0, 'F6', .04, d=4.6); bell(31.5, 'C7', .04, d=4.6)
solo(31.2, 'C5', 2.0, .06, att=.6, bright=1100); solo(32.3, 'D5', 1.4, .06, att=.5, bright=1100)
for t_ in (31.9, 32.6, 33.3): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), t_, .035)
# ================================================================== 33.6 - 37.3  Moses set limits around the mountain: no one may touch it (19:12): tension, Bb minor, stakes on the timpani, a boom at "no one may touch it" 36.2
pad(33.6, 37.7, ['Bb1', 'F2', 'Bb2', 'Db3'], .30, att=.5, bright=900)
drone(33.6, 37.8, FQ('Bb1'), .13, att=.5, rel=1.0)
trem_pad(34.0, 37.3, ['Db3', 'F3', 'Bb3'], .05, 6.0)
for t_ in (34.1, 34.5): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .05)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 36.2, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 36.22, .06)
solo(34.8, 'F5', 2.0, .07, att=.5, bright=900); solo(36.6, 'Db5', 1.8, .07, att=.5, bright=900)
# ================================================================== 37.3 - 41.8  only when the ram's horn sounds may they go up (19:13): a held suspended chord, the horn alone at 39.3, then F opens
pad(37.3, 39.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.6, bright=1000)
drone(37.3, 39.5, FQ('Bb1'), .11, att=.6, rel=1.0)
solo(37.9, 'C5', 1.6, .06, att=.5, bright=1000)
pad(40.1, 42.3, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=.9, bright=1300)
drone(40.1, 42.4, FQ('F1'), .10, att=.9, rel=1.0)
choir(40.3, 42.1, ['F3', 'A3', 'C4'], .10, 'oo', att=.8); bell(40.6, 'F6', .045, d=4.6)
# ================================================================== 41.8 - 44.9  the third morning: thunder and lightning (19:16): a dark D-minor hush, a deep boom at "thunder" 42.9, a rising tremolo
pad(41.8, 45.3, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(41.8, 45.4, FQ('D1'), .14, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 42.9, .12); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 42.92, .10)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 43.8, .07)
trem_pad(43.0, 44.9, ['D3', 'F3', 'A3'], .06, 6.5); solo(43.2, 'A4', 1.6, .06, att=.5, bright=900)
# ================================================================== 44.9 - 47.1  a thick cloud and a very loud horn (19:16): low brass fifths, timpani on the shock rings 46.15 and 46.85, a rising choir
pad(44.9, 47.5, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.5, bright=1300)
drone(44.9, 47.6, FQ('D1'), .16, att=.5, rel=1.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1500), 45.4, .09, pan=-.2 + .1 * (nn(m_) % 4))
choir(45.0, 47.6, ['D4', 'F4', 'A4'], .14, 'oo', att=.9)
for t_ in (46.15, 46.85): B['timp'].add(S.timpani(FQ('D1'), 1.8, 1.0), t_, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), t_ + .02, .08)
# ================================================================== 47.1 - 50.6  the whole camp trembled (19:16): fast tremolo strings in Bb minor, rolling timpani, deep booms, then a drop into the hush before the smoke
pad(47.1, 50.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.4, bright=1000)
drone(47.1, 50.9, FQ('Bb1'), .15, att=.4, rel=1.0)
trem_pad(47.2, 50.3, ['Db3', 'F3', 'Bb3'], .07, 8.5)
for k_, t_ in enumerate(np.arange(47.3, 50.3, .35)): B['timp'].add(S.timpani(FQ('Bb1'), 1.0, .8), float(t_), .03 + .004 * k_)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 47.2, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 48.9, .08)
solo(48.0, 'F5', 1.8, .06, att=.4, bright=900); solo(49.2, 'Db5', 1.4, .06, att=.4, bright=900)
# ================================================================== 50.6 - 54.6  smoke covered Sinai; the LORD came down in fire (19:18): a hush that swells, choir and brass fifths, timpani rolls, the full chord at "fire" 53.2, the horn grows louder at 53.9
pad(50.6, 55.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.4, bright=1400)
drone(50.6, 55.2, FQ('F1'), .14, att=1.2, rel=1.0)
choir(50.7, 52.3, ['F3', 'A3', 'C4', 'F4'], .13, 'oo', att=1.2); choir(52.2, 55.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .20, 'ah', att=.8)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.9, rel=1.2, peak=1600), 52.2, .07, pan=-.2 + .1 * (nn(m_) % 4))
for k_, t_ in enumerate(np.arange(52.3, 53.8, .25)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .8), float(t_), .03 + .008 * k_)
bell(53.2, 'C6', .06, d=4.6); bell(53.4, 'F6', .06, d=4.6); bell(53.6, 'A6', .06, d=4.6); bell(53.8, 'C7', .05, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, 1.0), 53.9, .12); B['sub'].add(S.sub_boom(FQ('F1'), 2.6), 53.92, .10)
# ================================================================== 54.6 - 58.2  the mountain shook; the horn grew louder; Moses spoke (55.6); God answered in thunder (56.9): a ring at 55.3, a hush for Moses, then the full F-major peak
pad(54.6, 58.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(54.6, 59.0, FQ('F1'), .14, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.0, 1.0), 55.3, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 55.32, .08)
solo(55.7, 'C5', 1.8, .07, att=.5, bright=1200); choir(55.6, 56.8, ['F3', 'A3', 'C4'], .10, 'oo', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.6, peak=2000), 56.9, .11, pan=-.2 + .1 * (nn(m_) % 4))
choir(56.9, 59.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .23, 'ah', att=.5)
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 56.9, .14); B['sub'].add(S.sub_boom(FQ('F1'), 3.0), 56.92, .12)
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 58.0, .12)
bell(57.4, 'C6', .06, d=4.6); bell(58.0, 'F6', .07, d=4.6)
# ================================================================== 58.2 - 60.6  the answer fades: a warm release into the reflection, choir and bells, a long F chord
pad(58.3, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(58.3, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(58.6, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(58.8, 'A6', .06, d=4.6); bell(59.5, 'C7', .06, d=4.6); bell(60.1, 'F6', .05, d=4.4)
solo(58.8, 'C5', 2.2, .08, att=.7, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)

'''
s = s[:a] + story + s[b:]
for bad in ('out68', 'Episode 68', 'Exodus 18', 'Jethro'):
    assert bad not in s, bad
open(M + 'compose69_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose68_sfx.py').read()
s = s.replace('out68', 'out69')
s = rep(s, 'Episode 68 ambience', 'Episode 69 ambience')
s = rep(s, 'world68.js, main68.js, reflect68.js).', 'world69.js, main69.js, reflect69.js).')
a = s.index('# ------------------------------------------------------------------ ambience and effects, scene by scene')
b = s.index('# the reflection (shared set')
scene = r'''def sfx_shofar(d, f=190.0, g=1.0):
    """a ram's horn: a nasal, slightly raw blast that leans up into its note, a little air in it, a soft ragged tail"""
    n = int((d + .5) * SR); t = np.arange(n) / SR
    fr = f * (1 - .06 * np.exp(-t / .09)) * (1 + .004 * np.sin(2 * np.pi * 5.6 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.zeros(n)
    for k in range(1, 16):
        if k * f > 6500: break
        y += (1.0 / k ** .8) / (1 + (k * f / 2300) ** 2) * np.sin(k * ph + .3 * k)
    y = y + bp(nz(n), 500, 3200, 2) * .05
    env = np.minimum(1, t / .06) * np.clip((d + .5 - t) / .45, 0, 1) * (.85 + .15 * np.minimum(1, t / (d * .6)))
    return (y * env * .35 * g).astype(np.float32)
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 19). Times follow data69.py (B, FLS, RINGS) / world69.js / main69.js / reflect69.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 68.2, 72.4, 78.4, 85.3, 90.0]))   # shared reflection timings -> Ep69 narration (h1 61.8, h2 68.2, h3 72.4, h4 78.4)
FLS = [43.05, 43.9, 45.0, 46.15, 47.4, 48.9, 49.9, 51.3, 52.55, 53.3, 54.6, 56.2, 57.5, 58.0, 59.3]
RINGS = [46.15, 46.85, 53.9, 55.3, 56.9]
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 41.8, .045, 2.0)                                                                                                     # dawn wind at the foot of Sinai
wind_bed(41.8, 61.0, .075, 2.0)                                                                                                    # the wind that rises with the storm cloud
bird_bed(0.5, 9.0, .12, .035, 3)                                                                                                   # morning birds, thinning as Moses climbs
bird_bed(28.9, 33.0, .12, .03, 5)                                                                                                  # the quiet of the washing
murmur_bed(3.6, 9.0, .02, 1.0)                                                                                                     # the camp below
murmur_bed(22.0, 24.6, .02, 1.0)                                                                                                   # the elders gathering
murmur_bed(24.8, 41.6, .035, 1.0)                                                                                                  # the people, then waiting
murmur_bed(41.8, 60.0, .02, 1.0)                                                                                                   # the people in fear
light_hum(9.5, 13.8, [(0, 0), (1.0, .04), (3.3, .04), (4.3, 0)], 1.0)                                                              # the light on the ledge
light_hum(18.2, 22.0, [(0, 0), (1.0, .04), (2.8, .04), (3.8, 0)], 1.0)                                                             # the praise
water_bed(29.2, 33.8, .05, 1.0)                                                                                                    # the stream where the clothes are washed
fire_bed(51.6, 60.0, [(0, 0), (1.6, .05), (4.6, .08), (6.2, .06), (8.4, 0)], 1.2)                                                  # the fire on Sinai
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 6.2  the third month, the wilderness of Sinai (19:1-2): cloth, a low breath, a far bleat, a riser, a chime and a sparkle for the camp before the mountain
SFX.add(sfx_cloth(.9), 0.8, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_bleat(), 2.2, .008, .2); SFX.add(sfx_riser(1.6), 3.0, .03, 0)
SFX.add(sfx_chime(), 4.6, .04, 0); SFX.add(sparkle(1.0, 4), 4.8, .06, 0); SFX.add(sfx_cloth(.9), 5.2, .012, .1)
# 6.2 - 9.5  Moses went up to God (19:3): steps on rock, cloth, a breath
for k_ in range(9): SFX.add(sfx_step(), 6.4 + .42 * k_, .010, .1 - .02 * k_)
SFX.add(sfx_cloth(.9), 7.4, .015, 0); SFX.add(sfx_breath(1.4), 8.8, .012, .1)
# 9.5 - 13.8  the LORD called to him from the mountain (19:3-4): a low note, a riser and a swell, a chime and a sparkle for the call
SFX.add(sfx_low(), 9.6, .04, 0); SFX.add(sfx_riser(1.6), 9.7, .03, 0); SFX.add(sfx_grow(2.6), 10.0, .05, 0); SFX.add(sfx_chime(), 10.3, .05, 0); SFX.add(sparkle(1.0, 10), 10.5, .07, 0)
SFX.add(sfx_cloth(.9), 12.2, .015, 0); SFX.add(sfx_chime(), 12.0, .035, 0)
# 13.8 - 18.2  if you obey me and keep my covenant; you will be my treasured possession (19:5): a low note, a chime for the covenant, a swell, a chime and a sparkle
SFX.add(sfx_low(), 14.0, .03, 0); SFX.add(sfx_chime(), 15.4, .04, 0); SFX.add(sfx_grow(2.2), 16.2, .05, 0); SFX.add(sfx_chime(), 16.9, .05, 0); SFX.add(sparkle(1.0, 17), 17.4, .07, 0)
# 18.2 - 22.0  a kingdom of priests, a holy nation (19:6): a riser, a swell, chimes and a sparkle at "holy nation"
SFX.add(sfx_riser(1.6), 17.9, .03, 0); SFX.add(sfx_grow(2.8), 18.4, .05, 0); SFX.add(sfx_chime(), 18.9, .04, 0); SFX.add(sfx_chime(), 19.9, .05, 0); SFX.add(sparkle(1.0, 20), 20.1, .08, 0)
SFX.add(sfx_cloth(.9), 21.0, .02, 0); SFX.add(sfx_chime(), 21.2, .03, 0)
# 22.0 - 24.8  Moses told the elders (19:7): a low note, a few steps, cloth
SFX.add(sfx_low(), 22.3, .02, 0); SFX.add(sfx_cloth(.9), 22.4, .02, 0)
for k_ in range(5): SFX.add(sfx_step(), 22.7 + .3 * k_, .009, -.3 + .15 * k_)
SFX.add(sfx_cloth(.9), 23.6, .015, .1)
# 24.8 - 28.8  the people answered: we will do (19:8): cloth, a swell, a chime and a sparkle at "we will do"
SFX.add(sfx_cloth(.9), 25.2, .015, 0); SFX.add(sfx_grow(2.4), 26.4, .05, 0); SFX.add(sfx_chime(), 27.1, .05, 0); SFX.add(sparkle(1.0, 27), 27.3, .08, 0); SFX.add(sfx_cloth(.9), 28.0, .012, 0)
# 28.8 - 33.6  wash your clothes; be ready for the third day (19:10-11): splashes and wringing at the stream, a chime for the cleansing, a slow heartbeat into the third day
SFX.add(sfx_chime(), 30.1, .03, 0); SFX.add(sparkle(1.0, 30), 30.3, .05, 0)
for k_, t_ in enumerate((30.2, 30.9, 31.6, 32.2)): SFX.add(sfx_splash(1.4, 1.0), t_, .012, -.3 + .2 * k_)
SFX.add(sfx_cloth(.9), 30.6, .02, 0); SFX.add(sfx_cloth(.9), 31.3, .02, .1); SFX.add(sfx_drip(1.2), 32.0, .012, 0)
SFX.add(sfx_heartbeat(3.0), 31.9, .012, 0); SFX.add(sfx_low(), 32.6, .03, 0)
# 33.6 - 37.3  Moses set limits around the mountain: no one may touch it (19:12): stakes driven in, a rope, a low note and a heavy beat at "no one may touch it"
for t_ in (34.1, 34.5): SFX.add(sfx_clack(0), t_, .014, -.1); SFX.add(sfx_thump(70, 1.0, .8), t_, .03, 0)
SFX.add(sfx_stone(), 35.0, .03, 0); SFX.add(sfx_cloth(.9), 35.4, .015, .1)
SFX.add(sfx_low(), 36.1, .04, 0); SFX.add(sfx_thump(52, 1.4, .8), 36.2, .04, 0); SFX.add(sfx_heartbeat(3.0), 36.6, .014, 0)
# 37.3 - 41.8  only when the ram's horn sounds may they go up (19:13): a low note, a riser, the ram's horn at 39.3 and its far echo, a breath, a riser into the third morning
SFX.add(sfx_low(), 37.4, .03, 0); SFX.add(sfx_riser(1.6), 38.0, .03, 0)
SFX.add(sfx_shofar(1.7, 190.0, 1.0), 39.3, .09, .1); SFX.add(sfx_shofar(1.7, 190.0, 1.0), 39.65, .03, -.4)
SFX.add(sfx_breath(1.4), 41.0, .012, 0); SFX.add(sfx_riser(2.0), 40.6, .035, 0)
# 41.8 - 60.6  the third morning (19:16-19): a thunder roll for every flash, the horn, the trembling camp, smoke and fire, the shaking mountain, God answering in thunder
TH = [(.10, 4.6, .16, -.2), (.10, 3.6, .15, .2), (.10, 3.4, .12, -.1), (.10, 4.2, .15, .1), (.10, 3.4, .12, -.2), (.10, 3.4, .12, .25), (.10, 3.2, .10, -.15), (.10, 3.2, .10, .15),
      (.10, 3.4, .11, -.25), (.10, 3.2, .12, .2), (.10, 4.0, .14, 0), (.10, 3.4, .13, -.2), (.10, 3.4, .12, .2), (.10, 4.6, .20, 0), (.10, 3.8, .12, -.1)]
for tf_, (dl_, d_, g_, p_) in zip(FLS, TH):
    SFX.add(sfx_thunder(d_), tf_ + (-.1 if tf_ == FLS[0] else dl_), g_, p_)
    SFX.add(sfx_burst(.5), tf_ + .02, .03, 0)
SFX.add(sfx_rumble(4.4), 42.9, .30, 0)
SFX.add(sfx_grow(2.4), 44.2, .06, 0); SFX.add(sfx_swirl(3.0), 44.3, .04, 0)                                                         # the thick cloud gathers
SFX.add(sfx_shofar(2.0, 185.0, 1.0), 45.4, .10, 0)                                                                                 # the very loud horn
for t_ in RINGS[:2]: SFX.add(sfx_thump(48, 1.6, .9), t_, .05, 0)
SFX.add(sfx_rumble(3.6), 47.1, .35, 0); SFX.add(sfx_earth(1.0), 47.2, .012, .1)                                                     # the camp trembles
for k_, t_ in enumerate((47.4, 47.9, 48.5, 49.1)): SFX.add(sfx_cloth(.9), t_, .022, -.3 + .2 * k_)
for k_, t_ in enumerate(np.arange(47.5, 49.9, .2)): SFX.add(sfx_clink(k_ % 3), float(t_), .006, -.5 + .1 * (k_ % 11))
SFX.add(sfx_stone(), 48.0, .03, -.2); SFX.add(sfx_stone(), 48.8, .03, .2); SFX.add(sfx_bleat(), 47.9, .010, .3); SFX.add(sfx_bleat(), 48.5, .010, -.3); SFX.add(sfx_camel_grunt(), 49.2, .008, 0)
SFX.add(sfx_grow(3.0), 50.4, .05, 0); SFX.add(sfx_swirl(3.0), 50.8, .035, 0)                                                         # smoke covers Sinai
SFX.add(sfx_burst(1.0), 53.1, .06, 0); SFX.add(sfx_thump(60, 1.2, .8), 53.1, .05, 0); SFX.add(sparkle(1.0, 53), 53.2, .06, 0)      # the LORD came down in fire
SFX.add(sfx_shofar(1.6, 190.0, 1.0), 53.9, .07, 0)                                                                                 # the horn grows louder
SFX.add(sfx_rumble(5.0), 54.1, .45, 0); SFX.add(sfx_earth(1.0), 54.3, .014, -.1); SFX.add(sfx_stone(), 54.5, .04, .2); SFX.add(sfx_stone(), 54.9, .04, -.2)   # the mountain shakes
SFX.add(sfx_shofar(1.8, 190.0, 1.0), 55.3, .09, 0)
SFX.add(sfx_shofar(2.4, 190.0, 1.0), 56.9, .12, 0); SFX.add(sfx_thump(48, 1.8, .9), 56.9, .06, 0)                                   # God answers in thunder
SFX.add(sfx_cloth(.9), 59.6, .02, 0); SFX.add(sfx_low(), 59.2, .03, 0); SFX.add(sfx_chime(), 59.0, .04, 0); SFX.add(sparkle(1.0, 59), 59.4, .06, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep68 narration)', '# the reflection (shared set, re-timed to the Ep69 narration)')
for bad in ('Ep68', 'out68', 'world68', 'reflect68', 'Episode 68', 'Exodus 18'):
    assert bad not in s, bad
open(M + 'compose69_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix68.py').read()
s = rep(s, 'Episode 68 final mix', 'Episode 69 final mix')
s = s.replace('out68', 'out69').replace('out_ep68', 'out_ep69').replace('ep68_', 'ep69_').replace('(Ep68, first pass', '(Ep69, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 6.2, 'b1': 13.8, 'b2': 22.0, 'c1': 28.8, 'c2': 33.6, 'd1': 41.8, 'd2': 50.6, 'h1': 61.8, 'h2': 68.2, 'h3': 72.4, 'h4': 78.4, 'i': 85.3}\n")
old = re.search(r"_XM = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XM = [(0, 0), (41.4, 0), (42.0, 2.0), (48.6, 2.0), (49.4, 0), (50.2, 0), (50.8, 2.5), (58.6, 2.5), (59.4, 0), (72.4, 0), (72.8, -4.0), (75.8, -4.0), (76.4, 0), (78.0, 0), (78.4, -4.5), (81.9, -4.5), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]\n")
old = re.search(r"_XS = \[.*?\]\n", s).group(0)
s = s.replace(old, "_XS = [(0, 0), (41.4, 0), (42.0, -6.5), (48.6, -6.5), (49.4, -2.5), (50.2, -2.5), (50.8, -9.0), (58.6, -9.0), (59.6, -3.0), (61.0, 0), (72.4, 0), (72.8, -4.5), (75.8, -4.5), (76.4, 0), (78.0, 0), (78.4, -4.0), (81.9, -4.0), (82.6, 0), (85.0, 0), (85.2, -6.5), (87.5, -6.5), (88.3, 0), (90, 0)]\n_XA = [(0, 0), (41.4, 0), (42.0, -2.0), (48.6, -2.0), (49.4, 0), (50.2, 0), (50.8, -3.0), (58.6, -3.0), (59.6, 0), (90, 0)]\n")
s = rep(s, "XS = 10 ** (np.interp(tt_, [a for a, b in _XS], [b for a, b in _XS]) / 20)\n", "XS = 10 ** (np.interp(tt_, [a for a, b in _XS], [b for a, b in _XS]) / 20)\nXA = 10 ** (np.interp(tt_, [a for a, b in _XA], [b for a, b in _XA]) / 20)\n")
s = rep(s, "a_ = amb * (G['amb'] * damb * bed)[:, None]", "a_ = amb * (G['amb'] * damb * bed * XA)[:, None]")
s = rep(s, "print('lvl', k_, 'vo %.1f' % v_, 'bed %.1f' % b_, 'gap %.1f' % (v_ - b_), 'bedpeak %.2f' % np.abs((m_ + a_ + s_)[i0:i1]).max())", "print('lvl', k_, 'vo %.1f' % v_, 'bed %.1f' % b_, 'gap %.1f' % (v_ - b_), 'bedpeak %.2f' % np.abs((m_ + a_ + s_)[i0:i1]).max())\n    print('   layers: music %.1f amb %.1f sfx %.1f' % (_rms(m_[i0:i1]), _rms(a_[i0:i1]), _rms(s_[i0:i1])))")
for bad in ('ep68', 'out68', 'Ep68'):
    assert bad not in s, bad
open(M + 'mix69.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass
s = open(M + 'lowtp68.py').read().replace('Ep68 (script unchanged', 'Ep69 (script unchanged', 1)
s = s.replace('out68', 'out69').replace('ep68_', 'ep69_')
assert 'out68' not in s and 'ep68' not in s, 'lowtp68 has Ep68-specific paths'
open(M + 'lowtp69.py', 'w').write(s)
print('ok')
