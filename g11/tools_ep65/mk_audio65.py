"""Derive the Episode 65 audio scripts from Episode 64's (shared helpers, reflection and question kept; the story section rewritten).
Writes /home/claude/music/compose65_music.py, compose65_sfx.py, mix65.py and lowtp65.py.  Run from anywhere:  python3 mk_audio65.py
Timeline (g11/src/world65.js, cams65.py): 0 the sea after the crossing | 3.9 Moses and Israel sing (15:1) | 5.3 horse and rider thrown into the sea (15:1, 4) | 9.6 the LORD is my strength (15:2) |
12.7 who is like you among the gods (15:11) | 16.0 Miriam takes a tambourine (15:20) | 19.7 the women dance (15:20-21) | 24.0 the wilderness of Shur (15:22) | 27.0 three days and no water (15:22) |
30.4 Marah, bitter water (15:23) | 33.0 the people grumble (15:24) | 36.8 Moses cries out to the LORD (15:25) | 40.3 the wood is thrown in (15:25) | 41.8 the water is fresh (15:25) |
44.8 a statute and a rule (15:25) | 46.2 the people drink | 51.7 "I am the LORD, your healer" (15:26) | 54.4 Elim, twelve springs, seventy palms (15:27) | 58.2 camped by the water | 60.6 reflection.
Narration (placed starts): a1 0.4 | a2 9.6 | b1 16.2 | b2 24.0 | c1 30.6 | c2 37.0 | d1 45.0 | d2 54.6 | h1 61.8 | h2 66.6 | h3 72.4 | h4 78.2 | question 85.3.
"""
import re
M = '/home/claude/music/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---------------------------------------------------------------- music
s = open(M + 'compose64_music.py').read()
head_end = s.index('"""', 3) + 3
doc = '''"""Episode 65 (Exodus 15, Bitter Water) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the song after the crossing, a warm F-major dawn by the sea, brass and choir rising for "who is like you among the gods" (a1, a2) -> Miriam's tambourine, a light dancing piano and bells (b1) ->
the wilderness of Shur, a dry D-minor pad, a low pulse, three days without water, then a dissonant pad at Marah (b2, c1) -> the grumbling, a Bb-minor lament (c1) -> Moses cries out, a hush, a timpani roll as the wood is thrown, and an F-major lift as the water turns fresh (c2) ->
a warm healing F major for "I am your healer" (d1) -> Elim, a gentle string pad with piano, bells and no brass (d2) -> the reflection and question as before.
Outputs: out65/music.wav (+ stems)
"""'''
s = doc + s[head_end:]
s = s.replace('out64', 'out65')
a = s.index('# ================================================================== 0 - 3.1  the LORD tells Moses to camp by the sea')
b = s.index('# ================================================================== 60 - 85  the reflection')
story = r'''# ================================================================== 0 - 3.9  the sea after the crossing: a warm hush at golden hour
pad(0.0, 4.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=1000)
drone(0.0, 7.0, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.4, 4.2, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(1.6, 'C5', 2.2, .09, att=.6, bright=1000)
# ================================================================== 3.9 - 9.6  Moses and Israel sing to the LORD; horse and rider thrown into the sea (15:1): the song begins, F major, brass and a timpani
pad(4.0, 9.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1400)
drone(4.0, 10.0, FQ('F1'), .14, att=.6, rel=1.2)
choir(4.1, 9.9, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=.8)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1500), 4.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 4.4, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 4.42, .08)
bell(4.6, 'C6', .06, d=4.6); solo(5.0, 'A4', 2.4, .08, att=.6, bright=1200)
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 5.6, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 5.62, .07)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.8, rel=1.2, peak=1400), 6.2, .07, pan=-.2 + .1 * (nn(m_) % 4))
arp(7.0, 9.6, 41, 4, .06, .5)
solo(7.4, 'C5', 2.2, .08, att=.6, bright=1300); bell(8.4, 'F6', .06, d=4.6)
# ================================================================== 9.6 - 16.0  the LORD is my strength and my refuge; who among the gods is like him? (15:2, 11): the full song, Bb then C and a held F
pad(9.5, 14.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.5, bright=1600)
drone(9.5, 16.4, FQ('F1'), .14, att=.5, rel=1.2)
choir(9.6, 14.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.2, peak=1700), 9.7, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 9.7, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 9.72, .08)
for k_, tt_ in enumerate((10.5, 11.3, 12.1)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C2'), 1.4, .8), tt_, .05 + .01 * k_)
pad(11.9, 15.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.5, bright=1500)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.6, rel=1.2, peak=1600), 12.0, .08, pan=-.2 + .1 * (nn(m_) % 4))
bell(12.0, 'D6', .06, d=4.6)
pad(13.2, 16.6, ['C2', 'G2', 'C3', 'E3', 'G3'], .34, att=.4, bright=1700)
for m_ in ('C4', 'E4', 'G4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1800), 13.3, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('C2'), 2.4, .8), 13.3, .10); B['sub'].add(S.sub_boom(FQ('C2'), 2.4), 13.32, .08)
bell(13.4, 'G6', .06, d=4.6); solo(13.6, 'E5', 2.2, .08, att=.5, bright=1500)
pad(15.0, 16.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.4, att=.5, rel=1.2, peak=1500), 15.0, .07, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 16.0 - 24.0  Miriam takes a tambourine and the women follow her dancing (15:20-21): light, a rolling piano, bells; the tambourine itself is in the effects
pad(16.0, 20.4, ['F2', 'C3', 'F3', 'A3'], .24, att=.8, bright=1700)
drone(16.0, 24.6, FQ('F1'), .10, att=.8, rel=1.2)
arp(16.2, 20.4, 41, 4, .10, .55)
choir(17.0, 20.4, ['A3', 'C4', 'F4'], .11, 'ah', att=1.0)
solo(16.8, 'A4', 2.2, .07, att=.5, bright=1700); bell(17.6, 'C6', .06, d=4.6); bell(18.6, 'F6', .06, d=4.6)
pad(20.0, 22.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=.5, bright=1900)
arp(20.3, 22.4, 34, 4, .10, .62)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.0, peak=1700), 19.7, .06, pan=-.2 + .1 * (nn(m_) % 4))
choir(20.0, 24.4, ['D4', 'F4', 'Bb4'], .13, 'ah', att=.8)
pad(22.2, 24.9, ['C2', 'G2', 'C3', 'E3', 'G3'], .26, att=.5, bright=1900)
arp(22.4, 24.4, 36, 4, .10, .66)
solo(20.6, 'D5', 2.0, .08, att=.4, bright=1900); solo(22.4, 'E5', 2.0, .08, att=.4, bright=1900); bell(21.4, 'D6', .06, d=4.6); bell(23.0, 'G6', .06, d=4.6)
B['timp'].add(S.timpani(FQ('C2'), 1.6, .8), 23.9, .06)
# ================================================================== 24.0 - 27.0  Moses led Israel into the wilderness of Shur (15:22): dry D minor, the choir gone
pad(24.2, 27.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(24.2, 28.0, FQ('D1'), .13, att=.9, rel=1.2)
solo(24.8, 'F4', 2.4, .08, att=.7, bright=800); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 24.4, .07)
trem_pad(25.4, 27.6, ['F3', 'A3', 'D4'], .045, 5.4)
# ================================================================== 27.0 - 30.4  three days in the wilderness and no water (15:22): thin, dry, a slow low pulse
pad(27.0, 30.9, ['A1', 'E2', 'A2', 'C3'], .30, att=.9, bright=700)
drone(27.0, 31.0, FQ('A1'), .13, att=.9, rel=1.2)
trem_pad(27.4, 30.6, ['C3', 'E3', 'A3'], .05, 5.6)
solo(27.6, 'E5', 2.4, .07, att=.7, bright=750); solo(29.2, 'C5', 2.4, .07, att=.7, bright=750)
for tt_ in (27.3, 28.5, 29.7): B['timp'].add(S.timpani(FQ('A1'), 1.8, .8), tt_, .06)
# ================================================================== 30.4 - 33.0  Marah: the water was too bitter to drink (15:23): a dissonant pad, a clashing second
pad(30.4, 33.4, ['E2', 'B2', 'E3', 'F3'], .30, att=.6, bright=900)
drone(30.4, 33.6, FQ('E1'), .13, att=.6, rel=1.0)
trem_pad(30.8, 33.2, ['F3', 'Bb3', 'E4'], .06, 6.2)
solo(31.0, 'F5', 2.2, .07, att=.5, bright=850); B['timp'].add(S.timpani(FQ('E1'), 2.2, .8), 31.0, .08); B['sub'].add(S.sub_boom(FQ('E1'), 2.2), 31.02, .06)
# ================================================================== 33.0 - 36.8  the people grumbled against Moses: what are we to drink? (15:24): a Bb-minor lament
pad(33.0, 37.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.7, bright=700)
drone(33.0, 37.2, FQ('Bb1'), .14, att=.7, rel=1.2)
trem_pad(33.4, 36.8, ['Db3', 'F3', 'Bb3'], .06, 5.8)
solo(33.8, 'Db5', 2.4, .08, att=.5, bright=700); solo(35.4, 'C5', 2.4, .07, att=.5, bright=700)
for tt_ in (34.2, 35.3, 36.2): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 36.8 - 40.3  Moses cried out to the LORD (15:25): a prayer, F with a suspended Bb, one lone string
pad(36.8, 40.9, ['F2', 'C3', 'F3', 'Bb3'], .26, att=1.4, bright=900)
drone(36.8, 41.0, FQ('F1'), .11, att=1.2, rel=1.0)
choir(37.4, 40.6, ['F3', 'Bb3', 'C4'], .11, 'oo', att=1.4)
solo(37.2, 'C5', 2.8, .09, att=.5, bright=900); solo(39.0, 'Bb4', 2.2, .07, att=.5, bright=900)
bell(38.4, 'F6', .05, d=4.6)
# ================================================================== 40.3 - 41.8  the LORD showed him a piece of wood; he threw it in (15:25): a hush, then a timpani roll into the splash
for k_, tt_ in enumerate((40.95, 41.1, 41.22, 41.32)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .8), tt_, .05 + .02 * k_)
# ================================================================== 41.5 - 44.8  the water became fresh (15:25): an F-major lift, brass, choir, bells, a bright rolling piano
pad(41.4, 45.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.3, bright=2000)
drone(41.4, 46.0, FQ('F1'), .14, att=.3, rel=1.2)
choir(41.5, 45.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1800), 41.5, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 41.5, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 41.52, .09)
bell(41.6, 'F6', .08, d=4.6); bell(42.3, 'A6', .06, d=4.6); bell(43.1, 'C7', .06, d=4.6); solo(41.8, 'C5', 2.6, .09, att=.4, bright=1800)
arp(41.9, 44.8, 41, 4, .09, .58)
# ================================================================== 44.8 - 46.2  there the LORD made a statute and a rule for them (15:25): a warm Bb hush
pad(44.8, 48.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.9, bright=1100)
drone(44.8, 49.0, FQ('Bb1'), .12, att=.9, rel=1.2)
choir(45.0, 48.2, ['D4', 'F4', 'Bb4'], .11, 'oo', att=1.0)
solo(45.4, 'D5', 2.4, .08, att=.6, bright=1200)
# ================================================================== 46.2 - 51.7  the people drink; if you listen and keep my commandments, I will not bring on you the diseases (15:26): warm healing F major, slow piano
pad(48.0, 52.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.2, bright=1200)
drone(48.0, 52.4, FQ('F1'), .12, att=1.2, rel=1.2)
choir(48.4, 51.6, ['F3', 'A3', 'C4'], .12, 'oo', att=1.3)
pno(46.6, 'A5', 2.4, .06, .42); pno(47.8, 'C6', 2.4, .05, .40); pno(49.0, 'F5', 2.4, .05, .40); solo(49.2, 'C5', 2.4, .08, att=.7, bright=1100); bell(50.2, 'A6', .05, d=4.6)
# ================================================================== 51.7 - 54.4  "I am the LORD, your healer" (15:26): a swell, brass, choir, bell
pad(52.0, 55.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1500)
choir(52.2, 55.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.4, att=.8, rel=1.4, peak=1500), 52.3, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 52.3, .06); bell(52.5, 'F6', .06, d=4.6); bell(53.4, 'A6', .05, d=4.6)
# ================================================================== 54.4 - 58.2  at Elim twelve springs and seventy palm trees (15:27): peaceful, gentle strings, a light piano, no brass
pad(54.6, 58.6, ['F2', 'C3', 'A3', 'E4'], .26, att=1.2, bright=1300)
drone(54.6, 59.0, FQ('F1'), .10, att=1.2, rel=1.2)
choir(55.0, 58.4, ['A3', 'C4', 'F4'], .10, 'oo', att=1.4)
pno(55.0, 'C6', 2.4, .06, .42); pno(56.0, 'A5', 2.4, .05, .40); pno(57.1, 'F5', 2.4, .05, .40); solo(55.6, 'A4', 2.6, .08, att=.7, bright=1300)
bell(56.4, 'C7', .05, d=4.6); bell(57.6, 'A6', .05, d=4.6)
# ================================================================== 58.2 - 60.6  and they camped by the water: calm, resolving into the reflection
pad(58.4, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1200)
choir(58.6, 60.6, ['F4', 'A4', 'C5'], .12, 'ah', att=1.0)
solo(58.8, 'C5', 2.2, .08, att=.7, bright=1250); bell(59.2, 'A6', .06, d=4.6); pno(59.4, 'F5', 2.0, .05, .42)
bell(60.0, 'C7', .06, d=4.4)

'''
s = s[:a] + story + s[b:]
assert 'out64' not in s and 'Episode 64' not in s
open(M + 'compose65_music.py', 'w').write(s)

