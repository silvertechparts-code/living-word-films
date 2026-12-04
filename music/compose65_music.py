"""Episode 65 (Exodus 15, Bitter Water) score -- original, synthesised with numpy.
Arc (written in F, sounding in Eb): the song after the crossing, a warm F-major dawn by the sea, brass and choir rising for "who is like you among the gods" (a1, a2) -> Miriam's tambourine, a light dancing piano and bells (b1) ->
the wilderness of Shur, a dry D-minor pad, a low pulse, three days without water, then a dissonant pad at Marah (b2, c1) -> the grumbling, a Bb-minor lament (c1) -> Moses cries out, a hush, a timpani roll as the wood is thrown, and an F-major lift as the water turns fresh (c2) ->
a warm healing F major for "I am your healer" (d1) -> Elim, a gentle string pad with piano, bells and no brass (d2) -> the reflection and question as before.
Outputs: out65/music.wav (+ stems)
"""
import sys, os, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3 import *
import synth as S
os.makedirs('/home/claude/music/out65', exist_ok=True)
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






# ================================================================== 0 - 3.9  the sea after the crossing: a warm hush at golden hour
pad(0.0, 4.4, ['F2', 'C3', 'F3', 'A3'], .30, att=.9, bright=1000)
drone(0.0, 7.0, FQ('F1'), .12, att=.9, rel=1.4)
choir(0.4, 4.2, ['F3', 'A3', 'C4'], .14, 'oo', att=1.2)
bell(0.8, 'A6', .06, d=4.6); solo(1.6, 'C5', 2.2, .09, att=.6, bright=1000)
# ================================================================== 3.9 - 9.6  Moses and Israel sing to the LORD; horse and rider thrown into the sea (15:1): the song begins, F major, brass and a timpani
pad(4.0, 9.9, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1400)
drone(4.0, 10.0, FQ('F1'), .14, att=.6, rel=1.2)
choir(4.1, 9.9, ['F3', 'A3', 'C4', 'F4'], .15, 'ah', att=.8)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.0, att=.7, rel=1.2, peak=1500), 4.4, .08, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 4.4, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 4.42, .08)
bell(4.6, 'C6', .06, d=4.6); solo(5.0, 'A4', 2.4, .08, att=.6, bright=1200)
B['timp'].add(S.timpani(FQ('Bb1'), 2.4, .8), 5.6, .08); B['sub'].add(S.sub_boom(FQ('Bb1'), 2.4), 5.62, .07)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.0, att=.8, rel=1.2, peak=1400), 6.2, .07, pan=-.2 + .1 * (nn(m_) % 4))
arp(7.0, 9.6, 41, 4, .06, .5)
solo(7.4, 'C5', 2.2, .08, att=.6, bright=1300); bell(8.4, 'F6', .06, d=4.6)
# ================================================================== 9.6 - 16.0  the LORD is my strength and my refuge; who among the gods is like him? (15:2, 11): the full song, Bb then C and a held F
pad(9.5, 14.8, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.5, bright=1600)
drone(9.5, 16.4, FQ('F1'), .14, att=.5, rel=1.2)
choir(9.6, 14.8, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.4, att=.6, rel=1.2, peak=1700), 9.7, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 9.7, .09); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 9.72, .08)
for k_, tt_ in enumerate((10.5, 11.3, 12.1)): B['timp'].add(S.timpani(FQ('F1' if k_ % 2 == 0 else 'C2'), 1.4, .8), tt_, .05 + .01 * k_)
pad(11.9, 15.0, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .34, att=.5, bright=1500)
for m_ in ('Bb3', 'D4', 'F4'): B['brass'].add(horn(M(m_), 3.2, att=.6, rel=1.2, peak=1600), 12.0, .08, pan=-.2 + .1 * (nn(m_) % 4))
bell(12.0, 'D6', .06, d=4.6)
pad(13.2, 16.6, ['C2', 'G2', 'C3', 'E3', 'G3'], .34, att=.4, bright=1700)
for m_ in ('C4', 'E4', 'G4'): B['brass'].add(horn(M(m_), 3.0, att=.5, rel=1.2, peak=1800), 13.3, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('C2'), 2.4, .8), 13.3, .10); B['sub'].add(S.sub_boom(FQ('C2'), 2.4), 13.32, .08)
bell(13.4, 'G6', .06, d=4.6); solo(13.6, 'E5', 2.2, .08, att=.5, bright=1500)
pad(15.0, 16.6, ['F2', 'C3', 'F3', 'A3', 'C4'], .30, att=.5, bright=1500)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.4, att=.5, rel=1.2, peak=1500), 15.0, .07, pan=-.2 + .1 * (nn(m_) % 4))
# ================================================================== 16.0 - 24.0  Miriam takes a tambourine and the women follow her dancing (15:20-21): light, a rolling piano, bells; the tambourine itself is in the effects
pad(16.0, 20.4, ['F2', 'C3', 'F3', 'A3'], .24, att=.8, bright=1700)
drone(16.0, 24.6, FQ('F1'), .10, att=.8, rel=1.2)
arp(16.2, 20.4, 41, 4, .10, .55)
choir(17.0, 20.4, ['A3', 'C4', 'F4'], .11, 'ah', att=1.0)
solo(16.8, 'A4', 2.2, .07, att=.5, bright=1700); bell(17.6, 'C6', .06, d=4.6); bell(18.6, 'F6', .06, d=4.6)
pad(20.0, 22.4, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .26, att=.5, bright=1900)
arp(20.3, 22.4, 34, 4, .10, .62)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 2.6, att=.5, rel=1.0, peak=1700), 19.7, .06, pan=-.2 + .1 * (nn(m_) % 4))
choir(20.0, 24.4, ['D4', 'F4', 'Bb4'], .13, 'ah', att=.8)
pad(22.2, 24.9, ['C2', 'G2', 'C3', 'E3', 'G3'], .26, att=.5, bright=1900)
arp(22.4, 24.4, 36, 4, .10, .66)
solo(20.6, 'D5', 2.0, .08, att=.4, bright=1900); solo(22.4, 'E5', 2.0, .08, att=.4, bright=1900); bell(21.4, 'D6', .06, d=4.6); bell(23.0, 'G6', .06, d=4.6)
B['timp'].add(S.timpani(FQ('C2'), 1.6, .8), 23.9, .06)
# ================================================================== 24.0 - 27.0  Moses led Israel into the wilderness of Shur (15:22): dry D minor, the choir gone
pad(24.2, 27.6, ['D2', 'A2', 'D3', 'F3'], .30, att=.9, bright=800)
drone(24.2, 28.0, FQ('D1'), .13, att=.9, rel=1.2)
solo(24.8, 'F4', 2.4, .08, att=.7, bright=800); B['timp'].add(S.timpani(FQ('D1'), 2.2, .8), 24.4, .07)
trem_pad(25.4, 27.6, ['F3', 'A3', 'D4'], .045, 5.4)
# ================================================================== 27.0 - 30.4  three days in the wilderness and no water (15:22): thin, dry, a slow low pulse
pad(27.0, 30.9, ['A1', 'E2', 'A2', 'C3'], .30, att=.9, bright=700)
drone(27.0, 31.0, FQ('A1'), .13, att=.9, rel=1.2)
trem_pad(27.4, 30.6, ['C3', 'E3', 'A3'], .05, 5.6)
solo(27.6, 'E5', 2.4, .07, att=.7, bright=750); solo(29.2, 'C5', 2.4, .07, att=.7, bright=750)
for tt_ in (27.3, 28.5, 29.7): B['timp'].add(S.timpani(FQ('A1'), 1.8, .8), tt_, .06)
# ================================================================== 30.4 - 33.0  Marah: the water was too bitter to drink (15:23): a dissonant pad, a clashing second
pad(30.4, 33.4, ['E2', 'B2', 'E3', 'F3'], .30, att=.6, bright=900)
drone(30.4, 33.6, FQ('E1'), .13, att=.6, rel=1.0)
trem_pad(30.8, 33.2, ['F3', 'Bb3', 'E4'], .06, 6.2)
solo(31.0, 'F5', 2.2, .07, att=.5, bright=850); B['timp'].add(S.timpani(FQ('E1'), 2.2, .8), 31.0, .08); B['sub'].add(S.sub_boom(FQ('E1'), 2.2), 31.02, .06)
# ================================================================== 33.0 - 36.8  the people grumbled against Moses: what are we to drink? (15:24): a Bb-minor lament
pad(33.0, 37.2, ['Bb1', 'F2', 'Bb2', 'Db3'], .34, att=.7, bright=700)
drone(33.0, 37.2, FQ('Bb1'), .14, att=.7, rel=1.2)
trem_pad(33.4, 36.8, ['Db3', 'F3', 'Bb3'], .06, 5.8)
solo(33.8, 'Db5', 2.4, .08, att=.5, bright=700); solo(35.4, 'C5', 2.4, .07, att=.5, bright=700)
for tt_ in (34.2, 35.3, 36.2): B['timp'].add(S.timpani(FQ('Bb1'), 1.8, .8), tt_, .06)
# ================================================================== 36.8 - 40.3  Moses cried out to the LORD (15:25): a prayer, F with a suspended Bb, one lone string
pad(36.8, 40.9, ['F2', 'C3', 'F3', 'Bb3'], .26, att=1.4, bright=900)
drone(36.8, 41.0, FQ('F1'), .11, att=1.2, rel=1.0)
choir(37.4, 40.6, ['F3', 'Bb3', 'C4'], .11, 'oo', att=1.4)
solo(37.2, 'C5', 2.8, .09, att=.5, bright=900); solo(39.0, 'Bb4', 2.2, .07, att=.5, bright=900)
bell(38.4, 'F6', .05, d=4.6)
# ================================================================== 40.3 - 41.8  the LORD showed him a piece of wood; he threw it in (15:25): a hush, then a timpani roll into the splash
for k_, tt_ in enumerate((40.95, 41.1, 41.22, 41.32)): B['timp'].add(S.timpani(FQ('F1'), 1.0, .8), tt_, .05 + .02 * k_)
# ================================================================== 41.5 - 44.8  the water became fresh (15:25): an F-major lift, brass, choir, bells, a bright rolling piano
pad(41.4, 45.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .36, att=.3, bright=2000)
drone(41.4, 46.0, FQ('F1'), .14, att=.3, rel=1.2)
choir(41.5, 45.0, ['F3', 'A3', 'C4', 'F4', 'A4'], .17, 'ah', att=.5)
for m_ in ('F3', 'A3', 'C4', 'F4'): B['brass'].add(horn(M(m_), 3.6, att=.5, rel=1.4, peak=1800), 41.5, .09, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.4, .8), 41.5, .10); B['sub'].add(S.sub_boom(FQ('F1'), 2.4), 41.52, .09)
bell(41.6, 'F6', .08, d=4.6); bell(42.3, 'A6', .06, d=4.6); bell(43.1, 'C7', .06, d=4.6); solo(41.8, 'C5', 2.6, .09, att=.4, bright=1800)
arp(41.9, 44.8, 41, 4, .09, .58)
# ================================================================== 44.8 - 46.2  there the LORD made a statute and a rule for them (15:25): a warm Bb hush
pad(44.8, 48.2, ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], .28, att=.9, bright=1100)
drone(44.8, 49.0, FQ('Bb1'), .12, att=.9, rel=1.2)
choir(45.0, 48.2, ['D4', 'F4', 'Bb4'], .11, 'oo', att=1.0)
solo(45.4, 'D5', 2.4, .08, att=.6, bright=1200)
# ================================================================== 46.2 - 51.7  the people drink; if you listen and keep my commandments, I will not bring on you the diseases (15:26): warm healing F major, slow piano
pad(48.0, 52.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.2, bright=1200)
drone(48.0, 52.4, FQ('F1'), .12, att=1.2, rel=1.2)
choir(48.4, 51.6, ['F3', 'A3', 'C4'], .12, 'oo', att=1.3)
pno(46.6, 'A5', 2.4, .06, .42); pno(47.8, 'C6', 2.4, .05, .40); pno(49.0, 'F5', 2.4, .05, .40); solo(49.2, 'C5', 2.4, .08, att=.7, bright=1100); bell(50.2, 'A6', .05, d=4.6)
# ================================================================== 51.7 - 54.4  "I am the LORD, your healer" (15:26): a swell, brass, choir, bell
pad(52.0, 55.2, ['F2', 'C3', 'F3', 'A3', 'C4'], .34, att=.6, bright=1500)
choir(52.2, 55.2, ['F3', 'A3', 'C4', 'F4', 'A4'], .16, 'ah', att=.7)
for m_ in ('F3', 'A3', 'C4'): B['brass'].add(horn(M(m_), 3.4, att=.8, rel=1.4, peak=1500), 52.3, .07, pan=-.2 + .1 * (nn(m_) % 4))
B['timp'].add(S.timpani(FQ('F1'), 2.2, .8), 52.3, .06); bell(52.5, 'F6', .06, d=4.6); bell(53.4, 'A6', .05, d=4.6)
# ================================================================== 54.4 - 58.2  at Elim twelve springs and seventy palm trees (15:27): peaceful, gentle strings, a light piano, no brass
pad(54.6, 58.6, ['F2', 'C3', 'A3', 'E4'], .26, att=1.2, bright=1300)
drone(54.6, 59.0, FQ('F1'), .10, att=1.2, rel=1.2)
choir(55.0, 58.4, ['A3', 'C4', 'F4'], .10, 'oo', att=1.4)
pno(55.0, 'C6', 2.4, .06, .42); pno(56.0, 'A5', 2.4, .05, .40); pno(57.1, 'F5', 2.4, .05, .40); solo(55.6, 'A4', 2.6, .08, att=.7, bright=1300)
bell(56.4, 'C7', .05, d=4.6); bell(57.6, 'A6', .05, d=4.6)
# ================================================================== 58.2 - 60.6  and they camped by the water: calm, resolving into the reflection
pad(58.4, 61.0, ['F2', 'C3', 'F3', 'A3', 'C4'], .28, att=1.0, bright=1200)
choir(58.6, 60.6, ['F4', 'A4', 'C5'], .12, 'ah', att=1.0)
solo(58.8, 'C5', 2.2, .08, att=.7, bright=1250); bell(59.2, 'A6', .06, d=4.6); pno(59.4, 'F5', 2.0, .05, .42)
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
    sf.write(f'/home/claude/music/out65/stem_{k}.wav', np.stack([L, R], 1).astype(np.float32), SR)
pk = max(np.abs(ML).max(), np.abs(MR).max()); print('music peak', pk)
sf.write('/home/claude/music/out65/music.wav', (np.stack([ML, MR], 1) / pk * .85).astype(np.float32), SR)

