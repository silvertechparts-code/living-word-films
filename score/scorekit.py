"""scorekit: the instruments and the renderer of the NEW score pattern (rule 25), shared by every episode.
An episode's score is a short *brief* file (score/briefs/epNN_score.py) that calls this kit: it picks the palette (which instruments and buses), the
mode, the tempo / meter grid and the arc, and writes the notes.  Nothing here is tied to one story.
Instruments (all synthesised in code, no samples): ks (Karplus-Strong pluck: oud, harp, lyre by its settings), reed (duduk-like), bow (bowed low string),
dum / tak / zil (frame drum), tom (low taiko-like drum, added for Ep82), anvil (struck metal bar, added for Ep87), bowl (struck bronze bowl, added for Ep88), bell (small golden bell, added for Ep89), flute (breathy wooden flute, added for Ep91), choir (formant voices, added for Ep90), rattle (grain shaker, Ep92), clap (hand clap, Ep93), glass (detuned sine pad).  Instruments are free functions that take the random generator first so that a brief is reproducible from its seed.
Output: 48 kHz stereo music.wav (peak .9) and one stem per bus.
"""
import os, numpy as np, scipy.signal as ss, soundfile as sf
import sys
sys.path.insert(0, '/home/claude/music')
from synth import SR, Bus, mf, make_ir, reverb

