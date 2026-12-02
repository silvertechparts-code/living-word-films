"""Episode 59 ambience + sound effects (original, synthesised). Events follow the film's own timings (g11/src/world59.js, main59.js, reflect59.js).
Outputs: out59/amb.wav, out59/sfx.wav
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

# ---- Episode 59 palette: hail (a roar and many small stone-on-earth impacts), a body falling
def hail_bed(t0, t1, keys, fade=.4, rate=210.0):
    """hail on a field: a bright roar with many small hard ticks; the level follows keys (relative to the bed start)"""
    n = int((t1 - t0) * SR); lv = lvl_env(n, keys); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    for c, Y in enumerate((L, R)):
        Y += (bp(nz(n), 1100, 7500, 2) * (.7 + .3 * smooth_noise(n, 3.0)) * .22 * lv + lp(nz(n), 260, 2) * .08 * lv).astype(np.float32)
    cnt = int((t1 - t0) * rate)
    for _ in range(cnt):
        ti = r_.uniform(0, t1 - t0 - .05); i = int(ti * SR); a = float(lv[min(i, n - 1)])
        if r_.random() > min(1.0, a / .08): continue
        m = int(r_.uniform(.006, .028) * SR); tt = np.arange(m) / SR; f = r_.uniform(900, 3600)
        y = (np.sin(2 * np.pi * f * tt) * np.exp(-tt / .004) * .55 + hp(nz(m), 2400, 1) * np.exp(-tt / .0025) * .6) * a * r_.uniform(.3, 1.0) * 2.4
        pan = r_.uniform(-.9, .9); L[i:i + m] += (y * (1 - pan) / 2 * 1.4).astype(np.float32); R[i:i + m] += (y * (1 + pan) / 2 * 1.4).astype(np.float32)
    tt = np.arange(n) / SR; e = np.clip(np.minimum(tt / fade, (t1 - t0 - tt) / fade), 0, 1)
    AMB.add_st((L * e).astype(np.float32), (R * e).astype(np.float32), t0)

# ------------------------------------------------------------------ ambience and effects, scene by scene (Exodus 9). Times follow world59.js / main59.js / reflect59.js
TW = lambda t: float(np.interp(t, [60, 61.4, 66.9, 72.4, 79.0, 86.1, 90.8], [60, 61.8, 69.8, 74.0, 79.2, 85.3, 90.0]))   # shared reflection timings -> Ep59 narration (h1 61.8, h2 69.8, h3 74.0, h4 79.2)
FLS = [32.9, 33.7, 34.7, 36.0, 37.0, 41.2, 43.9, 47.5, 50.8]                                                                          # the lightning (world59.js)
# beds. NOTE: level keys of lvl_env-based beds are relative to the bed's own start.
wind_bed(0.0, 62.0, .03, 1.8)                                                                                                     # the open air
wind_bed(30.0, 58.0, .06, 2.0)                                                                                                    # the storm wind
bird_bed(3.8, 10.0, .02, .012, 5)                                                                                                  # Goshen's morning, the court
fire_bed(7.0, 10.9, [(0, 0), (.8, .03), (3.0, .03), (3.9, 0)], .6)                                                                 # the kiln
murmur_bed(10.2, 14.4, .03, .8)                                                                                                    # the people with boils
bird_bed(13.4, 19.0, .015, .01, 9)                                                                                                 # the court
murmur_bed(21.0, 28.4, .025, 1.0)                                                                                                  # the servants at work
hail_bed(32.0, 57.0, [(0, 0), (.5, .02), (1.6, .09), (6.4, .09), (7.6, .06), (23.3, .06), (24.6, 0), (25.0, 0)], .4)              # the hail: it starts as the staff comes down (32.3), group B thins after 38.4, it stops at 55.3-56.6
bird_bed(38.3, 40.4, .03, .02, 7)                                                                                                  # Goshen, spared
bird_bed(56.4, 62.0, .03, .02, 13)                                                                                                 # birds return after the hail
cricket_bed(57.0, 62.0, [(0, 0), (2.0, .012), (5.0, .016)], 1.5)                                                                    # dusk
wind_bed(60.5, 90.4, .07, 2.0)                                                                                                     # the reflection
fire_bed(61.0, 80.6, [(0, 0), (2.0, .02), (TW(78.0) - 61.0, .02), (TW(80.6) - 61.0, 0)], 1.2)                                      # the lamp-lit house in the reflection
bird_bed(66.0, 85.0, .12, .045, 11)                                                                                                # a calm evening
# 0 - 4.0  the LORD's hand on the livestock (9:3): the light grows, a chime; crows over the still field
SFX.add(sfx_grow(2.0), 0.0, .05, 0); SFX.add(sfx_chime(), 0.5, .05, 0); SFX.add(sparkle(1.0, 570), 1.0, .04, 0)
SFX.add(sfx_caw(), 1.5, .012, -.4); SFX.add(sfx_caw(), 2.7, .01, .4); SFX.add(sfx_low(), 2.5, .03, 0)
# 4.0 - 7.5  Israel's flock in Goshen (9:4-6): bleats, a low, a soft chime
SFX.add(sfx_bleat(), 4.5, .02, -.3); SFX.add(sfx_bleat(), 5.4, .018, .3); SFX.add(sfx_moo(), 5.9, .02, .1); SFX.add(sfx_bleat(), 6.6, .016, -.1); SFX.add(sfx_chime(), 5.4, .03, 0)
# 7.5 - 10.2  the kiln (9:8): cloth, a stone, Moses takes the soot (7.9-8.7), a lift and a puff as he throws it (9.0-9.25)
SFX.add(sfx_cloth(.9), 7.6, .02, 0); SFX.add(sfx_stone(), 8.0, .01, -.1); SFX.add(sfx_cloth(.9), 8.6, .02, 0)
SFX.add(sfx_riser(.7), 8.5, .04, 0); SFX.add(sfx_burst(1.0), 9.05, .05, 0); SFX.add(sfx_thump(60, 1.2, .8), 9.05, .06, 0); SFX.add(sfx_earth(.8), 9.2, .014, .1); SFX.add(sfx_low(), 9.1, .04, 0)
# 10.2 - 13.4  the boils (9:9-10): groans, cloth
SFX.add(sfx_low(), 10.5, .03, 0); SFX.add(sfx_cloth(.9), 11.0, .02, -.2); SFX.add(sfx_cloth(.9), 12.1, .02, .2); SFX.add(sfx_low(), 12.6, .03, 0)
# 13.4 - 16.3  the LORD hardened Pharaoh's heart (9:12): a heavy beat, a stone
SFX.add(sfx_low(), 13.8, .05, 0); SFX.add(sfx_thump(50, 1.8, .9), 14.0, .06, 0); SFX.add(sfx_stone(), 15.0, .012, .1); SFX.add(sfx_cloth(.9), 15.5, .02, 0)
# 16.3 - 21.0  the warning: tomorrow, hail (9:18-19): cloth, a low breath, a distant thunder under the last words
SFX.add(sfx_cloth(.9), 16.6, .02, 0); SFX.add(sfx_low(), 17.2, .03, 0); SFX.add(sfx_riser(2.0), 17.6, .03, 0); SFX.add(sfx_thunder(4.5), 19.2, .03, 0); SFX.add(sfx_cloth(.9), 19.6, .02, 0)
# 21.0 - 28.4  the servants hurry their animals in (9:20): a door opening (24.4), hooves, lows and bleats, the barn door shut (28.3)
SFX.add(sfx_creak(1.6), 24.2, .018, .2)
for k_ in range(14): SFX.add(hoof(k_), 24.7 + .22 * k_, .02, .15 + .02 * (k_ % 3))
SFX.add(sfx_moo(), 24.9, .02, .1); SFX.add(sfx_bleat(), 25.5, .016, -.1); SFX.add(sfx_moo(), 26.2, .018, .1); SFX.add(sfx_bleat(), 26.9, .016, 0)
SFX.add(sfx_door(), 28.3, .05, .15)
# 28.1 - 30.5  the others pay no heed (9:21): a bleat, a low breath, wind
SFX.add(sfx_bleat(), 29.0, .014, -.3); SFX.add(sfx_low(), 28.6, .03, 0); SFX.add(sfx_cloth(.9), 29.8, .02, 0)
# 30.5 - 32.6  the staff stretched toward heaven (9:22-23): cloth, a rising swell, the first low rumble
SFX.add(sfx_cloth(.9), 30.8, .025, 0); SFX.add(sfx_riser(1.8), 30.8, .05, 0); SFX.add(sfx_thunder(5.0), 32.1, .06, 0)
# 32.6 - 38.4  thunder with each flash (9:23-24): a crack and a long roll, the hail striking; the animals fall (36.0-37.0)
for k_, tf_ in enumerate(FLS[:5]): SFX.add(sfx_thunder(3.6 + .3 * (k_ % 3)), tf_ + .1, .16 - .01 * k_, -.3 + .15 * k_); SFX.add(sfx_burst(.5), tf_ + .02, .03, 0)
SFX.add(sfx_moo(), 36.0, .03, .1); SFX.add(sfx_bleat(), 36.2, .02, -.2); SFX.add(sfx_bleat(), 36.4, .02, .3)
for k_ in range(6): SFX.add(sfx_thump(88 + 8 * k_, .6, .5), 36.4 + .13 * k_, .03, -.4 + .16 * k_)
SFX.add(sfx_thump(70, .9, .6), 37.1, .035, .1); SFX.add(sfx_low(), 36.8, .035, 0)
# 38.4 - 40.0  Goshen was spared (9:26): a glow in the storm
SFX.add(sfx_grow(2.0), 38.4, .04, 0); SFX.add(sfx_chime(), 38.9, .04, 0); SFX.add(sparkle(1.0, 5640), 39.4, .035, 0)
SFX.add(sfx_bleat(), 39.1, .014, -.2)
# 40.0 - 53.9  Pharaoh sends for them (9:27): cloth, steps, a low breath; the thunder of the later flashes grows fainter (41.2 43.9 47.5 50.8)
for k_, tf_ in enumerate(FLS[5:]): SFX.add(sfx_thunder(3.4), tf_ + .1, .11 - .02 * k_, .3 - .2 * k_)
SFX.add(sfx_cloth(.9), 40.3, .02, 0); SFX.add(sfx_low(), 41.4, .035, 0); SFX.add(sfx_cloth(.9), 42.8, .02, 0); SFX.add(sfx_stone(), 44.0, .01, .1)
SFX.add(sfx_cloth(.9), 46.3, .02, 0); SFX.add(sfx_chime(), 47.0, .03, 0); SFX.add(sfx_low(), 48.2, .03, 0)
SFX.add(sfx_cloth(.9), 49.9, .02, 0); SFX.add(sfx_low(), 50.4, .04, 0); SFX.add(sfx_cloth(.9), 52.2, .02, 0); SFX.add(sfx_thump(52, 1.4, .6), 52.8, .04, 0)
# 53.9 - 57.1  Moses spreads out his hands (9:33): a lift, the thunder fades, the hail stops (55.3-56.6): a soft glow, a long breath
SFX.add(sfx_cloth(.9), 54.0, .025, 0); SFX.add(sfx_thunder(5.0), 54.3, .04, 0); SFX.add(sfx_grow(2.4), 54.4, .04, 0); SFX.add(sfx_chime(), 55.6, .04, 0); SFX.add(sparkle(1.0, 5930), 56.2, .03, 0)
# 57.1 - 60.6  Pharaoh sins again and hardens his heart (9:34-35): a heavy beat, a low breath into the reflection
SFX.add(sfx_low(), 57.8, .05, 0); SFX.add(sfx_thump(50, 1.8, .9), 58.3, .07, 0); SFX.add(sfx_cloth(.9), 59.0, .02, 0); SFX.add(sfx_thump(46, 1.6, .7), 59.5, .05, 0); SFX.add(sfx_chime(), 60.3, .14, 0)
# the reflection (shared set, re-timed to the Ep59 narration)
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
    sf.write(f'/home/claude/music/out59/{name}.wav', (np.stack([L, R], 1) / p * .8).astype(np.float32), SR)
print('done')