# ---------------------------------------------------------------- sound effects
s = open(M + 'compose64_sfx.py').read()
s = s.replace('out64', 'out65')
s = rep(s, 'Episode 64 ambience', 'Episode 65 ambience')
s = rep(s, 'world64.js, main64.js, reflect64.js)', 'world65.js, main65.js, reflect65.js)')
a = s.index('# ---- Episode 64 palette')
b = s.index('# the reflection (shared set, re-timed to the Ep64 narration)')
scene = r'''# ---- Episode 65 palette: a tambourine (jingles and skin), the sea after the crossing, marching feet, the bitter pool, the thrown wood, fresh water and the springs of Elim
def sfx_tamb(kind=0, g=1.0, seed=0):
    """a hand tambourine: kind 0 = a shake (a burst of jingles), kind 1 = a hit on the skin with the jingles ringing after it"""
    rr = np.random.default_rng(seed * 131 + kind + 17); d = .42 if kind == 0 else .5; n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for _ in range(26 if kind == 0 else 14):
        i = int(rr.uniform(0, .26 if kind == 0 else .1) * SR); m = n - i; tt = np.arange(m) / SR
        f = rr.uniform(5200, 11500); y[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / rr.uniform(.035, .085)) * rr.uniform(.12, .5)
    y += hp(nz(n), 4200, 2) * np.exp(-t / .05) * (.25 if kind == 0 else .35)
    if kind == 1:
        y += (np.sin(2 * np.pi * 205 * t * (1 + .25 * np.exp(-t / .02))) * np.exp(-t / .04) * .9 + bp(nz(n), 250, 900, 2) * np.exp(-t / .02) * .5)
    return (y * g * .22).astype(np.float32)
def tamb_pattern(t0, t1, g=.03, bpm=72.0, seed=1):
    """a steady dance: a hit on every beat, a shake on the off-beat and a double shake before the next bar"""
    beat = 60.0 / bpm; tt = t0; k = 0
    while tt < t1 - .05:
        SFX.add(sfx_tamb(1, 1.0, seed + k), tt, g * (1.15 if k % 4 == 0 else 1.0), pan=-.1 + .2 * ((k % 3) / 2))
        SFX.add(sfx_tamb(0, 1.0, seed + 50 + k), tt + beat * .5, g * .55, pan=.1)
        if k % 4 == 3: SFX.add(sfx_tamb(0, 1.0, seed + 90 + k), tt + beat * .75, g * .45, pan=-.1)
        tt += beat; k += 1
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 15). Times follow world65.js / main65.js / reflect65.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 66.6, 72.4, 78.2, 85.3, 90.0]))   # shared reflection timings -> Ep65 narration (h1 61.8, h2 66.6, h3 72.4, h4 78.2)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
sea_bed(0.0, 26.0, [(0, .06), (5.0, .10), (14.0, .09), (22.0, .06), (26.0, .02)], 2.0)                                           # the sea after the crossing
wind_bed(0.0, 16.4, .026, 1.8)                                                                                                    # the open air on the shore
wind_bed(23.6, 41.0, .075, 2.4)                                                                                                   # the dry wind of the wilderness of Shur
wind_bed(54.0, 61.0, .03, 1.4)                                                                                                    # a breeze in the palms of Elim
bird_bed(0.2, 16.0, .02, .012, 7)                                                                                                  # gulls and birds over the shore
bird_bed(54.4, 60.6, .08, .035, 5)                                                                                                 # Elim
murmur_bed(9.6, 16.0, .014, .9)                                                                                                    # Israel gathered on the shore
murmur_bed(16.2, 24.0, .018, .9)                                                                                                   # the women, the people watching
murmur_bed(30.6, 33.0, .02, .6)                                                                                                    # the people at Marah
murmur_bed(33.0, 36.8, .045, .5)                                                                                                   # the people grumble (15:24)
murmur_bed(45.2, 51.6, .016, .9)                                                                                                   # the people drinking quietly
murmur_bed(54.6, 60.6, .016, .9)                                                                                                   # the camp at Elim
stream_bed(41.5, 54.2, [(0, 0), (.8, .055), (3.0, .035), (11.0, .030), (12.7, 0)], 1.0)                                          # the pool, running fresh
stream_bed(54.4, 61.0, [(0, 0), (1.4, .085), (5.0, .085), (6.6, 0)], 1.4)                                                         # the twelve springs of Elim
fire_bed(57.3, 61.4, [(0, 0), (1.0, .012), (3.0, .012), (4.1, 0)], 1.0)                                                          # the camp fires at Elim
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 3.9  the sea after the crossing: cloth, a low breath, a held riser
SFX.add(sfx_cloth(.9), 0.7, .02, 0); SFX.add(sfx_low(), 1.0, .03, 0); SFX.add(sfx_riser(1.6), 2.2, .03, 0)
# 3.9 - 5.3  Moses and Israel sing (15:1): a chime, a low breath
SFX.add(sfx_chime(), 4.1, .03, 0); SFX.add(sfx_cloth(.9), 4.6, .02, .1)
# 5.3 - 9.6  horse and rider thrown into the sea (15:1): wreckage floats, a wash, wood knocking
SFX.add(sfx_planks(1.8), 5.8, .02, .1); SFX.add(sfx_splash(1.8, .6), 6.5, .03, -.2); SFX.add(sfx_swirl(2.4), 7.2, .02, 0)
for k_ in range(3): SFX.add(sfx_clack(k_), 7.6 + .55 * k_, .007, -.3 + .2 * k_)
SFX.add(sfx_low(), 8.6, .03, 0)
# 9.6 - 12.7  the LORD is my strength and my refuge (15:2): a swell, a chime, cloth
SFX.add(sfx_grow(2.4), 9.6, .04, 0); SFX.add(sfx_chime(), 10.5, .03, 0); SFX.add(sfx_cloth(.9), 11.4, .02, -.1)
# 12.7 - 16.0  who among the gods is like him? (15:11): a heavy beat, a chime
SFX.add(sfx_thump(52, 1.6, .8), 13.3, .04, 0); SFX.add(sfx_chime(), 13.4, .04, 0); SFX.add(sfx_cloth(.9), 14.6, .02, .1)
# 16.0 - 19.7  Miriam takes a tambourine (15:20): cloth, the first shakes of the jingles, light steps
SFX.add(sfx_cloth(.9), 16.5, .02, .1)
SFX.add(sfx_tamb(0, 1.0, 1), 18.3, .020, .1); SFX.add(sfx_tamb(0, 1.0, 2), 18.9, .026, -.1); SFX.add(sfx_tamb(1, 1.0, 3), 19.3, .030, 0)
# 19.7 - 24.4  the women dance with tambourines (15:20-21): a steady beat of skin and jingles, light steps on the ground
tamb_pattern(19.7, 24.4, .030, 72.0, 10)
for k_ in range(10): SFX.add(sfx_step(), 19.9 + .46 * k_, .010, -.3 + .06 * k_)
# 24.0 - 27.0  into the wilderness of Shur (15:22): a low breath, a long line of steps and cloth
SFX.add(sfx_low(), 24.6, .03, 0)
for k_ in range(18): SFX.add(sfx_step(), 24.5 + .5 * k_, .012 + .0004 * k_, -.3 + .035 * k_)
SFX.add(sfx_cloth(.9), 25.2, .02, .1); SFX.add(sfx_cloth(.9), 26.4, .02, -.1)
# 27.0 - 30.4  three days and no water (15:22): a slow heartbeat, a low breath, cloth, a sigh
SFX.add(sfx_heartbeat(3.4), 27.2, .02, 0); SFX.add(sfx_low(), 28.4, .04, 0); SFX.add(sfx_breath(1.4), 28.9, .014, .2); SFX.add(sfx_cloth(.9), 29.6, .02, 0)
for k_ in range(6): SFX.add(sfx_step(), 27.5 + .55 * k_, .010, .2 - .06 * k_)
# 30.4 - 33.0  Marah: the water was too bitter to drink (15:23): arrival, a held riser, a low breath, a heavy beat
SFX.add(sfx_riser(1.8), 30.5, .03, 0); SFX.add(sfx_low(), 31.4, .04, 0); SFX.add(sfx_thump(48, 1.6, .8), 31.9, .04, 0); SFX.add(sfx_cloth(.9), 32.3, .02, -.1)
for k_ in range(5): SFX.add(sfx_step(), 30.7 + .45 * k_, .010, -.2 + .1 * k_)
# 33.0 - 36.8  the people grumbled (15:24): cloth, a baby, a bleat, a heartbeat, a low breath
SFX.add(sfx_cloth(.9), 33.6, .02, 0); SFX.add(sfx_baby_cry(.5, 470), 34.6, .016, -.2); SFX.add(sfx_bleat(), 35.4, .008, .2); SFX.add(sfx_heartbeat(2.6), 35.6, .016, 0); SFX.add(sfx_low(), 36.0, .03, 0)
# 36.8 - 40.3  Moses cried out to the LORD (15:25): a low breath, a swell, a chime, cloth, a hush
SFX.add(sfx_low(), 37.0, .03, 0); SFX.add(sfx_grow(2.6), 37.4, .04, 0); SFX.add(sfx_chime(), 38.6, .03, 0); SFX.add(sfx_cloth(.9), 39.6, .015, .1)
# 40.3 - 41.8  the wood is thrown in (15:25): a riser, the swing of an arm, the splash
SFX.add(sfx_riser(1.1), 40.3, .05, 0); SFX.add(sfx_cloth(.5), 40.8, .03, 0); SFX.add(sfx_splash(1.8, .9), 41.4, .07, 0)
# 41.5 - 44.8  the water became fresh (15:25): a chime, a bright sparkle, a swell, a rush of water, a swirl
SFX.add(sfx_chime(), 41.5, .08, 0); SFX.add(sparkle(1.0, 41), 41.55, .14, 0); SFX.add(sfx_grow(2.8), 41.5, .06, 0); SFX.add(sfx_pour(1.8), 41.6, .02, 0)
SFX.add(sfx_swirl(2.4), 42.2, .03, 0); SFX.add(sparkle(1.0, 42), 43.0, .10, 0); SFX.add(sfx_chime(), 43.6, .04, 0)
# 44.8 - 46.2  a statute and a rule (15:25): a low breath, a swell
SFX.add(sfx_low(), 45.0, .03, 0); SFX.add(sfx_grow(2.2), 45.2, .03, 0)
# 46.2 - 51.7  the people drink (15:26): water scooped and sipped, a sigh of relief, a soft chime
for k_ in range(8): SFX.add(sfx_pour(.9), 46.4 + .62 * k_, .006, -.4 + .11 * k_)
SFX.add(sfx_breath(1.2), 47.8, .02, .2); SFX.add(sfx_breath(1.2), 49.6, .016, -.2); SFX.add(sfx_chime(), 48.6, .02, 0); SFX.add(sfx_cloth(.9), 50.2, .015, .1)
# 51.7 - 54.4  "I am the LORD, your healer" (15:26): a swell, a chime, a sparkle, a low breath, steps as the people set out
SFX.add(sfx_grow(2.6), 52.1, .05, 0); SFX.add(sfx_chime(), 52.4, .05, 0); SFX.add(sparkle(1.0, 52), 52.6, .10, 0); SFX.add(sfx_low(), 53.0, .03, 0)
for k_ in range(6): SFX.add(sfx_step(), 53.3 + .42 * k_, .012, -.3 + .1 * k_)
# 54.4 - 58.2  Elim, twelve springs and seventy palms (15:27): steps arriving, cloth, a tent flap, tent poles, a chime
for k_ in range(10): SFX.add(sfx_step(), 54.6 + .4 * k_, .010, .3 - .06 * k_)
SFX.add(sfx_cloth(.9), 55.4, .02, 0); SFX.add(sfx_cloth(1.2), 57.0, .03, .1); SFX.add(sfx_planks(1.0), 57.3, .015, -.2); SFX.add(sfx_chime(), 57.9, .03, 0)
# 58.2 - 60.6  they camped by the water: a chime, a low breath, a chime into the reflection
SFX.add(sfx_chime(), 58.6, .03, 0); SFX.add(sfx_low(), 59.4, .03, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
'''
s = s[:a] + scene + s[b:]
s = rep(s, '# the reflection (shared set, re-timed to the Ep64 narration)', '# the reflection (shared set, re-timed to the Ep65 narration)')
for bad in ('Ep64', 'out64', 'world64', 'reflect64', 'Episode 64'):
    assert bad not in s, bad
