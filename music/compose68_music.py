"""Episode 68 (Exodus 18, Jethro's Advice) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a dawn hush on the hill where Jethro hears, a F-major opening for what God had done, a gentle walking figure as he comes down with the family, the warmest moment at the embrace,
a steady narrating D minor while Moses tells him all, a swell of praise (F major, choir, brass, bells) for "the LORD is greater than all gods", a solemn Bb for the burnt offering and a calm F for the meal before God,
a patient D minor morning and a heavy Bb evening while Moses judges alone, a suspended question for "why do you sit alone?", an earnest D minor for Moses' answer, a tense Bb minor for "too heavy for you alone",
then the brightening answer (F major, low brass fifths, choir), an ordered rising piano line for the four ranks of leaders, a light confident F for the small cases and a golden release for "Moses listened and did all that Jethro said"
-> the reflection and question as before.
Outputs: out68/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out68', exist_ok=True)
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






# ================================================================== 0 - 4.1  Jethro on the hill hears (18:1): a dawn hush, D minor, a lone string, one far bell
pad(0.0, 4.6, ['D2', 'A2', 'D3', 'F3'], .26, att=1.2, bright=900)
drone(0.0, 4.8, FQ('D1'), .11, att=1.2, rel=1.2)
solo(0.8, 'A4', 2.6, .08, att=.7, bright=900); bell(1.6, 'D6', .04, d=4.6)
# ================================================================== 4.1 - 6.85  he heard all that God had done for Israel (18:1): the pad opens to F major, a soft choir, a bell run
pad(4.1, 7.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.9, bright=1300)
drone(4.1, 7.4, FQ('F1'), .12, att=.9, rel=1.0)
choir(4.4, 7.0, ['F3', 'A3', 'C4'], .12, 'oo', att=1.0)
bell(4.6, 'F6', .05, d=4.6); bell(5.6, 'A6', .05, d=4.6); solo(5.0, 'C5', 2.0, .07, att=.5, bright=1100)
# ================================================================== 6.85 - 11.3  he comes down to the mountain of God with Moses' wife and sons (18:5-6): golden light, a gentle walking figure
pad(6.85, 11.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.8, bright=1500)
drone(6.85, 11.8, FQ('F1'), .12, att=.8, rel=1.0)
arp(7.0, 11.3, 41, 4, .08, .5); choir(7.4, 11.2, ['A3', 'C4', 'F4'], .12, 'oo', att=1.0)
bell(8.0, 'C6', .05, d=4.6); bell(9.6, 'A6', .05, d=4.6); solo(8.4, 'F5', 2.4, .07, att=.6, bright=1300)
# ================================================================== 11.3 - 14.2  Moses bowed and kissed him (18:7): the warmest moment, a rising F, a soft choir, bells at the embrace
pad(11.3, 14.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.5, bright=1900)
drone(11.3, 14.8, FQ('F1'), .13, att=.5, rel=1.0)
choir(11.5, 14.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.6)
bell(12.9, 'F6', .07, d=4.6); bell(13.3, 'A6', .06, d=4.6); bell(13.8, 'C7', .05, d=4.6); pno(12.6, 'F5', 2.4, .05, .45); pno(13.1, 'A5', 2.4, .05, .45)
# ================================================================== 14.2 - 17.45  Moses told him all the LORD had done to Egypt (18:8): a steady, narrating D minor, tremolo strings, a lone string
pad(14.2, 17.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .30, att=.7, bright=1100)
drone(14.2, 18.0, FQ('D1'), .12, att=.7, rel=1.0)
trem_pad(14.5, 17.6, ['F3', 'A3', 'D4'], .045, 5.0)
solo(14.8, 'D5', 2.6, .07, att=.5, bright=1100); solo(16.2, 'F5', 2.2, .06, att=.5, bright=1100)
# ================================================================== 17.45 - 22.36  Jethro rejoiced: the LORD is greater than all gods (18:9-11): a swell of praise, F major, choir, brass and bells, a peak at 19.3
pad(17.45, 22.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.8, bright=2000)
drone(17.45, 22.9, FQ('F1'), .15, att=.8, rel=1.0)
choir(17.6, 22.4, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.4, peak=1900), 19.3, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 19.3, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 19.32, .07)
bell(18.0, 'F6', .05, d=4.6); bell(19.4, 'A6', .06, d=4.6); bell(20.4, 'C7', .06, d=4.6); bell(21.4, 'F6', .05, d=4.6)
arp(18.2, 22.2, 41, 4, .07, .5)
# ================================================================== 22.36 - 24.6  he offered a burnt offering and sacrifices to God (18:12): a solemn Bb, a soft choir, a sub boom when the fire takes
pad(22.36, 25.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .30, att=.5, bright=1200)
drone(22.36, 25.2, FQ('Bb1'), .12, att=.5, rel=1.0)
choir(22.6, 25.0, ['D4', 'F4', 'Bb4'], .12, 'oo', att=.8)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 22.9, .07); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 22.92, .06)
bell(23.2, 'D6', .05, d=4.6); bell(24.0, 'F6', .05, d=4.6)
# ================================================================== 24.6 - 27.35  Aaron and all the elders ate with him before God (18:12): calm and warm, F major, a gentle figure
pad(24.6, 27.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1500)
drone(24.6, 27.8, FQ('F1'), .11, att=.7, rel=1.0)
arp(24.8, 27.3, 41, 4, .07, .46); choir(24.9, 27.4, ['A3', 'C4', 'F4'], .11, 'oo', att=1.0)
bell(25.6, 'C6', .05, d=4.6); bell(26.5, 'A6', .05, d=4.6)
# ================================================================== 27.35 - 29.6  next day Moses sat to judge the people (18:13): a patient D-minor morning, a lone string, a slow beat
pad(27.35, 30.0, ['D2', 'A2', 'D3', 'F3'], .28, att=.8, bright=1000)
drone(27.35, 30.2, FQ('D1'), .12, att=.8, rel=1.0)
solo(27.9, 'F4', 2.4, .08, att=.6, bright=1000); trem_pad(28.0, 29.8, ['F3', 'A3', 'D4'], .04, 5.0)
for tt_ in (28.4, 29.1): B['timp'].add(S.timpani(FQ('D1'), 1.6, .8), tt_, .04)
# ================================================================== 29.6 - 31.22  from morning until evening (18:13): the sun sets on a long line, a heavy Bb minor
pad(29.6, 31.8, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.6, bright=800)
drone(29.6, 32.0, FQ('Bb1'), .13, att=.6, rel=1.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.0, .8), 29.7, .07); solo(30.0, 'Db5', 2.0, .07, att=.5, bright=800)
# ================================================================== 31.22 - 34.45  Jethro asked: why do you sit alone? (18:14): a suspended chord, a questioning lone string
pad(31.22, 34.8, ['F2', 'C3', 'G3', 'Bb3'], .26, att=.6, bright=1100)
drone(31.22, 35.0, FQ('F1'), .10, att=.6, rel=1.0)
solo(31.9, 'G4', 2.0, .08, att=.5, bright=1100); solo(33.0, 'Bb4', 1.8, .07, att=.5, bright=1100); bell(33.6, 'C6', .05, d=4.6)
# ================================================================== 34.45 - 39.0  Moses: the people come to seek God's will; I settle their disputes (18:15-16): earnest D minor, a soft figure
pad(34.45, 39.4, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.8, bright=1100)
drone(34.45, 39.6, FQ('D1'), .11, att=.8, rel=1.0)
arp(34.8, 39.0, 38, 3, .06, .46); solo(35.4, 'A4', 2.4, .07, att=.5, bright=1100); solo(37.4, 'F4', 2.0, .06, att=.5, bright=1100)
# ================================================================== 39.0 - 43.9  Jethro: this is not wise; the task is too heavy for you alone (18:17-18): tension, Bb minor, a heartbeat of drums, rising
pad(39.0, 44.3, ['Bb1', 'F2', 'Bb2', 'Db3'], .32, att=.5, bright=900)
drone(39.0, 44.4, FQ('Bb1'), .14, att=.5, rel=1.0)
trem_pad(39.4, 43.9, ['Db3', 'F3', 'Bb3'], .055, 6.0)
B['timp'].add(S.timpani(FQ('Bb1'), 2.2, .8), 39.1, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.2), 39.12, .06)
for tt_ in (40.5, 41.7, 42.8): B['timp'].add(S.timpani(FQ('Bb1'), 1.4, .8), tt_, .05)
solo(40.0, 'F5', 2.2, .07, att=.5, bright=900); solo(42.0, 'Db5', 2.0, .07, att=.5, bright=900)
# ================================================================== 43.9 - 49.5  teach them the statutes; choose able, God-fearing, trustworthy men (18:19-21): the answer, brightening to F major, low brass fifths, choir
pad(43.9, 49.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.9, bright=1400)
drone(43.9, 50.0, FQ('F1'), .13, att=.9, rel=1.0)
for m_ in ('F3', 'C4'): B['brass'].add(horn(M(m_), 3.2, att=.6, rel=1.2, peak=1400), 45.4, .06, pan=-.2 + .1 * (nn(m_) % 4))
choir(44.4, 49.6, ['A3', 'C4', 'F4'], .14, 'oo', att=1.2); arp(44.6, 49.4, 41, 4, .07, .48)
bell(45.9, 'A6', .05, d=4.6); bell(47.6, 'C7', .05, d=4.6)
# ================================================================== 49.5 - 52.85  leaders of thousands, hundreds, fifties and tens (18:21): an ordered ascent, one rising note for each rank (49.45, 50.4, 51.0, 51.65)
pad(49.5, 53.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.4, bright=1800)
drone(49.5, 53.4, FQ('F1'), .14, att=.4, rel=1.0)
choir(49.6, 52.9, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.6)
for t_, n_ in ((49.45, 'F5'), (50.4, 'A5'), (51.0, 'C6'), (51.65, 'F6')): pno(t_, n_, 2.2, .07, .5); bell(t_ + .05, n_, .045, d=4.6)
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 49.5, .08)
# ================================================================== 52.85 - 56.7  let them judge the small cases; the hard ones come to Moses (18:22): light, confident F major, a steady figure, soft brass
pad(52.85, 57.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=.6, bright=1700)
drone(52.85, 57.2, FQ('F1'), .13, att=.6, rel=1.0)
choir(53.0, 56.7, ['A3', 'C4', 'F4'], .14, 'ah', att=.8); arp(53.0, 56.7, 41, 4, .08, .5)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.4, peak=1500), 55.2, .05, pan=-.2 + .1 * (nn(m_) % 4))
bell(53.6, 'A6', .05, d=4.6); bell(55.0, 'C7', .05, d=4.6)
# ================================================================== 56.7 - 60.6  Moses listened and did all that Jethro said (18:24): a golden sunset, a warm release, choir and bells, into the reflection
pad(56.7, 58.9, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.7, bright=1300)
pad(58.3, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .32, att=1.0, bright=1500)
drone(56.7, 58.9, FQ('Bb1'), .11, att=.7, rel=1.2); drone(58.3, 61.0, FQ('F1'), .11, att=1.0, rel=1.2)
choir(56.9, 58.8, ['D4', 'F4', 'Bb4'], .12, 'oo', att=1.0); choir(58.4, 60.6, ['F4', 'A4', 'C5'], .13, 'ah', att=1.0)
bell(57.3, 'D6', .06, d=4.6); bell(58.2, 'F6', .06, d=4.6); bell(59.0, 'A6', .06, d=4.6); bell(59.8, 'C7', .06, d=4.4)
solo(58.4, 'C5', 2.4, .08, att=.7, bright=1300); pno(58.9, 'F5', 2.2, .05, .42)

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
    sf.write(f'/home/claude/music/out68/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out68/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

