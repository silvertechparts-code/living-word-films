# Camera keys per shot for Episode 105 (Leviticus 15): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar (4.0, 10.15), the priest at the altar (3.75, 11.05) and the place of the offering before him (4.16, 11.12);
# the man's tent (ring tent 1, 6.25, 10.44) with his stool (7.0, 10.3) and his bed mat (7.45, 10.62), the washing basin (6.55, 11.3), the seven lamps (6.35, 10.95), the pond (8.2, 8.4) with the edge where he washes (7.75, 8.9);
# the woman's tent (ring tent 5, 0.98, 9.07) with her stool (1.5, 9.85), her bed mat (1.0, 10.35), her basin (1.95, 10.1), her lamps (0.65, 10.0). Tents 2, 3 and 4 (south) are hidden.
# Shots (35): see data105.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep105')
from data105 import B, CAMP, ST, DW
CAMS = {}
import clear105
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
            if all(not clear105.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)



S('S1', 0, (4.0, 9.5, .6), 0, 18, 4.8, (4.0, 9.7, .6), 0, 16, 3.8, dy=100)                                                                   # 15:1 the LORD spoke (the dwelling at dusk, the lamps lit)
S('S2', 1, (4.0, 9.2, .1), 0, 36, 5.2, (4.0, 9.2, .1), 6, 34, 4.6, dy=110)                                                                 # 15:1 the camp, a path of light to every doorway
S('S3', 2, (7.0, 10.3, .38), 30, 8, 1.1, (7.0, 10.3, .38), 35, 8, .95, dy=150)                                                              # 15:2 a person is unclean (the man at the door of his tent)
S('S4', 3, (6.9, 10.2, .42), 70, 6, 1.05, (6.7, 10.2, .42), 76, 6, .95, dy=145)                                                                # for worship (he looks toward the dwelling)
S('S5', 4, (7.0, 10.3, .4), -20, 10, 1.0, (7.0, 10.3, .4), -15, 10, .85, dy=145)                                                            # 15:2 a man with a discharge is unclean
S('S6', 5, (7.0, 10.32, .18), 40, 14, .6, (7.0, 10.32, .18), 46, 14, .5, dy=150)                                                            # 15:4 whatever he sits on (the stool)
S('S7', 6, (7.45, 10.62, .05), 30, 28, .7, (7.45, 10.62, .05), 36, 28, .62, dy=150)                                                         # 15:4 or lies on (the bed mat)
S('S8', 7, (7.4, 10.9, .3), 78, 8, .8, (7.4, 10.9, .3), 72, 8, .7, dy=150)                                                                  # 15:5 whoever touches it
S('S9', 8, (6.7, 11.27, .3), -35, 10, .8, (6.7, 11.27, .3), -30, 10, .7, dy=140)                                                           # 15:5 must wash (at the basin)
S('S10', 9, (6.85, 10.75, .35), 75, 8, 1.7, (6.8, 10.75, .35), 70, 8, 2.3, dy=140)                                                               # 15:5 and is unclean until evening
S('S11', 10, (7.0, 10.3, .38), 20, 8, 1.0, (7.0, 10.3, .38), 24, 8, .9, dy=150)                                                             # 15:13 when he is cleansed (morning)
S('S12', 11, (6.4, 10.95, .12), 78, 24, 1.1, (6.4, 10.95, .12), 84, 24, .95, dy=100)                                                            # 15:13 he waits seven days (the seven lamps)
S('S13', 12, (7.8, 8.85, .25), 75, 16, 1.2, (7.8, 8.85, .25), 80, 16, 1.0, dy=150)                                                          # 15:13 washes his clothes (at the pond)
S('S14', 13, (8.0, 8.7, .3), 65, 12, 1.1, (8.0, 8.7, .3), 70, 12, .9, dy=150)                                                               # 15:13 bathes in fresh water
S('S15', 14, (5.5, 10.3, .5), 10, 14, 4.5, (5.4, 10.4, .5), 8, 12, 3.8, dy=120)                                                             # 15:14 on the eighth day (dawn over the camp)
S('S16', 15, (6.6, 10.8, .3), 20, 8, 1.2, (6.2, 11.0, .3), 20, 8, 1.1, dy=145)                                                              # 15:14 he brings (he leaves his tent with the basket)
S('S17', 16, (6.3, 10.95, .25), -60, 8, .5, (4.75, 11.2, .25), -60, 8, .48, dy=150)                                                         # 15:14 two turtledoves or pigeons (the basket)
S('S18', 17, (3.95, 11.1, .38), 0, 8, 1.1, (3.95, 11.1, .38), 4, 8, .9, dy=150)                                                             # 15:14 to the priest (the two men face to face)
S('S19', 18, (3.95, 11.05, .38), -30, 3, 1.0, (3.95, 11.05, .38), -26, 3, .85, dy=155)                                                      # 15:15 who offers them for him
S('S20', 19, (1.85, 10.2, .3), 75, 10, .9, (1.85, 10.2, .3), 68, 10, .8, dy=150)                                                            # 15:19 a woman's monthly period (she rinses a cloth)
S('S21', 20, (1.6, 9.95, .32), -10, 8, .95, (1.5, 9.85, .3), -6, 8, .8, dy=145)                                                            # 15:19 unclean for seven days (she sits at her door)
S('S22', 21, (1.0, 10.35, .05), -30, 28, .7, (1.0, 10.35, .05), -24, 28, .62, dy=150)                                                       # 15:20 the same rules (her bed mat)
S('S23', 22, (1.25, 10.1, .2), 20, 12, 1.0, (1.25, 10.1, .2), 24, 12, .9, dy=150)                                                           # 15:20-23 for bed and seat
S('S24', 23, (1.5, 9.85, .38), 40, 8, 1.0, (1.5, 9.85, .38), 46, 8, .85, dy=150)                                                            # 15:25 a flow outside her period
M('S25', 24, [(39.1, (1.5, 9.85, .38), 35, 8, 1.0), (42.6, (2.5, 9.6, .45), 55, 10, 3.2)], dy=140)                                          # 15:25 as long as it lasts (slow pull-back)
S('S26', 25, (1.5, 9.85, .45), 30, 8, 1.1, (1.5, 9.85, .45), 34, 8, .95, dy=150)                                                            # 15:28 when it stops (dawn)
S('S27', 26, (0.65, 10.0, .1), -55, 22, 1.0, (0.7, 10.0, .1), -50, 22, .9, dy=150)                                                              # 15:28 she waits seven days (the lamps)
S('S28', 27, (2.2, 10.4, .3), 40, 8, 1.2, (3.4, 11.45, .3), 40, 8, 1.0, dy=145)                                                            # 15:29 then brings (she walks to the priest)
M('S29', 28, [(47.0, (3.6, 11.6, .25), -45, 8, .6), (48.1, (4.3, 11.45, .25), -45, 8, .55)], dy=150)                                           # 15:29 two turtledoves or pigeons
S('S30', 29, (4.05, 11.13, .38), -45, 4, 1.0, (4.05, 11.13, .38), -40, 4, .85, dy=160)                                                      # 15:30 the priest makes atonement for her
S('S31', 30, (4.0, 9.6, .5), 0, 18, 4.2, (4.0, 9.6, .5), 0, 16, 3.6, dy=100)                                                                # 15:31 the LORD said (the dwelling at dusk)
S('S32', 31, (4.0, 9.2, .1), 10, 38, 5.2, (4.0, 9.2, .1), 0, 34, 4.6, dy=110)                                                               # 15:31 keep the Israelites apart (the ring of tents)
S('S33', 32, (6.0, 10.0, .35), 60, 10, 2.4, (5.6, 10.0, .35), 52, 10, 2.2, dy=140)                                                          # 15:31 so that they do not die (the doorways)
S('S34', 33, (4.0, 8.6, .5), 0, 10, 2.4, (4.0, 8.7, .5), 0, 10, 2.0, dy=110)                                                                # 15:31 by defiling my dwelling
M('S35', 34, [(58.9, (4.0, 9.2, .5), 0, 14, 3.2), (62.9, (4.0, 9.0, .7), 0, 24, 5.4)], dy=120)                                              # 15:31 in their midst (the light on every doorway)
