"""Episode 48 (Genesis 48, Jacob Blesses Two Boys) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): Joseph brings his two sons to the sick father at golden hour; Jacob gathers his strength and sits up (a1, tender, a lift as he rises) -> 'your two sons are mine' (a2, warm) -> his eyes are dim, 'who are these?' and 'my sons, whom God gave me' (b1, a hush then a lift) -> 'I never thought to see your face again, and God has shown me your children too' (b2, the emotional peak of the story) -> the firstborn at the right hand (soft expectancy) -> the hands cross (c1, a ritual suspense: tremolo strings, soft timpani) -> the prayer to the God who has been his shepherd (c2, reverent choir) -> Joseph objects (d1, tension) -> 'I know, my son' (resolving, brass) -> 'I am dying, but God will be with you' (d2, a hush, then a warm settle) -> the reflection (same hopeful rise as every episode) -> the question chord.
Outputs: out48/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out48', exist_ok=True)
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






# ================================================================== 0 - 7.7  Joseph brings Manasseh and Ephraim to his sick father (48:1); Jacob gathers his strength and sits up (48:2): tender, a lift as he rises
drone(0, 8.0, FQ('F1'), .14, att=1.2, rel=1.8)
pad(0.2, 3.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1300)
bell(0.9, 'C6', .10, d=4.6); solo(1.6, 'A4', 2.6, .14, att=.6, bright=1200); arp(2.0, 3.9, 41, 4, .06, .42); B['timp'].add(S.timpani(FQ('F1'), 1.8, .6), 2.6, .09)
pad(3.7, 7.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .26, att=.8, bright=1000)
pad(5.2, 8.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.5, bright=1700)                 # he sits up
choir(4.4, 7.8, ['F3', 'A3', 'C4'], .18, 'oo', att=1.3); bell(5.4, 'F6', .11, d=4.4); solo(5.6, 'D5', 2.2, .14, att=.4, bright=1500)
# ================================================================== 7.6 - 12.8  'your two sons are mine, as Reuben and Simeon are' (48:5): warm
pad(7.6, 13.2, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .36, att=.6, bright=1800)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 2.8, att=.5, rel=1.3, peak=1700), 7.9, .11, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .7), 7.8, .12); bell(8.2, 'A6', .12, d=4.4); solo(8.4, 'C5', 2.4, .16, att=.4, bright=1700); pno(9.6, 'A5', 2.2, .10, .5)
choir(9.0, 12.9, ['F3', 'A3', 'C4', 'F4'], .22, 'ah', att=1.0); bell(10.8, 'C7', .09, d=4.4); pno(11.2, 'F5', 2.2, .09, .46)
# ================================================================== 12.7 - 19.7  his eyes were dim: 'who are these?' (48:8); 'my sons, whom God has given me' (48:9): a hush, then a lift
pad(12.7, 16.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.9, bright=900)
drone(12.7, 16.2, FQ('D1'), .10, att=1.2, rel=1.6)
solo(13.2, 'A4', 2.6, .14, att=.5, bright=950); pno(14.0, 'D5', 2.2, .08, .42); bell(14.6, 'A6', .07, d=4.6)
pad(15.8, 19.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.7, bright=1700)
choir(16.4, 19.6, ['F3', 'Bb3', 'D4', 'F4'], .22, 'oo', att=1.2); bell(17.0, 'F6', .12, d=4.4); solo(17.2, 'D5', 2.2, .16, att=.4, bright=1500); pno(18.2, 'F5', 2.2, .10, .48)
# ================================================================== 19.5 - 27.4  'I never thought I would see your face again, and God has shown me your children too' (48:11); Joseph bows (48:12): the warm peak
pad(19.5, 27.6, ['F2', 'C3', 'F3', 'A3', 'C4', 'F4'], .42, att=.6, bright=1900)
choir(19.8, 27.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .30, 'ah', att=.8)
for m_ in ('F3', 'C4', 'F4', 'A4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1800), 20.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 19.8, .14); bell(20.2, 'A6', .12, d=4.4); solo(20.4, 'C5', 2.4, .17, att=.4, bright=1800); arp(21.2, 24.4, 41, 4, .08, .46)
pno(22.4, 'A5', 2.2, .10, .5); bell(23.0, 'C7', .10, d=4.4); solo(24.4, 'F5', 2.4, .14, att=.4, bright=1700); bell(25.2, 'F6', .09, d=4.4); pno(26.0, 'C6', 2.0, .08, .46)
# ================================================================== 27.2 - 31.2  Joseph sets Manasseh at Jacob's right hand and Ephraim at his left (48:13): soft expectancy
pad(27.2, 31.8, ['C2', 'G2', 'C3', 'E3', 'G3'], .28, att=.9, bright=1300)
solo(28.4, 'G4', 2.4, .12, att=.5, bright=1100); pno(28.0, 'E5', 2.2, .08, .44); bell(29.4, 'G6', .08, d=4.6)
# ================================================================== 31.0 - 35.7  he crossed his hands, his right on Ephraim the younger (48:14): a ritual suspense
pad(31.0, 36.0, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.8, bright=900)
drone(31.0, 36.0, FQ('D1'), .13, att=1.2, rel=1.6)
trem_pad(31.4, 35.6, ['D3', 'A3', 'F4'], .06, 5.4)
for k_, t_ in enumerate((31.2, 32.4, 33.6, 34.8)): B['timp'].add(S.timpani(FQ('D1'), 1.4, .5), t_, .07 + .01 * k_)
solo(32.6, 'F4', 2.6, .13, att=.5, bright=900); bell(33.2, 'D6', .09, d=4.6); pno(34.0, 'A4', 2.2, .07, .40); bell(35.0, 'F6', .10, d=4.4)
# ================================================================== 35.5 - 41.9  the prayer: 'the God who has been my shepherd all my life, bless the boys' (48:15-16): reverent
pad(35.5, 42.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.9, bright=1500)
choir(36.0, 41.8, ['F3', 'A3', 'C4', 'F4'], .30, 'oo', att=1.2)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.6, rel=1.5, peak=1500), 38.0, .08, pan=-.2 + .1 * (nn(m_) % 4))
bell(36.4, 'F6', .12, d=4.4); pno(37.0, 'A5', 2.2, .09, .46); solo(37.6, 'C5', 2.4, .15, att=.5, bright=1500); bell(39.0, 'A6', .10, d=4.4); pno(40.0, 'F5', 2.2, .08, .44)
# ================================================================== 41.7 - 45.9  Joseph objects: 'this is the firstborn' (48:17-18): tension
pad(41.7, 46.1, ['D2', 'A2', 'D3', 'F3'], .30, att=.7, bright=800)
drone(41.7, 46.2, FQ('D1'), .15, att=1.0, rel=1.4)
trem_pad(42.0, 45.8, ['D3', 'A3', 'F4'], .06, 5.8)
for k_, t_ in enumerate((42.2, 43.2, 44.2, 45.2)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * k_)
solo(42.8, 'F4', 2.4, .13, att=.5, bright=850); pno(44.0, 'A4', 2.2, .07, .40)
# ================================================================== 45.7 - 51.7  'I know, my son': he too will be great, but his younger brother will be greater (48:19): resolving, brass
pad(45.7, 52.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .36, att=.6, bright=1700)
for m_ in ('F3', 'Bb3', 'D4'): B['brass'].add(horn(M(m_), 3.2, att=.5, rel=1.4, peak=1800), 46.0, .14, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 45.9, .14); choir(46.2, 51.6, ['F3', 'Bb3', 'D4', 'F4'], .28, 'ah', att=.9); bell(46.4, 'F6', .12, d=4.4)
solo(47.0, 'D5', 2.4, .16, att=.4, bright=1700); arp(47.8, 50.8, 34, 4, .08, .46); pno(49.0, 'F5', 2.2, .09, .48); bell(49.8, 'C7', .09, d=4.4)
# ================================================================== 51.5 - 58.3  'I am dying, but God will be with you and bring you back to the land of your fathers' (48:21): a hush, then a warm settle
pad(51.5, 55.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=1.0, bright=1000)
drone(51.5, 55.8, FQ('D1'), .11, att=1.4, rel=1.6)
solo(52.2, 'A4', 2.6, .14, att=.6, bright=1000); pno(53.0, 'D5', 2.2, .08, .42); solo(54.0, 'F4', 2.4, .13, att=.6, bright=1000); bell(54.4, 'D6', .09, d=4.6)
pad(55.6, 61.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=1500)
choir(55.8, 61.0, ['F3', 'A3', 'C4', 'F4'], .24, 'oo', att=1.1)
B['timp'].add(S.timpani(FQ('F1'), 2.6, .8), 55.6, .14); bell(55.9, 'F6', .12, d=4.4); solo(56.2, 'C5', 2.4, .15, att=.5, bright=1400); pno(57.4, 'A5', 2.2, .09, .46); bell(58.4, 'C7', .10, d=4.4)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.4, peak=1600), 57.6, .09, pan=-.2 + .1 * (nn(m_) % 4))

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
    sf.write(f'/home/claude/music/out48/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out48/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

