# Camera keys per shot for Episode 106 (Leviticus 16): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the veil (z 8.3) and the ark behind it (4.0, 7.98), the laver (4.0, 9.62), the altar (4.0, 10.15); Aaron's places: the entrance (4.55, 9.85), the laver (4.58, 9.8), the altar (3.75, 11.05), the bull (3.0, 11.6), the lots (4.35, 11.25);
# the two goats in the court (4.3 / 5.0, 11.75), the people on both sides of the court (west group x 1.4-2.5, east group x 6.0-6.9), the way of the live goat over the plain to the west (5.0, 11.6) -> (-6.6, 7.6). Tents 2, 3 and 4 (south) are hidden.
# Shots (34): see data106.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep106')
from data106 import B, CAMP, ST, DW
CAMS = {}
import clear106
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def _warn(n, p, az, el, w, dy=60):
    """the island ends at r = 15 (the rim fades from 13): warn when the lower edge of the frame sees ground beyond r = 14.3"""
    d = 3.85 * w; ca, ce = math.radians(az), math.radians(el)
    cx, cz = p[0] + d * math.cos(ce) * math.sin(ca), p[1] + d * math.cos(ce) * math.cos(ca); cy = .3 + p[2] + d * math.sin(ce)
    ang = math.radians(el + 13)                      # the lower edge of the frame looks this far below the horizon (vertical FOV 26)
    hit = cy / math.tan(ang) if ang > .01 else 99
    hx, hz = cx - hit * math.sin(ca), cz - hit * math.cos(ca)
    r = math.hypot(hx, hz)
    if r > 14.3: print('WARNING: %s lower edge of the frame sees r = %.1f at az %s w %s (camera at %.1f, %.1f)' % (n, r, az, w, cx, cz))
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 106"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 106 or abs(a1) > 106: continue
            if all(not clear106.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)



