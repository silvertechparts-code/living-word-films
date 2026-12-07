# Camera keys per shot for Episode 91 (Leviticus 1): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it, the herd to the west (x 1.2-2.8, z 11-11.8), the flock to the east (x 5.8-7.4, z 10.9-12).
# Shots: S1 hook, S2 called, S3 tent, S4 tell, S5 brings, S6 herd, S7 flock, S8 led, S9 male, S10 entrance, S11 accepted, S12 lays, S13 acc, S14 atone, S15 slain, S16 sons, S17 rites, S18 bloodwood, S19 fire, S20 ram, S21 blemish, S22 doves, S23 pigeon,
# S24 burned, S25 aroma, S26 gifts, S27 people, S28 every, S29 lord
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep91')
from data91 import B, CAMP, ST, DW
CAMS = {}
import clear91
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear91.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AL, BS = ST['ALT'], ST['BAS']
S('S1', 0, (4.0, 8.8, .6), 6, 5, 3.0, (4.0, 8.8, .55), 2, 6, 2.4, dy=60)                                                  # the hook: the dwelling in the haze of dawn, the cloud at rest on it
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                # 1:1 the LORD called Moses (he stands at the door)
S('S3', 2, (4.0, 8.5, .55), -8, 6, 2.1, (4.0, 8.5, .6), 6, 8, 1.8, dy=90)                                                 # 1:1 and spoke to him from the tent of meeting
S('S4', 3, (4.0, 11.0, .3), 0, 8, 1.9, (4.1, 10.9, .3), 6, 8, 1.6, dy=120)                                                # 1:2 tell the Israelites (Moses turns to them in the yard)
S('S5', 4, (2.6, 11.4, .25), -22, 8, 1.7, (2.5, 11.4, .25), -12, 8, 1.3, dy=120)                                           # 1:2 when any of you brings an offering to the LORD (a man goes to the herd)
S('S6', 5, (2.2, 11.3, .22), 20, 6, .85, (2.2, 11.3, .22), 12, 6, .72, dy=150)                                             # 1:2 from the herd
S('S7', 6, (6.7, 11.3, .2), -30, 8, 1.4, (6.7, 11.3, .2), -22, 8, 1.15, dy=130)                                            # 1:2 or the flock
S('S8', 7, (3.0, 10.9, .25), 15, 8, 1.15, (3.15, 10.8, .25), 22, 8, .95, dy=150)                                           # 1:3 the bull is led from the herd
S('S9', 8, (3.3, 10.72, .3), 58, 6, .75, (3.55, 10.5, .3), 66, 6, .6, dy=200)                                            # 1:3 a male without blemish
S('S10', 9, (3.6, 10.2, .3), 34, 8, 1.5, (3.65, 10.2, .3), 44, 8, 1.3, dy=140)                                             # 1:3 to the entrance of the tent of meeting
S('S11', 10, (3.78, 10.32, .27), 22, 4, .62, (3.78, 10.32, .27), 14, 4, .48, dy=220)                                       # 1:3 so that it may be accepted (he waits)
S('S12', 11, (3.7, 10.36, .27), 40, 6, .62, (3.7, 10.36, .27), 52, 6, .46, dy=220)                                         # 1:4 he lays his hand on the head of the burnt offering
S('S13', 12, (3.78, 10.32, .28), 18, 4, .52, (3.78, 10.32, .28), 8, 4, .42, dy=220)                                        # 1:4 and it is accepted for him
S('S14', 13, (3.65, 10.4, .25), -18, 8, .95, (3.65, 10.4, .25), -6, 8, .82, dy=170)                                        # 1:4 as atonement (he bows)
M('S15', 14, [(B[14], (3.6, 10.5, .25), -12, 8, 1.0), (E(14), (4.3, 10.7, .25), 10, 8, 1.1)], dy=130)                      # 1:5 the bull is led away (the killing is not shown)
M('S16', 15, [(B[15], (4.0, 9.7, .35), 0, 8, 1.5), (E(15), (4.0, 10.1, .35), 2, 8, 1.2)], dy=110)                          # 1:5 the priests, Aaron's sons, come to the altar
S('S17', 16, (3.85, 10.25, .3), 22, 4, .95, (3.85, 10.25, .3), 12, 4, .8, dy=220)                                          # 1:5 they present the blood (the bowl)
S('S18', 17, (4.0, 10.15, .22), -16, 14, .62, (4.0, 10.15, .22), -4, 14, .5, dy=230)                                       # 1:5, 7-8 against the altar; the wood is laid
S('S19', 18, (4.0, 10.15, .28), 0, 10, .78, (4.0, 10.15, .34), 0, 10, .6, dy=220)                                          # 1:7 the sons of Aaron put fire on the altar
S('S20', 19, (5.3, 10.75, .22), 20, 8, 1.15, (5.0, 10.6, .22), 28, 8, .92, dy=140)                                         # 1:10 from the flock
S('S21', 20, (4.78, 10.45, .22), 42, 6, .62, (4.7, 10.45, .22), 34, 6, .5, dy=200)                                         # 1:10 a male without blemish
S('S22', 21, (5.35, 10.85, .3), -56, 6, .85, (5.15, 10.8, .3), -46, 6, .64, dy=160)                                          # 1:14 a bird: a turtledove
S('S23', 22, (3.1, 11.05, .3), 72, 6, .72, (3.42, 10.72, .3), 64, 6, .62, dy=160)                                          # 1:14 or a young pigeon
M('S24', 23, [(B[23], (4.0, 10.15, .3), 0, 6, 1.0), (E(23), (4.0, 9.6, 1.1), 0, 10, 1.9)], dy=110)                          # 1:9 the priest shall turn all of it into smoke on the altar
S('S25', 24, (4.0, 9.5, .9), 6, 8, 2.4, (4.0, 9.5, 1.0), 0, 10, 2.0, dy=70)                                               # 1:9 a pleasing aroma to the LORD
S('S26', 25, (3.9, 11.5, .25), 0, 17, 1.8, (3.9, 11.4, .25), 4, 17, 1.55, dy=100)                                             # 1:2 herd, flock or birds (the gifts of the people stand before the altar)
S('S27', 26, (3.9, 12.0, .3), -14, 4, 1.2, (3.9, 12.0, .3), -6, 4, 1.0, dy=140)                                            # every gift was brought by one of the people
S('S28', 27, (5.55, 12.4, .2), 84, 6, .72, (5.6, 12.4, .2), 78, 6, .64, dy=220)                                             # a bird in the hands
S('S29', 28, (4.0, 10.2, .6), 0, 10, 2.2, (4.0, 10.2, .7), 0, 12, 2.9, dy=60)                                              # and every gift was for the LORD