open(M + 'compose65_sfx.py', 'w').write(s)

# ---------------------------------------------------------------- mix
s = open(M + 'mix64.py').read()
s = rep(s, 'Episode 64 final mix', 'Episode 65 final mix')
s = s.replace('out64', 'out65').replace('out_ep64', 'out_ep65').replace('ep64_', 'ep65_').replace('(Ep64, first pass', '(Ep65, first pass')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
new = "PLACE = {'a1': 0.4, 'a2': 9.6, 'b1': 16.2, 'b2': 24.0, 'c1': 30.6, 'c2': 37.0, 'd1': 45.0, 'd2': 54.6, 'h1': 61.8, 'h2': 66.6, 'h3': 72.4, 'h4': 78.2, 'i': 85.3}\n"
s = s.replace(old, new)
old_xm = re.search(r"_XM = \[.*?\]\n", s).group(0); old_xs = re.search(r"_XS = \[.*?\]\n", s).group(0)
new_xm = "_XM = [(0, 0), (72.2, 0), (72.6, -4.0), (77.0, -4.0), (77.6, 0), (77.9, 0), (78.3, -4.5), (82.3, -4.5), (83.0, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n"
new_xs = "_XS = [(0, 0), (72.2, 0), (72.6, -4.5), (77.0, -4.5), (77.6, 0), (77.9, 0), (78.3, -4.0), (82.3, -4.0), (83.0, 0), (85.0, 0), (85.2, -6.5), (87.4, -6.5), (88.2, 0), (90, 0)]\n"
s = s.replace(old_xm, new_xm).replace(old_xs, new_xs)
assert 'ep64' not in s and 'out64' not in s and 'Ep64' not in s, [m for m in ('ep64', 'out64', 'Ep64') if m in s]
open(M + 'mix65.py', 'w').write(s)
# ---------------------------------------------------------------- low-true-peak pass (same script, new docstring)
s = open(M + 'lowtp64.py').read().replace('Ep64 (script unchanged', 'Ep65 (script unchanged', 1)
assert 'out64' not in s and 'ep64' not in s, 'lowtp64 has Ep64-specific paths'
open(M + 'lowtp65.py', 'w').write(s)
print('ok')
