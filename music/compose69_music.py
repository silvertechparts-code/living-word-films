"""Episode 69 (Exodus 19, Sinai) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a dawn hush at the foot of Sinai in open D-minor fifths, a F-major opening for the camp, a climbing figure as Moses goes up and the golden light of the LORD's call,
a solemn Bb for the covenant that blooms into F major for "treasured possession", a swell of praise for "a kingdom of priests, a holy nation", a grounded D minor for the elders and a rising unison for "we will do",
a clean soft F for the washing, a tense Bb minor for the limits, a held suspended chord around the ram's horn, then the third morning: thunder in D minor, brass fifths and timpani for the thick cloud and the very loud horn,
a trembling Bb minor for the shaking camp, a hush and swell for the smoke and the fire, a pulled-back hush while Moses speaks, a full F-major peak when God answers in thunder, and a warm release
-> the reflection and question as before.
Outputs: out69/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out69', exist_ok=True)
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






# ================================================================== 0 - 4.1  the third month: a dawn hush at the foot of Sinai (19:1): D minor, open fifths, a lone string, far bells
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'A3'], .26, att=1.4, bright=850)
drone(0.0, 4.8, FQ('D1'), .12, att=1.4, rel=1.2)
solo(0.9, 'A4', 2.8, .08, att=.8, bright=850); bell(1.8, 'D6', .04, d=4.6); bell(3.1, 'A5', .035, d=4.6)
# ================================================================== 4.1 - 6.2  Israel camped before the mountain (19:2): the pad opens to F major, a soft choir, a bell run
pad(4.1, 6.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1300)
drone(4.1, 7.0, FQ('F1'), .12, att=.9, rel=1.0)
choir(4.3, 6.8, ['F3', 'A3', 'C4'], .12, 'oo', att=1.0)
bell(4.5, 'F6', .05, d=4.6); bell(5.4, 'A6', .05, d=4.6); solo(4.9, 'C5', 1.9, .07, att=.5, bright=1100)
# ================================================================== 6.2 - 9.5  Moses went up to God (19:3): a climbing D-minor figure, soft footfalls on timpani, a rising lone string
pad(6.2, 9.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.7, bright=1100)
drone(6.2, 10.0, FQ('D1'), .12, att=.7, rel=1.0)
arp(6.3, 9.5, 38, 3, .07, .48)
for t_ in (6.5, 7.3, 8.1, 8.9): B['timp'].add(S.timpani(FQ('D1'), 1.4, .8), t_, .035)
solo(6.6, 'D5', 1.8, .07, att=.5, bright=1100); solo(7.6, 'F5', 1.8, .07, att=.5, bright=1200); solo(8.5, 'A5', 1.6, .06, att=.5, bright=1300); bell(7.2, 'D6', .045, d=4.6)
# ================================================================== 9.5 - 13.8  the LORD called to him from the mountain: "you saw what I did to Egypt, how I carried you to myself" (19:3-4): golden light, F major, choir, a low brass fifth for the call
pad(9.5, 14.1, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.5, bright=1700)
drone(9.5, 14.2, FQ('F1'), .13, att=.5, rel=1.0)
choir(9.7, 13.9, ['F3', 'A3', 'C4', 'F4'], .14, 'ah', att=.8)
for m_ in ('F3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.8, rel=1.2, peak=1300), 9.9, .05, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 9.55, .06); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 9.57, .05)
bell(9.9, 'F6', .06, d=4.6); bell(10.6, 'A6', .05, d=4.6); bell(11.5, 'C7', .05, d=4.6); arp(10.4, 13.6, 41, 4, .07, .5)
# ================================================================== 13.8 - 16.1  if you obey me and keep my covenant (19:5): a solemn Bb, a soft choir, one bell for the covenant
pad(13.8, 16.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.6, bright=1200)
drone(13.8, 16.5, FQ('Bb1'), .12, att=.6, rel=1.0)
choir(14.0, 16.2, ['D4', 'F4', 'Bb4'], .12, 'oo', att=.9)
solo(14.6, 'F4', 1.8, .07, att=.5, bright=1100); bell(15.4, 'D6', .05, d=4.6)
# ================================================================== 16.1 - 18.2  you will be my treasured possession (19:5): the Bb blooms into F major, warm choir, bells on "treasured" and "possession"
pad(16.1, 18.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1900)
drone(16.1, 18.7, FQ('F1'), .13, att=.6, rel=1.0)
choir(16.3, 18.4, ['F3', 'A3', 'C4', 'F4'], .16, 'ah', att=.7)
bell(16.9, 'F6', .06, d=4.6); bell(17.35, 'A6', .06, d=4.6); pno(16.9, 'F5', 2.4, .05, .45)
# ================================================================== 18.2 - 22.0  a kingdom of priests, a holy nation (19:6): a swell of praise, F major, choir, brass and bells, the peak at "holy nation" 19.9
pad(18.2, 22.4, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=2000)
drone(18.2, 22.6, FQ('F1'), .15, att=.8, rel=1.0)
choir(18.3, 22.1, ['F3', 'A3', 'C4', 'F4', 'A4'], .19, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.4, peak=1900), 19.9, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 19.9, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 19.92, .07)
bell(18.4, 'C6', .05, d=4.6); bell(18.9, 'F6', .05, d=4.6); bell(20.0, 'A6', .06, d=4.6); bell(20.4, 'C7', .06, d=4.6); bell(21.4, 'F6', .05, d=4.6)
arp(18.4, 21.8, 41, 4, .07, .5)
# ================================================================== 22.0 - 24.8  Moses told the elders (19:7): grounded D minor, a gentle figure, a lone string
pad(22.0, 25.2, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.8, bright=1100)
drone(22.0, 25.4, FQ('D1'), .11, att=.8, rel=1.0)
arp(22.2, 24.8, 38, 3, .06, .46); solo(22.6, 'A4', 2.2, .07, att=.5, bright=1100); solo(24.0, 'F4', 1.8, .06, att=.5, bright=1100)
# ================================================================== 24.8 - 28.8  the people answered together: everything the LORD has said, we will do (19:8): a rising unison, F major, choir, the peak at "we will do" 27.1
pad(24.8, 29.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=1.0, bright=1700)
drone(24.8, 29.4, FQ('F1'), .13, att=1.0, rel=1.0)
choir(25.0, 28.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=1.0); arp(25.2, 28.4, 41, 4, .07, .5)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.3, peak=1700), 27.0, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 27.0, .08); B['sub'].add(S.sub_boom(FQ('F1'), 2.2), 27.02, .06)
bell(26.2, 'C6', .05, d=4.6); bell(27.1, 'A6', .06, d=4.6); bell(27.6, 'C7', .06, d=4.6)
# ================================================================== 28.8 - 33.6  the LORD said: wash your clothes and be ready for the third day (19:10-11): clean and soft, a sus2 F, drops of bells, a quiet heartbeat to the third day
pad(28.8, 33.9, ['F2', 'C3', 'F3', 'G3', 'C4'], .27, att=1.0, bright=1500)
drone(28.8, 34.0, FQ('F1'), .10, att=1.0, rel=1.0)
arp(29.0, 32.2, 41, 4, .055, .44)
bell(30.1, 'C6', .045, d=4.6); bell(30.5, 'A6', .04, d=4.6); bell(31.0, 'F6', .04, d=4.6); bell(31.5, 'C7', .04, d=4.6)
solo(31.2, 'C5', 2.0, .06, att=.6, bright=1100); solo(32.3, 'D5', 1.4, .06, att=.5, bright=1100)
for t_ in (31.9, 32.6, 33.3): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), t_, .035)
# ================================================================== 33.6 - 37.3  Moses set limits around the mountain: no one may touch it (19:12): tension, Bb minor, stakes on the timpani, a boom at "no one may touch it" 36.2
pad(33.6, 37.7, ['Bb1', 'F2', 'Bb2', 'Db3'], .30, att=.5, bright=900)
drone(33.6, 37.8, FQ('Bb1'), .13, att=.5, rel=1.0)
trem_pad(34.0, 37.3, ['Db3', 'F3', 'Bb3'], .05, 6.0)
for t_ in (34.1, 34.5): B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), t_, .05)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 36.2, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 36.22, .06)
solo(34.8, 'F5', 2.0, .07, att=.5, bright=900); solo(36.6, 'Db5', 1.8, .07, att=.5, bright=900)
# ================================================================== 37.3 - 41.8  only when the ram's horn sounds may they go up (19:13): a held suspended chord, the horn alone at 39.3, then F opens
pad(37.3, 39.3, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .26, att=.6, bright=1000)
drone(37.3, 39.5, FQ('Bb1'), .11, att=.6, rel=1.0)
solo(37.9, 'C5', 1.6, .06, att=.5, bright=1000)
pad(40.1, 42.3, ['F2', 'C3', 'F3', 'A3', 'C4'], .27, att=.9, bright=1300)
drone(40.1, 42.4, FQ('F1'), .10, att=.9, rel=1.0)
choir(40.3, 42.1, ['F3', 'A3', 'C4'], .10, 'oo', att=.8); bell(40.6, 'F6', .045, d=4.6)
# ================================================================== 41.8 - 44.9  the third morning: thunder and lightning (19:16): a dark D-minor hush, a deep boom at "thunder" 42.9, a rising tremolo
pad(41.8, 45.3, ['D2', 'A2', 'D3', 'F3'], .26, att=.8, bright=800)
drone(41.8, 45.4, FQ('D1'), .14, att=.8, rel=1.0)
B['timp'].add(S.timpani(FQ('D1'), 2.6, 1.0), 42.9, .12); B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 42.92, .10)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 43.8, .07)
trem_pad(43.0, 44.9, ['D3', 'F3', 'A3'], .06, 6.5); solo(43.2, 'A4', 1.6, .06, att=.5, bright=900)
# ================================================================== 44.9 - 47.1  a thick cloud and a very loud horn (19:16): low brass fifths, timpani on the shock rings 46.15 and 46.85, a rising choir
pad(44.9, 47.5, ['D2', 'A2', 'D3', 'F3', 'A3'], .34, att=.5, bright=1300)
drone(44.9, 47.6, FQ('D1'), .16, att=.5, rel=1.0)
for m_ in ('D3', 'A3', 'D4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1500), 45.4, .09, pan=-.2 + .1 * (nn(m_) % 4))
choir(45.0, 47.6, ['D4', 'F4', 'A4'], .14, 'oo', att=.9)
for t_ in (46.15, 46.85): B['timp'].add(S.timpani(FQ('D1'), 1.8, 1.0), t_, .10); B['sub'].add(S.sub_boom(FQ('D1'), 2.2), t_ + .02, .08)
# ================================================================== 47.1 - 50.6  the whole camp trembled (19:16): fast tremolo strings in Bb minor, rolling timpani, deep booms, then a drop into the hush before the smoke
pad(47.1, 50.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.4, bright=1000)
drone(47.1, 50.9, FQ('Bb1'), .15, att=.4, rel=1.0)
trem_pad(47.2, 50.3, ['Db3', 'F3', 'Bb3'], .07, 8.5)
for k_, t_ in enumerate(np.arange(47.3, 50.3, .35)): B['timp'].add(S.timpani(FQ('Bb1'), 1.0, .8), float(t_), .03 + .004 * k_)
B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 47.2, .10); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.6), 48.9, .08)
solo(48.0, 'F5', 1.8, .06, att=.4, bright=900); solo(49.2, 'Db5', 1.4, .06, att=.4, bright=900)
# ================================================================== 50.6 - 54.6  smoke covered Sinai; the LORD came down in fire (19:18): a hush that swells, choir and brass fifths, timpani rolls, the full chord at "fire" 53.2, the horn grows louder at 53.9
pad(50.6, 55.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=1.4, bright=1400)
drone(50.6, 55.2, FQ('F1'), .14, att=1.2, rel=1.0)
choir(50.7, 52.3, ['F3', 'A3', 'C4', 'F4'], .13, 'oo', att=1.2); choir(52.2, 55.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .20, 'ah', att=.8)
for m_ in ('F3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.9, rel=1.2, peak=1600), 52.2, .07, pan=-.2 + .1 * (nn(m_) % 4))
for k_, t_ in enumerate(np.arange(52.3, 53.8, .25)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .8), float(t_), .03 + .008 * k_)
bell(53.2, 'C6', .06, d=4.6); bell(53.4, 'F6', .06, d=4.6); bell(53.6, 'A6', .06, d=4.6); bell(53.8, 'C7', .05, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.4, 1.0), 53.9, .12); B['sub'].add(S.sub_boom(FQ('F1'), 2.6), 53.92, .10)
# ================================================================== 54.6 - 58.2  the mountain shook; the horn grew louder; Moses spoke (55.6); God answered in thunder (56.9): a ring at 55.3, a hush for Moses, then the full F-major peak
pad(54.6, 58.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(54.6, 59.0, FQ('F1'), .14, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('F1'), 2.0, 1.0), 55.3, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 55.32, .08)
solo(55.7, 'C5', 1.8, .07, att=.5, bright=1200); choir(55.6, 56.8, ['F3', 'A3', 'C4'], .10, 'oo', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.6, peak=2000), 56.9, .11, pan=-.2 + .1 * (nn(m_) % 4))
choir(56.9, 59.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .23, 'ah', att=.5)
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 56.9, .14); B['sub'].add(S.sub_boom(FQ('F1'), 3.0), 56.92, .12)
B['timp'].add(S.timpani(FQ('F1'), 2.6, 1.0), 58.0, .12)
bell(57.4, 'C6', .06, d=4.6); bell(58.0, 'F6', .07, d=4.6)
# ================================================================== 58.2 - 60.6  the answer fades: a warm release into the reflection, choir and bells, a long F chord
pad(58.3, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(58.3, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(58.6, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(58.8, 'A6', .06, d=4.6); bell(59.5, 'C7', .06, d=4.6); bell(60.1, 'F6', .05, d=4.4)
solo(58.8, 'C5', 2.2, .08, att=.7, bright=1300); pno(59.0, 'F5', 2.2, .05, .42)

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
    sf.write(f'/home/claude/music/out69/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out69/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

