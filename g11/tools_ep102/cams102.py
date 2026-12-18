# Camera keys per shot for Episode 102 (Leviticus 12): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15); Moses (3.2, 10.95) and Aaron (3.75, 11.05) south of the altar;
# the home of the mother of the son (5.25, 11.55) with the row of seven stones (z 12.05, x 3.4-4.6), the white eighth stone (4.85, 12.05) and the row of thirty-three stones (z 12.22, x 4.9-1.7); the home of the mother of the daughter (1.2, 10.7) with the rows of fourteen (z 11.4-11.55) and sixty-six stones (z 11.85-12.09);
# the priest (3.75, 10.8) and the woman with her offering (4.4, 11.3) south-east of the altar.
# Shots (40): see data102.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep102')
from data102 import B, CAMP, ST, DW
CAMS = {}
import clear102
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
            if all(not clear102.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (4.0, 9.6, .7), 0, 20, 3.4, (3.9, 10.0, .6), 0, 18, 2.7, dy=100)                                                           # 12:1 the LORD (the finished dwelling with the cloud)
S('S2', 1, (3.2, 10.95, .45), 30, 8, 1.2, (3.2, 10.95, .45), 20, 8, 1.0, dy=165)                                                       # 12:1 Moses
S('S3', 2, (3.2, 11.4, .4), -78, 14, 4.2, (3.2, 11.4, .4), -70, 14, 3.8, dy=115)   # 12:2 the Israelites (the yard with the two homes)
S('S4', 3, (5.25, 11.6, .35), -45, 12, 1.7, (5.25, 11.6, .33), -38, 12, 1.5, dy=140)   # 12:2 a woman who gives birth (the mother and her newborn)
S('S5', 4, (5.2, 11.78, .2), 10, 14, .7, (5.2, 11.78, .2), 6, 14, .6, dy=150)                                                          # 12:2 a son (the baby in the cloth)
S('S6', 5, (4.5, 10.9, .4), -80, 12, 4.6, (4.5, 10.9, .4), -74, 12, 4.2, dy=125)   # 12:2 unclean (the mother apart, the dwelling behind)
S('S7', 6, (4.0, 12.05, .12), -45, 22, 1.7, (4.0, 12.05, .12), -35, 22, 1.5, dy=150)   # 12:2 seven days (the seven stones)
S('S8', 7, (5.55, 11.7, .4), -30, 8, 1.3, (5.55, 11.7, .4), -24, 8, 1.1, dy=160)                                                       # 12:2 as in her monthly period (the older woman sits with her)
S('S9', 8, (4.6, 12.05, .1), -45, 14, 1.2, (4.7, 12.05, .1), -38, 14, .9, dy=150)   # 12:3 the eighth day (the white stone at dawn)
S('S10', 9, (4.72, 11.72, .42), -25, 8, 1.1, (4.72, 11.72, .42), -18, 8, .9, dy=165)                                                     # 12:3 the baby boy (the father lifts him)
S('S11', 10, (4.72, 11.72, .4), -50, 12, 2.2, (4.72, 11.72, .4), -44, 12, 1.9, dy=135)   # 12:3 circumcised (the family gathers around the child)
S('S12', 11, (5.2, 11.6, .38), 0, 8, 1.2, (5.2, 11.6, .38), 0, 8, 1.0, dy=160)                                                         # 12:4 she waits (the mother at home)
S('S13', 12, (3.3, 12.22, .1), -68, 24, 3.4, (3.3, 12.22, .1), -62, 24, 3.0, dy=140)   # 12:4 thirty-three more days (the row of stones)
S('S14', 13, (5.2, 11.6, .4), -35, 10, 1.4, (5.2, 11.6, .4), -28, 10, 1.2, dy=160)                                                     # 12:4 her purification (the mother, at rest)
S('S15', 14, (4.0, 10.2, .25), 15, 12, 1.5, (4.0, 10.2, .25), 10, 12, 1.3, dy=150)                                                     # 12:4 not to touch (the altar)
S('S16', 15, (4.0, 9.3, .4), 0, 12, 1.4, (4.0, 9.3, .4), 0, 12, 1.2, dy=150)                                                           # 12:4 anything holy (the lampstand in the dwelling)
S('S17', 16, (4.8, 10.9, .45), -60, 10, 3.2, (4.8, 10.9, .45), -55, 10, 3.0, dy=135)   # 12:4 the sanctuary (the mother looks toward it)
S('S18', 17, (2.0, 12.22, .1), -50, 16, 1.3, (2.0, 12.22, .1), -44, 16, 1.1, dy=150)   # 12:4 until the days are complete (the last stones)
S('S19', 18, (1.2, 10.75, .4), 25, 10, 1.7, (1.2, 10.75, .4), 18, 10, 1.4, dy=150)                                                     # 12:5 a daughter (the second mother and her newborn)
S('S20', 19, (1.2, 11.48, .1), -45, 22, 1.9, (1.2, 11.48, .1), -40, 22, 1.7, dy=150)   # 12:5 doubled (the second row of seven)
S('S21', 20, (1.2, 11.48, .1), -30, 18, 1.5, (1.2, 11.48, .1), -24, 18, 1.3, dy=150)   # 12:5 two weeks (fourteen stones)
S('S22', 21, (0.1, 11.97, .1), -72, 24, 3.4, (0.1, 11.97, .1), -66, 24, 3.0, dy=140)   # 12:5 sixty-six days (the long rows)
S('S23', 22, (5.2, 11.6, .5), -25, 8, 1.3, (5.2, 11.6, .5), -18, 8, 1.2, dy=160)                                                       # 12:6 the days are complete (the mother rises)
S('S24', 23, (5.75, 11.95, .2), -40, 12, 1.4, (5.75, 11.95, .2), -34, 12, 1.2, dy=150)   # 12:6 a yearling lamb
S('S25', 24, (4.0, 10.15, .25), -20, 12, 1.8, (4.0, 10.15, .25), -14, 12, 1.6, dy=150)                                                 # 12:6 a burnt offering (the altar)
S('S26', 25, (5.0, 11.5, .3), 24, 8, .9, (4.9, 11.45, .3), 18, 8, .8, dy=165)                                                         # 12:6 a pigeon (the basket)
S('S27', 26, (4.85, 11.45, .3), 30, 12, .6, (4.8, 11.43, .3), 24, 12, .5, dy=150)                                                     # 12:6 a turtledove
S('S28', 27, (4.7, 11.35, .3), -25, 8, 1.2, (4.65, 11.33, .3), -18, 8, 1.0, dy=150)                                                    # 12:6 a purification offering (the lamb and the basket)
S('S29', 28, (3.75, 10.8, .5), 20, 6, 1.1, (3.75, 10.8, .5), 14, 6, .95, dy=160)                                                       # 12:6 the priest
S('S30', 29, (4.1, 10.9, .4), -50, 12, 2.6, (4.1, 10.9, .4), -44, 12, 2.3, dy=130)   # 12:6 the entrance (the woman, the priest and the altar)
S('S31', 30, (4.0, 9.4, .6), 10, 14, 2.6, (4.0, 9.4, .6), 14, 14, 2.9, dy=105)                                                         # 12:6 the tent of meeting (the dwelling with the cloud)
S('S32', 31, (4.05, 11.05, .45), -35, 6, 1.2, (4.05, 11.05, .45), -28, 6, 1.0, dy=165)                                                 # 12:7 the priest makes atonement for her
S('S33', 32, (4.4, 11.3, .45), 25, 6, 1.0, (4.4, 11.3, .45), 18, 6, .85, dy=170)                                                       # 12:7 she is clean (she lifts her head)
S('S34', 33, (4.2, 11.1, .45), -40, 10, 2.2, (4.2, 11.1, .45), -34, 10, 2.0, dy=140)   # 12:7 again (the mother with her child in the light)
S('S35', 34, (4.9, 11.4, .4), -20, 8, 1.5, (4.6, 11.3, .4), -14, 8, 1.3, dy=150)                                                       # 12:8 if she cannot afford a lamb (the poorer woman comes)
S('S36', 35, (4.6, 11.3, .3), -28, 12, .6, (4.6, 11.3, .3), -22, 12, .5, dy=150)                                                         # 12:8 two turtledoves
S('S37', 36, (4.55, 11.3, .3), -32, 12, .6, (4.55, 11.3, .3), -26, 12, .5, dy=150)                                                     # 12:8 or two pigeons
S('S38', 37, (4.1, 11.0, .45), 30, 6, 1.2, (4.1, 11.0, .45), 24, 6, 1.0, dy=165)                                                       # 12:8 the priest makes atonement (the poorer woman)
S('S39', 38, (4.4, 11.3, .45), -25, 6, 1.0, (4.4, 11.3, .45), -18, 6, .85, dy=170)                                                     # 12:8 for her too (she looks up)
S('S40', 39, (5.0, 11.7, .35), -64, 12, 2.6, (5.0, 11.7, .35), -58, 12, 3.0, dy=130)   # dusk (the home, a slow pull back)
