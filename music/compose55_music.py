"""Episode 55 (Exodus 5, No More Straw) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the court, Pharaoh's scorn and refusal (a1, a2, b1) -> the order that takes away the straw, the yard, the work grows heavier (b2, c1) ->
the people scatter for stubble, the foremen are beaten (c2) -> they cry out and are mocked (d1) -> they blame Moses and Aaron; Moses brings his complaint to the LORD at dusk (d2) -> the reflection and question as before.
Outputs: out55/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out55', exist_ok=True)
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






# ================================================================== 0 - 3.6  Moses and Aaron before Pharaoh (5:1): a stately, tense court, low brass and a first drum
pad(0.0, 3.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.5, bright=900)
drone(0, 3.9, FQ('D1'), .16, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 0.25, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.4), 0.28, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1200), 0.6, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(1.2, 'F4', 2.2, .10, att=.5, bright=900); bell(2.4, 'D6', .05, d=4.6)
# ================================================================== 3.6 - 8.1  thus says the LORD: let my people go, a feast in the wilderness (5:1): the sound lifts, majestic
pad(3.6, 8.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.7, bright=1500)
choir(3.8, 8.2, ['F3', 'Bb3', 'D4', 'F4'], .24, 'ah', att=.9)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1500), 4.0, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .7), 3.7, .11); bell(4.2, 'F6', .09, d=4.6); solo(4.8, 'D5', 2.4, .13, att=.4, bright=1400)
pno(6.0, 'A5', 2.2, .08, .44); bell(6.8, 'C7', .07, d=4.4)
# ================================================================== 8.1 - 11.6  who is the LORD? (5:2): Pharaoh's scorn, cold and low
pad(8.1, 11.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=750)
drone(8.1, 11.9, FQ('D1'), .16, att=.3, rel=1.3)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 8.4, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.3, peak=900), 9.2, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(9.5, 'F4', 2.0, .11, att=.5, bright=800); B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 10.6, .09)
# ================================================================== 11.6 - 14.4  I will not let Israel go (5:2): a hard refusal
pad(11.6, 14.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .42, att=.15, bright=1300)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 12.55, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 12.58, .18)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=.8, peak=1700), 12.6, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 1.4, .6), 13.7, .09)
# ================================================================== 14.4 - 17.2  a three days' journey to sacrifice (5:3): a plea, sparse
pad(14.4, 17.6, ['D2', 'A2', 'D3', 'F3'], .22, att=.8, bright=800)
solo(14.8, 'A4', 2.0, .11, att=.5, bright=850); pno(15.7, 'F4', 2.0, .06, .38); solo(16.2, 'G4', 1.8, .10, att=.5, bright=850); bell(16.7, 'D6', .05, d=4.6)
# ================================================================== 17.2 - 20.2  get back to your work (5:4): a dismissal, heavy
pad(17.2, 20.6, ['D2', 'A2', 'D3', 'F3'], .32, att=.3, bright=700)
drone(17.2, 20.6, FQ('D1'), .15, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 18.55, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 18.58, .12); solo(19.0, 'F4', 1.8, .10, att=.5, bright=750)
# ================================================================== 20.2 - 23.3  that day Pharaoh ordered the taskmasters (5:6): ominous, a tremble under low brass
trem_pad(20.2, 23.6, ['D3', 'A3', 'F4'], .07, 5.6)
pad(20.2, 23.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 20.35, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.6, att=.6, rel=1.2, peak=1000), 21.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
bell(22.4, 'Db6', .05, d=4.6)
# ================================================================== 23.3 - 28.0  no more straw, the same number of bricks (5:7-8): the yard, a plodding pulse
pad(23.3, 28.3, ['D2', 'A2', 'D3', 'F3'], .32, att=.5, bright=900)
for k_, t_ in enumerate((23.6, 24.4, 25.2, 26.0, 26.8, 27.6)): B['timp'].add(S.timpani(FQ('D1'), .9, .5), t_, .06 + .008 * k_)
pno(24.0, 'D3', 2.0, .07, .36); pno(25.6, 'A2', 2.0, .07, .36); solo(25.2, 'F4', 2.2, .10, att=.5, bright=850)
# ================================================================== 28.0 - 30.6  they are lazy (5:8): cold, cruel
pad(28.0, 30.9, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.2, bright=1000)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .8), 28.1, .11); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.0), 28.12, .12)
for m_ in ('Db3', 'F3'): B['brass'].add(horn(M(m_), 2.0, att=.3, rel=.9, peak=1300), 28.3, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(29.2, 'Db5', 1.6, .09, att=.4, bright=900)
# ================================================================== 30.6 - 35.0  make their work heavier (5:9): grinding, piling up
pad(30.6, 35.4, ['D2', 'A2', 'D3', 'F3'], .36, att=.8, bright=1100)
drone(30.6, 35.4, FQ('D1'), .16, att=.8, rel=1.3)
trem_pad(31.0, 35.2, ['D3', 'A3', 'F4'], .06, 6.2)
for k_ in range(7): B['timp'].add(S.timpani(FQ('D1'), .8, .5), 31.0 + .6 * k_, .05 + .012 * k_)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1400), 32.8, .08, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 35.0 - 38.6  the people scattered across Egypt to gather stubble (5:12): sparse and wide
pad(35.0, 39.0, ['F2', 'C3', 'F3', 'A3'], .22, att=1.0, bright=1100)
solo(35.3, 'A4', 2.0, .10, att=.5, bright=1100); bell(36.0, 'F6', .07, d=4.6); pno(36.6, 'C5', 2.0, .06, .40); bell(37.3, 'A6', .06, d=4.6); solo(37.5, 'F4', 1.8, .09, att=.5, bright=950)
# ================================================================== 38.6 - 43.5  the foremen of the Israelites were beaten (5:14): blows, then a low sorrow
pad(38.6, 43.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=800)
drone(38.6, 43.9, FQ('D1'), .16, att=.4, rel=1.3)
for t_, g_ in ((39.7, .10), (40.3, .09), (40.9, .10), (41.4, .08)): B['timp'].add(S.timpani(FQ('D1'), .9, .7), t_, g_); B['sub'].add(S.sub_boom(FQ('D1'), .9), t_ + .02, g_ + .02)
solo(41.8, 'F4', 2.2, .10, att=.6, bright=800); bell(42.6, 'D6', .05, d=4.6)
# ================================================================== 43.5 - 47.2  the foremen cried out to Pharaoh (5:15): plaintive
pad(43.5, 47.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1100)
choir(43.8, 47.0, ['F3', 'A3', 'D4'], .18, 'oo', att=1.0)
solo(44.2, 'D5', 2.2, .12, att=.4, bright=1100); pno(45.4, 'A4', 2.0, .07, .42); bell(45.8, 'F6', .07, d=4.6)
# ================================================================== 47.2 - 51.2  lazy! no straw, the same number of bricks (5:17-18): hard again
pad(46.9, 51.6, ['D2', 'A2', 'D3', 'F3'], .38, att=.2, bright=900)
drone(46.9, 51.6, FQ('D1'), .15, att=.3, rel=1.3)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 46.62, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 46.65, .13)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 48.4, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1100), 48.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(49.3, 'F4', 2.0, .10, att=.5, bright=800)
# ================================================================== 51.2 - 55.0  they blamed Moses and Aaron (5:20-21): weary, a falling line
pad(51.2, 55.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.9, bright=900)
solo(51.7, 'D5', 2.2, .11, att=.5, bright=1000); pno(52.8, 'Bb4', 2.0, .07, .40); solo(53.6, 'A4', 2.0, .10, att=.5, bright=900); bell(54.4, 'D6', .05, d=4.6)
# ================================================================== 55.0 - 60.6  Moses asked the LORD: why have you mistreated this people? (5:22-23): dusk, the shaft of light; a hush that settles into the reflection
pad(55.0, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.2, bright=1200)
choir(55.4, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .20, 'oo', att=1.2)
solo(55.8, 'D5', 2.4, .12, att=.5, bright=1300); bell(56.2, 'F6', .09, d=4.6); pno(57.0, 'A5', 2.2, .08, .46); solo(58.0, 'F5', 2.2, .11, att=.5, bright=1200)
bell(58.8, 'C7', .07, d=4.4); pno(59.4, 'F5', 2.2, .07, .44)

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
    sf.write(f'/home/claude/music/out55/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out55/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

