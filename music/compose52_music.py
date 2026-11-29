"""Episode 52 (Exodus 2, Drawn from the Water) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a low hush, three months in hiding (a1) -> tender, hushed work: the sealed basket among the reeds (a2) -> a held breath, then wonder: the sister watches, Pharaoh's daughter finds the baby (b1) ->
the first warm peak: she pities him, the baby's own mother is brought (b2) -> calm and settled: he grows, is adopted, is named Moses (c1) -> dark and taut: the beating, the killing (c2) -> cold and watchful, then a running pulse: the next day, Pharaoh hears, Moses flees (d1) ->
heavy, then lifting: the Israelites groan, their cry rises (d2) -> the warm peak of the story: God heard and remembered his covenant -> the reflection and question as before.
Outputs: out52/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out52', exist_ok=True)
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






# ================================================================== 0 - 3.5  a Levite woman hid her fine baby for three months (2:2): a low hush, fear held quiet
drone(0, 4.4, FQ('D1'), .14, att=1.4, rel=1.4)
pad(0.2, 4.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.0, bright=700)
solo(0.9, 'A4', 2.2, .11, att=.7, bright=850); bell(1.8, 'D6', .07, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 0.3, .06)
# ================================================================== 3.5 - 9.0  she could hide him no more: she sealed a papyrus basket with pitch (2:3): tender, hushed work
pad(3.5, 9.6, ['F2', 'C3', 'F3', 'A3'], .28, att=1.0, bright=900)
trem_pad(5.0, 8.8, ['D3', 'A3', 'F4'], .04, 5.2)
pno(4.0, 'F5', 2.2, .07, .40); solo(5.0, 'D5', 2.4, .12, att=.6, bright=950); pno(6.6, 'A4', 2.2, .07, .40); bell(7.4, 'A6', .07, d=4.6); solo(7.8, 'F5', 2.2, .11, att=.6, bright=1000)
# ================================================================== 9.0 - 16.9  placed among the Nile reeds; his sister watched from afar; Pharaoh's daughter came to bathe (2:3-5): gentle drift, then a held breath
pad(9.0, 17.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1000)
choir(9.4, 16.9, ['F3', 'A3', 'C4'], .14, 'oo', att=1.4)
bell(10.0, 'F6', .08, d=4.6); pno(11.0, 'C5', 2.2, .07, .40); solo(12.4, 'A4', 2.4, .11, att=.6, bright=1000); pno(14.0, 'F5', 2.2, .07, .42); bell(14.8, 'C7', .07, d=4.4)
trem_pad(14.8, 17.2, ['D3', 'A3', 'F4'], .05, 5.6)
# ================================================================== 16.9 - 20.0  she found the basket and saw a crying baby (2:5-6): a quiet swell of wonder
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .6), 16.9, .08)
pad(16.9, 20.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
solo(17.1, 'D5', 2.4, .13, att=.5, bright=1200); bell(17.6, 'F6', .09, d=4.6); pno(18.6, 'A5', 2.2, .08, .42); solo(19.0, 'F5', 2.2, .12, att=.5, bright=1200)
# ================================================================== 20.0 - 26.7  she pitied him; his sister offered a Hebrew nurse; the baby's own mother (2:6-9): warm, rising
pad(20.0, 27.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=.9, bright=1500)
choir(20.2, 26.8, ['F3', 'A3', 'C4', 'F4'], .26, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.6, att=.6, rel=1.4, peak=1500), 20.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
solo(20.6, 'C5', 2.4, .14, att=.5, bright=1400); bell(21.4, 'A6', .09, d=4.6); pno(22.4, 'F5', 2.2, .08, .44); solo(23.4, 'A4', 2.4, .12, att=.5, bright=1300); pno(24.8, 'C6', 2.0, .08, .44); bell(25.6, 'F6', .10, d=4.6)
# ================================================================== 26.7 - 35.2  when he grew he was adopted; she named him Moses: I drew him out of the water (2:10): calm and settled, a warm swell at the name
pad(26.7, 35.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1300)
choir(27.4, 32.8, ['F3', 'A3', 'C4'], .16, 'oo', att=1.3)
solo(27.8, 'A4', 2.4, .12, att=.6, bright=1100); pno(29.4, 'F5', 2.2, .07, .42); bell(30.2, 'C7', .07, d=4.4); pno(31.6, 'A5', 2.2, .07, .42); solo(31.4, 'C5', 2.4, .12, att=.5, bright=1200)
choir(33.0, 36.0, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.8); bell(33.1, 'F6', .12, d=4.6); pno(33.6, 'C6', 2.0, .08, .44); solo(34.0, 'A4', 2.2, .12, att=.5, bright=1200)
# ================================================================== 35.2 - 41.3  Moses saw an Egyptian beating a Hebrew; he looked around and killed him (2:11-12): dark and taut, timpani and low brass
pad(35.2, 41.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.4, bright=700)
drone(35.2, 41.8, FQ('D1'), .17, att=.5, rel=1.4)
trem_pad(35.6, 40.4, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((36.0, 37.0, 38.0, 38.9)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .05 + .012 * k_)
solo(36.6, 'F4', 2.4, .12, att=.5, bright=850)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.4, rel=1.5, peak=1100), 39.6, .10, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('D1'), 2.6, .8), 39.9, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 40.0, .22)
bell(40.6, 'D6', .08, d=4.6)
# ================================================================== 41.3 - 48.9  the next day, a Hebrew asked who made you our judge; Pharaoh heard; Moses fled to Midian (2:13-15): cold and watchful, then a running pulse
pad(41.3, 49.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=900)
trem_pad(42.0, 46.0, ['F3', 'A3', 'C4'], .05, 5.4)
solo(42.4, 'D5', 2.4, .11, att=.5, bright=1000); pno(44.0, 'A4', 2.2, .07, .40); bell(44.8, 'F6', .08, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .7), 45.3, .11)
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1000), 45.4, .09, pan=-.2 + .1 * (nn(m_) % 4))
for k_, t_ in enumerate((46.9, 47.5, 48.1, 48.7)): B['timp'].add(S.timpani(FQ('D1'), 1.0, .5), t_, .07 + .012 * k_)
solo(46.6, 'F4', 2.2, .12, att=.4, bright=900)
# ================================================================== 48.9 - 53.9  the Israelites groaned under slavery, and their cry rose to God (2:23): heavy, then lifting
pad(48.9, 54.4, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.5, bright=800)
drone(48.9, 54.4, FQ('D1'), .16, att=.7, rel=1.4)
for k_, t_ in enumerate((49.4, 50.4, 51.4)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .01 * k_)
solo(49.8, 'A4', 2.2, .12, att=.5, bright=900)
solo(51.3, 'A4', 1.6, .12, att=.4, bright=1100); solo(52.0, 'C5', 1.6, .13, att=.4, bright=1300); solo(52.7, 'F5', 1.8, .14, att=.4, bright=1500)
choir(51.4, 54.2, ['F3', 'A3', 'C4'], .20, 'oo', att=1.0)
# ================================================================== 53.9 - 60.6  God heard, and remembered his covenant with Abraham, Isaac and Jacob (2:24): the warm peak of the story, then settling into the reflection
pad(53.8, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(54.0, 60.0, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 54.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 53.9, .14); bell(54.3, 'F6', .12, d=4.4); solo(54.9, 'D5', 2.4, .16, att=.4, bright=1800); pno(56.2, 'A5', 2.2, .10, .5); bell(57.0, 'C7', .10, d=4.4); solo(57.6, 'F5', 2.4, .14, att=.4, bright=1700)
bell(58.6, 'A6', .10, d=4.6); pno(59.0, 'F5', 2.2, .08, .44)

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
    sf.write(f'/home/claude/music/out52/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out52/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

