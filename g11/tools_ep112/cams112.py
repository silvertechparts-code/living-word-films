# Camera keys per shot for Episode 112 (Leviticus 21): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the laver (4.0, 9.62) and the altar (4.0, 10.15); the threshold where Aaron stands (4.0, 9.32); Moses west of the row of priests (2.5, 10.8); the row of the three sons of Aaron (z 10.75, x 3.15-4.35);
# the home of the priest's family (centre 5.3, 11.0, awning open to the south) and the home of the neighbours (centre 1.5, 11.0); the low rope on the south edge of the court (z 12.35, x 2.0-6.2) with the families behind it (z 12.7-13.4). Ring tents 1, 2, 3 and 4 (south) are hidden.
# Shots (28): see data112.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep112')
from data112 import B, CAMP, ST, DW
CAMS = {}
import clear112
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
            if all(not clear112.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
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

S('S1', 0, (3.9, 10.0, 0.5), -10, 16, 3.6, (3.8, 10.0, 0.5), -6, 14, 2.9, dy=80)
S('S2', 1, (4.0, 10.75, 0.33), -38, 12, 1.55, None, -34, 12, 1.35, dy=80)
S('S3', 2, (4.1, 10.3, 0.3), -25, 18, 1.0, None, -20, 18, 0.82, dy=80)
S('S4', 3, (3.8, 9.6, 0.5), -14, 12, 2.3, None, -8, 12, 1.9, dy=80)
S('S5', 4, (2.9, 10.6, 0.35), -12, 8, 1.25, None, -8, 8, 1.05, dy=80)
S('S6', 5, (3.5, 10.4, 0.33), -42, 14, 1.5, None, -38, 14, 1.3, dy=80)
S('S7', 6, (4.22, 9.68, 0.28), -70, 18, 0.95, None, -64, 18, 0.82, dy=80)
S('S8', 7, (3.9, 10.1, 0.55), 32, 8, 2.8, None, 26, 8, 3.1, dy=80)
S('S9', 8, (5.3, 11.1, 0.25), -26, 22, 1.55, None, -22, 22, 1.35, dy=80)
S('S10', 9, (3.6, 12.6, 0.35), -15, 14, 1.45, None, -10, 14, 1.25, dy=80)
S('S11', 10, (6.4, 12.2, 0.33), -30, 14, 1.6, (5.75, 11.7, 0.33), -26, 14, 1.45, dy=80)
S('S12', 11, (5.3, 11.05, 0.22), -20, 26, 1.45, None, -14, 26, 1.25, dy=80)
S('S13', 12, (5.15, 11.15, 0.25), 8, 22, 1.45, None, 4, 22, 1.25, dy=80)
S('S14', 13, (3.45, 12.0, 0.3), -30, 14, 1.5, (3.55, 11.4, 0.3), -30, 14, 1.25, dy=80)
S('S15', 14, (3.55, 11.35, 0.22), -8, 16, 1.45, None, -2, 16, 1.2, dy=80)
S('S16', 15, (1.7, 11.1, 0.15), 15, 22, 1.25, None, 10, 22, 1.05, dy=80)
S('S17', 16, (1.6, 11.1, 0.12), -22, 16, 0.85, None, -18, 16, 0.7, dy=80)
S('S18', 17, (4.25, 10.5, 0.3), -28, 14, 1.15, None, -22, 14, 0.95, dy=80)
S('S19', 18, (1.7, 11.1, 0.15), -34, 20, 1.3, None, -30, 20, 1.1, dy=80)
S('S20', 19, (1.8, 11.25, 0.12), 34, 18, 0.95, None, 30, 18, 0.8, dy=80)
S('S21', 20, (2.55, 10.8, 0.4), 22, 8, 1.4, None, 18, 8, 1.15, dy=80)
S('S22', 21, (3.9, 9.3, 0.5), -14, 10, 2.2, None, -8, 12, 1.8, dy=80)
S('S23', 22, (3.8, 10.4, 0.45), -8, 8, 2.3, None, -4, 8, 2.0, dy=80)
S('S24', 23, (4.0, 11.9, 0.5), -16, 20, 2.6, (4.0, 10.4, 0.4), -22, 29, 4.6, dy=80)
