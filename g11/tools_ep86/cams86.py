# Camera keys per shot for Episode 86 (Exodus 36): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (a camera far north of the camp is inside the mountain, so wide shots from the north are kept high), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers.
# Places: the camp (4.0, 8.9) with its ten tents on an ellipse; Moses at MC (5.3, 8.22) at the east end of the work table WT (4.0, 8.35, x 3.05-4.95); the six craftsmen north of the table at z 8.08 (x 3.25 ... 4.75; Bezalel 3.85, Oholiab 4.15); the heaps HW (2.7, 8.5) and HE (6.05, 8.6); the rack of the ten curtains LR (3.2, 9.45, x 2.55-3.85); the frames of the dwelling TS (4.75, 9.75, a U open to the south, x 4.45-5.05, z 9.05-10.45).
# Shots: S1 dawn, S2 oholiab, S3 skilled, S4 heart, S5 began, S6 gave, S7 bringing, S8 morning, S9 craftsmen, S10 said, S11 more, S12 message, S13 herald, S14 lower, S15 stopped, S16 enough, S17 curtains, S18 cherubim, S19 goathair, S20 frames, S21 bases, S22 bars, S23 gold, S24 veil, S25 columns.
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep86')
from data86 import B, CAMP, MC, WT, LR, TS, HW, HE, WORKX, WORKZ, HERALD_PATH
CAMS = {}
import clear86
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105 (a camera far in the north is inside the mountain)"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear86.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
def HP(t):   # the place of the herald on his round (25.1-32.6, at an even pace along HERALD_PATH)
    pts = HERALD_PATH; d = [0.0]
    for q in range(1, len(pts)): d.append(d[-1] + math.hypot(pts[q][0] - pts[q - 1][0], pts[q][1] - pts[q - 1][1]))
    u = min(1.0, max(0.0, (t - 25.1) / 7.5)) * d[-1]
    for q in range(1, len(pts)):
        if u <= d[q]: f = (u - d[q - 1]) / (d[q] - d[q - 1]); return (pts[q - 1][0] + (pts[q][0] - pts[q - 1][0]) * f, pts[q - 1][1] + (pts[q][1] - pts[q - 1][1]) * f)
    return pts[-1]
MX, MZ = MC; TX, TZ = TS; LX, LZ = LR
S('S1', 0, (4.0, 8.7, .3), 15, 22, 4.4, (4.0, 8.7, .3), 5, 20, 3.9)                                      # 36:1 the camp at dawn
S('S2', 1, (4.0, WORKZ, .42), 0, 10, 1.5, (4.0, WORKZ, .42), 8, 10, 1.3)                                  # 36:1 Bezalel and Oholiab at the work table
S('S3', 2, (4.0, 8.3, .3), 10, 18, 3.0, (4.0, 8.3, .3), -5, 18, 2.6)                                        # 36:1 every skilled person whose heart moved him comes to the table
S('S4', 3, (WORKX[1], WORKZ, .4), 15, 8, 1.0, (WORKX[1], WORKZ, .4), 5, 8, .85)                           # 36:2 whose heart moved him (the glow on his heart)
S('S5', 4, (4.0, 8.2, .3), -5, 16, 2.4, (4.0, 8.2, .3), 10, 16, 2.1)                                      # 36:1-2 they begin the work
S('S6', 5, (4.85, 8.3, .3), -60, 16, 1.5, (4.85, 8.3, .3), -45, 16, 1.3)                                  # 36:3 Moses gives them all the contributions
S('S7', 6, (4.0, 9.0, .3), 25, 24, 4.8, (4.0, 9.0, .3), 40, 24, 4.4)                                      # 36:3 the people bring more
S('S8', 7, (4.0, 9.0, .3), -30, 26, 6.0, (4.0, 9.0, .3), -15, 26, 5.4)                                    # 36:3 morning after morning
S('S9', 8, (4.6, 8.4, .3), 15, 22, 2.6, (4.6, 8.4, .3), 25, 22, 2.2)                                  # 36:4 the artisans come to Moses
S('S10', 9, (5.1, 8.45, .42), 20, 10, 1.3, (5.1, 8.45, .42), 30, 10, 1.15)                                # 36:5 they say: the people are bringing much more than is needed (over the shoulder)
S('S11', 10, (4.4, 8.6, .2), 10, 20, 4.4, (4.4, 8.6, .2), -10, 20, 3.9)                                   # 36:5 the heaps overflow
S('S12', 11, (5.15, 8.5, .38), -55, 12, 1.5, (5.15, 8.5, .38), -45, 12, 1.3)                                # 36:6 Moses has it proclaimed through the camp
M('S13', 12, [(B[12], (*HP(B[12]), .3), 20, 26, 1.5), (26.6, (*HP(26.6), .3), 20, 26, 1.5), (E(12), (*HP(E(12)), .3), 20, 26, 1.5)])   # 36:6 the herald goes through the camp (tracking)
S('S14', 13, (4.0, 9.4, .3), 30, 22, 4.6, (4.0, 9.4, .3), 15, 22, 4.2)                                    # 36:6 no one is to make any more contributions
S('S15', 14, (4.0, 9.4, .3), -10, 22, 4.4, (4.0, 9.4, .3), -25, 22, 4.0)                                  # 36:6 so the people were restrained
M('S16', 15, [(B[15], (4.2, 8.6, .2), 0, 28, 3.6), (E(15), (4.2, 8.6, .2), 20, 40, 5.0)])                 # 36:7 more than enough (crane up over the heaps)
S('S17', 16, (LX, LZ, .3), 10, 16, 1.8, (LX, LZ, .3), -5, 16, 1.6)                                        # 36:8 the ten curtains of fine twisted linen
S('S18', 17, (LX - .15, LZ, .3), -10, 14, 1.3, (LX - .15, LZ, .3), 5, 14, 1.1)                            # 36:8 with cherubim worked into them
S('S19', 18, (LX, LZ, .35), 30, 22, 2.2, (LX, LZ, .35), 45, 22, 2.0)                                      # 36:14 the tent of goat hair over the dwelling
S('S20', 19, (TX, TZ, .3), 20, 22, 2.2, (TX, TZ, .3), 30, 22, 2.0)                                        # 36:20 the frames of acacia wood
S('S21', 20, (TX, TZ - .35, .08), 20, 12, 1.0, (TX, TZ - .35, .08), 5, 12, .9)                            # 36:24 the silver bases
S('S22', 21, (TX, TZ, .3), -30, 18, 1.5, (TX, TZ, .3), -15, 18, 1.4)                                      # 36:31-33 the bars
S('S23', 22, (TX, TZ, .3), 20, 20, 1.6, (TX, TZ, .3), 30, 20, 1.4)                                        # 36:34 the gold overlay
S('S24', 23, (TX, TZ, .3), 50, 30, 2.4, (TX, TZ, .3), 70, 30, 2.2)                                        # 36:35-37 the veil and the screen
M('S25', 24, [(B[24], (TX, TZ + .25, .3), 20, 20, 1.9), (59.5, (TX, TZ + .2, .3), 14, 22, 2.6), (62.9, (4.0, 9.2, .3), 8, 32, 6.6)])   # 36:38 the columns, gold; the whole camp at work (crane up)
