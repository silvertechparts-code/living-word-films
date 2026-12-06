"""Episode 79 ambience + sound effects (original, synthesised). Events follow the film's own timings (g11/src/world79.js, main79.js, reflect79.js).
Outputs: out79/amb.wav, out79/sfx.wav
"""
import sys, re, json, numpy as np, scipy.signal as ss, soundfile as sf
sys.path.insert(0, '/home/claude/music')
from lib3_sfx import *     # helpers, buses AMB / SFX, r_, S, SR ...

def night_bed(t0, t1, level, fade=1.6):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); ch = []
    for c in range(2):
        y = lp(nz(n), 120, 3) * 1.4 + bp(nz(n), 2500, 6000, 1) * .012 + np.sin(2 * np.pi * 118 * t) * .01
        ch.append((y * env * level).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)

def sfx_hiss(d):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = bp(nz(n), 3500, 9500, 2) * (.55 + .45 * np.sin(2 * np.pi * 7.5 * t + 1.0)) ** 1.6 * np.sin(np.pi * np.clip(u * 1.05, 0, 1)) ** 1.2
    low = bp(nz(n), 300, 1400, 2) * .1 * np.sin(np.pi * u); rat = np.zeros(n)
    for _ in range(int(d * 9)):
        i = int(r_.uniform(0, d - .06) * SR); m = int(.02 * SR); rat[i:i + m] += hp(nz(m), 1500, 1) * np.exp(-np.arange(m) / SR / .006) * r_.uniform(.1, .35)
    return ((x * .5 + low + rat * .35) * .6).astype(np.float32)
def sfx_crunch():
    n = int(.5 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, t0 in enumerate((0, .045, .095)):
        i = int(t0 * SR); m = int(.09 * SR); tt = np.arange(m) / SR; y[i:i + m] += bp(nz(m), 900, 5200, 2) * np.exp(-tt / .02) * (.9 - .22 * k)
    y += np.sin(2 * np.pi * 95 * t) * np.exp(-t / .07) * .5
    return (y * .6).astype(np.float32)
def sfx_shatter():
    n = int(3.2 * SR); y = np.zeros(n); t = np.arange(n) / SR
    for _ in range(46):
        t0 = r_.exponential(.28); t0 = min(t0, 1.6); i = int(t0 * SR); m = n - i; tt = np.arange(m) / SR; f = r_.uniform(1700, 7200)
        y[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / r_.uniform(.12, .55)) * r_.uniform(.06, .22)
    y += hp(nz(n), 3000, 2) * np.exp(-t / .22) * .5 + lp(nz(n), 300, 2) * np.exp(-t / .12) * 1.2
    return (y * .55).astype(np.float32)
def sfx_heartbeat(d):
    n = int(d * SR); y = np.zeros(n + int(.6 * SR)); t = 0.0; k = 0
    while t < d - .6:
        for dt, f, a in ((0, 62, 1.0), (.23, 52, .7)):
            i = int((t + dt) * SR); m = int(.4 * SR); tt = np.arange(m) / SR
            y[i:i + m] += np.sin(2 * np.pi * f * tt * (1 + .25 * np.exp(-tt / .05))) * np.exp(-tt / .09) * a * (n - i > m)
        t += 1.2 - .0 * k; k += 1
    y = y[:n]; env = np.clip(np.minimum(np.arange(n) / SR / 1.2, (d - np.arange(n) / SR) / 1.5), 0, 1)
    return (y * env * .55).astype(np.float32)
def sfx_snap():
    n = int(2.2 * SR); t = np.arange(n) / SR
    y = bp(nz(n), 700, 4200, 2) * np.exp(-t / .012) * 1.1 + np.sin(2 * np.pi * 210 * t) * np.exp(-t / .06) * .6 + np.sin(2 * np.pi * 95 * t) * np.exp(-t / .2) * .6
    tw = np.sin(2 * np.pi * (180 + 40 * np.exp(-t / .2)) * t) * np.exp(-t / .5) * .22 * (t > .02)
    return ((y + tw) * .6).astype(np.float32)
def sfx_planks(d):
    n = int((d + .3) * SR); y = np.zeros(n); t = .0; gap = .06
    while t < d:
        i = int(t * SR); m = int(.18 * SR); tt = np.arange(m) / SR; a = r_.uniform(.3, 1) * (1 - t / (d * 1.1))
        y[i:i + m] += (np.sin(2 * np.pi * r_.uniform(140, 330) * tt) * np.exp(-tt / .04) * .7 + bp(nz(m), 400, 2200, 1) * np.exp(-tt / .012) * .6) * a
        gap *= 1.17; t += gap + r_.uniform(0, .05)
    return (y * .55).astype(np.float32)
def sfx_clack(k=0):
    m = int(.2 * SR); tt = np.arange(m) / SR; f = 250 + 25 * k
    return ((np.sin(2 * np.pi * f * tt) * np.exp(-tt / .035) * .7 + bp(nz(m), 700, 2800, 1) * np.exp(-tt / .01) * .55) * .6).astype(np.float32)


# ---- Episode 8 sound palette: rain, sea, thunder, timber, door, animals
def lvl_env(n, keys):
    t = np.arange(n) / SR; ks = np.array(keys, float); return np.interp(t, ks[:, 0], ks[:, 1]).astype(np.float32)
def rain_bed(t0, t1, keys, fade=1.5):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        hiss = bp(nz(n), 1800, 9500, 2) * (.8 + .2 * smooth_noise(n, 2.5)) * .5 + bp(nz(n), 500, 2200, 2) * .22 + lp(nz(n), 300, 2) * .1
        y = hiss.astype(np.float32)
        for _ in range(int((t1 - t0) * 70)):
            i = int(r_.uniform(0, t1 - t0 - .05) * SR); m = int(r_.uniform(.004, .014) * SR); tt = np.arange(m) / SR
            y[i:i + m] += (hp(nz(m), 2500, 1) * np.exp(-tt / .003) * r_.uniform(.1, .5)).astype(np.float32) * .35
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sea_bed(t0, t1, keys, fade=2.0):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        sw = np.clip(.5 + .5 * smooth_noise(n, .22), 0, 1.3) ** 1.5
        y = lp(nz(n), 420, 2) * 1.5 * sw + bp(nz(n), 400, 1800, 2) * .22 * sw + lp(nz(n), 90, 3) * 1.0
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def room_bed(t0, t1, level, fade=1.0):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); ch = []
    for c in range(2):
        y = lp(nz(n), 160, 3) * 1.5 + np.sin(2 * np.pi * 58 * t) * .05 + bp(nz(n), 600, 1400, 1) * .012
        ch.append((y * env * level).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sfx_thunder(d):
    n = int(d * SR); t = np.arange(n) / SR; crack = hp(nz(n), 1200, 2) * np.exp(-t / .06) * .35
    roll = lp(nz(n), 150, 3) * 2.4 * (np.exp(-t / (d * .38)) * (.6 + .4 * np.sin(2 * np.pi * (1.1 + 1.3 * t / d) * t) ** 2)) + lp(nz(n), 55, 3) * 3 * np.exp(-t / (d * .5))
    return ((crack + roll) * np.minimum(1, t / .05) * .55).astype(np.float32)
def sfx_creak(d):
    n = int(d * SR); t = np.arange(n) / SR; f = 95 + 70 * smooth_noise(n, .8) * .5 + 40 * np.sin(2 * np.pi * .35 * t); ph = 2 * np.pi * np.cumsum(f) / SR
    saw = (np.sin(ph) + .55 * np.sin(2 * ph) + .35 * np.sin(3 * ph) + .2 * np.sin(5 * ph)) * (.55 + .45 * np.clip(smooth_noise(n, 6), -1, 1))
    x = bp(saw, 140, 1100, 2) * .5 + bp(nz(n), 300, 1600, 2) * .08 * (.5 + .5 * smooth_noise(n, 9) ** 2)
    env = np.minimum(1, t / .6) * np.clip((d - t) / .9, 0, 1); return (x * env * .6).astype(np.float32)
def sfx_door():
    n = int(2.6 * SR); t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * (68 - 18 * (1 - np.exp(-t / .12))) * t) * np.exp(-t / .38) * 1.0 + np.sin(2 * np.pi * 40 * t) * np.exp(-t / .6) * .7
    wood = bp(nz(n), 160, 1100, 2) * np.exp(-t / .07) * .8 + bp(nz(n), 1200, 3800, 2) * np.exp(-t / .02) * .35
    lat = np.zeros(n); i = int(.22 * SR); m = int(.12 * SR); tt = np.arange(m) / SR; lat[i:i + m] = (np.sin(2 * np.pi * 420 * tt) * np.exp(-tt / .025) * .3 + bp(nz(m), 1500, 5000, 1) * np.exp(-tt / .008) * .4)
    rev = lp(nz(n), 240, 2) * np.exp(-t / .9) * .4
    return ((thud + wood + lat + rev) * .6).astype(np.float32)
