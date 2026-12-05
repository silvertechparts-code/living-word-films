"""Episode 74 (Exodus 24, the covenant sealed, the meal on the mountain, the cloud and the fire) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): a quiet D-minor dawn at the mountain (a low brass fifth at "LORD", a soft choir), a rising F-major processional for the leaders called up (a soft timpani step and a lone string for each of Aaron, Nadab, Abihu, a brass fifth at "seventy"),
a Bb hush for the distance, a grave D minor with a brass fifth at "Moses" and a stroke at "near"; a pastoral F sus2 piano figure for the words told to the people, then a warm rising F major with brass and bells at "we will do everything";
a quiet piano figure for the writing, a warm F major with bells at "dawn", "twelve", "pillars", "each" and "tribe" and a stroke at "altar"; a reverent D minor for the book of the covenant and a hopeful F major with bells at "hear" and "do";
a grave Bb-minor tremolo with strokes at "sprinkled" and "blood", a D-minor swell with brass and a stroke at "covenant" that opens into F major with a choir, brass and bells at "LORD" and "you";
a rising Bb-to-F processional for the leaders who go up, the awe at "saw" and "God" (brass swell, choir, bell), luminous bells and a high choir for the sapphire, a gentle piano figure for the meal;
a D-minor rise with a brass fifth at "called" and a stroke at "tablets", a plodding pulse for the climb with Joshua, a Bb hush with lone strings for Aaron and Hur left behind,
a D-minor swell with tremolo for the cloud, the climax of brass, choir, timpani and a sub boom at "glory", "consuming" and "fire", then a hush with slow bells for "forty days and nights" and a rising choir into the reflection, which is re-timed to the Ep74 narration.
Outputs: out74/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out74', exist_ok=True)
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






brs = lambda t, ns, d, g, att=.7, rel=1.3, peak=1300: [B['brass'].add(horn(M(m_), d, att=att, rel=rel, peak=peak), t, g, pan=-.2 + .1 * (nn(m_) % 4)) for m_ in ns]
# ================================================================== 0 - 2.0  The LORD told Moses (24:1): the hook at the mountain: a quiet D-minor dawn, a low brass fifth at "LORD" 0.46, a soft choir and a timpani stroke
pad(0.0, 2.3, ['D2', 'A2', 'D3', 'F3'], .27, att=1.0, bright=800)
drone(0.0, 2.4, FQ('D1'), .13, att=.9, rel=1.0)
brs(0.46, ['D3', 'A3'], 2.6, .05, att=.8, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 0.5, .06)
choir(0.7, 2.4, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(1.0, 'A4', 1.8, .06, att=.6, bright=900)
# ================================================================== 2.0 - 5.6  come up with Aaron, Nadab, Abihu and seventy elders (24:1): a rising F-major processional, a soft timpani step and a lone string for each name (2.54, 3.01, 3.65), a brass fifth at "seventy" 4.44
pad(2.0, 5.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=.8, bright=1100)
drone(2.0, 5.9, FQ('F1'), .11, att=.8, rel=1.0)
for t_, nm in ((2.54, 'A4'), (3.01, 'C5'), (3.65, 'D5'), (4.44, 'F5')):
    B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .035); solo(t_, nm, 1.5, .05, att=.4, bright=1000)
brs(4.44, ['F3', 'A3', 'C4'], 2.4, .05, att=.7, rel=1.2, peak=1200)
choir(3.0, 5.8, ['F3', 'A3', 'C4'], .09, 'oo', att=1.0)
# ================================================================== 5.6 - 7.4  worship from a distance (24:1): a Bb hush, a thin tremolo and a lone string at "worship" 5.94
pad(5.6, 7.7, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.6, bright=800)
drone(5.6, 7.8, FQ('Bb1'), .11, att=.6, rel=1.0)
trem_pad(5.8, 7.4, ['Db3', 'F3', 'Bb3'], .035, 6.0)
solo(5.94, 'C5', 1.6, .05, att=.5, bright=800)
# ================================================================== 7.4 - 10.0  only Moses comes near (24:2): a grave D minor, a brass fifth at "Moses" 7.83, a timpani stroke at "near" 8.75, a soft choir
pad(7.4, 10.3, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.6, bright=800)
drone(7.4, 10.4, FQ('D1'), .13, att=.6, rel=1.0)
brs(7.83, ['D3', 'A3'], 2.6, .055, att=.7, rel=1.2, peak=1100)
B['timp'].add(S.timpani(FQ('D1'), 2.2, .9), 8.75, .08)
choir(8.2, 10.2, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(8.4, 'A4', 1.8, .05, att=.5, bright=900)
# ================================================================== 10.0 - 13.4  Moses told the people all the words of the LORD (24:3): a pastoral F sus2, a piano figure, lone strings
pad(10.0, 13.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .25, att=.9, bright=1100)
drone(10.0, 13.7, FQ('F1'), .10, att=.9, rel=1.0)
arp(10.3, 13.3, 41, 4, .05, .42)
solo(10.7, 'C5', 1.8, .05, att=.6, bright=1000); solo(11.9, 'A4', 1.6, .05, att=.5, bright=1000)
# ================================================================== 13.4 - 16.4  we will do everything the LORD has said (24:3): a warm rising F major, a choir, brass at "we" 13.87, bells at "everything" 14.37 and "said" 15.15
pad(13.3, 16.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .31, att=.7, bright=1500)
drone(13.3, 16.8, FQ('F1'), .12, att=.7, rel=1.0)
choir(13.6, 16.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.7)
brs(13.87, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1400)
bell(14.37, 'C6', .05, d=4.6); bell(15.15, 'F6', .055, d=4.6); bell(15.55, 'A6', .045, d=4.6); solo(13.9, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 16.4 - 18.3  Moses wrote them down (24:4): a quiet F sus2 piano figure, a lone string at "wrote" 17.1
pad(16.4, 18.6, ['F2', 'C3', 'F3', 'G3', 'C4'], .24, att=.9, bright=1000)
drone(16.4, 18.7, FQ('F1'), .10, att=.9, rel=1.0)
arp(16.6, 18.3, 41, 4, .045, .40)
solo(17.1, 'A4', 1.4, .05, att=.5, bright=1000)
# ================================================================== 18.3 - 23.3  at dawn an altar with twelve pillars, one for each tribe (24:4): a warm F major, a bell at "dawn" 18.55, brass at "built" 19.11, a stroke at "altar" 19.44, bells at "twelve" 20.02 and "pillars" 20.37, a rising choir and bells at "each" 21.62 and "tribe" 21.91
pad(18.3, 23.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1400)
drone(18.3, 23.7, FQ('F1'), .12, att=.7, rel=1.0)
bell(18.55, 'C6', .05, d=4.6)
brs(19.11, ['F3', 'A3', 'C4'], 2.6, .05, att=.6, rel=1.2, peak=1300)
B['timp'].add(S.timpani(FQ('F1'), 1.8, .9), 19.44, .07)
bell(20.02, 'F6', .05, d=4.6); bell(20.37, 'A6', .05, d=4.6)
choir(21.1, 23.6, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.7)
bell(21.62, 'C7', .05, d=4.4); bell(21.91, 'F6', .055, d=4.6); solo(19.6, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 23.3 - 25.6  he read the book of the covenant aloud (24:7): a reverent D minor, a soft choir, a lone string at "book" 24.03, a soft brass fifth at "covenant" 24.51
pad(23.3, 25.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.8, bright=800)
drone(23.3, 26.0, FQ('D1'), .12, att=.8, rel=1.0)
choir(23.6, 25.8, ['D4', 'F4', 'A4'], .08, 'oo', att=1.0)
solo(24.03, 'A4', 1.8, .05, att=.5, bright=900)
brs(24.51, ['D3', 'A3'], 2.2, .045, att=.6, rel=1.0, peak=1100)
# ================================================================== 25.6 - 29.0  we will hear and do (24:7): a hopeful F major, a rising choir, brass at "we" 26.91, bells at "hear" 27.17, "do" 27.69
pad(25.6, 29.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1400)
drone(25.6, 29.3, FQ('F1'), .12, att=.6, rel=1.0)
choir(26.0, 29.1, ['F3', 'A3', 'C4', 'F4'], .12, 'ah', att=.6)
brs(26.91, ['F3', 'A3', 'C4'], 2.6, .055, att=.5, rel=1.2, peak=1400)
bell(27.17, 'C6', .05, d=4.6); bell(27.69, 'F6', .055, d=4.6); bell(28.0, 'A6', .05, d=4.6); solo(26.9, 'C5', 2.0, .06, att=.5, bright=1200)
# ================================================================== 29.0 - 31.4  Moses sprinkled the blood on the people (24:8): a grave Bb minor, a tremolo, soft strokes at "sprinkled" 29.62 and "blood" 30.45
pad(29.0, 31.7, ['Bb1', 'F2', 'Bb2', 'Db3', 'F3'], .28, att=.5, bright=800)
drone(29.0, 31.8, FQ('Bb1'), .13, att=.5, rel=1.0)
trem_pad(29.1, 31.4, ['Db3', 'F3', 'Bb3'], .05, 6.5)
B['timp'].add(S.timpani(FQ('Bb1'), 1.2, .8), 29.62, .05); B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .9), 30.45, .08)
solo(30.0, 'Db5', 1.4, .05, att=.4, bright=800)
# ================================================================== 31.4 - 35.4  this is the blood of the covenant the LORD makes with you (24:8): a D-minor swell, brass and a stroke at "covenant" 33.27, then F major with a choir, brass at "LORD" 33.91 and bells at "you" 34.88
pad(31.4, 33.6, ['D2', 'A2', 'D3', 'F3', 'A3'], .28, att=.6, bright=900)
drone(31.4, 33.7, FQ('D1'), .13, att=.6, rel=1.0)
choir(31.7, 33.5, ['D4', 'F4', 'A4'], .08, 'oo', att=.8)
brs(33.27, ['D3', 'A3', 'D4'], 2.6, .06, att=.5, rel=1.2, peak=1300)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 33.27, .07)
pad(33.6, 35.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.6, bright=1500)
drone(33.6, 35.8, FQ('F1'), .12, att=.6, rel=1.0)
choir(33.7, 35.6, ['F3', 'A3', 'C4', 'F4'], .13, 'ah', att=.6)
brs(33.91, ['F3', 'A3', 'C4'], 2.8, .055, att=.6, rel=1.3, peak=1400)
bell(34.88, 'C6', .05, d=4.6); bell(35.15, 'F6', .045, d=4.6); solo(33.9, 'C5', 1.8, .06, att=.5, bright=1200)
# ================================================================== 35.4 - 40.4  Moses, Aaron, Nadab, Abihu and the elders go up and see the God of Israel (24:9-10): a rising Bb-to-F processional, a timpani step and a lone string at each name (36.88, 37.31, 38.14, 38.99), the awe at "saw" 39.4: a choir, brass at "God" 39.68, a bell at "Israel" 40.16
pad(35.4, 37.7, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=.8, bright=1000)
drone(35.4, 37.8, FQ('Bb1'), .11, att=.8, rel=1.0)
pad(37.5, 40.7, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.7, bright=1400)
drone(37.5, 40.8, FQ('F1'), .12, att=.7, rel=1.0)
for t_, nm in ((36.88, 'F4'), (37.31, 'A4'), (38.14, 'C5'), (38.99, 'D5')):
    B['timp'].add(S.timpani(FQ('F1'), 1.0, .7), t_, .03); solo(t_, nm, 1.4, .05, att=.4, bright=1000)
choir(39.0, 40.7, ['F3', 'A3', 'C4', 'F4', 'A4'], .15, 'ah', att=.5)
brs(39.68, ['F3', 'A3', 'C4', 'F4'], 3.2, .065, att=.6, rel=1.5, peak=1600)
bell(40.16, 'C6', .05, d=4.6)
# ================================================================== 40.4 - 43.0  sapphire beneath his feet (24:10): luminous bells at "sapphire" 40.88, "beneath" 41.49, "feet" 42.02, a high choir, a piano note
pad(40.4, 43.3, ['F2', 'C3', 'F3', 'G3', 'C4'], .28, att=.6, bright=1700)
drone(40.4, 43.4, FQ('F1'), .11, att=.6, rel=1.0)
choir(40.5, 43.2, ['A3', 'C4', 'F4', 'A4', 'C5'], .15, 'ah', att=.6)
bell(40.88, 'C6', .055, d=4.6); bell(41.49, 'F6', .055, d=4.6); bell(42.02, 'A6', .06, d=4.6); bell(42.5, 'C7', .05, d=4.4)
solo(41.0, 'C5', 2.0, .06, att=.5, bright=1400); pno(41.5, 'F5', 2.2, .05, .42)
# ================================================================== 43.0 - 45.2  they ate and drank (24:11): a warm F, a gentle piano figure, a soft choir, a bell at "drank" 43.67
pad(43.0, 45.5, ['F2', 'C3', 'F3', 'A3', 'C4'], .26, att=.8, bright=1200)
drone(43.0, 45.6, FQ('F1'), .11, att=.8, rel=1.0)
arp(43.2, 45.2, 41, 4, .045, .42)
choir(43.3, 45.3, ['F3', 'A3', 'C4'], .08, 'oo', att=.8)
bell(43.67, 'F6', .04, d=4.6)
# ================================================================== 45.2 - 48.6  the LORD called Moses higher, for the stone tablets (24:12): a D-minor rise, a brass fifth at "called" 45.85, lone strings at "higher" 46.66 and "stone" 47.59, a stroke at "tablets" 48.10
pad(45.2, 48.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .29, att=.5, bright=1000)
drone(45.2, 49.0, FQ('D1'), .13, att=.5, rel=1.0)
brs(45.85, ['D3', 'A3'], 2.6, .055, att=.6, rel=1.2, peak=1200)
choir(46.0, 48.8, ['D4', 'F4', 'A4'], .09, 'oo', att=.8)
solo(46.66, 'A4', 1.8, .05, att=.5, bright=900); solo(47.59, 'D5', 1.6, .05, att=.5, bright=1000)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 48.10, .07)
# ================================================================== 48.6 - 50.4  he went up with Joshua (24:13): a plodding pulse of soft timpani steps (48.9, 49.3, 49.7, 50.1), a lone string
pad(48.6, 50.7, ['D2', 'A2', 'D3', 'F3', 'A3'], .27, att=.4, bright=1000)
drone(48.6, 50.8, FQ('D1'), .12, att=.4, rel=1.0)
for t_ in (48.9, 49.3, 49.7, 50.1): B['timp'].add(S.timpani(FQ('D1'), 1.0, .7), t_, .04)
solo(49.4, 'F5', 1.4, .05, att=.4, bright=1000)
# ================================================================== 50.4 - 53.6  leaving Aaron and Hur behind (24:14): a Bb hush, lone strings at "Aaron" 50.96 and "Hur" 51.51, a thin tremolo
pad(50.4, 53.9, ['Bb1', 'F2', 'Bb2', 'C3', 'F3'], .25, att=.7, bright=800)
drone(50.4, 54.0, FQ('Bb1'), .11, att=.7, rel=1.0)
solo(50.96, 'D5', 1.6, .05, att=.5, bright=800); solo(51.51, 'C5', 1.8, .05, att=.5, bright=800)
trem_pad(51.8, 53.6, ['Db3', 'F3', 'Bb3'], .03, 6.0)
# ================================================================== 53.6 - 55.6  the cloud covered the mountain (24:15-16): a D-minor swell, a tremolo, soft strokes at "cloud" 53.86 and "covered" 54.36, a brass fifth at "covered"
pad(53.6, 55.9, ['D2', 'A2', 'D3', 'F3', 'A3'], .31, att=.5, bright=1000)
drone(53.6, 56.0, FQ('D1'), .15, att=.5, rel=1.0)
trem_pad(53.8, 55.7, ['D3', 'F3', 'A3'], .045, 6.0)
B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 53.86, .07); B['timp'].add(S.timpani(FQ('D1'), 1.8, .8), 54.36, .06)
brs(54.36, ['D3', 'A3'], 2.4, .05, att=.6, rel=1.1, peak=1200)
# ================================================================== 55.6 - 58.3  the glory of the LORD like a consuming fire (24:17): the climax: brass at "LORD's" 55.73, a stroke at "glory" 56.11, a choir, the largest brass swell and strokes at "consuming" 57.13 and "fire" 57.71, a sub boom
pad(55.6, 58.6, ['D2', 'A2', 'D3', 'F3', 'A3', 'D4'], .33, att=.5, bright=1500)
drone(55.6, 58.7, FQ('D1'), .15, att=.5, rel=1.0)
brs(55.73, ['D3', 'A3', 'D4'], 3.0, .06, att=.5, rel=1.3, peak=1400)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 56.11, .09)
choir(56.2, 58.8, ['D4', 'F4', 'A4', 'D5'], .16, 'ah', att=.7)
brs(57.13, ['D3', 'A3', 'D4', 'F4'], 3.2, .07, att=.4, rel=1.6, peak=1800)
B['timp'].add(S.timpani(FQ('D1'), 2.0, .9), 57.13, .08); B['timp'].add(S.timpani(FQ('D1'), 2.4, 1.0), 57.71, .10)
B['sub'].add(S.sub_boom(FQ('D1'), 3.0), 57.71, .35)
# ================================================================== 58.3 - 61.2  Moses stayed forty days and nights (24:18): a D-minor hush, a soft choir, a lone string at "Moses" 58.84, slow bells at "forty" 59.61 and "nights" 60.52
pad(58.3, 61.5, ['D2', 'A2', 'D3', 'F3', 'A3'], .26, att=.8, bright=900)
drone(58.3, 61.6, FQ('D1'), .11, att=.8, rel=1.0)
choir(58.6, 61.4, ['D4', 'F4', 'A4'], .09, 'oo', att=.9)
solo(58.84, 'A4', 2.0, .06, att=.6, bright=900)
bell(59.61, 'D6', .05, d=4.6); bell(60.52, 'A6', .055, d=4.6)
# ================================================================== 61.0 - 63.3  the release into the reflection chord: a rising choir, bells
choir(61.0, 63.6, ['F3', 'A3', 'C4', 'F4', 'A4'], .18, 'ah', att=.9)
bell(61.5, 'C6', .05, d=4.6); bell(62.0, 'F6', .045, d=4.6); bell(62.6, 'A6', .05, d=4.6); solo(61.3, 'C5', 1.8, .06, att=.5, bright=1200)

# ================================================================== 60 - 85  the reflection (re-timed to the Ep74 narration): a soft dawn, gentle piano, slow strings, a hopeful rise (F - Dm - Bb - C -> F)
RW = lambda t: float(np.interp(t, [60.0, 63.3, 67.8, 74.6, 80.4, 85.3, 90.0], [60.0, 63.3, 70.4, 74.6, 80.8, 85.3, 90.0]))   # Ep71 reflection times -> Ep74 narration (h1 63.3, h2 70.4, h3 74.6, h4 80.8)
B['timp'].add(S.timpani(FQ('A1'), 3.0, .5), 61.0, .2)
CH = [(61.0, 63.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (63.6, 67.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (67.0, 70.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (70.6, 74.2, ['C2', 'G2', 'C3', 'E3', 'G3'], 36, 4),
      (74.2, 77.6, ['F2', 'C3', 'F3', 'A3', 'C4'], 41, 4), (77.6, 80.6, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], 34, 4), (80.6, 83.0, ['D2', 'A2', 'D3', 'F3', 'A3'], 38, 3), (83.0, 85.4, ['C2', 'G2', 'Bb2', 'E3', 'G3'], 36, 4)]
IKs = [(60.0, .12), (67.0, .28), (74.2, .6), (80.6, .86), (85.4, .96)]
for a, b, ns, r, ti in [(RW(a_), RW(b_), ns_, r_, ti_) for a_, b_, ns_, r_, ti_ in CH]:
    i = float(np.interp(a + .3, [RW(x) for x, y in IKs], [y for x, y in IKs])); pad(a, b, ns, .24 + .5 * i, att=1.0, bright=1100 + 3400 * i)
    arp(a, b, r, ti, .09 + .09 * i, .46 + .2 * i); B['piano'].add(piano(M(ns[0]), min(4.5, b - a + .5), .85), a, .4, pan=-.15)
choir(63.6, 67.0, ['D4', 'F4', 'Bb4'], .2, 'oo', att=1.2); choir(67.0, 74.2, ['A3', 'C4', 'F4', 'A4'], .3, 'ah', att=1.2)
choir(74.2, 80.6, ['A3', 'C4', 'F4', 'A4', 'C5'], .5, 'ah', att=.9); choir(80.6, 85.4, ['F4', 'A4', 'D5', 'F5'], .56, 'ah', att=.8)
THEME = [(61.4, 'C5', 1.6), (63.2, 'A4', 1.4), (65.0, 'D5', 1.6), (66.8, 'F5', 1.4), (68.6, 'D5', 1.2), (70.0, 'F5', 1.2), (71.4, 'G5', 1.8), (73.4, 'E5', 1.2), (74.8, 'F5', 1.6),
         (76.2, 'A5', 1.2), (77.6, 'Bb5', 1.6), (79.2, 'D6', 1.2), (80.4, 'F6', 1.2), (81.6, 'D6', 1.0), (82.5, 'E6', 1.0)]
for t_, nm, d in [(RW(t0_), nm_, d_) for t0_, nm_, d_ in THEME]:
    pno(t_, nm, d + .9, .56, .8)
    if t_ >= 66.0: solo(t_, nm, d, .3, att=.3, bright=2400)
    if t_ >= 76.0: B['brass'].add(horn(M(nm) / 2, d, att=.3, rel=.6, peak=2200), t_, .38, pan=.15)
bell(RW(61.2), 'D6', .24); bell(RW(65.7), 'F6', .26); bell(RW(71.7), 'C6', .3); bell(RW(78.6), 'F6', .3); bell(RW(79.4), 'D6', .26); bell(RW(80.6), 'F6', .3)
for t_, g_ in ((80.4, .3), (81.0, .36), (81.6, .42), (82.0, .5), (82.4, .58), (82.7, .66), (83.0, .74)): B['timp'].add(S.timpani(FQ('C2'), 1.0, .5), RW(t_), g_ * .6)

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
    sf.write(f'/home/claude/music/out74/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out74/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

