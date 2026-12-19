# Camera keys per shot for Episode 110 (Leviticus 20): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it and the altar (4.0, 10.15); Moses at (3.25, 9.85) and the people in the yard south of him; the home of the family (centre 5.3, 11.0, awning open to the south);
# the home of the neighbours (centre 1.5, 11.0) with the low wall between the two homes (x 3.4, z 10.5-12.5); the barley field on the plain south-west of the camp (x -8.8 to -3.2, z 5.8 to 9.9, the strip left standing is its south edge z 8.75-9.9); the road (z about 11.6-12.7, x -4.5 to 1);
# the houses of Goshen (west, x -6.5 to -2.4, z 3 to 5.7); the walled town on the plain north-west of the camp (centre -8.2, -0.2) with the judge's seat outside its gate (-11.85, -0.2). Ring tents 1, 2, 3 and 4 (south) are hidden.
# Shots (33): see data110.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep110')
from data110 import B, CAMP, ST, DW
CAMS = {}
import clear110
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def _rim(p, az, el, w):
    """r (distance from the island centre) of the ground seen at the lower edge of the frame"""
    d = 3.85 * w; ca, ce = math.radians(az), math.radians(el)
    cx, cz = p[0] + d * math.cos(ce) * math.sin(ca), p[1] + d * math.cos(ce) * math.cos(ca); cy = .3 + p[2] + d * math.sin(ce)
    ang = math.radians(el + 13)
    hit = cy / math.tan(ang) if ang > .01 else 99
    return math.hypot(cx - hit * math.sin(ca), cz - hit * math.cos(ca))
RIM = 15.0
def _warn(n, p, az, el, w, dy=60):
    """warn when the lower edge of the frame still sees ground beyond the rim after the elevation was raised"""
    r = _rim(p, az, el, w)
    if r > RIM + .3: print('WARNING: %s lower edge of the frame sees r = %.1f at az %s el %s w %s' % (n, r, az, el, w))
def lift(n, p, az, el, w):
    """the smallest elevation (>= el, <= 42) at which the lower edge of the frame stays on the island"""
    e = el
    while _rim(p, az, e, w) > RIM and e < el + 14 and e < 30: e += 1
    if e != el: print('  lift %s: el %s -> %s' % (n, el, e))
    return e
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 106"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 106 or abs(a1) > 106: continue
            if all(not clear110.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=True):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    el0 = lift(n + 'a', p0, a0, el0, w0); el1 = lift(n + 'b', p1, a1, el1, w1)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=True):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); el = lift(n, p, a, el, w); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (3.9, 10.0, .5), -48, 18, 3.4, (3.7, 9.9, .5), -44, 16, 2.7, dy=90)                                                                 # 20:1 the LORD told Moses (the camp at golden hour, the people gather)