def sfx_burst(d):
    n = int(d * SR); t = np.arange(n) / SR; rush = bp(nz(n), 500, 6500, 2) * np.minimum(1, t / .25) * np.exp(-t / (d * .5)) * .9 + lp(nz(n), 180, 2) * 1.6 * np.minimum(1, t / .2) * np.exp(-t / (d * .6))
    for _ in range(int(d * 26)):
        i = int(r_.uniform(0, d - .2) * SR); m = int(r_.uniform(.03, .09) * SR); tt = np.arange(m) / SR; f = r_.uniform(300, 1500) * (1 + 3 * tt / (m / SR))
        rush[i:i + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .02) * r_.uniform(.03, .1)
    return (rush * .5).astype(np.float32)
def hoof(k=0):
    m = int(.18 * SR); tt = np.arange(m) / SR; f = 150 + 18 * (k % 5)
    return ((np.sin(2 * np.pi * f * tt) * np.exp(-tt / .03) * .7 + bp(nz(m), 500, 2600, 1) * np.exp(-tt / .008) * .5) * .5).astype(np.float32)
def formant_voice(f0, d, forms, vib=0.0, drop=0.0, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 * (1 - drop * t / d) * (1 + .05 * np.sin(2 * np.pi * vib * t)) if vib else f0 * (1 - drop * t / d)
    src = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in range(1, 14)); y = sum(bp(src, a, b, 2) for a, b in forms) * np.sin(np.pi * t / d) ** .7
    return (y * g * .22).astype(np.float32)
def sfx_bleat(): return formant_voice(380, .62, [(600, 900), (1100, 1600)], vib=28, drop=.12)
def sfx_moo(): return formant_voice(112, 1.5, [(300, 520), (700, 1000)], vib=5, drop=.2, g=1.0)


# ---- Episode 8 additions
def sfx_flutter(d, rate=9.0, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n); k = 0; tt_ = 0.0
    while tt_ < d - .05:
        i = int(tt_ * SR); m = int(.05 * SR); u = np.arange(m) / SR
        y[i:i + m] += bp(nz(m), 900, 3800, 2) * np.exp(-u / .014) * (.5 + .5 * np.sin(np.pi * tt_ / d)) * r_.uniform(.5, 1.0) + np.sin(2 * np.pi * 220 * u) * np.exp(-u / .02) * .12
        tt_ += 1 / rate * (1 + .12 * r_.standard_normal())
    env = np.minimum(1, t / .25) * np.clip((d - t) / .35, 0, 1)
    return (y * env * g * .45).astype(np.float32)
def sfx_caw():
    a = formant_voice(300, .46, [(550, 950), (1300, 2100)], vib=0, drop=.35, g=2.4)
    return a
def sfx_coo():
    return formant_voice(430, .7, [(500, 800), (1500, 2100)], vib=6, drop=-.1, g=1.4)
def sfx_thump(f=70, d=1.2, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * f * (1 + .3 * np.exp(-t / .04)) * t) * np.exp(-t / .22) + bp(nz(n), 150, 900, 2) * np.exp(-t / .03) * .5) * g * .7).astype(np.float32)
def sfx_stone():
    n = int(1.0 * SR); t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * 95 * t) * np.exp(-t / .16) * .8 + bp(nz(n), 400, 3000, 2) * np.exp(-t / .02) * .7 + np.sin(2 * np.pi * 420 * t) * np.exp(-t / .03) * .25) * .55).astype(np.float32)

