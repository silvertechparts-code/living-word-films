# Camera keys per shot for Episode 104 (Leviticus 14): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15); the priest at the altar (3.75, 11.05) and the place of the offering before him (4.16, 11.12);
# outside the camp (east): the lone shelter (8.4, 10.45), the low rock (7.95, 10.85), the priest outside the camp (7.2, 11.12), the healed man (7.85, 11.0), the flat stone (7.2, 11.4) with the cage (7.0, 11.38), the basin (7.2, 11.36), the cedar (7.26, 11.51), the yarn (7.4, 11.48), the hyssop (7.14, 11.51);
# the washing pond (8.2, 8.4); his tent (ring tent 1, 6.25, 10.44) and the place where he sits (7.0, 10.3) with the seven shoots (z 10.93, x 6.5-7.25).
# Shots (44): see data104.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep104')
from data104 import B, CAMP, ST, DW
CAMS = {}
import clear104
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
            if all(not clear104.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)


S('S1', 0, (4.0, 9.6, .7), 0, 20, 3.4, (3.9, 10.0, .6), 0, 18, 2.7, dy=100)                                                           # 14:1 the LORD (the finished dwelling with the cloud)
S('S2', 1, (3.75, 11.05, .45), -8, 8, 1.1, (3.75, 11.05, .45), -4, 8, .95, dy=165)                                                      # 14:1 the law (the priest listens)
S('S3', 2, (7.95, 10.85, .3), -50, 8, .85, (7.95, 10.85, .3), -44, 8, .72, dy=160)                                                      # 14:1 a skin disease is healed (the man on the rock, his arm)
S('S4', 3, (4.3, 11.2, .35), 10, 8, 2.0, (6.0, 11.4, .35), 14, 8, 1.8, dy=140)                                                          # 14:2 the priest goes out to the person
S('S5', 4, (7.4, 11.0, .4), -28, 14, 1.9, (7.5, 11.0, .4), -22, 14, 1.7, dy=135)                                                              # 14:3 outside the camp (he arrives at the man before his shelter)
S('S6', 5, (7.55, 11.05, .35), -10, 8, 1.5, (7.55, 11.05, .35), -6, 8, 1.3, dy=145)                                                     # 14:4 if he is healed (the two men)
S('S7', 6, (7.2, 11.12, .45), 50, 6, .75, (7.2, 11.12, .45), 45, 6, .65, dy=165)                                                         # 14:4 the priest orders
S('S8', 7, (7.0, 11.38, .17), 5, 12, .5, (7.0, 11.38, .17), 8, 12, .45, dy=150)                                                          # 14:4 two live clean birds (the cage)
S('S9', 8, (7.26, 11.51, .12), 0, 25, .42, (7.26, 11.51, .12), 4, 25, .36, dy=150)                                                       # 14:4 cedar
S('S10', 9, (7.4, 11.48, .1), 0, 28, .34, (7.4, 11.48, .1), -4, 28, .3, dy=150)                                                         # 14:4 scarlet yarn
S('S11', 10, (7.14, 11.51, .12), 0, 25, .36, (7.2, 11.5, .1), 0, 28, .6, dy=150)                                                         # 14:4 hyssop (and the three together)
S('S12', 11, (7.1, 11.3, .3), 15, 10, .62, (7.1, 11.3, .3), 20, 10, .55, dy=150)                                                         # 14:5 one bird (the priest takes it from the cage)
S('S13', 12, (7.2, 11.36, .17), 10, 18, .5, (7.2, 11.36, .17), 14, 18, .44, dy=150)                                                      # 14:5 is killed over fresh water (the basin; nothing is shown)
S('S14', 13, (7.2, 11.3, .3), 20, 10, .8, (7.2, 11.3, .3), 16, 10, .7, dy=150)                                                          # 14:6 the priest dips the live bird
S('S15', 14, (7.2, 11.3, .33), 20, 8, .46, (7.2, 11.3, .33), 15, 8, .4, dy=155)                                                         # 14:6 with cedar, yarn and hyssop (the bundle in his hands)
S('S16', 15, (7.2, 11.34, .2), 8, 16, .5, (7.2, 11.34, .2), 12, 16, .44, dy=150)                                                         # 14:6 in the blood (the second dip)
S('S17', 16, (7.6, 11.05, .38), -60, 8, 1.0, (7.6, 11.05, .38), -55, 8, .9, dy=150)                                                      # 14:7 sprinkles him (over the priest's shoulder)
S('S18', 17, (7.5, 11.05, .4), 0, 10, 1.7, (7.5, 11.05, .4), 4, 10, 1.5, dy=140)                                                         # 14:7 seven times (the drops)
S('S19', 18, (7.5, 11.05, .4), -20, 6, 1.2, (7.5, 11.05, .4), -14, 6, 1.0, dy=155)                                                      # 14:7 he declares him clean
S('S20', 19, (7.4, 11.1, .3), 80, 8, .55, (7.4, 11.1, .3), 74, 8, .5, dy=155)                                                            # 14:7 and lets the living bird (in his hand)
S('S21', 20, (7.3, 11.0, .45), 60, 5, .9, (7.0, 10.8, .8), 58, 8, 1.3, dy=150)                                                           # 14:7 fly (it takes off)
M('S22', 21, [(30.6, (6.3, 10.4, 1.2), 85, 8, 1.4), (31.6, (4.7, 9.3, 1.9), 88, 10, 1.7), (32.4, (2.4, 7.8, 2.6), 90, 12, 2.0), (33.0, (-0.2, 6.2, 3.2), 92, 14, 2.4)], dy=130, lock=True)   # 14:7 into the open country (the bird over the camp)
S('S23', 22, (7.8, 8.85, .2), 75, 16, 1.3, (7.8, 8.85, .2), 80, 16, 1.1, dy=150)                                                          # 14:8 he washes (his clothes at the pond)
S('S24', 23, (7.75, 8.9, .45), 70, 5, .5, (7.75, 8.9, .45), 76, 5, .45, dy=165)                                                            # 14:9 shaves (his head)
S('S25', 24, (8.0, 8.7, .3), 65, 12, 1.1, (8.0, 8.7, .3), 70, 12, .9, dy=150)                                                              # 14:9 bathes (in the pond)
S('S26', 25, (7.6, 9.3, .3), 20, 8, 1.8, (7.1, 10.1, .3), 20, 8, 1.6, dy=140)                                                            # 14:9 he may enter the camp
S('S27', 26, (7.0, 10.3, .25), 5, 8, 1.1, (7.0, 10.3, .25), 9, 8, .95, dy=150)                                                           # 14:9 but must stay outside his tent
S('S28', 27, (7.0, 10.6, .25), 0, 10, 1.6, (6.9, 10.6, .25), 4, 12, 2.2, dy=140)                                                          # 14:9 for seven days (the seven shoots)
S('S29', 28, (5.5, 10.3, .5), 10, 14, 4.5, (5.4, 10.4, .5), 8, 12, 3.8, dy=120)                                                           # 14:10 on the eighth day (dawn over the camp)
S('S30', 29, (6.6, 11.0, .3), 5, 8, 1.8, (5.9, 11.25, .3), 8, 8, 1.6, dy=140)                                                            # 14:10 he brings lambs
S('S31', 30, (5.8, 11.27, .3), -75, 10, .5, (5.0, 11.26, .3), -72, 10, .46, dy=150)                                                        # 14:10 flour (the tray)
S('S32', 31, (5.0, 11.25, .3), -75, 10, .46, (4.4, 11.17, .3), -70, 10, .42, dy=150)                                                        # 14:10 oil (the jar)
S('S33', 32, (3.95, 11.1, .38), 0, 8, 1.1, (3.95, 11.1, .38), 4, 8, .9, dy=150)                                                          # 14:14 the priest puts (two men at the altar)
S('S34', 33, (3.95, 11.05, .32), 20, 12, .46, (3.95, 11.05, .32), 14, 12, .4, dy=155)                                                    # 14:14 blood and oil (the bowl)
S('S35', 34, (4.1, 11.12, .49), -62, 4, .5, (4.1, 11.12, .49), -56, 4, .44, dy=165)                                                         # 14:14 his right ear
S('S36', 35, (4.0, 11.15, .28), -50, 12, .42, (4.0, 11.15, .28), -44, 12, .38, dy=155)                                                  # 14:14 his right thumb
S('S37', 36, (4.07, 11.24, .03), -40, 20, .46, (4.07, 11.24, .03), -34, 20, .4, dy=150)                                                 # 14:14 and toe
S('S38', 37, (6.0, 11.9, .3), 0, 13, 1.4, (5.6, 11.75, .3), 4, 13, 1.25, dy=145)                                                          # 14:21 if he is poor (he waits in the yard)
S('S39', 38, (5.5, 11.7, .3), 15, 13, 1.25, (5.0, 11.5, .3), 12, 13, 1.1, dy=145)                                                           # 14:21 one lamb
S('S40', 39, (4.6, 11.35, .32), -55, 8, .5, (4.55, 11.32, .32), -50, 8, .46, dy=150)                                                       # 14:22 two turtledoves or pigeons (the basket)
S('S41', 40, (4.3, 11.2, .35), -45, 8, 1.3, (4.3, 11.2, .35), -40, 8, 1.1, dy=150)                                                         # 14:22 instead (he offers them)
S('S42', 41, (4.2, 11.2, .38), -45, 3, 1.1, (4.2, 11.2, .38), -40, 3, .9, dy=160)                                                       # 14:20 the priest makes atonement (low angle, the raised hand)
S('S43', 42, (4.5, 11.3, .4), -30, 6, 1.0, (4.5, 11.3, .4), -26, 6, .8, dy=160)                                                           # 14:20 and he is clean (he rises, the light)
S('S44', 43, (4.6, 11.2, .4), -92, 20, 3.0, (4.7, 11.0, .5), -100, 24, 4.8, dy=130)                                                           # 14:20 welcomed (slow pull-back in the evening light)