S('S1', 0, (4.0, 9.6, .6), 0, 16, 5.2, (4.0, 9.7, .6), 0, 14, 4.2, dy=100)                                                                   # 16:1 after the death of Aaron's sons (the quiet court at dawn)
S('S2', 1, (4.0, 8.7, .78), 6, 8, 2.4, (4.0, 8.7, .8), 6, 8, 2.0, dy=110)                                                                   # 16:2 the LORD said (the cloud over the dwelling)
S('S3', 2, (4.6, 9.9, .38), 40, 8, 1.1, (4.6, 9.9, .38), 36, 8, .95, dy=150)                                                                # 16:2 Aaron must not enter (Aaron stops at the entrance)
S('S4', 3, (4.0, 8.5, .2), 24, 10, .75, (4.0, 8.5, .2), 22, 10, .62, dy=130)                                                                # 16:2 behind the veil whenever he pleases (the veil)
S('S5', 4, (4.7, 10.0, .36), 38, 6, 1.0, (4.8, 10.2, .34), 34, 6, .85, dy=150)                                                              # 16:2 or he will die (Aaron steps back, head bowed)
S('S6', 5, (4.4, 9.9, .4), -25, 12, 3.2, (4.4, 9.9, .4), -20, 12, 2.6, dy=120)                                                              # 16:3 He may enter once a year (sunrise)
S('S7', 6, (4.4, 9.8, .3), 40, 10, .8, (4.4, 9.8, .5), 36, 12, 1.0, dy=150)                                                                 # 16:4 bathed, in sacred linen (at the laver)
S('S8', 7, (3.3, 11.4, .28), 28, 8, 1.9, (3.3, 11.4, .28), 24, 8, 1.6, dy=140)                                                              # 16:3 with a bull
S('S9', 8, (3.5, 11.35, .36), 25, 6, 1.0, (3.5, 11.35, .36), 20, 6, .85, dy=150)                                                            # 16:6 as a sin offering for himself
S('S10', 9, (5.6, 11.8, .22), -68, 8, 2.5, (5.2, 11.8, .22), -62, 8, 2.0, dy=140)                                                           # 16:5 He takes two goats from the community
S('S11', 10, (4.6, 11.4, .3), 25, 8, .8, (4.6, 11.4, .3), 20, 8, .65, dy=150)                                                               # 16:8 and casts lots
S('S12', 11, (4.3, 11.75, .22), 30, 8, 1.0, (4.3, 11.75, .22), 26, 8, .85, dy=145)                                                          # 16:8 one for the LORD
S('S13', 12, (5.0, 11.7, .22), -30, 8, 1.0, (5.0, 11.7, .22), -26, 8, .8, dy=145)                                                           # 16:8 one for Azazel
S('S14', 13, (4.5, 10.6, .4), 18, 8, 1.1, (4.55, 10.05, .4), 14, 8, .95, dy=150)                                                           # 16:12 Aaron takes incense and coals
S('S15', 14, (3.9, 8.5, .16), 18, 10, .72, (3.9, 8.35, .16), 14, 10, .6, dy=130)                                                           # 16:12 inside the veil
S('S16', 15, (3.85, 8.1, .14), -12, 12, .55, (3.85, 8.1, .15), -8, 12, .45, dy=130)                                                          # 16:14 and sprinkles blood
S('S17', 16, (3.88, 8.05, .17), 8, 10, .6, (3.9, 8.05, .18), 4, 10, .5, dy=120)                                                              # 16:14 before the cover
S('S18', 17, (3.65, 11.2, .36), 24, 8, 1.55, (3.7, 11.15, .38), 20, 8, 1.35, dy=150)                                                        # 16:15 He offers the LORD's goat
S('S19', 18, (2.0, 11.3, .3), 62, 6, 2.8, (2.0, 11.3, .3), 56, 6, 2.5, dy=140)                                                              # 16:15 for the people
S('S20', 19, (4.5, 9.95, .35), 42, 10, 1.5, (4.45, 9.95, .35), 36, 10, 1.3, dy=145)                                                         # 16:16 and purifies the sanctuary
S('S21', 20, (4.4, 11.45, .3), -50, 8, 1.6, (4.7, 11.5, .3), -44, 8, 1.2, dy=145)                                                           # 16:21 Aaron lays
S('S22', 21, (4.75, 11.5, .3), -30, 8, .8, (4.75, 11.5, .3), -26, 8, .65, dy=150)                                                           # 16:21 both hands on the live goat
S('S23', 22, (4.5, 11.5, .42), -60, 6, .8, (4.5, 11.5, .42), -55, 6, .65, dy=155)                                                           # 16:21 and confesses
S('S24', 23, (4.8, 11.5, .3), -78, 8, 2.0, (4.8, 11.5, .3), -74, 8, 2.2, dy=130)                                                            # 16:21 all Israel's sins over it
S('S25', 24, (4.6, 11.75, .3), -55, 8, 1.6, (4.2, 12.0, .3), -50, 8, 1.5, dy=140)                                                           # 16:21 a man leads the goat
S('S26', 25, (3.4, 12.2, .2), 62, 8, 2.4, (1.6, 12.1, .2), 62, 8, 3.0, dy=130)                                                              # 16:21 into the wilderness
S('S27', 26, (0.6, 11.8, .2), 62, 10, 4.5, (-1.8, 10.5, .2), 66, 12, 5.5, dy=120)                                                           # 16:22 and it carries their sins
S('S28', 27, (-3.5, 9.5, .2), 70, 18, 8.0, (-3.5, 9.5, .2), 70, 22, 9.5, dy=110)                                                            # 16:22 to an isolated place
S('S29', 28, (-5.5, 8.5, .1), 70, 14, 9.0, (-5.5, 8.5, .1), 70, 14, 9.6, dy=110)                                                            # 16:22 (the empty plain)
S('S30', 29, (4.0, 9.8, .4), -10, 14, 4.2, (4.0, 9.8, .4), -10, 14, 3.4, dy=120)                                                            # 16:29 a lasting law
M('S31', 30, [(50.3, (4.0, 10.2, .4), 20, 14, 5.0), (52.6, (4.0, 10.4, .5), 12, 26, 6.0)], dy=120)                                         # 16:29 on the tenth day of the seventh month (the camp)
S('S32', 31, (6.4, 11.3, .3), -62, 6, 2.6, (6.4, 11.3, .3), -56, 6, 2.2, dy=140)                                                            # 16:29 humble yourselves and do no work
S('S33', 32, (1.9, 11.4, .4), 52, 8, 2.0, (1.9, 11.4, .4), 46, 8, 1.7, dy=140)                                                              # 16:30 On this day you are cleansed
M('S34', 33, [(56.6, (1.0, 11.8, .5), 58, 10, 5.0), (62.9, (-2.0, 9.5, .9), 80, 18, 11.0)], dy=120)                                         # 16:30 from all your sins before the LORD (the plain to the west)
