"""Episode 60 (Exodus 10, The Locusts and the Darkness) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the warning, tomorrow locusts (a1) -> the servants: Egypt is ruined (a2) -> who is to go, all of us, only the men (b1) -> the east wind, the swarm, the land eaten bare (b2) ->
I have sinned, the west wind, the heart hardened (c1) -> the darkness and the light in Goshen (c2) -> go but leave your flocks, not a hoof (d1) -> the heart hardened, never see my face again, as you say (d2) -> the reflection and question as before.
Outputs: out60/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out60', exist_ok=True)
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






# ================================================================== 0 - 4.3  Moses and Aaron warn Pharaoh (10:3-4): a still court at dawn, a hushed low weight
pad(0.0, 4.9, ['D2', 'A2', 'D3', 'F3'], .30, att=.6, bright=900)
drone(0.0, 4.9, FQ('D1'), .13, att=.6, rel=1.2)
choir(0.2, 4.2, ['D3', 'F3', 'A3', 'D4'], .15, 'oo', att=.9)
bell(0.5, 'A6', .07, d=4.6); solo(1.3, 'F4', 2.2, .10, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .8), 3.0, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 3.02, .10)
# ================================================================== 4.3 - 7.5  tomorrow, locusts will cover the land (10:4-5): a rising unease
pad(4.3, 8.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.6, bright=850)
trem_pad(4.6, 8.4, ['D3', 'A3', 'F4'], .06, 6.0)
solo(5.2, 'Bb4', 2.0, .09, att=.5, bright=900); pno(6.4, 'D5', 2.0, .05, .38)
# ================================================================== 7.5 - 12.7  the servants of Pharaoh: let them go, do you not see that Egypt is ruined (10:7): mournful, thin
pad(7.5, 13.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=850)
solo(8.0, 'Db5', 2.2, .09, att=.6, bright=800); solo(10.2, 'F4', 2.0, .09, att=.5, bright=800)
trem_pad(10.4, 12.9, ['F3', 'Bb3', 'Db4'], .05, 5.2)
bell(11.0, 'Db6', .05, d=4.6)
# ================================================================== 12.7 - 14.6  Pharaoh asks who is to go (10:8): a pause, a low breath
pad(12.7, 15.0, ['D2', 'A2', 'D3', 'F3'], .30, att=.5, bright=950)
drone(12.7, 15.0, FQ('D1'), .12, att=.5, rel=1.0)
# ================================================================== 14.6 - 18.4  Moses: with our young and our old, with our flocks and herds (10:9): warm, brief hope
pad(14.6, 18.8, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1300)
choir(14.8, 18.2, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.9)
solo(15.2, 'C5', 2.2, .11, att=.5, bright=1300); bell(16.0, 'F6', .07, d=4.6); pno(17.0, 'A5', 2.0, .06, .42)
# ================================================================== 18.4 - 21.0  Pharaoh: only the men (10:11): the warmth is shut, cold low brass
pad(18.4, 21.4, ['G2', 'D3', 'G3', 'Bb3'], .30, att=.4, bright=800)
drone(18.4, 21.4, FQ('G1'), .13, att=.4, rel=1.2)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 2.4, att=.3, rel=1.2, peak=1200), 18.7, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('G1'), 2.2, .9), 19.0, .12); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 19.02, .12)
solo(19.6, 'Bb4', 2.0, .08, att=.6, bright=800)
# ================================================================== 21.0 - 24.7  the east wind all that day and all that night (10:13): wind, a swelling tremolo, a rising night
pad(21.0, 25.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.8, bright=900)
trem_pad(21.2, 25.0, ['D3', 'A3', 'F4'], .07, 6.6)
drone(21.0, 25.0, FQ('Bb1'), .12, att=.8, rel=1.0)
solo(22.4, 'Db5', 2.0, .08, att=.6, bright=800)
# ================================================================== 24.7 - 27.9  the locusts ate every plant and all the fruit (10:15): dissonant, relentless, the land bare
pad(24.7, 28.3, ['Bb1', 'F2', 'Bb2', 'Db3', 'E3'], .40, att=.3, bright=1500)
trem_pad(24.8, 28.3, ['Db3', 'F3', 'A3', 'E4'], .09, 8.2)
for k_, tt_ in enumerate((25.1, 25.9, 26.7, 27.5)): B['timp'].add(S.timpani(FQ('Bb1' if k_ % 2 == 0 else 'F1'), 1.6, .8), tt_, .08)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 2.6, att=.3, rel=1.0, peak=1500), 25.2, .08, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 27.9 - 31.2  Pharaoh: I have sinned, forgive my sin just this once (10:16-17): a fragile admission
pad(27.9, 31.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=1000)
trem_pad(28.2, 31.2, ['D3', 'A3', 'F4'], .05, 5.2)
solo(28.8, 'F4', 2.0, .10, att=.5, bright=950); pno(30.0, 'A4', 2.0, .06, .38); bell(30.6, 'D6', .05, d=4.6)
# ================================================================== 31.2 - 33.9  a very strong west wind lifted the locusts and drove them into the sea (10:19): a release, a clearing
pad(31.2, 34.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=.4, bright=1700)
choir(31.4, 34.0, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=.5)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 31.6, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 31.62, .10)
solo(32.0, 'C5', 2.2, .11, att=.4, bright=1500); bell(32.8, 'F6', .08, d=4.6); pno(33.4, 'A5', 2.0, .07, .44)
# ================================================================== 33.9 - 36.8  but the LORD hardened Pharaoh's heart (10:20): the weight returns
pad(33.9, 37.2, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(33.9, 37.2, FQ('D1'), .15, att=.5, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 34.5, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 34.52, .14)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.8, att=.6, rel=1.2, peak=900), 35.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 36.8 - 41.5  dense darkness over Egypt for three days (10:21-22): almost nothing, a very low held weight, a distant cluster
pad(36.8, 41.9, ['Bb1', 'F2', 'Bb2'], .34, att=1.4, bright=500)
drone(36.8, 41.9, FQ('Bb1'), .16, att=1.2, rel=1.6)
drone(37.2, 41.9, FQ('F1'), .10, att=1.5, rel=1.6)
trem_pad(38.0, 41.6, ['Db3', 'E3', 'A3'], .04, 4.2)
B['timp'].add(S.timpani(FQ('Bb1'), 3.0, .9), 37.4, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 3.0), 37.42, .13)
solo(40.0, 'E4', 2.0, .05, att=.9, bright=600)
# ================================================================== 41.5 - 44.9  but all the Israelites had light where they lived (10:23): warm light opens in the dark: the peak of warmth
pad(41.5, 45.3, ['F2', 'C3', 'F3', 'A3', 'C4'], .38, att=1.0, bright=1600)
choir(41.7, 45.1, ['F3', 'A3', 'C4', 'F4'], .26, 'ah', att=1.0)
solo(42.2, 'C5', 2.2, .12, att=.5, bright=1500); bell(43.1, 'F6', .09, d=4.6); bell(43.9, 'A6', .06, d=4.6); pno(44.0, 'A5', 2.0, .07, .44)
# ================================================================== 44.9 - 48.8  Pharaoh: go, even your children, but leave your flocks and herds (10:24): a bargain, tentative
pad(44.9, 49.2, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.7, bright=1000)
trem_pad(45.1, 48.6, ['D3', 'A3', 'F4'], .05, 5.4)
solo(45.9, 'Bb4', 2.0, .09, att=.5, bright=950); pno(47.3, 'D5', 2.0, .05, .40)
# ================================================================== 48.8 - 52.8  Moses: not a hoof shall be left behind (10:26): firm, a rising line
pad(48.8, 53.2, ['F2', 'C3', 'F3', 'A3'], .36, att=.4, bright=1500)
choir(49.0, 52.6, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .9), 49.0, .12); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 49.02, .12)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.8, att=.4, rel=1.0, peak=1700), 49.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
solo(50.2, 'C5', 2.2, .11, att=.4, bright=1500); bell(51.0, 'F6', .08, d=4.6)
# ================================================================== 52.8 - 55.0  the LORD hardened Pharaoh's heart (10:27): a low weight
pad(52.8, 55.4, ['D2', 'A2', 'D3', 'F3'], .36, att=.3, bright=750)
drone(52.8, 55.4, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .9), 53.3, .13); B['sub'].add(S.sub_boom(FQ('D1'), 2.6), 53.32, .14)
# ================================================================== 55.0 - 57.9  never see my face again (10:28): cold and final
pad(55.0, 58.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.5, bright=800)
drone(55.0, 58.2, FQ('Bb1'), .13, att=.7, rel=1.2)
for m_ in ('Bb2', 'D3', 'F3'): B['brass'].add(horn(M(m_), 2.8, att=.5, rel=1.2, peak=1100), 55.5, .08, pan=-.1 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .9), 56.3, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 56.32, .13)
# ================================================================== 57.9 - 60.6  Moses: just as you say (10:29): quiet, resigned, into the reflection
pad(57.9, 61.0, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(57.9, 61.0, FQ('D1'), .12, att=.7, rel=1.4)
solo(58.6, 'F4', 2.0, .09, att=.6, bright=800)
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
    sf.write(f'/home/claude/music/out60/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out60/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

