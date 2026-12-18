# Camera keys per shot for Episode 96 (Leviticus 6): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the herd to the west, the flock to the east;
# the two men (3.5 and 4.4, z 11.9), the purses (5.0, 12.4) and (2.78, 12.52), the priest at the altar (4.0, 10.58), the man bowing (4.45, 10.95), the ram (4.95, 10.8), the flat stone (5.05, 10.55), the linen priest (4.55, 10.5), the clean place (-1.15, 10.65), the three priests in the holy place (z 9.95-10.6).
# Shots: S1 hook, S2 told, S3 cheats, S4 keeping, S5 theft, S6 force, S7 lying, S8 found, S9 guilty, S10 give, S11 fifth, S12 admits, S13 brings, S14 ram, S15 offering, S16 atone, S17 forgiven, S18 dusk, S19 burnt, S20 night, S21 fire, S22 first, S23 linen, S24 ashes,
# S25 changes, S26 carries, S27 outside, S28 morning, S29 wood, S30 altarfire, S31 notout, S32 grain, S33 baked, S34 eat, S35 place, S36 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep96')
from data96 import B, CAMP, ST, DW
CAMS = {}
import clear96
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
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear96.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (6.3, 12.5, .3), -80, 5, 1.8, (5.8, 12.3, .3), -85, 5, 1.4, dy=120)                                              # 6:2 a man carries a bundle across the yard (what was left in his care)
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                  # 6:1 the LORD told Moses (Moses at the door)
S('S3', 2, (3.95, 11.9, .3), 15, 11, 1.42, (3.95, 11.9, .3), 22, 11, 1.3, dy=150)                                              # 6:2 cheats a neighbor (two men face each other; he turns away)
S('S4', 3, (3.95, 11.9, .3), -28, 6, 1.5, (3.95, 11.9, .3), -22, 6, 1.3, dy=170)                                              # 6:2 keeping what was left in his care (the bundle held close; the open hands)
S('S5', 4, (5.0, 12.4, .2), -75, 6, .85, (5.0, 12.4, .2), -68, 6, .7, dy=180)                                                # 6:2 theft (the purse on the ground; he reaches)
S('S6', 5, (3.9, 12.4, .25), 12, 6, 1.0, (3.9, 12.4, .25), 5, 6, .85, dy=170)                                                # 6:2 by force (two men pull at one sack)
S('S7', 6, (3.8, 11.9, .3), 52, 6, 1.05, (3.8, 11.9, .3), 42, 6, .85, dy=170)                                                # 6:3 lying under oath (the raised hand; the other hand behind his back)
S('S8', 7, (2.9, 12.5, .15), -30, 14, .6, (2.8, 12.5, .12), -22, 14, .5, dy=200)                                             # 6:3 something he found (his hand takes the purse from the ground)
S('S9', 8, (2.8, 12.5, .32), -5, 6, .6, (2.8, 12.5, .32), 6, 6, .5, dy=200)                                                  # 6:3 he is guilty (alone, the head bowed)
S('S10', 9, (3.95, 11.9, .3), -18, 7, .85, (3.95, 11.9, .3), -10, 7, .7, dy=170)                                             # 6:4 give back what he took (the bundle into open hands)
S('S11', 10, (3.82, 11.9, .3), 0, 10, .75, (3.82, 11.9, .3), -8, 10, .62, dy=180)                                          # 6:5 add a fifth (the coins in the open hands: five, and one more)
S('S12', 11, (3.95, 11.9, .3), 30, 6, .85, (3.95, 11.9, .3), 20, 6, .7, dy=170)                                              # 6:5 on the day he admits his guilt (he bows)
M('S13', 12, [(B[12], (6.15, 12.35, .25), -60, 8, 1.3), (E(12), (5.2, 11.35, .25), -55, 8, 1.1)], dy=150)                        # 6:6 he brings a ram (he leads it across the yard)
S('S14', 13, (5.25, 11.2, .22), -35, 10, .6, (5.25, 11.2, .22), -28, 10, .5, dy=180)                                         # 6:6 a ram without blemish
S('S15', 14, (4.6, 10.9, .28), 22, 8, 1.0, (4.6, 10.9, .28), 14, 8, .85, dy=170)                                             # 6:6 as a guilt offering (at the altar)
S('S16', 15, (4.3, 10.8, .3), -18, 8, .8, (4.3, 10.8, .3), -8, 8, .65, dy=190)                                               # 6:7 the priest makes atonement (his hand raised over the man who bows)
S('S17', 16, (4.4, 11.0, .3), 8, 7, 1.0, (4.4, 11.0, .3), 0, 7, .85, dy=180)                                                 # 6:7 and he is forgiven (he lifts his head; the neighbor stands beside him)
S('S18', 17, (4.0, 10.3, .4), 0, 9, 2.2, (4.0, 10.2, .5), 0, 9, 1.8, dy=110)                                                 # the camp at dusk
S('S19', 18, (4.0, 10.15, .4), 14, 16, .65, (4.0, 10.15, .45), 8, 16, .55, dy=180)                                           # 6:9 the burnt offering stays on the altar
S('S20', 19, (4.0, 10.0, .9), 0, 3, 2.0, (4.0, 9.9, 1.1), 0, 3, 2.3, dy=90)                                                  # 6:9 all night until the morning (the stars over the camp)
S('S21', 20, (4.0, 10.15, .5), -22, 6, .6, (4.0, 10.15, .55), -14, 6, .5, dy=190)                                            # 6:9 the fire is kept burning
S('S22', 21, (4.0, 10.3, .5), -32, 8, 2.6, (4.0, 10.3, .5), -26, 8, 2.1, dy=110)                                             # first light over the camp
S('S23', 22, (4.55, 10.5, .3), 28, 6, .7, (4.55, 10.5, .3), 20, 6, .6, dy=190)                                               # 6:10 in linen garments the priest
S('S24', 23, (4.4, 10.35, .32), 38, 12, .5, (4.4, 10.35, .32), 30, 12, .42, dy=200)                                          # 6:10 takes up the ashes
S('S25', 24, (5.05, 10.55, .1), 28, 20, .4, (5.05, 10.55, .1), 20, 20, .34, dy=190)                                          # 6:11 then changes clothes (the folded linen on the stone)
M('S26', 25, [(B[25], (3.9, 11.0, .3), -50, 6, .9), (E(25), (2.9, 11.4, .3), -45, 6, .8)], dy=160)                             # 6:11 carries them (he carries the ashes out of the yard)
M('S27', 26, [(B[26], (0.3, 11.0, .3), -80, 5, 1.9), (E(26), (-0.7, 10.8, .3), -78, 5, 1.5)], dy=130)                          # 6:11 to a clean place outside the camp
S('S28', 27, (4.2, 10.3, .5), 8, 9, 2.0, (4.2, 10.2, .5), 4, 9, 1.7, dy=110)                                                 # 6:12 every morning (the sun over the altar)
S('S29', 28, (4.35, 10.3, .35), 32, 8, .75, (4.35, 10.3, .35), 24, 8, .6, dy=190)                                            # 6:12 he adds wood
S('S30', 29, (4.3, 10.2, .4), -25, 10, 1.1, (4.3, 10.2, .4), -16, 10, .9, dy=170)                                            # 6:13 the altar fire shall be kept burning
M('S31', 30, [(B[30], (4.0, 10.15, .5), -15, 6, .55), (51.4, (4.0, 10.0, .8), -8, 10, .9), (E(30), (4.0, 9.6, 1.1), 0, 12, 1.4)], dy=150)   # 6:13 it shall not go out (the flame; the smoke rises to the cloud)
M('S32', 31, [(B[31], (5.0, 10.55, .14), 28, 20, .5), (E(31), (5.0, 10.55, .16), 18, 20, .38)], dy=190)                       # 6:14-16 the grain offering is most holy (the flat loaves on the stone)
S('S33', 32, (5.0, 10.55, .1), 22, 28, .3, (5.0, 10.55, .1), 14, 28, .26, dy=200)                                            # 6:16 baked without leaven
S('S34', 33, (4.0, 10.0, .32), -10, 7, 1.9, (4.0, 10.0, .32), -4, 7, 1.6, dy=150)                                            # 6:16 the priests eat it (Aaron and his sons)
S('S35', 34, (4.0, 9.8, .55), 0, 10, 2.6, (4.0, 9.6, .6), 0, 10, 2.2, dy=110)                                                # 6:16 in a holy place
M('S36', 35, [(B[35], (4.0, 10.0, .5), 0, 10, 1.6), (61.9, (4.0, 9.6, .5), 0, 12, 2.4), (E(35), (4.0, 9.2, 1.0), 0, 12, 2.8)], dy=90)   # the cloud over the tent
