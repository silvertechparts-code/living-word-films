"""Episode 66 (Exodus 16, Bread from Heaven) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the dry D-minor wilderness of Sin, a Bb-minor lament over the empty pots, a rising F-major promise of bread from heaven, a fluttering evening for the quail,
a shimmering dawn for the dew and the flakes, a warm F-major lift for "the bread the LORD has given you", gentle piano for the gathering, a dissonant E/F pad for the spoiled manna, warm for the sixth day,
hollow fifths for the empty seventh-day field, sweet bells for the manna, a solemn Bb for the jar, and a calm resolve for the forty years -> the reflection and question as before.
Outputs: out66/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out66', exist_ok=True)
_nn0 = nn
nn = lambda n: _nn0(n) - 2     # everything below is written in F and sounds a whole tone lower, in Eb
FQ = lambda n: mf(nn(n))
T = 91.0
B = {k: Bus(T) for k in ('str', 'choir', 'brass', 'piano', 'harp', 'bell', 'sub', 'timp', 'dry')}
M = lambda n: mf(nn(n)) if isinstance(n, str) else mf(n)
def trem(x, rate=6.5, depth=.55, ph=0.0):
    t = np.arange(len(x)) / SR; return (x * (1 - depth * (.5 + .5 * np.sin(2 * np.pi * rate * t + ph)))).astype(np.float32)
def pad(a, b, notes, g, att=1.2, bright=1400, rel=1.4, pan0=-.4, tr=None):
    for k, m in enumerate(notes):
        x = strings_note(M(m), (b - a) + .3, att=att, rel=rel, bright=bright)
        if tr: x = trem(x, tr[0], tr[1], k)
        B['str'].add(x, a, g * (1.0 if k < 3 else .8), pan=pan0 + .18 * k)
def choir(a, b, notes, g, vowel='oo', att=1.4, rel=1.3):
    for k, m in enumerate(notes):
        v = vowel + ('_f' if M(m) > 330 else '_m')
        B['choir'].add(choir_note(M(m), (b - a) + .3, v, att=att, rel=rel, voices=3), a, g * (.9 if M(m) < 330 else .7), pan=-.3 + .12 * (k % 5))
def drone(a, b, f, g, att=3.0, rel=2.0):
    n = int((b - a + rel) * SR); t = np.arange(n) / SR; x = (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)).astype(np.float32) * env_pad(n, att, rel, b - a)
    B['sub'].add(x, a, g)
def pno(t, name, d=2.4, g=.5, vel=.8, pan=.1): B['piano'].add(piano(M(name), d, vel), t, g, pan=pan)
def bell(t, name, g=.4, d=3.6, pan=0.0): B['bell'].add(S.bell(M(name), d, 1.0), t, g, pan=pan)
def solo(t, name, d, g=.3, att=.4, bright=2200, pan=-.1): B['str'].add(solo_string(M(name), d, att=att, bright=bright), t, g, pan=pan)
BEAT = 60 / 72.0
def arp(a, b, root, third, g, vel=.55, top=1.0):
    """a rolling piano figure on a chord root (MIDI), 8th notes at 72 bpm"""
    t_ = a; n_ = 0
    while t_ < b - .05:
        pat = [root + 24, root + 24 + third, root + 31, root + 36, root + 31, root + 24 + third]
        B['piano'].add(piano(mf(pat[n_ % 6] - 3), 2.2, vel), t_, g * (1.0 if n_ % 6 == 0 else .72), pan=-.4 + .8 * ((n_ % 6) / 5)); t_ += BEAT / 2; n_ += 1


trem_pad = lambda a, b, ns, g, tr: [B['str'].add(trem(strings_note(M(m), (b - a) + .3, att=1.0, rel=1.2, bright=1100), tr, .6, k), a, g, pan=-.4 + .15 * k) for k, m in enumerate(ns)]






# ================================================================== 0 - 5.2  the wilderness of Sin (16:1): dry D minor, a low drone, one lone string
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

# ================================================================== 60 - 85  the reflection: a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 60.0, .2)
CH = [(60.2, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
      (74.2, 77.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (77.6, 80.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (80.6, 83.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (83.0, 85.4, ['C2', 'G2', 'Bb2', 'E3', 'G3'], 36, 4)]
IKs = [(60.0, .12), (67.0, .28), (74.2, .6), (80.6, .86), (85.4, .96)]
for a, b, ns, r, ti in CH:
    i = float(np.interp(a + .3, [x for x, y in IKs], [y for x, y in IKs])); pad(a, b, ns, .24 + .5 * i, att=1.0, bright=1100 + 3400 * i)
    arp(a, b, r, ti, .09 + .09 * i, .46 + .2 * i); B['piano'].add(piano(M(ns[0]), min(4.5, b - a + .5), .85), a, .4, pan=-.15)
choir(63.6, 67.0, ['D4', 'F4', 'Bb4'], .2, 'oo', att=1.2); choir(67.0, 74.2, ['A3', 'C4', 'F4', 'A4'], .3, 'ah', att=1.2)
choir(74.2, 80.6, ['A3', 'C4', 'F4', 'A4', 'C5'], .5, 'ah', att=.9); choir(80.6, 85.4, ['F4', 'A4', 'D5', 'F5'], .56, 'ah', att=.8)
THEME = [(61.4, 'C5', 1.6), (63.2, 'A4', 1.4), (65.0, 'D5', 1.6), (66.8, 'F5', 1.4), (68.6, 'D5', 1.2), (70.0, 'F5', 1.2), (71.4, 'G5', 1.8), (73.4, 'E5', 1.2), (74.8, 'F5', 1.6),
         (76.2, 'A5', 1.2), (77.6, 'Bb5', 1.6), (79.2, 'D6', 1.2), (80.4, 'F6', 1.2), (81.6, 'D6', 1.0), (82.5, 'E6', 1.0)]
for t_, nm, d in THEME:
    pno(t_, nm, d + .9, .56, .8)
    if t_ >= 66.0: solo(t_, nm, d, .3, att=.3, bright=2400)
    if t_ >= 76.0: B['brass'].add(horn(M(nm) / 2, d, att=.3, rel=.6, peak=2200), t_, .38, pan=.15)
bell(61.2, 'D6', .24); bell(65.7, 'F6', .26); bell(71.7, 'C6', .3); bell(78.6, 'F6', .3); bell(79.4, 'D6', .26); bell(80.6, 'F6', .3)
for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), t_, g_ * .6)

# ================================================================== 85 - 90  the question: a warm sustained F-major chord that settles
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, 1.0), 85.0, .6); B['sub'].add(S.sub_boom(FQ('F1'), 3.6), 85.0, .45)
for m in ('F3', 'C4', 'F4', 'A4', 'C5'): B['brass'].add(horn(M(m), 4.6, att=.5, rel=1.8, peak=2600), 85.0, .38, pan=-.2 + .1 * (nn(m) % 4))
pad(85.0, 89.0, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .7, att=.5, bright=3800)
choir(85.0, 89.0, ['F3', 'C4', 'F4', 'A4', 'C5', 'F5'], .7, 'ah', att=.6)
n_ = int(SR * 5.8); B['sub'].add(np.sin(2 * np.pi * FQ('F1') * np.arange(n_) / SR).astype(np.float32) * env_pad(n_, .4, 2.4, 3.4), 85.0, .5)
for t_, nm, g_ in ((85.4, 'F6', .42), (86.8, 'A6', .34), (87.6, 'C7', .28)): bell(t_, nm, g_)
for k_, m in enumerate(('F5', 'C6', 'F6', 'A6', 'C7')): pno(87.4 + .22 * k_, m, 3.2, .28, .6, pan=-.4 + .2 * k_)

# ================================================================== reverb + bus mix
ir = make_ir(4.2, 9)
wet = {'str': .36, 'choir': .55, 'brass': .3, 'piano': .32, 'harp': .42, 'bell': .6, 'sub': 0, 'timp': .2, 'dry': 0}
lvl = {'str': 1.0, 'choir': .85, 'brass': .75, 'piano': 1.0, 'harp': .8, 'bell': .8, 'sub': .95, 'timp': .9, 'dry': 1.0}
ML = np.zeros(B['str'].N, np.float32); MR = np.zeros(B['str'].N, np.float32)
for k, b in B.items():
    L, R = b.L * lvl[k], b.R * lvl[k]
    if wet[k] > 0: wl, wr = reverb(L, R, ir, wet[k]); L = L + wl; R = R + wr
    ML += L; MR += R
    sf.write(f'/home/claude/music/out66/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out66/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