S('S2', 1, (5.2, 11.1, .25), -30, 22, 1.85, (5.2, 11.1, .25), -24, 22, 1.55, dy=40)                                                               # 20:2 no one may give his children (the family keeps its children close)
S('S3', 2, (7.0, 9.7, .35), 62, 8, .95, (7.0, 9.7, .35), 68, 8, .8, dy=60)                                                                  # 20:2 to Molech (the idol stands alone)
S('S4', 3, (3.3, 11.5, .4), 80, 12, 3.0, (3.3, 11.5, .4), 72, 12, 2.5, dy=70)                                                                    # 20:4 the community must not look away (the people look steadily)
S('S5', 4, (3.25, 9.9, .35), -22, 9, 1.5, (3.25, 9.9, .35), -16, 9, 1.25, dy=100)                                                               # 20:3 I will turn against anyone who does this (Moses speaks)
S('S6', 5, (3.8, 9.0, .5), -14, 12, 2.3, (3.8, 9.0, .5), -8, 12, 2.0, dy=120)                                                                    # 20:3 the LORD turns against him (the glow of the dwelling)
S('S7', 6, (8.2, 10.9, .5), 78, 22, 1.55, (8.6, 10.8, .5), 84, 22, 1.8, dy=150)                                                                       # 20:3 cut off from his people (a man stands apart)
S('S8', 7, (4.7, 12.5, .3), -50, 14, 1.9, (6.2, 11.0, .3), -44, 14, 1.7, dy=60)                                                                    # 20:6 anyone who consults mediums and spirits (a man walks alone to the idol)
S('S9', 8, (6.5, 10.1, .4), 52, 12, 1.6, (6.5, 10.1, .4), 58, 12, 1.4, dy=60)                                                               # 20:6 (he stands before the idol, a hand raised)
S('S10', 9, (3.3, 10.8, .4), 0, 17, 2.6, (3.3, 10.6, .4), 8, 17, 2.3, dy=110)                                                                    # 20:7 consecrate yourselves and be holy (the people listen to Moses)
S('S11', 10, (3.7, 9.3, .5), -30, 12, 2.1, (3.7, 9.3, .5), -26, 12, 1.8, dy=120)                                                                 # 20:7 I am the LORD your God (the glow of the dwelling)
S('S12', 11, (-2.0, 12.3, .3), 62, 12, 2.2, (-.4, 12.3, .3), 56, 12, 2.0, dy=60)                                                                  # 20:8 keep my statutes and follow them (the elder and the young man walk in step)
S('S13', 12, (3.6, 10.3, .5), 8, 10, 3.2, (3.7, 10.0, .6), 14, 20, 2.6, dy=100)                                                                  # 20:8 I am the LORD who makes you holy (the people before the dwelling)
S('S14', 13, (3.2, 11.6, .4), -70, 12, 2.6, (3.2, 11.6, .4), -66, 12, 2.3, dy=80)                                                               # 20:9-21 the laws repeated (the people listen)
S('S15', 14, (3.25, 9.9, .4), 24, 15, 1.6, (3.25, 9.9, .4), 18, 15, 1.35, dy=100)                                                               # 20:9-21 each carries a penalty (Moses speaks gravely)
S('S16', 15, (3.45, 11.8, .38), 75, 6, 1.15, (3.45, 11.8, .38), 70, 6, .95, dy=50)                                                               # 20:9-21 some of them death (the elder, grave)
S('S17', 16, (3.8, 10.3, .5), -30, 14, 3.0, (3.8, 10.5, .5), -22, 16, 3.8, dy=100)                                                               # 20:9-21 (the dwelling in the dusk, heads bowed)
S('S18', 17, (-2.5, 12.0, .4), 26, 10, 2.2, (-2.5, 12.0, .4), 28, 10, 2.2, dy=40)                                                                # 20:23 do not follow the customs of the nations (the people look toward the town)
S('S19', 18, (-1.6, 12.3, .3), 68, 10, 2.3, (.9, 12.35, .3), 62, 10, 2.1, dy=60)                                                                 # 20:23 I am driving out before you (they turn and walk back toward the camp)
S('S20', 19, (.9, 12.5, .4), 30, 8, 1.9, (1.1, 12.5, .4), 24, 8, 1.6, dy=50)                                                                      # 20:24 you shall possess their land (the elder points west)
S('S21', 20, (-6.0, 7.8, .3), 10, 12, 5.0, (-6.0, 7.8, .3), 4, 14, 4.2, dy=40)                                                                    # 20:24 a land flowing with milk and honey (the barley field)
S('S22', 21, (1.45, 12.75, .1), 0, 36, .7, (1.45, 12.75, .1), 0, 36, .55, dy=0)                                                                      # 20:24 milk and honey (the bowls on the mat)
S('S23', 22, (3.5, 10.8, .4), -20, 14, 2.8, (3.5, 10.7, .4), -12, 14, 2.4, dy=100)                                                               # 20:26 you shall be holy to me (the people before the dwelling)
S('S24', 23, (3.9, 9.3, .5), -14, 10, 2.2, (3.9, 9.3, .5), -8, 12, 1.8, dy=120)                                                                    # 20:26 for I, the LORD, am holy (the glow of the dwelling)
M('S25', 24, [(56.4, (4.0, 10.0, .3), -30, 26, 4.0), (58.8, (4.0, 10.0, .3), -22, 32, 5.0)], dy=90)                                              # 20:26 I have set you apart from the other peoples (the camp, high and wide)
S('S26', 25, (5.3, 11.1, .3), -25, 16, 1.9, (5.3, 11.1, .3), -20, 16, 1.6, dy=50)                                                                # 20:26 to be my own (the family at its lamp, the child asleep)
S('S27', 26, (5.3, 11.0, .4), -38, 16, 2.4, (5.2, 10.8, .6), -42, 20, 3.8, dy=60)                                                                  # (the home at sunset)
