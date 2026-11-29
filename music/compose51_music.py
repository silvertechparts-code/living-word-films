"""Episode 51 (Exodus 1, The Midwives Who Said No) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a low hush at Joseph's coffin as the people multiply (a1) -> a cold turn: a new king who knew nothing of Joseph (a2) -> a slow heavy march, the brick yard (b1, b2) -> tension: the order to the midwives (c1) ->
the turn: the midwives feared God and let the boys live, warm and tender (c2) -> the king asks why, a watchful hush (d1) -> God treats the midwives well and gives them families, the warm peak of the story (d2) -> Pharaoh's decree, a cold darkness, then the empty river (d2 end) -> the reflection and question as before.
Outputs: out51/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out51', exist_ok=True)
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






# ================================================================== 0 - 8.6  that generation died; the Israelites multiplied and the land was filled with them (1:6-7): a low hush that slowly grows
drone(0, 9.0, FQ('D1'), .15, att=1.4, rel=1.6)
pad(0.2, 9.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=1.2, bright=800)
solo(0.9, 'A4', 2.6, .13, att=.7, bright=900); bell(1.6, 'D6', .08, d=4.8); pno(3.2, 'F5', 2.2, .07, .40); solo(4.2, 'D5', 2.4, .12, att=.6, bright=1000); bell(5.4, 'A6', .07, d=4.6)
choir(5.0, 8.8, ['F3', 'A3', 'C4'], .14, 'oo', att=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 2.4, .07)
# ================================================================== 8.6 - 15.8  a new king arose who knew nothing of Joseph (1:8); the Israelites are more numerous than we are (1:9): a cold turn, low brass and timpani
pad(8.6, 16.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.5, bright=700)
drone(8.6, 16.2, FQ('D1'), .17, att=.6, rel=1.4)
B['timp'].add(S.timpani(FQ('D1'), 2.4, .7), 8.9, .12)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.6, att=.6, rel=1.5, peak=1000), 9.3, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(10.4, 'F4', 2.4, .12, att=.5, bright=800); pno(12.0, 'A4', 2.2, .07, .40); bell(13.2, 'D6', .08, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 12.4, .09); B['timp'].add(S.timpani(FQ('D1'), 1.6, .6), 14.4, .09)
trem_pad(12.6, 16.0, ['D3', 'A3', 'F4'], .05, 5.4)
# ================================================================== 15.8 - 29.5  taskmasters force them into hard labor; Pithom and Raamses; the more they were oppressed the more they multiplied; their lives made bitter (1:11-14): a slow heavy march
pad(15.8, 30.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.6, bright=900)
drone(15.8, 30.0, FQ('D1'), .16, att=.8, rel=1.4)
for k_, t_ in enumerate((16.2, 17.6, 19.0, 20.4, 21.8, 23.2, 24.6, 26.0, 27.4, 28.8)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * (k_ % 3))
for t_ in (16.4, 22.8, 26.4):
    for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.7, rel=1.5, peak=1200), t_, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(17.0, 'A4', 2.4, .13, att=.5, bright=1000); pno(18.8, 'F5', 2.2, .07, .40); bell(20.0, 'D6', .08, d=4.6); solo(21.0, 'F4', 2.4, .12, att=.6, bright=950)
pno(24.0, 'A4', 2.2, .07, .40); bell(25.0, 'F6', .08, d=4.4); solo(27.0, 'D5', 2.4, .12, att=.6, bright=950)
trem_pad(26.2, 29.8, ['D3', 'A3', 'F4'], .06, 5.6)
# ================================================================== 29.5 - 36.7  the king orders the Hebrew midwives, Shiphrah and Puah, to kill the boys at birth (1:15-16): cold tension
pad(29.5, 37.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=800)
drone(29.5, 37.2, FQ('D1'), .14, att=.9, rel=1.4)
trem_pad(29.9, 36.8, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((30.2, 31.6, 33.0, 34.4, 35.6)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .012 * k_)
solo(30.8, 'F4', 2.4, .12, att=.5, bright=850); pno(32.4, 'A4', 2.2, .07, .40); B['timp'].add(S.timpani(FQ('D1'), 2.4, .7), 33.3, .12)
for m_ in ('D3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.5, peak=1000), 33.3, .09, pan=-.2 + .1 * (nn(m_) % 4))
bell(35.0, 'D6', .08, d=4.6); pno(35.8, 'F4', 2.2, .06, .38)
# ================================================================== 36.7 - 43.4  the midwives feared God and let the boys live (1:17): the turn, warm and tender
pad(36.7, 43.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.9, bright=1100)
choir(37.0, 43.5, ['F3', 'A3', 'C4'], .20, 'oo', att=1.3)
solo(37.4, 'C5', 2.4, .13, att=.6, bright=1100); bell(38.2, 'A6', .09, d=4.6); pno(39.4, 'F5', 2.2, .07, .42); solo(40.4, 'A4', 2.4, .12, att=.6, bright=1100); bell(41.6, 'F6', .09, d=4.6); pno(42.4, 'C6', 2.0, .07, .42)
# ================================================================== 43.4 - 50.5  the king asks why; the midwives answer: Hebrew women are strong (1:18-19): a watchful hush
pad(43.4, 51.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.8, bright=1200)
trem_pad(44.0, 48.0, ['F3', 'A3', 'C4'], .04, 5.4)
solo(44.2, 'D5', 2.4, .12, att=.5, bright=1100); pno(46.0, 'A4', 2.2, .07, .40); bell(47.2, 'F6', .08, d=4.6); solo(48.4, 'C5', 2.4, .12, att=.5, bright=1200); pno(49.6, 'F5', 2.2, .07, .42)
choir(48.0, 51.0, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
# ================================================================== 50.5 - 53.9  God treated the midwives well and gave them families (1:20-21): the warm peak of the story
pad(50.4, 54.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .44, att=.5, bright=1900)
choir(50.6, 54.2, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 50.7, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 50.5, .14); bell(50.9, 'F6', .12, d=4.4); solo(51.3, 'D5', 2.4, .16, att=.4, bright=1800); pno(52.4, 'A5', 2.2, .10, .5); bell(53.0, 'C7', .10, d=4.4); solo(53.4, 'F5', 2.4, .14, att=.4, bright=1800)
# ================================================================== 53.9 - 60.6  Pharaoh orders every newborn Hebrew boy thrown into the Nile (1:22): a cold, sudden darkness, then the empty river, a sparse solemn hush
pad(53.9, 61.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.4, bright=700)
drone(53.9, 61.2, FQ('D1'), .16, att=.6, rel=1.6)
B['timp'].add(S.timpani(FQ('D1'), 2.6, .8), 54.2, .13)
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.6, peak=1000), 54.3, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(55.6, 'F4', 2.4, .12, att=.6, bright=900); pno(57.2, 'A4', 2.2, .07, .40); bell(58.2, 'D6', .08, d=4.6); solo(58.8, 'D4', 2.6, .12, att=.7, bright=900); bell(59.8, 'A6', .07, d=4.6)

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
    sf.write(f'/home/claude/music/out51/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out51/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

