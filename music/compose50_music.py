"""Episode 50 (Genesis 50, God Meant It for Good) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the low mourning hush at Jacob's bed (a1) -> Pharaoh's leave, a hopeful hush (a2) -> the great company goes up, a slow solemn march with timpani and brass (b1) -> the burial at Machpelah, a solemn choir (b2) ->
the brothers' fear, tremolo tension (c1) -> Joseph weeps, tender (c2) -> 'you meant evil, God meant it for good', the warm peak of the story (d1) -> 'I will provide for you', warm (d2) -> Joseph's last words, settling, soft and hopeful (e1) -> the reflection and question as before.
Outputs: out50/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out50', exist_ok=True)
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






# ================================================================== 0 - 6.8  Joseph falls on his father's face, weeps and kisses him; Egypt mourns (50:1-3): a low mourning hush
drone(0, 7.2, FQ('D1'), .15, att=1.2, rel=1.8)
pad(0.2, 7.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=1.2, bright=800)
solo(0.9, 'A4', 2.6, .13, att=.7, bright=900); bell(1.6, 'D6', .08, d=4.8); pno(3.2, 'F5', 2.2, .07, .40); solo(4.0, 'D5', 2.4, .12, att=.6, bright=900); bell(5.2, 'A6', .07, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .5), 2.4, .07)
# ================================================================== 6.9 - 13.7  Joseph asks Pharaoh's leave to bury his father as he swore; Pharaoh says: go up (50:4-6): a hopeful hush
pad(6.9, 14.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.9, bright=1200)
choir(8.0, 13.4, ['F3', 'A3', 'C4'], .16, 'oo', att=1.4)
solo(7.6, 'D5', 2.4, .13, att=.5, bright=1200); pno(9.0, 'A4', 2.2, .08, .42); bell(10.0, 'F6', .09, d=4.6); solo(11.4, 'C5', 2.4, .13, att=.5, bright=1300); pno(12.4, 'F5', 2.2, .08, .44)
# ================================================================== 13.7 - 19.4  the great company goes up, with chariots and horsemen; they mourn seven days (50:7-10): a slow solemn march
pad(13.7, 19.8, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.6, bright=900)
drone(13.7, 19.8, FQ('D1'), .15, att=.8, rel=1.4)
for k_, t_ in enumerate((13.9, 14.9, 15.9, 16.9, 17.9, 18.9)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .06 + .012 * (k_ % 3))
for m_ in ('D3', 'F3', 'A3'): B['brass'].add(horn(M(m_), 3.4, att=.7, rel=1.5, peak=1300), 14.2, .10, pan=-.2 + .1 * (nn(m_) % 4))
solo(14.6, 'A4', 2.4, .13, att=.5, bright=1000); pno(16.2, 'F5', 2.2, .07, .40); bell(17.2, 'D6', .08, d=4.6); solo(17.8, 'F4', 2.4, .12, att=.6, bright=950)
# ================================================================== 19.4 - 24.2  they bury Jacob in the cave of Machpelah and return to Egypt (50:13-14): a solemn choir, then a soft turn homeward
pad(19.4, 24.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .32, att=.9, bright=1000)
choir(19.6, 24.0, ['D3', 'F3', 'A3', 'D4'], .26, 'oo', att=1.2)
bell(20.2, 'A6', .10, d=4.6); solo(20.6, 'D5', 2.4, .13, att=.6, bright=1000); pno(21.6, 'F5', 2.2, .08, .42); B['timp'].add(S.timpani(FQ('D1'), 2.4, .6), 21.0, .08)
solo(22.6, 'A4', 2.2, .12, att=.6, bright=1000); bell(23.2, 'F6', .08, d=4.4)
# ================================================================== 24.25 - 32.5  the brothers fear Joseph will repay them and send word (50:15-17): tremolo tension
pad(24.2, 32.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=800)
drone(24.2, 32.9, FQ('D1'), .14, att=1.0, rel=1.4)
trem_pad(24.6, 32.2, ['D3', 'A3', 'F4'], .07, 5.8)
for k_, t_ in enumerate((25.0, 26.4, 27.8, 29.2, 30.6)): B['timp'].add(S.timpani(FQ('D1'), 1.2, .5), t_, .055 + .012 * k_)
solo(25.6, 'F4', 2.4, .12, att=.5, bright=850); pno(27.4, 'A4', 2.2, .07, .40); bell(29.0, 'D6', .08, d=4.6); pno(30.8, 'F4', 2.2, .06, .38)
# ================================================================== 32.5 - 37.5  Joseph weeps when they speak; they fall before him (50:17-18): tender
pad(32.5, 38.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1100)
choir(33.0, 37.6, ['F3', 'A3', 'C4'], .20, 'oo', att=1.3)
solo(33.4, 'C5', 2.4, .13, att=.6, bright=1100); bell(34.2, 'A6', .09, d=4.6); pno(35.4, 'F5', 2.2, .07, .42); solo(36.0, 'A4', 2.4, .12, att=.6, bright=1100)
# ================================================================== 37.55 - 46.1  do not be afraid; you meant evil, God meant it for good, to save many lives (50:19-20): the warm peak of the story
pad(37.55, 46.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3', 'Bb3'], .46, att=.5, bright=1900)
choir(37.8, 45.8, ['F3', 'Bb3', 'D4', 'F4', 'A4'], .32, 'ah', att=.8)
for m_ in ('F3', 'Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=1900), 38.0, .12, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 37.6, .14); bell(38.2, 'F6', .12, d=4.4); solo(38.6, 'D5', 2.4, .16, att=.4, bright=1800); arp(39.4, 43.0, 41, 4, .08, .46)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.5, rel=1.4, peak=2000), 41.4, .14, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.8, .85), 41.3, .16); bell(41.5, 'A6', .13, d=4.4); solo(41.8, 'C5', 2.4, .18, att=.4, bright=1900); pno(43.0, 'A5', 2.2, .10, .5); bell(43.8, 'C7', .10, d=4.4); solo(44.4, 'F5', 2.4, .14, att=.4, bright=1800)
# ================================================================== 46.1 - 50.25  I will provide for you and your little ones; he spoke kindly (50:21): warm
pad(46.1, 50.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=1600)
choir(46.4, 50.4, ['F3', 'A3', 'C4', 'F4'], .24, 'ah', att=1.0)
bell(46.8, 'F6', .10, d=4.6); solo(47.2, 'A4', 2.4, .14, att=.5, bright=1500); pno(48.4, 'C6', 2.0, .08, .44); bell(49.0, 'A6', .08, d=4.6)
# ================================================================== 50.25 - 60.6  Joseph lived 110 years; God will bring you up to the land he swore; carry up my bones (50:22-25): settling, soft, a hopeful dawn
pad(50.25, 61.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.2, bright=1300)
choir(50.6, 60.4, ['F3', 'A3', 'C4', 'F4'], .22, 'oo', att=1.4)
solo(51.0, 'C5', 2.6, .13, att=.7, bright=1200); pno(52.6, 'A5', 2.2, .08, .44); bell(53.6, 'F6', .10, d=4.6); solo(54.6, 'A4', 2.6, .12, att=.7, bright=1200)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.7, rel=1.5, peak=1500), 55.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.6, .7), 57.2, .10); bell(58.0, 'C7', .10, d=4.6); solo(58.4, 'F5', 2.4, .12, att=.7, bright=1300); bell(59.6, 'F6', .10, d=4.6)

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
    sf.write(f'/home/claude/music/out50/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out50/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