def lp(x, fc, o=2): return ss.sosfilt(ss.butter(o, fc, 'lp', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return ss.sosfilt(ss.butter(o, fc, 'hp', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return ss.sosfilt(ss.butter(o, [a, b], 'bp', fs=SR, output='sos'), x)
def env_ar(n, att, rel, sus_n):
    t = np.arange(n) / SR; a = np.clip(t / max(att, 1e-3), 0, 1); a = a * a * (3 - 2 * a)
    idx = np.arange(n); rr = np.clip(1 - (idx - sus_n) / max(rel * SR, 1), 0, 1); rr = rr * rr * (3 - 2 * rr)
    return (a * np.where(idx < sus_n, 1.0, rr)).astype(np.float32)

# ---------------------------------------------------------------- instruments
def ks(rng, f, dur, damp=.995, bright=.5, vel=.8):
    """Karplus-Strong plucked string. Built at an integer delay length and re-read at the exact pitch."""
    N = max(4, int(round(SR / f))); fk = SR / N; n = int(dur * SR * (f / fk)) + N * 3
    e = rng.standard_normal(N) * 1.0; e = lp(e, 1500 + bright * 6500, 1)
    exc = np.zeros(n); exc[:N] = e
    a = np.zeros(N + 2); a[0] = 1; a[N] = -.5 * damp; a[N + 1] = -.5 * damp
    y = ss.lfilter([1.0], a, exc)
    m = int(dur * SR); rd = np.arange(m) * (f / fk); y = np.interp(rd, np.arange(len(y)), y)
    y *= vel / (np.abs(y).max() + 1e-9); y *= np.minimum(1, np.arange(m) / (.002 * SR))
    fo = int(.05 * SR); y[-fo:] *= np.linspace(1, 0, fo)
    return y.astype(np.float32) * .6
def reed(rng, f, dur, att=.22, rel=.45, vib=.0045, vdel=.45, br=.035):
    sus = int(dur * SR); n = sus + int(rel * SR); t = np.arange(n) / SR
    vr = vib * np.clip((t - vdel) / .7, 0, 1) * np.sin(2 * np.pi * 5.1 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * (1 + vr)) / SR + rng.uniform(0, 6)
    x = np.zeros(n)
    for k in range(1, 15):
        if k * f > 9000: break
        x += (1.0 / k) * (1.0 if k % 2 else .42) * np.sin(k * ph)
    x = x + .9 * bp(x, 800, 1500) + .45 * bp(x, 2100, 3100); x = lp(x, 4800)
    x += br * bp(rng.standard_normal(n), 1400, 4200) * (.6 + .4 * np.sin(2 * np.pi * .7 * t))
    return (x * env_ar(n, att, rel, sus) * .22).astype(np.float32)
def bow(rng, f, dur, att=1.4, rel=1.8, bright=700):
    sus = int(dur * SR); n = sus + int(rel * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for c in (-3, 3):
        ph = 2 * np.pi * np.cumsum(f * 2 ** (c / 1200) * (1 + .0016 * np.sin(2 * np.pi * 4.7 * t))) / SR + rng.uniform(0, 6)
        for k in range(1, 18): x += (1.0 / k) * np.sin(k * ph)
    x = lp(x, bright, 2); x += .5 * np.sin(2 * np.pi * f * t) * 0 + .25 * np.sin(2 * np.pi * f * t)
    return (x * env_ar(n, att, rel, sus) * .12).astype(np.float32)
def dum(rng, v=1.0):
    n = int(.5 * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(78 + 70 * np.exp(-t / .045)) / SR
    x = np.sin(ph) * np.exp(-t / .16) + .35 * np.sin(2 * ph) * np.exp(-t / .07) + lp(rng.standard_normal(n), 700, 2) * np.exp(-t / .03) * .5
    return (x * v * .75).astype(np.float32)
def tak(rng, v=1.0):
    n = int(.25 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 5200) * np.exp(-t / .028) * 1.2 + np.sin(2 * np.pi * 360 * t) * np.exp(-t / .05) * .35
    return (x * v * .5).astype(np.float32)
def zil(rng, v=1.0):
    n = int(.5 * SR); t = np.arange(n) / SR; x = hp(rng.standard_normal(n), 6500, 2) * np.exp(-t / .11)
    for f in (7300, 8900, 10100): x += .25 * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / .22)
    return (x * v * .16).astype(np.float32)
def tom(rng, v=1.0, f0=62):
    """NEW (Ep82): a big low tom / taiko-like hit: a fast pitch drop onto f0 Hz, a long round body, a short skin slap.  For judgement, anger, the broken tablets."""
    n = int(1.5 * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f0 + 58 * np.exp(-t / .055)) / SR
    x = np.sin(ph) * np.exp(-t / .36) + .42 * np.sin(2 * ph + .5) * np.exp(-t / .13) + .22 * np.sin(3.3 * ph) * np.exp(-t / .05)
    x += lp(rng.standard_normal(n), 900, 2) * np.exp(-t / .022) * .6
    return (x * v * .46).astype(np.float32)
def anvil(rng, f, v=1.0, ring=1.0):
    """NEW (Ep87): a struck metal bar / small anvil: free-bar partials 1 : 2.76 : 5.40 : 8.93, each with its own decay, and a short bright tick on the strike.  For hands at work: the craftsman's blow."""
    n = int(2.0 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for r, g, tau in ((1.0, 1.0, 1.0), (2.756, .55, .5), (5.404, .3, .25), (8.933, .14, .12)):
        ff = f * r
        if ff > 14000: continue
        x += g * np.sin(2 * np.pi * ff * t + rng.uniform(0, 6)) * np.exp(-t / (tau * ring))
    x += bp(rng.standard_normal(n), 2500, 7000) * np.exp(-t / .012) * .5
    x *= np.minimum(1, t / .001)
    return (x * v * .3).astype(np.float32)
def bowl(rng, f, v=1.0, ring=1.0):
    """NEW (Ep88): a struck bronze bowl / basin: inharmonic partials 1 : 2.71 : 5.15 : 8.4, each a close pair that beats slowly (the wavering shimmer of a bowl or a mirror's light), a long warm ring and a soft mallet knock.  For the bronze basin and for water."""
    n = int(5.0 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for r, g, tau, beat in ((1.0, 1.0, 2.6, .6), (2.71, .55, 1.5, .9), (5.15, .26, .8, 1.3), (8.4, .1, .4, 1.8)):
        ff = f * r
        if ff > 12000: continue
        for b in (-beat / 2, beat / 2): x += .5 * g * np.sin(2 * np.pi * (ff + b) * t + rng.uniform(0, 6)) * np.exp(-t / (tau * ring))
    x += bp(rng.standard_normal(n), 400, 2400) * np.exp(-t / .02) * .35
    x *= np.minimum(1, t / .003)
    return (x * v * .3).astype(np.float32)
def bell(rng, f, v=1.0, ring=1.0):
    """NEW (Ep89): a small golden bell (the bells on the hem of the robe): a tuned hand-bell's partials 1 : 1.2 (the minor-third 'tierce') : 1.5 : 2.0 : 2.62, short bright decays, a tiny clapper tick.  For small bright things that chime when they move."""
    n = int(2.2 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for r, g, tau in ((1.0, 1.0, .95), (1.2, .42, .7), (1.5, .36, .55), (2.0, .5, .45), (2.62, .16, .22)):
        ff = f * r
        if ff > 14000: continue
        x += g * np.sin(2 * np.pi * ff * t + rng.uniform(0, 6)) * np.exp(-t / (tau * ring))
    x += bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / .006) * .3
    x *= np.minimum(1, t / .0008)
    return (x * v * .26).astype(np.float32)
def glass(rng, f, dur, att=2.2, rel=2.6):
    sus = int(dur * SR); n = sus + int(rel * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for c, g in ((-5, 1), (0, 1), (6, .9)):
        ff = f * 2 ** (c / 1200); x += g * (np.sin(2 * np.pi * ff * t + rng.uniform(0, 6)) + .28 * np.sin(4 * np.pi * ff * t) + .08 * np.sin(6 * np.pi * ff * t))
    x *= (.8 + .2 * np.sin(2 * np.pi * .13 * t + rng.uniform(0, 6)))
    return (x * env_ar(n, att, rel, sus) * .075).astype(np.float32)

def choir(rng, f, dur, att=1.6, rel=2.2, vowel='a'):
    """NEW (Ep90): a small choir, four detuned voices on one vowel (formant-weighted harmonics, a slow shared vibrato, a little breath).  Used for the glory."""
    FM = {'a': ((730, 90, 1.0), (1090, 110, .55), (2440, 160, .25)), 'o': ((570, 80, 1.0), (840, 100, .45), (2410, 160, .15)), 'u': ((300, 60, 1.0), (870, 100, .25), (2240, 140, .1))}[vowel]
    sus = int(dur * SR); n = sus + int(rel * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for c, g in ((-9, .8), (-3, 1.0), (4, 1.0), (10, .7)):
        ff = f * 2 ** (c / 1200); vr = .0035 * np.clip((t - .3) / 1.0, 0, 1) * np.sin(2 * np.pi * (5.0 + .07 * c) * t + rng.uniform(0, 6))
        ph = 2 * np.pi * np.cumsum(ff * (1 + vr)) / SR + rng.uniform(0, 6)
        for k in range(1, 40):
            fk = k * ff
            if fk > 6000: break
            a = sum(A * np.exp(-((fk - F) / B) ** 2) for F, B, A in FM) + .035
            x += g * a / k ** .6 * np.sin(k * ph)
    x += .03 * bp(rng.standard_normal(n), 700, 2600) * (.6 + .4 * np.sin(2 * np.pi * .5 * t))
    return (x * env_ar(n, att, rel, sus) * .05).astype(np.float32)

def flute(rng, f, dur, att=.14, rel=.5, vib=.0042, vdel=.35, breath=.05):
    """NEW (Ep91): a breathy wooden flute (ney-like): a nearly pure tone with a soft second and third harmonic, a slow vibrato that arrives after a moment, and a band of breath noise that swells with the note.  Used for the call, the unblemished note and the doves."""
    sus = int(dur * SR); n = sus + int(rel * SR); t = np.arange(n) / SR
    vr = vib * np.clip((t - vdel) / .5, 0, 1) * np.sin(2 * np.pi * 5.3 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * (1 + vr)) / SR + rng.uniform(0, 6)
    x = np.sin(ph) + .30 * np.sin(2 * ph) + .10 * np.sin(3 * ph) + .03 * np.sin(4 * ph)
    e = env_ar(n, att, rel, sus)
    x = x + breath * 4.0 * bp(rng.standard_normal(n), 900, 4200) * (.45 + .55 * e)
    return (lp(x, 5200) * e * .2).astype(np.float32)

def rattle(rng, v=1.0, kind='tick'):
    """NEW (Ep92): a gourd rattle of dry grain (the grain offering: sifting flour, the quern, salt falling).  kind 'tick' = one short dry shake (two tiny bursts), 'pour' = grain falling:
    sparse clicks that thin out over ~1.2 s, band-limited to 2.5-9 kHz.  Quiet by design; it keeps the pulse of the quern without a drum."""
    if kind == 'pour':
        n = int(1.4 * SR); t = np.arange(n) / SR; dens = .020 * np.exp(-t / .55) * np.clip(t / .06, 0, 1)
        x = (rng.random(n) < dens) * rng.standard_normal(n); x = bp(x, 2500, 9000) * 3.2
        e = np.clip(t / .05, 0, 1) * np.exp(-t / .75); return (x * e * v * .30).astype(np.float32)
    n = int(.22 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 3200, 9500) * np.exp(-t / .03); k = int(.038 * SR); x[k:] += .55 * bp(rng.standard_normal(n - k), 2600, 8500) * np.exp(-t[:n - k] / .028)
    return (x * v * .42).astype(np.float32)

def clap(rng, v=1.0):
    """NEW (Ep93): a hand clap (the shared meal: families clapping the table-song).  Two layers a hair apart (a flam of two hands), band-limited to 0.9-4.2 kHz, plus the low 'cupped hand' resonance near 430 Hz; very short.  Quiet by design: it keeps the dance without a drum."""
    n = int(.30 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 4200) * np.exp(-t / .026)
    k = int(.010 * SR); x[k:] += .7 * bp(rng.standard_normal(n - k), 1300, 4600) * np.exp(-t[:n - k] / .020)
    x += .30 * np.sin(2 * np.pi * (410 + rng.uniform(-25, 25)) * t) * np.exp(-t / .018)
    x *= np.minimum(1, t / .0006)
    return (x * v * .34).astype(np.float32)

# ---------------------------------------------------------------- the score: a grid, buses and the renderer
class Score:
    """A score on a bar grid.  bar = seconds per bar, div = subdivisions per bar (6 for 6/8, 4 for 4/4 in sixteenths ...), T = length in seconds.
    cfg maps bus -> (reverb seconds, reverb seed, wet, gain).  The helpers (oud, harp, rd, bass, pad, D, K, Z) add notes to their bus."""
    BUSES = ('oud', 'reed', 'bass', 'daf', 'pad', 'harp')
    def __init__(self, seed, out, T=90.0, bar=1.5, div=6, cfg=None):
        self.rng = np.random.default_rng(seed); self.out = out; os.makedirs(out, exist_ok=True)
        self.T = T; self.BAR = bar; self.div = div; self.E = bar / div
        self.B = {k: Bus(T + 3) for k in self.BUSES}
        self.cfg = cfg or {'oud': (1.6, 11, .12, 2.2), 'reed': (3.0, 12, .34, .62), 'bass': (1.0, 13, .0, 1.0), 'daf': (1.1, 14, .10, 1.5), 'pad': (4.0, 15, .5, .36), 'harp': (3.0, 16, .35, 2.0)}
    def tm(self, bar, e=0): return bar * self.BAR + e * self.E
    @staticmethod
    def midi(n): return mf(n)
    def oud(self, t, m, d=1.2, v=.8, pan=-.25): self.B['oud'].add(ks(self.rng, self.midi(m), d, .9935, .45, v), t, 1.0, pan=pan)
    def harp(self, t, m, d=3.0, v=.7, pan=.2): self.B['harp'].add(ks(self.rng, self.midi(m), d, .9985, .85, v), t, 1.0, pan=pan)
    def rd(self, t, m, d, g=1.0, att=.22, pan=.05, **kw): self.B['reed'].add(reed(self.rng, self.midi(m), d, att=att, **kw), t, g, pan=pan)
    def bass(self, t0, t1, m, g=1.0, att=1.4): self.B['bass'].add(bow(self.rng, self.midi(m), t1 - t0, att=att), t0, g)
    def pad(self, t0, t1, ms, g=1.0): [self.B['pad'].add(glass(self.rng, self.midi(m), t1 - t0), t0, g * (1 - .05 * k), pan=-.4 + .27 * k) for k, m in enumerate(ms)]
    def D(self, t, v=1.0): self.B['daf'].add(dum(self.rng, v), t, 1.0, pan=-.05)
    def K(self, t, v=1.0): self.B['daf'].add(tak(self.rng, v), t, 1.0, pan=.1)
    def Z(self, t, v=1.0): self.B['daf'].add(zil(self.rng, v), t, 1.0, pan=.3)
    def A(self, t, m, v=1.0, ring=1.0, pan=0.0): self.B['daf'].add(anvil(self.rng, self.midi(m), v, ring), t, 1.0, pan=pan)   # NEW (Ep87): the anvil / struck metal bar, on the drum bus
    def W(self, t, m, v=1.0, ring=1.0, pan=0.0): self.B['harp'].add(bowl(self.rng, self.midi(m), v, ring), t, 1.0, pan=pan)   # NEW (Ep88): the bronze bowl / basin, on the harp bus (its long reverb)
    def BL(self, t, m, v=1.0, ring=1.0, pan=0.0): self.B['harp'].add(bell(self.rng, self.midi(m), v, ring), t, 1.0, pan=pan)   # NEW (Ep89): the small golden bell, on the harp bus
    def CH(self, t0, t1, ms, g=1.0, vowel='a', att=1.6, rel=2.2): [self.B['pad'].add(choir(self.rng, self.midi(m), t1 - t0, att, rel, vowel), t0, g * (1 - .04 * k), pan=-.45 + .3 * k) for k, m in enumerate(ms)]   # NEW (Ep90): the choir, on the pad bus
    def FL(self, t, m, d, g=1.0, att=.14, pan=.1, **kw): self.B['reed'].add(flute(self.rng, self.midi(m), d, att=att, **kw), t, g, pan=pan)   # NEW (Ep91): the breathy flute, on the reed bus
    def RT(self, t, v=1.0, kind='tick', pan=.15): self.B['daf'].add(rattle(self.rng, v, kind), t, 1.0, pan=pan)   # NEW (Ep92): the grain rattle, on the drum bus
    def CP(self, t, v=1.0, pan=.1): self.B['daf'].add(clap(self.rng, v), t, 1.0, pan=pan)   # NEW (Ep93): the hand clap, on the drum bus
    def TM(self, t, v=1.0, f0=62): self.B['daf'].add(tom(self.rng, v, f0), t, 1.0, pan=-.05)   # NEW (Ep82): the low tom
    def phrase(self, items, g):
        for t, m, d in items: self.rd(t, m, d, g)
    def render(self, sections=((0, 5), (5, 15), (15, 30), (30, 45), (45, 58), (58, 60), (60, 85), (85, 90)), write_stems=True):
        N = int(self.T * SR); mix = np.zeros((N, 2), np.float32); stems = {}
        for k, bus in self.B.items():
            rt, sd, wet, g = self.cfg[k]; L, R = bus.L[:N], bus.R[:N]
            if wet > 0:
                wl, wr = reverb(L, R, make_ir(rt, sd), 1.0); L = L + wl[:N] * wet * 2.4; R = R + wr[:N] * wet * 2.4
            s = np.stack([L, R], 1) * g; stems[k] = s; mix += s
            print(k, 'rms %.4f peak %.3f' % (np.sqrt(np.mean(s ** 2)), np.abs(s).max()))
        pk = max(np.abs(mix).max(), 1e-9); mix *= 1.0 / (pk / .9)
        sf.write(self.out + 'music.wav', mix.astype(np.float32), SR)
        if write_stems:
            for k, s in stems.items(): sf.write(self.out + f'stem_{k}.wav', (s / max(np.abs(mix).max(), 1e-9)).astype(np.float32), SR)
        print('music rms %.4f peak %.3f' % (np.sqrt(np.mean(mix ** 2)), np.abs(mix).max()))
        db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
        print('section   ' + ' '.join('%6s' % k for k in list(stems) + ['MIX']))
        for a, b in sections:
            if a >= self.T: continue
            i, j = int(a * SR), int(min(b, self.T) * SR); print('%3d-%3d  ' % (a, b) + ' '.join('%6.1f' % db(stems[k][i:j] / pk * .9) for k in stems) + ' %6.1f' % db(mix[i:j]))
        return mix
