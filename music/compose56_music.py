"""Episode 56 (Exodus 6, I Will Free You) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the LORD speaks at the prayer place and Pharaoh stands firm (a1) -> I am the LORD, the God of the fathers, the covenant remembered (a2, b1) -> the groaning in the yard, then the promises
rise: I will free you, an outstretched arm, my people, your God (b2, c1) -> the land sworn; Moses tells the people but worn down they do not listen (c2) -> go to Pharaoh, how will he listen? (d1) ->
Moses and Aaron together at dusk (d2) -> the reflection and question as before.
Outputs: out56/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out56', exist_ok=True)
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






# ================================================================== 0 - 3.0  the LORD speaks to Moses (6:1): a hushed, sacred opening under a shaft of light
pad(0.0, 3.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1000)
choir(0.3, 3.3, ['F3', 'A3', 'C4', 'F4'], .20, 'ah', att=1.0)
bell(0.9, 'F6', .09, d=4.6); solo(1.4, 'C5', 2.0, .10, att=.5, bright=1100)
# ================================================================== 3.0 - 6.0  Pharaoh will let them go (6:1): the throne, low brass and a drum
pad(3.0, 6.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.3, bright=800)
drone(3.0, 6.4, FQ('D1'), .16, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 3.15, .12); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 3.18, .13)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.2, peak=1000), 3.7, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(4.4, 'F4', 1.8, .10, att=.5, bright=850)
# ================================================================== 6.0 - 11.9  I am the LORD; to Abraham, Isaac and Jacob as God Almighty (6:2-3): the altars, majestic
pad(5.8, 12.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .38, att=.8, bright=1500)
choir(6.4, 12.0, ['F3', 'Bb3', 'D4', 'F4'], .24, 'ah', att=.9)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 6.45, .13); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 6.48, .13)
bell(7.6, 'F6', .08, d=4.6); solo(8.0, 'D5', 2.4, .12, att=.4, bright=1400); pno(9.2, 'A5', 2.2, .08, .44)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 2.6, att=.4, rel=1.2, peak=1700), 10.8, .10, pan=-.2 + .1 * (nn(m_) % 4))
bell(10.9, 'C7', .08, d=4.4)
# ================================================================== 11.9 - 16.1  by my name, the LORD, I was not known to them (6:3): sparse, searching
pad(11.9, 16.6, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=900)
solo(12.6, 'A4', 2.0, .10, att=.5, bright=900); pno(13.6, 'F4', 2.0, .06, .38); solo(14.4, 'G4', 1.8, .09, att=.5, bright=900); bell(15.2, 'D6', .05, d=4.6)
# ================================================================== 16.1 - 19.1  I made my covenant, I remember it (6:4-5): warm and steady
pad(16.1, 19.4, ['G2', 'D3', 'G3', 'Bb3'], .28, att=.8, bright=1000)
choir(16.3, 19.2, ['G3', 'Bb3', 'D4'], .16, 'oo', att=1.0)
solo(16.6, 'D5', 2.2, .11, att=.5, bright=1100); pno(17.8, 'Bb4', 2.0, .07, .40); bell(18.2, 'D6', .05, d=4.6)
# ================================================================== 19.1 - 22.2  I have heard Israel's groaning (6:5): the brick yard at dusk, a tremble under low brass
trem_pad(19.1, 22.6, ['D3', 'A3', 'F4'], .07, 5.6)
pad(19.1, 22.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.5, bright=900)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .7), 19.25, .10)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.4, att=.6, rel=1.2, peak=1000), 20.0, .07, pan=-.1 + .1 * (nn(m_) % 4))
solo(20.4, 'Db5', 2.0, .10, att=.5, bright=900); bell(21.6, 'Db6', .05, d=4.6)
# ================================================================== 22.2 - 27.2  tell them: I will free you, deliver you, (6:6): hope rises
pad(22.2, 27.6, ['F2', 'C3', 'F3', 'A3'], .34, att=.9, bright=1200)
choir(22.6, 27.4, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .6), 23.2, .09)
solo(23.0, 'C5', 2.2, .12, att=.5, bright=1300); bell(23.4, 'F6', .08, d=4.6); pno(24.6, 'A5', 2.2, .07, .44); bell(26.2, 'C7', .07, d=4.4)
# ================================================================== 27.2 - 30.8  redeem you with an outstretched arm (6:6): the swell, brass and a drum
pad(27.0, 31.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .40, att=.6, bright=1700)
choir(27.3, 31.0, ['F3', 'Bb3', 'D4', 'F4'], .26, 'ah', att=.7)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.4, rel=1.3, peak=1800), 28.5, .11, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .9), 28.55, .14); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 28.58, .15)
bell(28.7, 'F6', .09, d=4.6); solo(29.4, 'D5', 2.2, .13, att=.4, bright=1500)
# ================================================================== 30.8 - 34.0  I will take you as my people, and be your God (6:7): tender
pad(30.8, 34.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.8, bright=1100)
choir(31.0, 34.2, ['F3', 'A3', 'C4'], .18, 'oo', att=1.0)
solo(31.2, 'A4', 2.0, .11, att=.5, bright=1100); pno(32.0, 'C5', 2.0, .07, .42); bell(32.8, 'F6', .07, d=4.6)
# ================================================================== 34.0 - 37.5  you will know that I am the LORD (6:7): a glowing pad
pad(34.0, 37.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.8, bright=1400)
choir(34.2, 37.5, ['F3', 'Bb3', 'D4', 'F4'], .22, 'ah', att=.9)
solo(34.6, 'D5', 2.4, .12, att=.4, bright=1400); bell(35.4, 'C7', .07, d=4.4); pno(36.4, 'F5', 2.2, .07, .44)
# ================================================================== 37.5 - 41.1  the land I swore to give (6:8): wide and sparse
pad(37.5, 41.5, ['F2', 'C3', 'F3', 'A3'], .24, att=1.0, bright=1100)
solo(37.8, 'F4', 2.0, .10, att=.5, bright=1100); bell(38.6, 'A6', .07, d=4.6); pno(39.4, 'C5', 2.0, .06, .40); solo(40.0, 'A4', 1.8, .09, att=.5, bright=1000); bell(40.6, 'F6', .06, d=4.6)
# ================================================================== 41.1 - 44.0  Moses told the Israelites (6:9): gentle, then a held breath
pad(41.1, 44.4, ['G2', 'D3', 'G3', 'Bb3'], .26, att=.7, bright=900)
solo(41.6, 'D5', 2.0, .10, att=.5, bright=950); pno(42.6, 'Bb4', 2.0, .06, .38); bell(43.2, 'D6', .05, d=4.6)
# ================================================================== 44.0 - 47.0  they did not listen, worn down by slavery (6:9): heavy, falling
pad(44.0, 47.4, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=750)
drone(44.0, 47.4, FQ('D1'), .15, att=.5, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .7), 44.2, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 44.22, .11); solo(45.0, 'F4', 2.2, .10, att=.6, bright=800)
# ================================================================== 47.0 - 50.1  go to Pharaoh (6:11): firm, low brass
pad(46.8, 50.4, ['Bb1', 'F2', 'Bb2', 'Db3'], .36, att=.3, bright=1000)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 47.3, .12); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 47.33, .12)
for m_ in ('Bb2', 'Db3'): B['brass'].add(horn(M(m_), 2.4, att=.4, rel=1.1, peak=1100), 47.4, .08, pan=-.1 + .1 * (nn(m_) % 4))
solo(48.6, 'Db5', 1.8, .09, att=.4, bright=900)
# ================================================================== 50.1 - 52.4  Israel did not listen to me (6:12): weary
pad(50.1, 52.8, ['G2', 'D3', 'G3', 'Bb3'], .24, att=.6, bright=850)
solo(50.5, 'D5', 2.0, .10, att=.5, bright=900); pno(51.6, 'A4', 1.8, .06, .38)
# ================================================================== 52.4 - 54.8  how will Pharaoh listen to me? (6:12): a held tension under the throne
trem_pad(52.4, 55.0, ['D3', 'A3', 'F4'], .07, 5.6)
pad(52.4, 55.2, ['D2', 'A2', 'D3', 'F3'], .34, att=.4, bright=850)
drone(52.4, 55.2, FQ('D1'), .15, att=.4, rel=1.2)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .7), 52.55, .11); B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 52.58, .11)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 2.2, att=.6, rel=1.1, peak=1000), 53.2, .08, pan=-.1 + .1 * (nn(m_) % 4))
bell(54.2, 'D6', .05, d=4.6)
# ================================================================== 54.8 - 60.6  Moses and Aaron stand together, dusk (6:13, 6:26-27); I will free you: a warm swell into the reflection
pad(54.8, 60.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .32, att=1.2, bright=1200)
choir(55.2, 60.2, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.2)
solo(55.6, 'D5', 2.4, .12, att=.5, bright=1300); bell(56.0, 'F6', .09, d=4.6); pno(57.0, 'A5', 2.2, .08, .46); solo(58.0, 'F5', 2.2, .11, att=.5, bright=1200)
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
    sf.write(f'/home/claude/music/out56/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out56/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

