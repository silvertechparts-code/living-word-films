"""Episode 62 (Exodus 12, The Night of the Passover) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the month begins, a warm hush (a1) -> twilight and the blood on the doorposts, three soft timpani for the three marks (a2) -> the meal, warm and watchful (b1) -> the LORD passes through, a dark pad with a slow weight (b2) ->
Moses tells the elders, the people bow, a hushed choir (c1) -> midnight, the firstborn struck, the wailing, a mournful held choir (c2) -> Pharaoh calls Moses and Aaron, rising brass and timpani (d1) -> they leave Rameses, a hopeful F-major lift to six hundred thousand men, then quiet (d2) -> the reflection and question as before.
Outputs: out62/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out62', exist_ok=True)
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






# ================================================================== 0 - 7.9  the LORD speaks, this month begins your year, the tenth day, a household takes a lamb (12:1-3): a warm hush under the thin crescent
pad(0.0, 8.2, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=900)
drone(0.0, 8.2, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.5, 7.4, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(1.8, 'C5', 2.4, .09, att=.6, bright=900); solo(4.6, 'A4', 2.2, .07, att=.6, bright=900); pno(6.2, 'C6', 2.0, .05, .40)
B['timp'].add(S.timpani(FQ('F1'), 2.0, .8), 3.3, .07)
# ================================================================== 7.9 - 14.2  twilight on the fourteenth day, the blood on the doorposts and the lintel (12:6-7): darker, a held breath; three soft timpani for the three marks
pad(7.8, 14.6, ['D2', 'A2', 'D3', 'F3'], .32, att=.8, bright=800)
drone(7.8, 14.6, FQ('D1'), .13, att=.8, rel=1.2)
trem_pad(9.0, 13.8, ['D3', 'A3', 'F4'], .05, 5.2)
solo(10.2, 'F4', 2.2, .08, att=.6, bright=850); bell(11.4, 'D6', .05, d=4.6)
for tt_, g_ in ((12.5, .09), (12.95, .09), (13.3, .10)): B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), tt_, g_)
B['sub'].add(S.sub_boom(FQ('D1'), 2.0), 12.52, .08)
# ================================================================== 14.2 - 22.0  the meal, roasted, with unleavened bread and bitter herbs, dressed for travel, the LORD's Passover (12:8-11): warm and watchful, the lamp-lit house
pad(14.0, 22.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.0, bright=1200)
choir(14.6, 21.8, ['F3', 'A3', 'C4', 'F4'], .16, 'ah', att=1.2)
solo(15.4, 'C5', 2.4, .09, att=.6, bright=1250); bell(16.6, 'F6', .06, d=4.6); pno(18.0, 'A5', 2.0, .06, .42); bell(19.4, 'A6', .05, d=4.6); pno(20.4, 'C6', 2.0, .05, .40)
# ================================================================== 22.0 - 28.2  I will pass through Egypt this night; when I see the blood I will pass over you (12:12-13): a dark pad with a slow weight, a last light at the end
pad(22.0, 28.6, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=1.0, bright=700)
drone(22.0, 28.6, FQ('Bb1'), .15, att=1.0, rel=1.4)
trem_pad(22.6, 27.6, ['Db3', 'F3', 'A3'], .05, 5.0)
for k_, tt_ in enumerate((22.6, 24.4, 26.2)): B['timp'].add(S.timpani(FQ('Bb1' if k_ % 2 == 0 else 'F1'), 1.8, .7), tt_, .07)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.0), 22.62, .08)
solo(24.0, 'Db5', 2.2, .07, att=.7, bright=700)
choir(25.6, 28.2, ['Bb3', 'Db4', 'F4'], .10, 'oo', att=1.4)
bell(27.0, 'F6', .05, d=4.6)
# ================================================================== 28.2 - 36.0  Moses tells the elders, the people bow and stay in until morning (12:21-27): hushed and solemn, a slow beat as the door closes
pad(28.0, 36.4, ['D2', 'A2', 'D3', 'F3'], .30, att=1.0, bright=800)
drone(28.0, 36.4, FQ('D1'), .13, att=1.0, rel=1.2)
choir(29.0, 35.6, ['D4', 'F4', 'A4'], .12, 'oo', att=1.3)
solo(30.4, 'F4', 2.4, .08, att=.7, bright=850); solo(33.4, 'D4', 2.4, .07, att=.7, bright=800); bell(31.6, 'A6', .05, d=4.6)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 30.4, .07); B['timp'].add(S.timpani(FQ('D1'), 2.4, .8), 33.8, .09); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), 33.82, .08)
# ================================================================== 36.0 - 44.4  at midnight the LORD struck down every firstborn, a loud wailing, no house without its dead (12:29-30): a mournful held choir, no wail in the effects
pad(35.8, 44.6, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .38, att=1.0, bright=800)
drone(35.8, 44.6, FQ('Bb1'), .14, att=1.0, rel=1.4)
choir(36.4, 43.6, ['Bb3', 'Db4', 'F4'], .22, 'oo', att=1.3, rel=1.8)
choir(38.4, 43.4, ['F4', 'Bb4'], .12, 'oo', att=1.4)
trem_pad(36.6, 43.4, ['Db3', 'F3', 'Bb3'], .05, 5.2)
solo(37.4, 'Db5', 3.0, .08, att=.9, bright=700); solo(40.8, 'F4', 2.6, .07, att=.8, bright=700); bell(39.0, 'Db6', .04, d=4.6)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 36.2, .09); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 36.22, .10)
B['timp'].add(S.timpani(FQ('Bb1'), 2.6, .8), 38.7, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 38.72, .11)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 42.2, .08)
# ================================================================== 44.4 - 52.4  Pharaoh calls Moses and Aaron by night: leave, take your flocks too (12:31-32): rising tension, brass and timpani
pad(44.2, 52.6, ['G2', 'D3', 'G3', 'Bb3'], .32, att=.5, bright=900)
drone(44.2, 52.6, FQ('G1'), .13, att=.5, rel=1.2)
trem_pad(44.6, 49.6, ['D3', 'A3', 'F4'], .06, 5.8)
B['timp'].add(S.timpani(FQ('G1'), 2.2, .8), 45.2, .10); B['sub'].add(S.sub_boom(FQ('G1'), 2.2), 45.22, .10)
solo(46.0, 'Bb4', 2.2, .08, att=.6, bright=900)
for m_ in ('D3', 'G3', 'Bb3'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1300), 47.9, .08, pan=-.2 + .1 * (nn(m_) % 4))
for k_, (tt_, g_) in enumerate(((49.0, .08), (49.8, .09), (50.4, .10), (50.9, .12), (51.3, .13), (51.7, .14))): B['timp'].add(S.timpani(FQ('G1' if k_ % 2 == 0 else 'D1'), 1.4, .8), tt_, g_)
# ================================================================== 52.4 - 60.6  they left Rameses, six hundred thousand men on foot, besides children, a mixed crowd (12:37-38): a hopeful lift in F major, then quiet
pad(52.2, 61.0, ['F2', 'C3', 'F3', 'A3'], .34, att=1.0, bright=1000)
drone(52.2, 61.0, FQ('F1'), .14, att=1.0, rel=1.4)
choir(53.4, 60.6, ['F4', 'A4', 'C5'], .16, 'ah', att=1.0)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1200), 54.6, .07, pan=-.2 + .1 * (nn(m_) % 4))
for m_ in ('C3', 'F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.3, peak=1700), 56.8, .09, pan=-.2 + .1 * (nn(m_) % 4))
for k_, tt_ in enumerate((53.0, 54.0, 55.0, 56.0)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C1'), 1.4, .8), tt_, .06 + .01 * k_)
B['timp'].add(S.timpani(FQ('F1'), 2.4, .9), 56.9, .11); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 56.92, .11)
solo(58.0, 'A4', 2.2, .08, att=.6, bright=1000)
bell(59.6, 'C7', .06, d=4.4)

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
    sf.write(f'/home/claude/music/out62/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out62/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

