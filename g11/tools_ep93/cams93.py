# Camera keys per shot for Episode 93 (Leviticus 3): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the herd to the west, the flock to the east;
# the calf station west of the altar (3.45, 10.58), the lamb station east (4.62, 10.55), the goat station south-west (3.3, 10.82); the families who watch stand at the south edge of the yard.
# Shots: S1 hook, S2 told, S3 comm, S4 herd, S5 mf, S6 blem, S7 giver, S8 hand, S9 slay, S10 entr, S11 sons, S12 splash, S13 every, S14 fat, S15 kid, S16 burn, S17 byfire, S18 law, S19 lamb, S20 lhand, S21 lblood, S22 lfat, S23 goat, S24 rites, S25 gfat,
# S26 allfat, S27 lasting, S28 wherever, S29 nofat, S30 noblood
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep93')
from data93 import B, CAMP, ST, DW
CAMS = {}
import clear93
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
            if all(not clear93.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AL, BS = ST['ALT'], ST['BAS']
S('S1', 0, (4.0, 10.15, .35), 0, 6, 1.1, (4.0, 9.2, 1.0), 3, 12, 2.6, dy=60)                                                 # the hook: the thread of smoke from the altar, rising to the dwelling and the cloud
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                  # 3:1 the LORD told Moses (he stands at the door)
S('S3', 2, (4.0, 10.0, .35), -12, 8, 1.6, (4.0, 10.0, .4), 4, 8, 1.35, dy=110)                                               # 3:1 the communion sacrifice (the altar, the thread of smoke)
S('S4', 3, (2.2, 11.3, .22), 20, 6, .85, (2.2, 11.3, .22), 12, 6, .72, dy=150)                                               # 3:1 an animal from the herd
S('S5', 4, (2.45, 11.4, .25), -25, 8, 1.1, (2.45, 11.4, .25), -15, 8, .95, dy=140)                                           # 3:1 male or female
M('S6', 5, [(B[5], (2.45, 11.25, .3), 20, 8, 1.25), (E(5), (3.2, 10.75, .28), 34, 8, .85)], dy=150)                          # 3:1 without blemish (the giver leads the calf)
S('S7', 6, (3.55, 10.5, .3), 45, 6, .9, (3.6, 10.45, .3), 52, 6, .75, dy=190)                                                # 3:2 the giver brings the calf to the entrance
S('S8', 7, (3.7, 10.36, .27), 40, 6, .62, (3.7, 10.36, .27), 52, 6, .46, dy=220)                                             # 3:2 he lays his hand on its head
M('S9', 8, [(B[8], (3.6, 10.5, .25), -12, 8, 1.0), (E(8), (4.3, 10.7, .25), 10, 8, 1.1)], dy=130)                            # 3:2 and slaughters it (not shown: the calf is led away)
S('S10', 9, (3.9, 9.9, .4), 8, 8, 1.8, (3.9, 9.9, .4), 2, 8, 1.5, dy=100)                                                    # 3:2 at the entrance of the tent of meeting
M('S11', 10, [(B[10], (4.0, 9.7, .35), 0, 8, 1.5), (E(10), (4.0, 10.1, .35), 2, 8, 1.2)], dy=110)                           # 3:2 Aaron's sons, the priests, come to the altar
S('S12', 11, (3.85, 10.2, .25), -60, 6, .8, (3.85, 10.2, .25), -50, 6, .65, dy=210)                                          # 3:2 they splash the blood against the altar
M('S13', 12, [(B[12], (4.0, 10.15, .25), -75, 10, .95), (23.4, (4.0, 10.15, .25), 0, 10, .95), (E(12), (4.0, 10.15, .25), 75, 10, .95)], dy=200, lock=True)   # 3:2 on every side
S('S14', 13, (3.62, 10.3, .35), 30, 6, .7, (3.62, 10.3, .35), 20, 6, .55, dy=220)                                            # 3:3 the fat around the inner parts
S('S15', 14, (3.62, 10.3, .35), 10, 6, .5, (3.62, 10.3, .35), 0, 6, .45, dy=230)                                             # 3:4 and the kidneys
S('S16', 15, (3.85, 10.2, .35), -20, 10, .8, (4.0, 10.15, .4), -8, 10, .62, dy=220)                                          # 3:5 is burned on the altar
M('S17', 16, [(B[16], (4.0, 10.15, .4), 0, 8, .9), (E(16), (4.0, 9.6, 1.1), 0, 10, 1.9)], dy=110)                            # 3:5 an offering by fire to the LORD (the smoke to the cloud)
S('S18', 17, (5.3, 10.75, .22), 20, 8, 1.15, (5.0, 10.6, .22), 28, 8, .92, dy=140)                                           # 3:6 the same law for the flock
S('S19', 18, (4.85, 10.75, .25), 25, 6, .95, (4.75, 10.65, .25), 32, 6, .8, dy=170)                                           # 3:6 a sheep or a lamb
S('S20', 19, (4.78, 10.45, .22), 42, 6, .62, (4.7, 10.45, .22), 34, 6, .5, dy=200)                                           # 3:8 a hand on its head
S('S21', 20, (4.25, 10.25, .25), 48, 6, .8, (4.2, 10.2, .25), 38, 6, .65, dy=210)                                            # 3:8 the blood on the altar
S('S22', 21, (4.0, 10.15, .3), 0, 10, .9, (4.0, 10.15, .4), 4, 10, .75, dy=220)                                              # 3:9 the fat burned
S('S23', 22, (4.7, 10.75, .3), 12, 6, .95, (4.65, 10.72, .3), 20, 6, .8, dy=160)                                              # 3:12 a goat may be offered too
S('S24', 23, (4.72, 10.58, .28), -42, 6, .72, (4.72, 10.56, .28), -50, 6, .56, dy=200)                                               # 3:13 with the same rites
S('S25', 24, (4.0, 10.15, .35), 0, 12, .8, (4.0, 10.2, .5), 0, 12, 1.0, dy=210)                                              # 3:16 and the fat is the LORD's
M('S26', 25, [(B[25], (4.0, 10.15, .4), -8, 10, 1.1), (E(25), (4.0, 9.5, 1.0), 0, 10, 2.0)], dy=110)                         # 3:16 all fat belongs to the LORD
S('S27', 26, (3.1, 11.8, .3), -14, 4, 1.4, (3.15, 11.8, .3), -6, 4, 1.15, dy=120)                                            # 3:17 a lasting law for every generation
S('S28', 27, (4.0, 9.6, .5), 0, 16, 3.8, (4.0, 9.6, .5), 4, 18, 3.2, dy=60)                                                  # 3:17 wherever you live (the camp)
S('S29', 28, (4.0, 10.15, .4), -24, 10, .85, (4.0, 10.15, .4), -14, 10, .7, dy=210)                                          # 3:17 you must never eat any fat
M('S30', 29, [(B[29], (4.0, 10.0, .25), 10, 8, .9), (60.2, (4.0, 9.9, .5), 4, 10, 1.5), (E(29), (4.0, 9.2, 1.0), 0, 12, 2.8)], dy=90)   # 3:17 you must never eat any blood (the basin at the foot of the altar)
