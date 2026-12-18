# Camera keys per shot for Episode 94 (Leviticus 4): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the herd to the west, the flock to the east;
# the bull station west of the altar (3.45, 10.58), the goat station (4.6, 10.72) and the lamb station (4.62, 10.55) east of it; the community stands at the south edge of the yard (z 11.5-12.4).
# Shots: S1 hook, S2 told, S3 anyone, S4 forbids, S5 right, S6 anointed, S7 brings, S8 sinoff, S9 hand, S10 blood, S11 before, S12 fat, S13 burn, S14 comm, S15 unk, S16 elders, S17 lay, S18 rite, S19 ruler, S20 goat, S21 ord, S22 brings2, S23 lamb, S24 chand,
# S25 comm2, S26 alike, S27 priest, S28 forgiven, S29 anp, S30 hum, S31 none, S32 reach
# S26 allfat, S27 lasting, S28 wherever, S29 nofat, S30 noblood
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep94')
from data94 import B, CAMP, ST, DW
CAMS = {}
import clear94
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
            if all(not clear94.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AL, BS = ST['ALT'], ST['BAS']

S('S1', 0, (4.0, 12.9, .3), -82, 5, 1.7, (4.0, 12.0, .3), -88, 5, 1.3, dy=120)                                                  # 4:2 a man crosses the yard alone, toward the dwelling and the cloud
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                  # 4:1 the LORD told Moses (he stands at the door)
S('S3', 2, (4.0, 11.6, .28), -18, 6, .85, (4.0, 11.6, .28), -12, 6, .7, dy=170)                                              # 4:2 anyone who sins without meaning to (the man stops and bows his head)
S('S4', 3, (4.0, 10.0, .35), -12, 8, 1.6, (4.0, 10.0, .4), 4, 8, 1.35, dy=110)                                               # 4:2 what the LORD forbids (the altar, the thread of smoke)
M('S5', 4, [(B[4], (4.0, 10.15, .4), 0, 8, 1.1), (E(4), (4.0, 9.5, 1.0), 0, 10, 2.0)], dy=110)                              # 4:2 it must be put right (the smoke to the cloud)
M('S6', 5, [(B[5], (4.0, 9.4, .3), 8, 6, .85), (10.1, (4.0, 9.4, .3), 8, 6, .8), (E(5), (3.5, 9.95, .3), 22, 6, 1.1)], dy=190)    # 4:3 the anointed priest comes out of the tent
M('S7', 6, [(B[6], (2.55, 11.3, .28), 20, 6, 1.0), (E(6), (3.0, 11.0, .28), 32, 6, .85)], dy=170)                            # 4:3 he brings a young bull
S('S8', 7, (3.6, 10.45, .3), 20, 10, 1.15, (3.65, 10.4, .3), 28, 10, .95, dy=170)                                            # 4:3 without blemish, a sin offering (the bull at the altar)
S('S9', 8, (3.62, 10.4, .3), 12, 12, .85, (3.62, 10.4, .3), 24, 12, .7, dy=190)                                           # 4:4 his hand on its head
M('S10', 9, [(B[9], (3.6, 9.75, .3), 30, 6, .9), (E(9), (3.95, 9.4, .3), 12, 6, .85)], dy=170)                              # 4:5 its blood is carried to the tent
S('S11', 10, (4.0, 9.3, .3), 55, 5, .8, (4.0, 9.3, .3), 62, 5, .65, dy=190)                                                  # 4:6-7 before the LORD, before the veil
S('S12', 11, (3.58, 10.3, .3), 25, 6, .65, (3.62, 10.3, .32), 15, 6, .5, dy=220)                                             # 4:8-10 all the fat (the platter)
S('S13', 12, (4.0, 10.15, .35), -20, 10, .8, (4.0, 10.15, .45), -5, 10, .7, dy=210)                                          # 4:10 burned on the altar
S('S14', 13, (3.4, 12.2, .35), -84, 9, 2.4, (3.8, 12.0, .35), -76, 9, 2.1, dy=120)                                             # 4:13 the whole community of Israel comes into the yard
S('S15', 14, (3.6, 12.0, .3), -35, 5, 1.3, (3.4, 12.1, .3), -28, 5, 1.1, dy=170)                                             # 4:13 sins unknowingly (the faces)
M('S16', 15, [(B[15], (2.9, 11.5, .28), 20, 6, 1.2), (E(15), (3.3, 10.8, .28), 32, 6, .9)], dy=150)                          # 4:15 the elders go to the bull
S('S17', 16, (3.4, 10.62, .3), 62, 14, 1.0, (3.4, 10.62, .3), 74, 14, .8, dy=190)                                             # 4:15 they lay their hands on its head
S('S18', 17, (4.3, 10.3, .3), -30, 8, 1.0, (4.1, 10.2, .4), -12, 10, .85, dy=180)                                            # 4:19-20 the same rite is done (the fat on the altar)
S('S19', 18, (5.9, 11.5, .32), -25, 6, .9, (5.9, 11.5, .32), -15, 6, .75, dy=180)                                            # 4:22 a ruler
M('S20', 19, [(B[19], (5.7, 11.35, .28), 30, 6, 1.1), (34.5, (5.15, 10.9, .28), 40, 6, .9), (E(19), (4.8, 10.62, .28), -35, 6, .8)], dy=160)   # 4:23 a male goat without blemish
S('S21', 20, (4.05, 11.55, .3), -15, 5, .9, (4.05, 11.55, .3), -8, 5, .75, dy=180)                                           # 4:27 an ordinary person
M('S22', 21, [(B[21], (4.15, 11.4, .28), -20, 6, 1.1), (E(21), (4.6, 10.9, .28), -35, 6, .85)], dy=150)                      # 4:32 he brings a lamb
S('S23', 22, (4.7, 10.6, .25), 30, 6, .75, (4.68, 10.58, .25), 22, 6, .6, dy=200)                                            # 4:32 a lamb without blemish
S('S24', 23, (4.75, 10.5, .27), 5, 6, .6, (4.75, 10.5, .27), -5, 6, .48, dy=230)                                             # 4:33 a hand on its head
S('S25', 24, (4.6, 11.9, .3), -82, 9, 2.5, (5.0, 11.6, .3), -76, 9, 2.2, dy=120)                                               # 4:20, 4:26 the community and the ruler
S('S26', 25, (4.8, 10.5, .28), 20, 6, .9, (4.8, 10.5, .28), 10, 6, .75, dy=190)                                              # 4:31 and the ordinary person alike
S('S27', 26, (4.72, 10.3, .3), 12, 6, .7, (4.72, 10.3, .3), 4, 6, .58, dy=220)                                               # 4:35 the priest makes atonement (his hand is raised over the man who bows his head)
M('S28', 27, [(B[27], (4.85, 10.4, .3), -8, 6, .75), (E(27), (4.85, 10.4, .36), -3, 6, .62)], dy=220)                        # 4:35 they are forgiven (he lifts his head)
S('S29', 28, (4.0, 9.35, .3), 12, 6, .85, (4.0, 9.35, .3), 4, 6, .7, dy=190)                                                 # from the anointed priest
S('S30', 29, (4.85, 10.4, .28), -22, 6, .8, (4.85, 10.4, .28), -15, 6, .65, dy=190)                                          # to the humblest neighbor
M('S31', 30, [(B[30], (4.5, 10.3, .4), 28, 8, 1.35), (57.3, (4.4, 10.3, .45), 10, 9, 1.65), (E(30), (4.3, 10.3, .5), -6, 10, 1.95)], dy=120)   # no one was beyond the need for forgiveness
M('S32', 31, [(B[31], (4.0, 10.0, .5), 0, 10, 1.6), (60.9, (4.0, 9.6, .5), 0, 12, 2.4), (E(31), (4.0, 9.2, 1.0), 0, 12, 2.8)], dy=90)   # or beyond its reach (the cloud over the tent)
