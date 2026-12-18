# Camera keys per shot for Episode 101 (Leviticus 11): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15); Moses (3.2, 10.95) and Aaron (3.75, 11.05) south of the altar; the family table (4.7, 11.5) in the south yard; the flock around (1.6, 11.9);
# the camel (6.3, 11.25), the hare (5.5, 12.0) and the pig (3.25, 12.45); the pool (8.2, 8.4) with the fish; the dead branch with the four birds (0.25, 11.45); the barley patch (2.0, 10.5) with the locusts and the crickets; the carcass (0.75, 10.8) and the man who touches it, then stands apart at (-0.2, 12.1).
# Shots (40): see data101.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep101')
from data101 import B, CAMP, ST, DW
CAMS = {}
import clear101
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
            if all(not clear101.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (4.0, 9.6, .7), 0, 20, 3.4, (3.9, 10.0, .6), 0, 18, 2.7, dy=100)                                                             # 11:1 the LORD (the finished dwelling with the cloud; Moses and Aaron small in front)
S('S2', 1, (3.2, 10.95, .45), 30, 8, 1.2, (3.2, 10.95, .45), 20, 8, 1.0, dy=165)                                                       # 11:1 Moses
S('S3', 2, (3.75, 11.05, .45), -35, 8, 1.2, (3.75, 11.05, .45), -28, 8, 1.0, dy=165)                                                   # 11:1 and Aaron
S('S4', 3, (2.8, 11.6, .3), -80, 14, 3.6, (2.6, 11.6, .3), -72, 14, 3.2, dy=120)                                                         # 11:2 the living creatures (the flock and the table in the south yard, seen from the west)
S('S5', 4, (4.7, 11.5, .35), -25, 10, 1.5, (4.7, 11.5, .35), -18, 10, 1.25, dy=150)                                                    # 11:2 you may eat (the family at the table)
S('S6', 5, (1.8, 11.6, .3), 80, 12, 2.4, (1.9, 11.55, .3), 70, 12, 2.0, dy=130)                                                         # 11:3 land animals (the flock walks toward us)
S('S7', 6, (1.95, 11.55, .1), 20, 6, .9, (2.0, 11.55, .1), 12, 6, .7, dy=150)                                                          # 11:3 a divided hoof
S('S8', 7, (2.6, 11.85, .2), 30, 8, 1.0, (2.65, 11.9, .2), 22, 8, .8, dy=150)                                                          # 11:3 chews the cud
S('S9', 8, (6.3, 11.25, .4), -30, 12, 2.0, (6.3, 11.25, .4), -22, 12, 1.7, dy=135)                                                     # 11:4 the camel
S('S10', 9, (5.5, 12.0, .12), 10, 8, .9, (5.5, 12.0, .12), 2, 8, .7, dy=160)                                                           # 11:6 the hare
S('S11', 10, (6.3, 11.25, .1), -15, 6, 1.0, (6.3, 11.25, .1), -8, 6, .8, dy=160)                                                       # 11:4 no divided hoof (the camel's pad)
S('S12', 11, (5.9, 11.5, .3), -80, 18, 2.6, (5.9, 11.5, .3), -72, 18, 2.3, dy=125)                                                       # 11:4-6 so they are unclean
S('S13', 12, (3.25, 12.45, .3), -20, 8, 1.3, (3.25, 12.45, .3), -12, 8, 1.1, dy=150)                                                   # 11:7 the pig
S('S14', 13, (3.25, 12.45, .1), 10, 6, .9, (3.25, 12.45, .1), 4, 6, .75, dy=160)                                                       # 11:7 a divided hoof
S('S15', 14, (3.3, 12.4, .25), -45, 8, .9, (3.3, 12.4, .25), -36, 8, .8, dy=160)                                                       # 11:7 does not chew the cud
S('S16', 15, (4.6, 11.6, .3), -80, 12, 3.2, (4.6, 11.6, .3), -72, 12, 2.9, dy=120)                                                       # 11:7 so it is unclean (the camel, the hare and the pig)
S('S17', 16, (8.2, 8.4, .3), 70, 38, 2.0, (8.2, 8.4, .3), 62, 40, 1.8, dy=130)                                                         # 11:9 water creatures
S('S18', 17, (8.2, 8.45, .32), 60, 52, 1.3, (8.2, 8.45, .32), 52, 54, 1.1, dy=140)                                                        # 11:9 fins and scales (a silver fish leaps)
S('S19', 18, (8.2, 8.4, .3), 55, 54, 1.5, (8.2, 8.4, .3), 62, 56, 1.3, dy=140)                                                          # 11:10 those without (the dark fish)
S('S20', 19, (3.4, 8.1, 1.4), 0, 6, 2.8, (3.4, 8.1, 1.5), 10, 6, 2.5, dy=95)                                                           # 11:13 the birds (four dark birds circle over the camp)
S('S21', 20, (3.4, 8.1, 1.5), -15, 6, 2.4, (3.4, 8.1, 1.5), -22, 6, 2.1, dy=100)                                                       # 11:13 unclean
S('S22', 21, (0.25, 11.45, .55), 40, 6, .6, (0.25, 11.45, .55), 34, 6, .55, dy=165)                                                    # 11:13 the vulture
S('S23', 22, (0.02, 11.49, .37), 25, 6, .55, (0.02, 11.49, .37), 20, 6, .5, dy=170)                                                    # 11:14 the kite
S('S24', 23, (0.45, 11.41, .27), 5, 6, .5, (0.45, 11.41, .27), 0, 6, .45, dy=175)                                                      # 11:15 the crow
S('S25', 24, (-0.15, 11.35, .09), 10, 6, .55, (-0.15, 11.35, .09), 5, 6, .5, dy=175)                                                   # 11:16 the owl
S('S26', 25, (2.0, 10.5, .25), 30, 12, 1.7, (2.0, 10.5, .25), 22, 12, 1.4, dy=130)                                                       # 11:20-21 winged insects (the locusts on the barley)
S('S27', 26, (2.1, 10.45, .3), 20, 8, .55, (2.1, 10.45, .3), 12, 8, .45, dy=170)                                                        # 11:21 jointed legs
S('S28', 27, (2.0, 10.5, .3), 45, 10, 1.1, (2.0, 10.5, .3), 38, 10, 1.0, dy=150)                                                       # 11:21 hopping (locusts)
S('S29', 28, (1.65, 10.95, .06), 30, 8, .55, (1.65, 10.95, .06), 24, 8, .45, dy=150)                                                         # 11:22 crickets
S('S30', 29, (4.7, 11.5, .35), 15, 20, 1.3, (4.7, 11.5, .35), 8, 22, 1.1, dy=150)                                                      # 11:22 may be eaten (the plate of roasted locusts)
S('S31', 30, (0.75, 10.8, .1), 25, 10, 1.1, (0.75, 10.8, .1), 18, 10, .95, dy=140)                                                       # 11:24 touching the carcass
S('S32', 31, (1.5, 11.0, .35), 35, 8, 1.9, (1.3, 11.0, .35), 28, 8, 1.6, dy=125)                                                       # 11:24 of an unclean animal (the man comes)
S('S33', 32, (0.95, 10.9, .25), 50, 8, 1.4, (0.95, 10.9, .25), 42, 8, 1.2, dy=150)                                                      # 11:24 makes a person unclean (he touches it)
S('S34', 33, (-0.2, 12.1, .4), 55, 6, 1.4, (-0.2, 12.1, .4), 47, 6, 1.2, dy=140)                                                        # 11:24 until evening (he stands apart at sunset)
S('S35', 34, (3.5, 10.4, .55), 5, 20, 2.8, (3.5, 10.4, .55), 0, 18, 2.5, dy=105)                                                       # 11:44 I am the LORD your God (the dwelling, Moses and Aaron)
S('S36', 35, (3.2, 10.95, .5), 30, 8, 1.0, (3.2, 10.95, .5), 22, 8, .9, dy=170)                                                        # 11:44 make yourselves holy (Moses)
S('S37', 36, (3.5, 11.0, .45), -10, 8, 1.6, (3.5, 11.0, .45), -4, 8, 1.4, dy=150)                                                      # 11:44 because I am holy
S('S38', 37, (3.5, 11.6, .4), -80, 14, 3.8, (3.5, 11.6, .4), -72, 14, 3.5, dy=115)                                                       # 11:45 I brought you up from Egypt (people walk in the camp)
S('S39', 38, (4.7, 11.5, .35), -20, 12, 1.4, (4.7, 11.5, .35), -12, 12, 1.2, dy=150)                                                   # 11:45 to be your God (the lit lamp at the table)
S('S40', 39, (4.3, 10.0, .55), 0, 30, 3.0, (4.3, 9.7, .6), 0, 30, 3.9, dy=105)                                                         # dusk (the camp and the table, a slow pull back)
