# Camera keys per shot for Episode 111 (Leviticus 21): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the laver (4.0, 9.62) and the altar (4.0, 10.15); the threshold where Aaron stands (4.0, 9.32); Moses west of the row of priests (2.5, 10.8); the row of the three sons of Aaron (z 10.75, x 3.15-4.35);
# the home of the priest's family (centre 5.3, 11.0, awning open to the south) and the home of the neighbours (centre 1.5, 11.0); the low rope on the south edge of the court (z 12.35, x 2.0-6.2) with the families behind it (z 12.7-13.4). Ring tents 1, 2, 3 and 4 (south) are hidden.
# Shots (28): see data111.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep111')
from data111 import B, CAMP, ST, DW
CAMS = {}
import clear111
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
            if all(not clear111.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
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

S('S1', 0, (3.9, 10.0, .5), -10, 16, 3.6, (3.8, 10.0, .5), -6, 14, 2.9, dy=90)                    # 21:1 the LORD told Moses (the camp at golden hour)
S('S2', 1, (3.0, 10.8, .33), 20, 9, 1.6, (3.0, 10.8, .33), 24, 9, 1.4, dy=80)                    # 21:1 speak to the priests (Moses and the priests)
S('S3', 2, (3.75, 10.75, .35), 8, 8, 1.55, (3.75, 10.75, .35), 12, 8, 1.3, dy=90)                                                               # 21:1 the sons of Aaron (the three stand in a row)
S('S4', 3, (3.75, 10.75, .38), -28, 9, 1.5, (3.7, 10.75, .38), -24, 9, 1.25, dy=80)                    # 21:1 tell them what they must keep (the priests listen)
S('S5', 4, (3.75, 10.7, .4), -12, 7, 1.05, (3.75, 10.7, .4), -8, 7, .85, dy=90)                                                                  # 21:1 a priest must not make himself unclean (one priest stands firm)
S('S6', 5, (3.75, 10.7, .45), 22, 5, .75, (3.75, 10.7, .45), 18, 5, .62, dy=100)                                                                  # 21:1 for the dead (a quiet shot: his face, nothing else)
M('S7', 6, [(11.0, (4.0, 11.3, .35), -55, 12, 1.8), (13.2, (4.55, 11.4, .35), -48, 12, 1.6)], dy=70)                    # 21:2 except for his closest family (the priest walks to the home of his family)
S('S8', 7, (5.3, 11.0, .22), -20, 26, 1.45, (5.3, 11.0, .22), -14, 26, 1.25, dy=-30)                    # 21:2 mother, father, son, daughter (the family on the mat)
S('S9', 8, (5.3, 11.0, .22), 20, 26, 1.4, (5.3, 11.0, .22), 14, 26, 1.2, dy=-30)                    # 21:2 brother or unmarried sister (the family on the mat)
S('S10', 9, (3.75, 10.75, .38), 14, 3, .46, (3.75, 10.75, .38), 10, 3, .38, dy=100)                    # 21:5 shave their heads, trim the edges of their beards (the head and beard whole)
S('S11', 10, (3.75, 10.75, .3), -18, 8, 1.05, (3.75, 10.75, .3), -14, 8, .9, dy=80)                                                              # 21:5 or cut their bodies (his arms open, whole)
S('S12', 11, (4.3, 9.7, .35), -35, 12, 1.0, (4.3, 9.7, .35), -31, 12, .85, dy=80)                    # 21:6 holy to their God (a priest washes his hands at the laver)
S('S13', 12, (3.8, 9.6, .5), -14, 12, 2.3, (3.8, 9.6, .5), -8, 12, 1.9, dy=120)                                                                   # 21:6 not profane his name (the glow of the dwelling over the priests)
M('S14', 13, [(29.2, (5.7, 12.0, .35), -35, 12, 1.5), (31.9, (4.5, 11.0, .35), -35, 12, 1.3)], dy=80)                    # 21:6 they bring the LORD's offerings (a priest carries the loaves)
S('S15', 14, (4.1, 10.3, .3), -25, 18, .95, (4.1, 10.3, .3), -20, 18, .78, dy=80)                    # 21:6 the food of their God (the loaves on the altar)
S('S16', 15, (4.0, 9.4, .45), -6, 10, 1.5, (4.0, 9.4, .45), -2, 10, 1.2, dy=110)                    # 21:10 the high priest (Aaron at the door of the dwelling)
S('S17', 16, (4.0, 9.32, .42), -35, 4, .55, (4.0, 9.32, .42), -31, 4, .48, dy=100)                    # 21:10 anointed with oil and consecrated (his brow)
S('S18', 17, (4.0, 9.32, .42), -20, 6, .95, (4.0, 9.32, .42), -16, 6, .85, dy=100)                    # 21:10 stricter rules still (Aaron, grave)
S('S19', 18, (4.0, 9.32, .42), -38, 5, .72, (4.0, 9.32, .42), -34, 5, .62, dy=100)                    # 21:11 he must not go near any dead body (Aaron stays where he is)
S('S20', 19, (4.0, 9.32, .42), -28, 3, .52, (4.0, 9.32, .42), -24, 3, .46, dy=100)                    # 21:11 not even for his father or his mother (his face, eyes lowered)
S('S21', 20, (4.0, 9.9, .4), -18, 10, 2.2, (4.0, 9.9, .4), -14, 10, 1.9, dy=80)                    # 21:12 he must not leave the sanctuary (Aaron at the threshold, the court beyond)
S('S22', 21, (4.0, 9.32, .42), -34, 6, .58, (4.0, 9.32, .42), -30, 6, .5, dy=100)                    # 21:12 the oil of his God's anointing (gold motes around his head)
S('S23', 22, (4.0, 9.32, .4), -18, 8, 1.2, (4.0, 9.32, .4), -14, 8, 1.0, dy=100)                    # 21:12 is on him (Aaron in the golden light)
S('S24', 23, (3.9, 9.3, .5), -14, 10, 2.2, (3.9, 9.3, .5), -8, 12, 1.8, dy=120)                                                                    # 21:15 I am the LORD who makes them holy (the glow of the dwelling)
S('S25', 24, (2.55, 10.8, .4), 22, 8, 1.4, (2.55, 10.8, .4), 18, 8, 1.15, dy=80)                    # 21:24 Moses told this (Moses speaks)
S('S26', 25, (3.8, 10.4, .45), -8, 8, 2.3, (3.8, 10.4, .45), -4, 8, 2.0, dy=80)                    # 21:24 to Aaron, his sons (Aaron and his sons listen)
S('S27', 26, (4.0, 12.0, .5), -22, 22, 2.6, (4.0, 11.9, .5), -16, 24, 2.3, dy=70)                                                                   # 21:24 and all Israel (the families wait behind the rope)
S('S28', 27, (4.0, 10.3, .4), -30, 24, 4.2, (4.0, 10.3, .4), -24, 28, 4.8, dy=80)                                                                  # (the court in the morning light)