def murmur_bed(t0, t1, level, fade=2.0):
    """a table of people talking quietly: band-limited noise with slow syllable-like modulation (no words)"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); ch = []
    for c in range(2):
        v = bp(nz(n), 180, 2600, 2) * np.clip(.45 + .55 * smooth_noise(n, 3.2), 0, 1.6) ** 1.4 + bp(nz(n), 300, 1100, 2) * np.clip(.4 + .6 * smooth_noise(n, 5.0), 0, 1.6) ** 1.6 * .8
        ch.append((v * env * level * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sfx_clink(k=0):
    m = int(.5 * SR); tt = np.arange(m) / SR; f = 2300 + 260 * (k % 4)
    return ((np.sin(2 * np.pi * f * tt) * np.exp(-tt / .12) * .5 + np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / .05) * .25) * .5).astype(np.float32)
def thread_sfx(t0, g=.3, pan=0.0, d=1.4):
    SFX.add(S.whoosh(d, 500, 3800, .6, .4), t0, g, pan); SFX.add(sparkle(1.0, int(t0 * 10) % 97 + 3), t0 + .1, g * .8, pan)

def cicada_bed(t0, t1, keys, fade=2.0):
    """noon heat: a shimmering, pulsed high band (no tune), level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        pulse = np.clip(.5 + .5 * np.sin(2 * np.pi * (36 + 3 * smooth_noise(n, .4)) * t + c), 0, 1) ** 1.5 * np.clip(.6 + .4 * smooth_noise(n, .5), 0, 1.4)
        y = bp(nz(n), 4200, 7600, 2) * pulse * .6 + bp(nz(n), 2600, 4000, 1) * .05
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def cricket_bed(t0, t1, keys, fade=2.5):
    """evening: soft pulsed chirps around 3.6 kHz, irregular, level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = np.zeros(n)
        for f0, r0 in ((3500, 5.1), (3900, 4.3), (3200, 6.2)):
            gate = np.clip(np.sin(2 * np.pi * (.55 + .12 * r_.random()) * t + r_.random() * 6) * 3, 0, 1)
            y += np.sin(2 * np.pi * f0 * t + 2 * np.sin(2 * np.pi * r0 * t)) * (.5 + .5 * np.sin(2 * np.pi * r0 * 2.0 * t)) ** 2 * gate * .12
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)


def fire_bed(t0, t1, keys, fade=1.2):
    """a big fire: low roar, wide hiss and hard crackles, level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = lp(nz(n), 160, 3) * 2.2 * (.7 + .3 * smooth_noise(n, .5)) + bp(nz(n), 400, 3200, 2) * .26 * np.clip(.6 + .4 * smooth_noise(n, 1.4), 0, 1.5) + bp(nz(n), 3000, 9000, 1) * .04
        for _ in range(int((t1 - t0) * 34)):
            i = int(r_.uniform(0, t1 - t0 - .05) * SR); m = int(r_.uniform(.004, .03) * SR)
            y[i:i + m] += hp(nz(m), 1500, 1) * np.exp(-np.arange(m) / SR / r_.uniform(.003, .01)) * r_.uniform(.15, .8) * .4
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def crowd_shout(t0, t1, level, seed=0):
    """an angry crowd: men's voices (no words) rising and falling, a low murmur under them"""
    rr = np.random.default_rng(seed + 5); n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / 1.2, (t1 - t0 - t) / 1.2), 0, 1); ch = []
    for c in range(2):
        v = bp(nz(n), 160, 2400, 2) * np.clip(.4 + .6 * smooth_noise(n, 4.0), 0, 1.6) ** 1.5 * .8
        ch.append((v * env * level * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
    for _ in range(int((t1 - t0) * 1.6)):
        d = rr.uniform(.45, .95); f0 = rr.uniform(105, 165)
        AMB.add(formant_voice(f0, d, [(500, 900), (1000, 1600)], vib=5, drop=rr.uniform(.05, .3), g=rr.uniform(.8, 1.6)), t0 + rr.uniform(0, t1 - t0 - d), level * .5, pan=rr.uniform(-.7, .7))


def sfx_roll(d):
    """a heavy stone rolled over dry ground: a low rumble with a slow grinding pulse, then a soft settling thud"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    env = np.minimum(1, t / .25) * np.clip((d - t) / .5, 0, 1)
    rum = lp(nz(n), 140, 3) * 2.4 * (.6 + .4 * np.sin(2 * np.pi * 1.7 * t) ** 2) + lp(nz(n), 60, 3) * 1.6
    gr = bp(nz(n), 300, 1800, 2) * .3 * (.5 + .5 * np.sin(2 * np.pi * 3.4 * t + 1.0)) ** 2
    y = (rum + gr) * env
    i = int((d - .35) * SR); m = n - i; tt = np.arange(m) / SR
    y[i:] += np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / .12) * .9 + bp(nz(m), 200, 1400, 2) * np.exp(-tt / .03) * .5
    return (y * .5).astype(np.float32)
def sfx_cloth(d=.9):
    n = int(d * SR); t = np.arange(n) / SR
    return (bp(nz(n), 400, 3200, 2) * np.sin(np.pi * t / d) ** 1.6 * .22).astype(np.float32)


def sfx_pour(d=1.6):
    """water poured from a jar: a bright, bubbling stream that thins out at the end"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    env = np.minimum(1, t / .12) * np.clip((d - t) / .5, 0, 1)
    y = bp(nz(n), 900, 5200, 2) * (.55 + .45 * smooth_noise(n, 9.0)) * .5 + bp(nz(n), 300, 1200, 2) * .18 * (.5 + .5 * np.sin(2 * np.pi * 7 * t))
    for _ in range(int(d * 26)):
        i = int(r_.uniform(0, d - .08) * SR); m = int(.05 * SR); tt = np.arange(m) / SR; f = r_.uniform(500, 1500) * (1 + 1.5 * tt / .05)
        y[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / .015) * r_.uniform(.1, .35) * (1 - .6 * u[i])
    return (y * env * .5).astype(np.float32)
def sfx_camel_grunt(): return formant_voice(88, .9, [(300, 520), (800, 1150)], vib=6, drop=.3, g=1.0)


def sfx_baby_cry(d=.55, f0=470, g=1.0):
    """a newborn's cry: a short, high, wavering formant call that falls at the end (no words)"""
    return formant_voice(f0, d, [(750, 1200), (1800, 2700)], vib=7.0, drop=.18, g=g * 1.5)
def pot_bed(t0, t1, keys, fade=1.2):
    """a pot simmering on a fire: soft bubbling pops over a low, wet murmur; level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = lp(nz(n), 260, 2) * .5 * (.6 + .4 * smooth_noise(n, 1.1)) + bp(nz(n), 500, 2200, 2) * .06
        for _ in range(int((t1 - t0) * 9)):
            i = int(r_.uniform(0, t1 - t0 - .1) * SR); m = int(.07 * SR); tt = np.arange(m) / SR; f = r_.uniform(260, 620) * (1 + 1.6 * tt / .07)
            y[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / .018) * r_.uniform(.08, .3)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sfx_spoon(k=0):
    m = int(.3 * SR); tt = np.arange(m) / SR; f = 1900 + 190 * (k % 3)
    return ((np.sin(2 * np.pi * f * tt) * np.exp(-tt / .06) * .4 + bp(nz(m), 900, 3600, 1) * np.exp(-tt / .01) * .4) * .5).astype(np.float32)


# ---- Episode 27 palette: wells, earth, spades, spring water, a quarrel, flocks
def sfx_earth(d=1.0):
    """earth tipped into a well: a dull heavy thud, a slide of grit, a few stones rattling"""
    n = int(d * SR); t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * (62 - 14 * (1 - np.exp(-t / .1))) * t) * np.exp(-t / .2) * .9 + lp(nz(n), 220, 2) * np.exp(-t / .12) * 1.2
    slide = bp(nz(n), 300, 2600, 2) * np.exp(-t / (d * .35)) * np.minimum(1, t / .03) * .45
    y = thud + slide
    for _ in range(int(d * 22)):
        i = int(r_.uniform(.03, d - .08) * SR); m = int(.05 * SR); tt = np.arange(m) / SR
        y[i:i + m] += bp(nz(m), 500, 3200, 1) * np.exp(-tt / .012) * r_.uniform(.06, .22) * np.exp(-i / SR / (d * .5))
    return (y * .55).astype(np.float32)
def sfx_spade():
    """a spade biting into dry ground, then a soft scrape and drop of earth"""
    n = int(.7 * SR); t = np.arange(n) / SR
    bite = bp(nz(n), 700, 3600, 2) * np.exp(-t / .018) * 1.0 + np.sin(2 * np.pi * 120 * t) * np.exp(-t / .05) * .55
    sc = bp(nz(n), 300, 1800, 2) * np.exp(-(t - .08).clip(0) / .12) * (t > .08) * .35
    drop = np.zeros(n); i = int(.34 * SR); m = int(.2 * SR); tt = np.arange(m) / SR; drop[i:i + m] = lp(nz(m), 400, 2) * np.exp(-tt / .06) * .5 + bp(nz(m), 400, 2200, 1) * np.exp(-tt / .02) * .3
    return ((bite + sc + drop) * .6).astype(np.float32)
def stream_bed(t0, t1, keys, fade=1.0):
    """spring water rising in a well and trickling: a bright bubbling murmur, level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = bp(nz(n), 900, 5200, 2) * (.5 + .5 * smooth_noise(n, 7.0)) * .4 + bp(nz(n), 300, 1100, 2) * .12 * (.6 + .4 * smooth_noise(n, 2.0))
        for _ in range(int((t1 - t0) * 16)):
            i = int(r_.uniform(0, t1 - t0 - .09) * SR); m = int(.05 * SR); tt = np.arange(m) / SR; f = r_.uniform(500, 1500) * (1 + 1.6 * tt / .05)
            y[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / .015) * r_.uniform(.06, .22)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def seed_patter(t0, t1, g=.04, rate=14):
    """seed scattered on dry earth: light, quick, random ticks"""
    for _ in range(int((t1 - t0) * rate)):
        t_ = r_.uniform(t0, t1 - .05); m = int(.035 * SR); tt = np.arange(m) / SR
        SFX.add((hp(nz(m), 2200, 1) * np.exp(-tt / .006) * .7 + np.sin(2 * np.pi * r_.uniform(900, 1700) * tt) * np.exp(-tt / .01) * .15).astype(np.float32), t_, g * r_.uniform(.5, 1.0), r_.uniform(-.5, .5))




# ---- Episode 28 palette: the road, a stone pillow, a stairway of light, the dawn
def light_hum(t0, t1, keys, fade=1.5):
    """a soft, wide celestial hum: three slow sines with a gentle shimmer (no melody); level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = sum(np.sin(2 * np.pi * f * t + c * .7 + k) * (.55 + .45 * np.sin(2 * np.pi * (.11 + .03 * k) * t + k)) * a for k, (f, a) in enumerate(((146.8, 1.0), (220.0, .7), (293.7, .5), (440.0, .22))))
        y = y + bp(nz(n), 2400, 5200, 1) * .018 * (.5 + .5 * np.sin(2 * np.pi * .23 * t + c))
        ch.append((y * env * lv * .3).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)



def sfx_rip(d=.55, g=1.0):
    """cloth torn: a ragged, rising shred of mid and high noise with a few sharp fibres snapping"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    env = np.minimum(1, t / .015) * np.clip((d - t) / .15, 0, 1)
    y = bp(nz(n), 700, 5200, 2) * np.clip(.5 + .5 * smooth_noise(n, 38.0), 0, 2) ** 1.4 * (.6 + .6 * u) + bp(nz(n), 250, 900, 2) * .25 * np.exp(-t / .2)
    for _ in range(int(d * 40)):
        i = int(r_.uniform(0, d - .02) * SR); m = int(.012 * SR); y[i:i + m] += hp(nz(m), 2200, 1) * np.exp(-np.arange(m) / SR / .003) * r_.uniform(.15, .5)
    return (y * env * g * .45).astype(np.float32)
def sfx_sack(d=.7, g=1.0):
    """a full grain sack set down: a soft heavy thump with a short slide of grain"""
    n = int(d * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * (68 - 12 * (1 - np.exp(-t / .09))) * t) * np.exp(-t / .16) * .8 + lp(nz(n), 260, 2) * np.exp(-t / .1) * .9 + bp(nz(n), 600, 3000, 1) * np.exp(-(t - .03).clip(0) / .12) * .22
    return (y * g * .5).astype(np.float32)


# ---- Episode 57 palette: a staff striking water, snakes, flies, the red bowls, the Egyptians' spades
def sfx_splash(d=2.2, g=1.0):
    """a staff struck on the surface of a river: a sharp slap and crack, a heavy low thump, a spray of drops, then a slow rolling wash"""
    n = int(d * SR); t = np.arange(n) / SR
    slap = bp(nz(n), 1200, 7500, 2) * np.exp(-t / .045) * 1.1 + hp(nz(n), 3000, 1) * np.exp(-t / .012) * .5
    thump = np.sin(2 * np.pi * (74 - 26 * (1 - np.exp(-t / .12))) * t) * np.exp(-t / .22) * .9 + lp(nz(n), 200, 2) * np.exp(-t / .16) * 1.1
    spray = bp(nz(n), 2500, 9000, 2) * np.minimum(1, t / .05) * np.exp(-(t - .05).clip(0) / .35) * .35
    for _ in range(int(d * 34)):
        i = int(r_.uniform(.04, d * .7) * SR); m = int(.05 * SR); tt = np.arange(m) / SR; f = r_.uniform(600, 2200) * (1 + 1.4 * tt / .05)
        spray[i:i + m] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / .012) * r_.uniform(.08, .3) * np.exp(-i / SR / (d * .45))
    wash = bp(nz(n), 300, 2400, 2) * (.5 + .5 * smooth_noise(n, 3.0)) * np.minimum(1, t / .3) * np.exp(-t / (d * .45)) * .3
    return ((slap + thump + spray + wash) * g * .5).astype(np.float32)
def sfx_slither(d=1.3, g=1.0):
    """a snake moving on stone: a dry, scaly rustle that swells and falls, with a faint hiss"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.3
    y = bp(nz(n), 1800, 6500, 2) * np.clip(.55 + .6 * smooth_noise(n, 17.0), 0, 2) * .5 + bp(nz(n), 500, 1600, 2) * .16 * (.5 + .5 * np.sin(2 * np.pi * 4.5 * t))
    for _ in range(int(d * 40)):
        i = int(r_.uniform(0, d - .02) * SR); m = int(.014 * SR); y[i:i + m] += hp(nz(m), 2500, 1) * np.exp(-np.arange(m) / SR / .004) * r_.uniform(.08, .3)
    return (y * env * g * .45).astype(np.float32)
def flies_bed(t0, t1, keys, fade=1.5):
    """flies over a dead river: many thin wavering buzzes that drift in and out; level follows keys"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = np.zeros(n)
        for _ in range(9):
            f0 = r_.uniform(150, 260); ph = np.cumsum(f0 * (1 + .06 * smooth_noise(n, r_.uniform(1.5, 4.0))) / SR) * 2 * np.pi
            amp = np.clip(.5 + 1.1 * smooth_noise(n, r_.uniform(.3, .9)), 0, 2) ** 2
            y += (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * amp * .1
        y = bp(y + bp(nz(n), 1200, 4500, 1) * .02, 120, 3200, 2)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)
def sfx_bowl_red(d=1.0, g=1.0):
    """a bowl of water going dark: a soft wet swirl and a low pulse under it"""
    n = int(d * SR); t = np.arange(n) / SR
    sw = bp(nz(n), 300, 1800, 2) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5 * (.5 + .5 * smooth_noise(n, 5.0)) * .45
    pulse = np.sin(2 * np.pi * 58 * t) * np.exp(-t / .3) * .6 + lp(nz(n), 160, 2) * np.exp(-t / .2) * .35
    return ((sw + pulse) * g * .5).astype(np.float32)

# ---- Episode 58 palette: frogs (a lone ribbit, a chorus), gnats, a staff striking dust
def sfx_ribbit(d=.5, f0=170.0, g=1.0):
    """one frog call: a pulsed, throaty buzz with a small pitch arch, band-limited like a small body"""
    n = int(d * SR); t = np.arange(n) / SR; u = np.clip(t / d, 0, 1)
    f = f0 * (1 + .22 * np.sin(np.pi * u)); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) + .6 * np.sin(2 * ph) + .45 * np.sin(3 * ph) + .3 * np.sin(4 * ph)
    am = (.55 + .45 * np.sin(2 * np.pi * (24 + 10 * r_.random()) * t)) ** 2 * np.sin(np.pi * u) ** .6
    y = bp(w * am + bp(nz(n), 600, 2400, 1) * .05 * am, 260, 2300, 2)
    return (y * g * .5).astype(np.float32)
