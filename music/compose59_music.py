"""Episode 59 (Exodus 9, The Hail) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the shaft of light over the still herd, Israel's flock untouched (a1) -> the soot from the kiln, the boils, the heart hardened (a2) -> the warning of hail (b1) -> the servants who hurry their animals in, the others who do not (b2) ->
the staff, thunder, hail and lightning (c1) -> Goshen spared, Pharaoh: I have sinned (c2) -> pray, I will let you go; you do not yet fear the LORD God (d1) -> the hands spread, the hail stops, Pharaoh sins again (d2) -> the reflection and question as before.
Outputs: out59/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out59', exist_ok=True)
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






# ================================================================== 0 - 4.0  the LORD's hand on the livestock of Egypt (9:3): a shaft of light over a still field, hushed and heavy
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 4.6, FQ('D1'), .13, att=.6, rel=1.2)
choir(0.2, 4.1, ['D3', 'F3', 'A3', 'D4'], .16, 'oo', att=.9)
bell(0.5, 'A6', .08, d=4.6); solo(1.2, 'F4', 2.2, .10, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 2.6, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 2.62, .11)
# ================================================================== 4.0 - 7.5  not one of Israel's animals died (9:4-7): warm, safe
pad(4.0, 8.0, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1200)
choir(4.2, 7.7, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.9)
solo(4.6, 'C5', 2.2, .11, att=.5, bright=1300); bell(5.2, 'F6', .07, d=4.6); pno(6.2, 'A5', 2.0, .06, .42)
# ================================================================== 7.5 - 10.2  Moses takes soot from the kiln and throws it toward heaven (9:8, thrown at 9.0): a low gathering, a rise, a hit
pad(7.5, 9.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.5, bright=800)
drone(7.5, 9.5, FQ('G1'), .12, att=.5, rel=1.0)
trem_pad(8.0, 10.6, ['D3', 'A3', 'F4'], .06, 5.8)
B['timp'].add(S.timpani(FQ('G1'), 2.4, 1.0), 9.0, .15); B['sub'].add(S.sub_boom(FQ('G1'), 2.4), 9.02, .16)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 2.4, att=.15, rel=1.2, peak=1500), 9.0, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(9.1, 'D6', .07, d=4.6)
# ================================================================== 10.2 - 13.4  boils on people and animals (9:9-10): thin and uneasy, a held dissonance
pad(10.2, 13.9, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.6, bright=850)
trem_pad(10.4, 13.9, ['F3', 'Bb3', 'Db4'], .05, 5.2)
solo(10.6, 'Db5', 2.2, .08, att=.6, bright=800); solo(12.0, 'F4', 1.8, .08, att=.5, bright=800)
# ================================================================== 13.4 - 16.3  the LORD hardened the heart of Pharaoh (9:12): a low weight
pad(13.4, 16.9, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(13.4, 16.9, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 13.9, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 13.92, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.2, peak=950), 14.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(15.0, 'A4', 2.0, .09, att=.6, bright=800)
# ================================================================== 16.3 - 21.0  the warning, tomorrow hail (9:18-19): a hush, a rising unease; the sky darkens (19.0)
pad(16.3, 19.5, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.6, bright=850)
drone(16.3, 19.5, FQ('G1'), .12, att=.5, rel=1.2)
solo(17.0, 'Bb4', 2.0, .09, att=.5, bright=900); pno(18.0, 'D5', 2.0, .05, .38)
trem_pad(18.6, 22.0, ['D3', 'A3', 'F4'], .06, 5.6)
pad(19.0, 22.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=950)
# ================================================================== 21.0 - 28.1  the servants who feared the word of the LORD hurry their animals in (9:20): urgent, a soft pulse
pad(21.0, 24.5, ['F2', 'C3', 'F3', 'A3'], .26, att=.5, bright=1100)
choir(21.4, 24.3, ['F3', 'A3', 'C4'], .13, 'oo', att=.8)
solo(21.6, 'C5', 1.8, .10, att=.4, bright=1100); bell(22.2, 'F6', .06, d=4.6)
for k_, tt_ in enumerate((24.4, 25.3, 26.2, 27.1)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C2'), 1.2, .5), tt_, .06)
pad(24.2, 28.5, ['D2', 'A2', 'D3', 'F3'], .28, att=.5, bright=950)
solo(25.0, 'A4', 1.8, .09, att=.4, bright=1000); pno(26.2, 'F4', 1.8, .06, .40)
# ================================================================== 28.1 - 30.5  the others do not take it to heart (9:21): cold, low brass
pad(28.1, 31.0, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.5, bright=800)
drone(28.1, 30.8, FQ('G1'), .12, att=.5, rel=1.2)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.0, peak=950), 28.6, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(29.2, 'Bb4', 2.0, .08, att=.6, bright=800)
# ================================================================== 30.5 - 32.6  Moses stretches out his staff toward heaven (9:22-23): a held breath, then a rise
pad(30.4, 33.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .36, att=.5, bright=1100)
trem_pad(30.6, 33.3, ['D3', 'A3', 'F4'], .08, 6.4)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 31.4, .13); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 31.42, .13)
# ================================================================== 32.6 - 38.4  thunder, hail and lightning; the hail struck down everything in the open (9:23-25): the peak
pad(32.6, 38.9, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .50, att=.2, bright=2200)
choir(32.8, 38.7, ['F3', 'Bb3', 'Db4', 'F4'], .26, 'ah', att=.4)
for tf_, nm_ in ((32.9, 'Bb1'), (33.7, 'F1'), (34.7, 'Bb1'), (36.0, 'F1'), (37.0, 'Bb1')):
    B['timp'].add(S.timpani(FQ(nm_), 2.0, 1.0), tf_ + .02, .15); B['sub'].add(S.sub_boom(FQ(nm_), 2.0), tf_ + .04, .14)
for tt_, ch_ in ((33.0, ('Bb2', 'Db3', 'F3')), (34.8, ('F3', 'Bb3', 'Db4')), (36.0, ('Bb2', 'Db3', 'F3'))):
    for m_ in ch_: B['brass'].add(horn(M(m_), 2.6, att=.2, rel=1.2, peak=1900), tt_, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(34.2, 'Db5', 2.0, .12, att=.3, bright=1600); bell(34.0, 'F6', .07, d=4.6); bell(36.2, 'Db6', .06, d=4.6)
# ================================================================== 38.4 - 40.0  Goshen was spared (9:26): sudden warm light in the storm
pad(38.3, 41.7, ['F2', 'C3', 'F3', 'A3'], .36, att=.35, bright=1500)
choir(38.4, 41.5, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.5)
solo(38.7, 'C5', 2.0, .12, att=.4, bright=1400); bell(39.0, 'F6', .08, d=4.6); pno(40.0, 'A5', 2.0, .06, .42)
# ================================================================== 40.0 - 46.1  Pharaoh: this time I have sinned; the LORD is in the right (9:27); pray, and I will let you go (9:28): a fragile admission
pad(40.8, 46.4, ['D2', 'A2', 'D3', 'F3'], .30, att=.8, bright=1000)
trem_pad(41.0, 44.0, ['D3', 'A3', 'F4'], .05, 5.2)
solo(41.8, 'F4', 2.0, .10, att=.5, bright=950); pno(43.2, 'A4', 2.0, .06, .38); solo(44.6, 'G4', 1.8, .08, att=.5, bright=900); bell(45.2, 'D6', .05, d=4.6)
# ================================================================== 46.1 - 49.7  the promise (9:28): a fragile hope
pad(46.1, 50.0, ['F2', 'C3', 'F3', 'A3'], .28, att=.9, bright=1200)
choir(46.4, 49.6, ['F3', 'A3', 'C4', 'F4'], .16, 'oo', att=.9)
solo(46.8, 'C5', 2.0, .10, att=.5, bright=1200); bell(47.6, 'F6', .06, d=4.6); pno(48.6, 'A5', 2.0, .06, .42)
# ================================================================== 49.7 - 53.9  Moses: you do not yet fear the LORD God (9:30): somber, stern
pad(49.7, 54.3, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.6, bright=1000)
drone(49.7, 54.3, FQ('Bb1'), .12, att=.7, rel=1.2)
choir(50.4, 53.7, ['F3', 'Bb3', 'D4'], .14, 'oo', att=.9)
solo(51.0, 'D5', 2.0, .09, att=.5, bright=1000); pno(52.4, 'Bb4', 2.0, .06, .40)
# ================================================================== 53.9 - 57.1  Moses spreads out his hands; the hail stops (9:33): a release, the storm clears
pad(53.8, 57.5, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.5, bright=1600)
choir(54.0, 57.3, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 54.2, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 54.22, .10)
solo(54.6, 'C5', 2.2, .11, att=.4, bright=1500); bell(55.4, 'F6', .08, d=4.6); pno(56.2, 'A5', 2.0, .07, .44)
# ================================================================== 57.1 - 60.6  Pharaoh sins again and hardens his heart (9:34-35): the weight returns, into the reflection
pad(57.0, 61.0, ['D2', 'A2', 'D3', 'F3'], .38, att=.3, bright=750)
drone(57.0, 61.0, FQ('D1'), .15, att=.5, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 57.8, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 57.82, .14)
solo(58.5, 'F4', 2.0, .09, att=.6, bright=800)
choir(59.4, 61.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.0); bell(60.0, 'C7', .06, d=4.4)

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
    sf.write(f'/home/claude/music/out59/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out59/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

