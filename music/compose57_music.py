"""Episode 57 (Exodus 7, The Nile Turns to Blood) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD's light over the Nile, Pharaoh in his court, the Egyptians will know the LORD (a1) -> two old brothers, the staff becomes a snake, the magicians do the same, the snake swallows theirs (a2, b1) ->
Pharaoh's heart is hard, he will not listen (b2) -> the morning on the bank, let my people go, by this you will know (c1, c2) -> the strike, the water turns to blood, the fish die (d1) -> the magicians copy it, Pharaoh goes into his house (d2) ->
the Egyptians dig, seven days (d2) -> the reflection and question as before.
Outputs: out57/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out57', exist_ok=True)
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






# ================================================================== 0 - 1.9  the LORD's light over the Nile: a hushed, sacred opening
pad(0.0, 2.3, ['F2', 'C3', 'F3', 'A3'], .30, att=.5, bright=1000)
choir(0.1, 2.2, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=.8)
bell(0.5, 'F6', .09, d=4.6); solo(1.0, 'C5', 2.0, .10, att=.4, bright=1100)
# ================================================================== 1.9 - 4.0  Pharaoh in his court (7:1-4): the throne, low brass and a drum
pad(1.9, 4.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=800)
drone(1.9, 4.4, FQ('D1'), .16, att=.3, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 2.05, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 2.08, .13)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.4, att=.4, rel=1.2, peak=1000), 2.6, .08, pan=-.1 + .1 * (nn(m_) % 4))
# ================================================================== 4.0 - 6.7  the Egyptians shall know that I am the LORD (7:5): a glowing pad
pad(4.0, 7.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1500)
choir(4.2, 6.9, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.8)
bell(4.5, 'F6', .08, d=4.6); solo(5.0, 'D5', 2.0, .12, att=.4, bright=1400); bell(6.0, 'C7', .06, d=4.4)
# ================================================================== 6.7 - 11.0  Moses eighty, Aaron eighty-three (7:7): sparse, aged
pad(6.7, 11.3, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=900)
solo(7.4, 'A4', 2.0, .10, att=.5, bright=900); pno(8.5, 'F4', 2.0, .06, .38); solo(9.3, 'G4', 1.8, .09, att=.5, bright=900); bell(10.2, 'D6', .05, d=4.6)
# ================================================================== 11.0 - 15.4  Aaron's staff, thrown down, becomes a snake (7:10): a held breath, then the swell
pad(11.0, 12.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.4, bright=850)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 11.9, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 11.92, .11)
trem_pad(12.3, 15.6, ['D3', 'A3', 'F4'], .08, 5.8)
pad(12.5, 15.7, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.25, bright=1100)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 12.85, .14); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 12.88, .15)
for m_ in ('Bb2', 'Db3', 'F3'): B['brass'].add(horn(M(m_), 2.6, att=.25, rel=1.2, peak=1500), 12.85, .10, pan=-.2 + .1 * (nn(m_) % 4))
bell(12.9, 'Db6', .06, d=4.6); solo(13.6, 'Db5', 1.8, .10, att=.4, bright=1000)
# ================================================================== 15.4 - 19.9  the magicians of Egypt do the same (7:11-12): eerie, a shimmer under low strings
trem_pad(15.4, 20.2, ['D3', 'A3', 'F4'], .08, 6.6)
pad(15.4, 20.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=1000)
for t_, nm in ((17.7, 'F5'), (18.2, 'A5'), (18.7, 'Db6')): bell(t_ + .5, nm, .06, d=3.6)
solo(16.6, 'Db5', 2.0, .09, att=.5, bright=950); solo(18.6, 'F5', 1.8, .08, att=.4, bright=1100)
# ================================================================== 19.9 - 22.9  Aaron's staff swallows theirs (7:12): the peak, three hard hits and brass
pad(19.9, 23.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .42, att=.3, bright=1800)
choir(20.2, 23.0, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.5)
for k_, t_ in enumerate((20.6, 21.2, 21.8)):
    B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .9), t_, .15); B['sub'].add(S.sub_boom(FQ('Bb1'), 1.8), t_ + .02, .13)
    for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 1.8, att=.2, rel=1.0, peak=1900), t_, .08 + .02 * k_, pan=-.2 + .1 * (nn(m_) % 4))
bell(21.9, 'F6', .08, d=4.6); solo(22.0, 'D5', 2.0, .12, att=.3, bright=1600)
# ================================================================== 22.9 - 25.4  Pharaoh's heart is hard (7:13): heavy, falling
pad(22.9, 25.8, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=750)
drone(22.9, 25.8, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 23.3, .11); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 23.32, .12); solo(24.0, 'F4', 2.0, .10, att=.6, bright=800)
# ================================================================== 25.4 - 29.0  he would not listen, as the LORD had said (7:13): cold, low brass
pad(25.4, 29.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.6, bright=800)
drone(25.4, 29.4, FQ('G1'), .13, att=.6, rel=1.4)
for m_ in ('D3', 'G3'): B['brass'].add(horn(M(m_), 2.8, att=.8, rel=1.2, peak=950), 26.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(27.4, 'Bb4', 2.0, .09, att=.6, bright=800); pno(28.2, 'D4', 1.8, .05, .36)
# ================================================================== 29.0 - 31.7  the morning on the bank of the Nile (7:15): quiet, a little light
pad(29.0, 32.0, ['F2', 'C3', 'F3', 'A3'], .26, att=1.0, bright=1100)
solo(29.4, 'F4', 2.0, .10, att=.5, bright=1100); pno(30.4, 'C5', 2.0, .06, .40); bell(31.0, 'A6', .06, d=4.6)
# ================================================================== 31.7 - 35.0  the LORD, the God of the Hebrews, sent me to you (7:16): firm and warm
pad(31.7, 35.3, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=.7, bright=1300)
choir(31.9, 35.1, ['F3', 'Bb3', 'D4'], .18, 'oo', att=.9)
solo(32.2, 'D5', 2.2, .11, att=.5, bright=1300); pno(33.4, 'Bb4', 2.0, .06, .42); bell(34.0, 'F6', .06, d=4.6)
# ================================================================== 35.0 - 37.9  let my people go, that they may serve me (7:16): hope rises
pad(35.0, 38.2, ['F2', 'C3', 'F3', 'A3'], .34, att=.8, bright=1400)
choir(35.2, 37.9, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=.9)
solo(35.5, 'C5', 2.2, .12, att=.5, bright=1400); bell(36.0, 'F6', .08, d=4.6); pno(36.8, 'A5', 2.0, .07, .44)
# ================================================================== 37.9 - 41.0  by this you shall know that I am the LORD (7:17): a glowing pad, a held tension
pad(37.9, 41.5, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.7, bright=1500)
choir(38.1, 41.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.8)
solo(38.4, 'D5', 2.2, .12, att=.4, bright=1400); bell(39.2, 'C7', .06, d=4.4)
trem_pad(40.0, 43.3, ['D3', 'A3', 'F4'], .07, 5.6)
# ================================================================== 41.0 - 46.4  the strike (7:20): a rise to 43.3, a great hit, the red spreads
pad(41.0, 43.3, ['D2', 'A2', 'D3', 'F3'], .34, att=1.2, bright=1000)
drone(41.0, 43.4, FQ('D1'), .15, att=1.0, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 43.3, .16); B['sub'].add(S.sub_boom(FQ('D1'), 3.2), 43.3, .18)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.4, att=.1, rel=1.6, peak=2000), 43.3, .12, pan=-.2 + .1 * (nn(m_) % 4))
pad(43.3, 47.0, ['D2', 'A2', 'D3', 'F3', 'Bb3'], .40, att=.2, bright=1300)
choir(43.5, 46.8, ['D3', 'F3', 'A3', 'D4'], .22, 'ah', att=.4)
bell(43.4, 'D6', .09, d=4.6); solo(44.6, 'F4', 2.0, .11, att=.5, bright=1000)
# ================================================================== 46.4 - 49.7  the fish die, the river stinks, the Egyptians cannot drink (7:21): dark and low
trem_pad(46.4, 50.0, ['D3', 'A3', 'F4'], .07, 5.6)
pad(46.4, 50.0, ['Bb1', 'F2', 'Bb2', 'Db3'], .38, att=.5, bright=800)
drone(46.4, 50.0, FQ('Bb1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 46.6, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.6, att=.7, rel=1.2, peak=950), 47.2, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(48.2, 'Db5', 1.8, .08, att=.5, bright=800)
# ================================================================== 49.7 - 52.6  the magicians do the same with their magic (7:22): the bowls turn red, a cold shimmer
pad(49.7, 52.9, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=900)
for t_, nm in ((50.9, 'D6'), (51.3, 'F6'), (51.7, 'A6')): bell(t_, nm, .07, d=3.8)
drone(49.7, 52.9, FQ('D1'), .14, att=.5, rel=1.2)
# ================================================================== 52.6 - 55.4  Pharaoh turns and goes into his house (7:23): a held, closing weight
pad(52.6, 55.8, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.5, bright=750)
drone(52.6, 55.8, FQ('G1'), .14, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('G1'), 2.0, .7), 54.7, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.0), 54.72, .12)
solo(53.4, 'D5', 2.0, .09, att=.6, bright=800)
# ================================================================== 55.4 - 57.6  the Egyptians dig along the Nile for water (7:24): sparse, uneasy
pad(55.4, 58.0, ['D2', 'A2', 'D3', 'F3'], .26, att=.6, bright=800)
solo(55.9, 'F4', 1.8, .08, att=.5, bright=850); pno(56.8, 'A4', 1.8, .05, .36)
# ================================================================== 57.6 - 60.6  seven days (7:25): a warm swell into the reflection
pad(57.6, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.0, bright=1200)
choir(57.8, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.0)
solo(58.0, 'D5', 2.2, .12, att=.5, bright=1300); bell(58.4, 'F6', .08, d=4.6); pno(59.0, 'A5', 2.0, .07, .44); solo(59.4, 'F5', 1.8, .10, att=.5, bright=1200)
bell(60.0, 'C7', .06, d=4.4)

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
    sf.write(f'/home/claude/music/out57/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out57/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

