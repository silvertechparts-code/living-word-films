# Camera keys per shot for Episode 108 (Leviticus 18): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the laver (4.0, 9.62) and the altar (4.0, 10.15); Moses at (3.25, 9.85) and the people of the camp in the yard south of him; the home of the family (centre 5.3, 11.0, awning open to the south);
# the home of the neighbours (centre 1.5, 11.0); the houses of Goshen (west, x -6.5 to -2.4, z 3 to 5.7); the walled town on the plain north-west of the camp (centre -8.2, -0.2) with its gate in the west wall at (-10.8, -0.2). Ring tents 1, 2, 3 and 4 (south) are hidden.
# Shots (34): see data108.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep108')
from data108 import B, CAMP, ST, DW
CAMS = {}
import clear108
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
            if all(not clear108.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=True):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=True):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (4.0, 9.9, .5), 0, 24, 3.4, (4.0, 9.6, .6), 0, 20, 2.6, dy=100)                                                                 # 18:1 the LORD told Moses (the camp at golden hour)
S('S2', 1, (3.3, 9.9, .35), -55, 8, 1.5, (3.3, 9.9, .35), -48, 8, 1.25, dy=110)                                                             # 18:2 I am your God (Moses before the dwelling)
S('S3', 2, (3.3, 10.8, .4), 0, 17, 2.6, (3.3, 10.6, .4), 8, 17, 2.3, dy=110)                                                               # 18:3 do not live as they live (the people of the camp listen)
S('S4', 3, (-4.4, 4.2, .4), 8, 10, 4.6, (-4.4, 4.2, .4), 12, 10, 3.9, dy=110)                                                               # 18:3 in Egypt, where you lived (the houses of Goshen)
S('S5', 4, (-8.2, -.2, .5), 60, 16, 3.8, (-8.2, -.2, .5), 66, 16, 3.2, dy=20)   # 18:3 or in Canaan, where I am taking you (the walled town)
S('S6', 5, (3.1, 11.3, .4), 80, 8, 1.9, (3.1, 11.3, .4), 72, 8, 1.5, dy=140)                                                               # 18:4 keep my laws
S('S7', 6, (3.6, 9.2, .5), -35, 12, 2.3, (3.6, 9.2, .5), -28, 12, 1.9, dy=120)                                                             # 18:4 and my statutes (the glow of the dwelling)
S('S8', 7, (4.9, 12.0, .35), -75, 9, 1.5, (5.25, 11.7, .35), -70, 9, 1.4, dy=140)                                                          # 18:5 the person who keeps them (the father walks home)
S('S9', 8, (5.3, 11.1, .3), 0, 26, 1.9, (5.3, 11.1, .3), 0, 24, 1.6, dy=-70)   # 18:5 will find life through them (the family at its lamp)
S('S10', 9, (5.3, 11.0, .3), -12, 26, 1.7, (5.3, 11.0, .3), -8, 22, 1.4, dy=-50)   # 18:6 the LORD protects the family
S('S11', 10, (5.12, 10.95, .4), 14, 28, 1.0, (5.12, 10.95, .4), 10, 28, .9, dy=20)   # 18:6 no one is to have (the hand of the father on the boy)
S('S12', 11, (5.3, 11.1, .3), 24, 30, 2.0, (5.3, 11.1, .3), -14, 28, 2.2, dy=-50)   # 18:6 sexual relations with a close relative (the whole family at the lamp)
S('S13', 12, (5.7, 11.37, .2), -20, 30, .9, (5.7, 11.37, .2), -14, 30, .8, dy=20)   # 18:7 a mother
S('S14', 13, (4.88, 11.53, .2), 30, 34, .85, (4.88, 11.53, .2), 24, 34, .75, dy=30)   # 18:9 a sister
S('S15', 14, (4.75, 11.2, .3), 40, 32, 1.0, (4.75, 11.2, .3), 34, 32, .85, dy=20)   # 18:10 a granddaughter
S('S16', 15, (5.95, 10.88, .3), -35, 30, .85, (5.95, 10.88, .3), -28, 30, .75, dy=20)   # 18:12 an aunt
S('S17', 16, (3.4, 11.4, .5), 58, 28, 3.6, (3.4, 11.4, .5), 52, 28, 3.2, dy=40)                                                            # 18:20 nor is anyone to take a neighbor's wife (the two homes at dusk)
S('S18', 17, (1.55, 12.2, .4), -25, 22, 1.0, (1.55, 12.2, .4), -18, 22, .85, dy=100)                                                       # 18:20 adultery is forbidden (the neighbours at their own lamp)
S('S19', 18, (5.1, 11.2, .35), -25, 28, 1.3, (5.1, 11.2, .35), -18, 28, 1.15, dy=20)   # 18:21 do not give your children
S('S20', 19, (4.9, 11.4, .3), 28, 28, .8, (4.9, 11.4, .3), 22, 28, .7, dy=20)   # 18:21 to be sacrificed (the children close to the father)
S('S21', 20, (5.3, 10.9, .3), -10, 24, 1.2, (5.3, 10.9, .3), 0, 24, .9, dy=-40)   # 18:21 to Molech (the father looks to the door)
S('S22', 21, (5.3, 11.17, .12), 0, 36, .65, (5.3, 11.17, .12), 0, 36, .4, dy=60)                                                           # 18:21 that would profane the name of your God (the steady flame of the lamp)
S('S23', 22, (3.3, 9.9, .4), -50, 10, 1.9, (3.3, 9.9, .4), -44, 10, 1.55, dy=130)                                                          # 18:22-23 the chapter names other sexual wrongs
S('S24', 23, (4.0, 9.8, .8), 20, 26, 3.6, (4.0, 9.8, .8), 14, 26, 4.0, dy=100)                                                             # 18:22-23 too (the camp at dusk)
S('S25', 24, (4.0, 11.0, .4), -60, 12, 3.5, (4.0, 11.0, .4), -52, 12, 3.2, dy=110)                                                         # 18:24 such practices defile a person
S('S26', 25, (-1.5, 9.5, .4), 80, 8, 4.5, (-1.5, 9.5, .4), 74, 8, 3.9, dy=100)                                                             # 18:24-25 and the land (the plain at dusk)
S('S27', 26, (-8.2, -.2, .5), 20, 16, 3.8, (-8.2, -.2, .5), 26, 16, 3.2, dy=60)                                                            # 18:24 the nations living there before you (the walled town)
S('S28', 27, (-10.6, -.2, .5), -60, 10, 2.0, (-10.6, -.2, .5), -56, 10, 1.7, dy=60)                                                        # 18:24 defiled themselves (the gate)
S('S29', 28, (-10.6, -.2, .5), -85, 10, 1.7, (-10.6, -.2, .5), -82, 10, 1.45, dy=60)                                                       # 18:25 and the land cast out (the torches of the gate go out)
S('S30', 29, (-8.2, -.2, .5), 0, 16, 3.8, (-8.2, -.2, .5), -6, 16, 4.3, dy=60)                                                             # 18:25 its inhabitants (the town dark)
S('S31', 30, (5.3, 10.9, .5), 8, 26, 1.5, (5.3, 10.95, .55), 6, 26, 1.3, dy=-20)   # 18:26 keep my laws (the father rises)
S('S32', 31, (5.3, 11.95, .5), -55, 8, 1.2, (5.3, 11.95, .5), -48, 8, 1.1, dy=140)                                                         # 18:28 so the land will not cast you out (the father stands at the front)
S('S33', 32, (5.3, 11.95, .55), 76, 6, 1.6, (5.3, 11.95, .55), 70, 6, 1.4, dy=130)                                                         # 18:28 as it cast out the nations before you
M('S34', 33, [(59.8, (5.3, 11.2, .6), -22, 26, 3.0), (62.9, (4.6, 10.6, .8), -16, 30, 4.2)], dy=110)                                       # (the home of the family glows at dusk)