def frog_bed(t0, t1, keys, fade=.4, rate=12.0, seed_off=0):
    """a chorus of frogs: random calls (rate per second at full level) with random pitch and pan; level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    cnt = int((t1 - t0) * rate * 1.4)
    for _ in range(cnt):
        ti = r_.uniform(0, t1 - t0 - .3); i = int(ti * SR); a = lv[min(i, n - 1)]
        if r_.random() > min(1.0, a / .05): continue
        d = r_.uniform(.18, .55); y = sfx_ribbit(d, r_.uniform(115, 270)) * a * r_.uniform(.5, 1.0); m = min(len(y), n - i)
        pan = r_.uniform(-.8, .8); L[i:i + m] += y[:m] * (1 - pan) / 2 * 1.6; R[i:i + m] += y[:m] * (1 + pan) / 2 * 1.6
    tt = np.arange(n) / SR; e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((L * e).astype(np.float32), (R * e).astype(np.float32), t0)
def buzz_bed(t0, t1, keys, fade=1.2, flo=520, fhi=1100, voices=10, amp=.08):
    """gnats: thin, high, wavering whines that drift in and out"""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; env = np.clip(np.minimum(t / fade, (t1 - t0 - t) / fade), 0, 1); lv = lvl_env(n, keys); ch = []
    for c in range(2):
        y = np.zeros(n)
        for _ in range(voices):
            f0 = r_.uniform(flo, fhi); ph = np.cumsum(f0 * (1 + .05 * smooth_noise(n, r_.uniform(1.5, 4.0))) / SR) * 2 * np.pi
            ampv = np.clip(.5 + 1.1 * smooth_noise(n, r_.uniform(.3, .9)), 0, 2) ** 2
            y += (np.sin(ph) + .3 * np.sin(2 * ph)) * ampv * amp
        y = bp(y + bp(nz(n), 2000, 6500, 1) * .01, 400, 5200, 2)
        ch.append((y * env * lv * .5).astype(np.float32))
    AMB.add_st(ch[0], ch[1], t0)

# ---- the earlier palette (kept for the shared helpers): a tambourine (jingles and skin), the sea after the crossing, marching feet, the bitter pool, the thrown wood, fresh water and the springs of Elim
def sfx_tamb(kind=0, g=1.0, seed=0):
    """a hand tambourine: kind 0 = a shake (a burst of jingles), kind 1 = a hit on the skin with the jingles ringing after it"""
    rr = np.random.default_rng(seed * 131 + kind + 17); d = .42 if kind == 0 else .5; n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for _ in range(26 if kind == 0 else 14):
        i = int(rr.uniform(0, .26 if kind == 0 else .1) * SR); m = n - i; tt = np.arange(m) / SR
        f = rr.uniform(5200, 11500); y[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / rr.uniform(.035, .085)) * rr.uniform(.12, .5)
    y += hp(nz(n), 4200, 2) * np.exp(-t / .05) * (.25 if kind == 0 else .35)
    if kind == 1:
        y += (np.sin(2 * np.pi * 205 * t * (1 + .25 * np.exp(-t / .02))) * np.exp(-t / .04) * .9 + bp(nz(n), 250, 900, 2) * np.exp(-t / .02) * .5)
    return (y * g * .22).astype(np.float32)
def tamb_pattern(t0, t1, g=.03, bpm=72.0, seed=1):
    """a steady dance: a hit on every beat, a shake on the off-beat and a double shake before the next bar"""
    beat = 60.0 / bpm; tt = t0; k = 0
    while tt < t1 - .05:
        SFX.add(sfx_tamb(1, 1.0, seed + k), tt, g * (1.15 if k % 4 == 0 else 1.0), pan=-.1 + .2 * ((k % 3) / 2))
        SFX.add(sfx_tamb(0, 1.0, seed + 50 + k), tt + beat * .5, g * .55, pan=.1)
        if k % 4 == 3: SFX.add(sfx_tamb(0, 1.0, seed + 90 + k), tt + beat * .75, g * .45, pan=-.1)
        tt += beat; k += 1
def sfx_shofar(d, f=190.0, g=1.0):
    """a ram's horn: a nasal, slightly raw blast that leans up into its note, a little air in it, a soft ragged tail"""
    n = int((d + .5) * SR); t = np.arange(n) / SR
    fr = f * (1 - .06 * np.exp(-t / .09)) * (1 + .004 * np.sin(2 * np.pi * 5.6 * t)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.zeros(n)
    for k in range(1, 16):
        if k * f > 6500: break
        y += (1.0 / k ** .8) / (1 + (k * f / 2300) ** 2) * np.sin(k * ph + .3 * k)
    y = y + bp(nz(n), 500, 3200, 2) * .05
    env = np.minimum(1, t / .06) * np.clip((d + .5 - t) / .45, 0, 1) * (.85 + .15 * np.minimum(1, t / (d * .6)))
    return (y * env * .35 * g).astype(np.float32)
# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 29). Times follow data79.py (B) / world79.js / acts79.js / main79.js / reflect79.js
TW = lambda t: float(np.interp(t, [60, 61.2, 66.4, 72.4, 80.0, 86.1, 90.8], [62.1, 63.2, 68.9, 72.9, 80.5, 85.3, 90.0]))   # shared reflection timings -> Ep79 narration (h1 63.2, h2 68.9, h3 72.9, h4 80.5)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 63.0, .04, 2.0)                                                                                                      # a light wind over the mountain and the court
bird_bed(0.0, 3.5, .10, .03, 2)                                                                                                    # a few dawn birds in the hook
bird_bed(3.0, 35.0, .10, .035, 5)                                                                                                  # the morning in the court (the light turns to dusk at 35.5)
fire_bed(23.4, 81.0, [(0, 0), (1.4, .02), (TW(78.0) - 23.4, .02), (TW(81.0) - 23.4, 0)], 1.2)                                       # the altar fire from 23.5 (kindled 23.5-24.4) through the night and the reflection
cricket_bed(38.0, 63.0, [(0, 0), (4.0, .012), (17.5, .02), (21.0, .025), (24.5, 0)], 2.0)                                           # the dusk that becomes night (dusk 35.5, night 55.5)
light_hum(46.8, 62.8, [(0, 0), (2.4, .03), (4.2, .04), (6.0, .042), (12.8, .04), (15.0, .02), (16.0, 0)], 1.2)                      # the glory over the tent (46.8 on, strongest 48.6-50.8), a cinematic interpretation
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 2.3  The LORD gave Moses the rite: a low note at "LORD" 0.46, a soft swell, cloth at 1.4
SFX.add(sfx_low(), 0.46, .03, 0); SFX.add(sfx_grow(2.4), 0.5, .035, 0); SFX.add(sfx_cloth(.9), 1.4, .012, -.1)
# 2.3 - 5.0  Aaron and his sons come into the court: footsteps (2.45 - 4.25), cloth at "Aaron" 2.74, a chime at "sons" 3.53, a swell, a chime and a sparkle at "priests" 3.95
for k_ in range(7): SFX.add(sfx_step(), 2.45 + .3 * k_, .012, -.3 + .1 * k_)
SFX.add(sfx_cloth(1.0), 2.74, .012, 0); SFX.add(sfx_chime(), 3.53, .02, -.1); SFX.add(sfx_grow(2.0), 3.4, .03, 0); SFX.add(sfx_chime(), 3.95, .03, .1); SFX.add(sparkle(1.0, 3), 4.1, .045, 0)
# 5.0 - 8.5  the washing at the entrance: cloth (5.0), a chime at "washed" 5.30, the water poured over Aaron (5.45 - 7.2, soft), a chime at "entrance" 6.45
SFX.add(sfx_cloth(.8), 5.0, .010, 0); SFX.add(sfx_chime(), 5.30, .02, -.1); SFX.add(sfx_pour(1.75), 5.5, .011, 0); SFX.add(sfx_chime(), 6.45, .018, .1)
# 8.55 - 11.2  Aaron is dressed: cloth and a chime for each garment (robe 9.05, ephod 9.55, breastpiece 10.1, turban 10.6), a swell (10.0), sparkles at the breastpiece (10.25) and the turban (10.75)
for t_, p_ in ((9.05, -.2), (9.55, -.1), (10.1, .1), (10.6, .2)): SFX.add(sfx_cloth(.8), t_ - .05, .014, p_); SFX.add(sfx_chime(), t_, .02, p_)
SFX.add(sfx_grow(2.4), 10.0, .035, 0); SFX.add(sparkle(1.0, 10), 10.25, .05, 0); SFX.add(sparkle(1.0, 11), 10.75, .05, 0)
# 11.2 - 14.2  the anointing: chimes at "anointing" 11.54 and "oil" 12.24, the oil poured slowly (12.8 - 14.2, a duller stream), a swell, a chime and a sparkle at "head" 13.44
SFX.add(sfx_chime(), 11.54, .022, 0); SFX.add(sfx_chime(), 12.24, .02, 0); SFX.add(lp(sfx_pour(1.5), 2400, 2).astype(np.float32), 12.8, .008, 0)
SFX.add(sfx_grow(2.4), 12.6, .035, 0); SFX.add(sfx_chime(), 13.44, .03, 0); SFX.add(sparkle(1.0, 13), 13.6, .05, 0)
# 14.2 - 17.05  Aaron joins his sons in the row (steps 14.7 - 15.75), a chime at "sons" 15.53, cloth for the tunic (16.5), a chime at "tunics" 16.70
for t_ in (14.7, 15.05, 15.4, 15.75): SFX.add(sfx_step(), t_, .012, .1)
SFX.add(sfx_chime(), 15.53, .02, 0); SFX.add(sfx_cloth(1.0), 16.5, .016, -.2); SFX.add(sfx_chime(), 16.70, .022, -.2)
# 17.05 - 19.3  sashes and caps: cloth and a chime for the sash (17.55), a soft thump and a chime for the cap (18.25, 18.35)
SFX.add(sfx_cloth(.8), 17.55, .014, 0); SFX.add(sfx_chime(), 17.56, .02, 0); SFX.add(sfx_thump(120, .4, .4), 18.25, .010, .2); SFX.add(sfx_chime(), 18.35, .022, .2)
# 19.3 - 23.4  the priesthood by a perpetual statute: a chime at "priesthood" 19.51, a swell, a chime at "perpetual" 21.17, a low note, a chime and a sparkle at "statute" 21.76
SFX.add(sfx_chime(), 19.51, .02, 0); SFX.add(sfx_grow(2.4), 20.4, .035, 0); SFX.add(sfx_chime(), 21.17, .022, 0)
SFX.add(sfx_low(), 21.76, .03, 0); SFX.add(sfx_chime(), 21.76, .028, 0); SFX.add(sparkle(1.0, 21), 21.9, .05, 0)
# 23.4 - 26.3  for seven days: the altar fire is kindled (swell 23.5, a soft thump 23.6), seven gold sparks (a sparkle each, 24.05 + 0.3 k), chimes at "seven" 24.0 and "made" 25.69
SFX.add(sfx_grow(1.8), 23.5, .03, 0); SFX.add(sfx_thump(60, .9, .5), 23.6, .012, 0)
for k_ in range(7): SFX.add(sparkle(1.0, 24 + k_), 24.05 + .3 * k_, .03, -.3 + .1 * k_)
SFX.add(sfx_chime(), 24.0, .022, 0); SFX.add(sfx_chime(), 25.69, .022, 0)
# 26.3 - 29.2  the priests are consecrated: a swell (26.5), a chime at "priests" 26.73, a chime and a sparkle at "consecrated" 27.32, a sparkle at 28.3
SFX.add(sfx_grow(2.4), 26.5, .04, 0); SFX.add(sfx_chime(), 26.73, .022, 0); SFX.add(sfx_chime(), 27.32, .034, 0); SFX.add(sparkle(1.0, 27), 27.5, .06, 0); SFX.add(sparkle(1.0, 28), 28.3, .04, 0)
# 29.2 - 33.9  the two lambs at the entrance of the tent: a soft bleat at "yearling" 30.65 and at "entrance" 32.65, soft hoof taps (31.2, 31.5)
SFX.add(sfx_bleat(), 30.65, .022, -.15); SFX.add(sfx_bleat(), 32.65, .016, .15); SFX.add(hoof(0), 31.2, .010, -.1); SFX.add(hoof(1), 31.5, .008, .1)
# 33.9 - 35.5  one in the morning: the lamb steps up (34.0, 34.3), a chime at "one" 34.22, a swell, a chime and a sparkle at "morning" 34.73
SFX.add(hoof(2), 34.0, .010, 0); SFX.add(hoof(3), 34.3, .008, 0); SFX.add(sfx_chime(), 34.22, .02, 0); SFX.add(sfx_grow(2.0), 34.4, .03, 0); SFX.add(sfx_chime(), 34.73, .028, 0); SFX.add(sparkle(1.0, 34), 34.85, .05, 0)
# 35.5 - 38.0  one at twilight: the second lamb steps up (35.65, 35.95), a low note and a chime at "twilight" 36.11, a soft bleat at 37.0
SFX.add(hoof(4), 35.65, .010, 0); SFX.add(hoof(0), 35.95, .008, 0); SFX.add(sfx_low(), 36.11, .022, 0); SFX.add(sfx_chime(), 36.11, .02, 0); SFX.add(sfx_bleat(), 37.0, .014, 0)
# 38.0 - 41.9  fine flour with crushed olive oil: Aaron steps to the stand (38.05, 38.35), chimes at "fine" 39.08, "flour" 39.52 and "mixed" 39.97, the oil poured (40.5 - 41.85, a duller stream), a chime at "oil" 41.24
SFX.add(sfx_step(), 38.05, .012, .1); SFX.add(sfx_step(), 38.35, .012, .1)
SFX.add(sfx_chime(), 39.08, .02, -.2); SFX.add(sfx_chime(), 39.52, .02, 0); SFX.add(sfx_chime(), 39.97, .02, .2)
SFX.add(lp(sfx_pour(1.5), 2400, 2).astype(np.float32), 40.5, .008, 0); SFX.add(sfx_chime(), 41.24, .026, 0)
# 41.9 - 44.9  a drink offering of wine: Aaron steps to the altar (41.95, 42.25), a chime at "drink" 42.29, the wine poured (42.6 - 44.1), a chime at "offering" 42.64, a chime and a sparkle at "wine" 43.27
SFX.add(sfx_step(), 41.95, .012, .1); SFX.add(sfx_step(), 42.25, .012, .1); SFX.add(sfx_chime(), 42.29, .02, -.1); SFX.add(lp(sfx_pour(1.6), 3200, 2).astype(np.float32), 42.6, .009, .1)
SFX.add(sfx_chime(), 42.64, .02, 0); SFX.add(sfx_chime(), 43.27, .03, 0); SFX.add(sparkle(1.0, 43), 43.45, .05, 0)
# 44.9 - 48.5  there, the LORD said, I will meet you: Moses and Aaron come before the entrance (steps 44.95 - 45.55), a low note at "LORD" 45.54, a swell (46.6), a chime and a sparkle at "meet" 47.06, a chime at "speak" 47.63
for k_ in range(3): SFX.add(sfx_step(), 44.95 + .3 * k_, .012, -.2 + .2 * k_)
SFX.add(sfx_low(), 45.54, .028, 0); SFX.add(sfx_grow(2.4), 46.6, .04, 0); SFX.add(sfx_chime(), 47.06, .026, 0); SFX.add(sparkle(1.0, 47), 47.4, .05, 0); SFX.add(sfx_chime(), 47.63, .02, 0)
# 48.5 - 52.0  my glory will make the place holy: a swell (48.6), a chime and a sparkle at "glory" 48.93, a low note, a chime and a sparkle at "holy" 50.30
SFX.add(sfx_grow(2.4), 48.6, .04, 0); SFX.add(sfx_chime(), 48.93, .036, 0); SFX.add(sparkle(1.0, 48), 49.05, .07, 0)
SFX.add(sfx_low(), 50.30, .034, 0); SFX.add(sfx_chime(), 50.30, .032, 0); SFX.add(sparkle(1.0, 50), 50.45, .06, 0)
# 52.0 - 55.5  I will dwell among the Israelites and be their God: chimes at "dwell" 52.57 and "Israelites" 53.40, a chime and a sparkle at "God" 54.69
SFX.add(sfx_chime(), 52.57, .02, -.2); SFX.add(sfx_chime(), 53.40, .022, .2); SFX.add(sfx_chime(), 54.69, .03, 0); SFX.add(sparkle(1.0, 54), 54.85, .05, 0)
# 55.5 - 58.5  they shall know that I brought them out of Egypt: a low note at "know" 56.22, a swell (56.8), chimes at "out" 57.41 and "Egypt" 57.74
SFX.add(sfx_low(), 56.22, .02, 0); SFX.add(sfx_grow(2.4), 56.8, .035, 0); SFX.add(sfx_chime(), 57.41, .022, 0); SFX.add(sfx_chime(), 57.74, .028, 0)
# 58.5 - 62.9  to dwell among them: a chime at "dwell" 58.74, a chime, a sparkle and a low note at "them" 59.55; the night settles over the court: a chime at 60.6 and a sparkle
SFX.add(sfx_chime(), 58.74, .03, 0); SFX.add(sfx_chime(), 59.55, .04, 0); SFX.add(sparkle(1.0, 59), 59.7, .06, 0); SFX.add(sfx_low(), 59.55, .03, 0)
SFX.add(sfx_chime(), 60.6, .03, 0); SFX.add(sparkle(1.0, 60), 60.75, .04, 0)
# the reflection (shared set, re-timed to the Ep79 narration)
SFX.add(sfx_grow(2.6), TW(62.0), .14, 0); SFX.add(sfx_chime(), TW(62.4), .2, 0)
SFX.add(sfx_chime(), TW(65.7), .14, 0); SFX.add(sparkle(1.0, 65), TW(66.0), .14, 0)
SFX.add(sfx_low(), TW(68.2), .08, 0); SFX.add(sfx_cloth(1.2), TW(69.0), .045, 0); SFX.add(sfx_chime(), TW(69.4), .18, 0); SFX.add(sparkle(1.0, 69), TW(69.7), .16, 0)
SFX.add(sfx_grow(2.4), TW(72.4), .16, 0); SFX.add(sfx_chime(), TW(73.0), .22, 0); SFX.add(sparkle(1.0, 73), TW(73.4), .2, 0)
SFX.add(sfx_riser(1.6), TW(77.2), .1, 0)
for k_ in range(8): SFX.add(sfx_step(), TW(80.8) + .5 * k_, .026, .1 + .05 * k_)
SFX.add(sfx_chime(), TW(79.4), .3, 0); SFX.add(sparkle(1.0, 79), TW(79.6), .3, 0); SFX.add(sfx_grow(2.4), TW(79.4), .16, 0)
SFX.add(sfx_chime(), TW(82.6), .24, 0); SFX.add(sparkle(1.0, 82), TW(82.8), .24, 0); SFX.add(sfx_chime(), TW(84.2), .2, 0)
# the question
SFX.add(sfx_chime(), 85.3, .5, 0)

for name, bus in (('amb', AMB), ('sfx', SFX)):
    L, R = bus.L, bus.R; p = max(np.abs(L).max(), np.abs(R).max(), 1e-6); print(name, 'peak', p)
    sf.write(f'/home/claude/music/out79/{name}.wav', (np.stack([L, R], 1) / p * .8).astype(np.float32), SR)
print('done')
