# Camera keys per shot for Episode 97 (Leviticus 7): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the herd and the flock to the east;
# the cloth of the first family (3.35, 11.8) with the giver (2.95), his wife (3.75) and their child (3.35, 11.47); the cloth of the second family (1.2, 11.8) to the west; the priest at the altar (4.0, 10.58); the man with the raised hand (4.45, 10.95); the door of the tent (3.78, 9.42); the clean place (-1.15, 10.65); the three priests in the holy place (z 9.95-10.6).
# Shots: S1 hook, S2 told, S3 law, S4 holy, S5 priests, S6 place, S7 communion, S8 thanks, S9 loaves, S10 cakes, S11 oil, S12 meat, S13 eaten, S14 day, S15 none, S16 morning, S17 vow, S18 freewill, S19 thatday, S20 leftover, S21 nextday, S22 third, S23 burned, S24 noteaten,
# S25 forbids, S26 fat, S27 neither, S28 receive, S29 breastthigh, S30 sacrifices, S31 due, S32 israelites, S33 laws, S34 gave, S35 sinai, S36 commanded, S37 offerings, S38 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep97')
from data97 import B, CAMP, ST, DW
CAMS = {}
import clear97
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
            if all(not clear97.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (3.9, 11.15, .28), 4, 5, .9, (3.9, 11.15, .30), 12, 6, .7, dy=170)                                                  # a child holds up a loaf (the hook)
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                  # 7:1 the LORD gave Moses (Moses at the door)
S('S3', 2, (4.0, 10.5, .3), -20, 7, 1.0, (4.0, 10.5, .32), -12, 7, .8, dy=160)                                               # 7:1 the law of the guilt offering (Aaron at the altar with the portions)
S('S4', 3, (4.0, 9.0, .62), -8, 12, 1.5, (4.0, 9.0, .7), -4, 16, 1.0, dy=150)                                                # 7:1 it is most holy (the cloud over the tent)
S('S5', 4, (3.95, 10.1, .32), -14, 7, 1.9, (4.0, 10.1, .32), -8, 7, 1.6, dy=150)                                             # 7:6 the priests eat it
S('S6', 5, (4.0, 9.8, .55), 0, 10, 2.6, (4.0, 9.6, .6), 0, 10, 2.2, dy=110)                                                  # 7:6 in a holy place
M('S7', 6, [(B[6], (5.0, 12.0, .25), -70, 8, 1.5), (E(6), (3.9, 11.9, .25), -62, 8, 1.2)], dy=150)                              # 7:11 the communion sacrifice (the families come)
S('S8', 7, (3.2, 11.7, .35), 24, 6, 1.1, (3.2, 11.7, .35), 16, 6, .9, dy=170)                                                # 7:12 a thanksgiving (the giver lifts his hands)
S('S9', 8, (3.3, 11.75, .34), -30, 6, .8, (3.3, 11.75, .34), -22, 6, .7, dy=180)                                             # 7:12 the giver brings loaves (the tray in his hands)
S('S10', 9, (3.45, 11.8, .06), 30, 24, .55, (3.45, 11.8, .06), 22, 24, .45, dy=190)                                          # 7:12 and flat cakes (on the cloth)
S('S11', 10, (3.5, 11.8, .12), -28, 12, .55, (3.5, 11.8, .12), -20, 12, .45, dy=190)                                         # 7:12 mixed with oil (the oil is poured)
S('S12', 11, (3.35, 11.75, .2), -15, 10, 1.15, (3.35, 11.75, .2), -8, 10, .95, dy=170)                                       # 7:15 the meat of the thanksgiving offering (the family sits at the cloth)
S('S13', 12, (3.35, 11.7, .25), 22, 8, .85, (3.35, 11.7, .25), 14, 8, .7, dy=180)                                            # 7:15 must be eaten (they eat)
S('S14', 13, (3.6, 11.2, .4), -30, 12, 2.2, (3.6, 11.2, .4), -24, 12, 1.9, dy=110)                                             # 7:15 on the day it is offered (midday over the yard)
S('S15', 14, (3.35, 11.8, .08), 20, 18, .5, (3.35, 11.8, .08), 12, 18, .42, dy=190)                                          # 7:15 none may be left (the empty platter)
M('S16', 15, [(B[15], (2.4, 12.0, .3), 20, 5, 1.4), (E(15), (1.4, 12.1, .3), 24, 5, 1.3)], dy=140)                              # 7:15 until morning (the family goes home in the night)
S('S17', 16, (4.35, 10.8, .3), -18, 8, .85, (4.35, 10.8, .3), -10, 8, .7, dy=180)                                            # 7:16 a vow offering (the raised hand)
S('S18', 17, (1.0, 11.65, .3), 28, 7, .8, (1.0, 11.65, .3), 20, 7, .7, dy=180)                                               # 7:16 or a freewill offering (a loaf given to a child)
S('S19', 18, (1.2, 11.8, .2), 28, 9, 1.1, (1.2, 11.8, .2), 20, 9, .95, dy=170)                                               # 7:16 may be eaten that day
S('S20', 19, (1.2, 11.8, .12), 30, 12, .65, (1.2, 11.8, .12), 22, 12, .55, dy=190)                                           # 7:16 what is left over (the cloth over the platter, dusk)
S('S21', 20, (1.2, 11.8, .18), 28, 10, .8, (1.2, 11.8, .18), 20, 10, .7, dy=180)                                             # 7:16 the next day (they eat what was kept)
S('S22', 21, (1.2, 11.7, .15), 26, 12, .7, (1.2, 11.7, .15), 18, 12, .6, dy=190)                                             # 7:17 on the third day (a small piece is left)
M('S23', 22, [(B[22], (0.5, 11.2, .25), 50, 6, 1.1), (E(22), (-0.5, 10.9, .25), 56, 6, .95)], dy=150)                           # 7:17 it must be burned
S('S24', 23, (-0.7, 10.9, .3), 52, 6, .85, (-0.7, 10.9, .3), 44, 6, .7, dy=170)                                              # 7:18 and not eaten (he steps back with open hands)
S('S25', 24, (4.1, 10.6, .35), -28, 8, .9, (4.1, 10.6, .38), -20, 8, .75, dy=170)                                            # 7:23 the LORD forbids (Aaron's raised hand; the glory)
S('S26', 25, (4.0, 10.15, .4), 14, 16, .65, (4.0, 10.15, .45), 8, 16, .55, dy=180)                                           # 7:23-25 the fat (on the altar fire)
S('S27', 26, (3.35, 11.55, .28), 22, 7, .85, (3.35, 11.55, .28), 14, 7, .7, dy=170)                                          # 7:26-27 you shall eat neither the fat nor the blood
S('S28', 27, (3.95, 10.85, .32), -20, 7, 1.0, (3.95, 10.85, .32), -12, 7, .85, dy=170)                                       # 7:30-31 the priests receive (the platter into the open hands)
S('S29', 28, (4.0, 10.62, .26), -22, 16, .42, (4.0, 10.62, .26), -14, 16, .36, dy=200)                                       # 7:31-32 the breast and the right thigh
S('S30', 29, (4.0, 10.3, .4), 0, 9, 1.3, (4.0, 10.2, .45), 0, 10, 1.1, dy=150)                                               # 7:32 of the communion sacrifices (the priests lift the platter toward the tent)
S('S31', 30, (2.4, 10.85, .3), 66, 7, 1.6, (2.5, 10.85, .3), 58, 7, 1.5, dy=150)                                           # 7:34 a lasting due (the line of families with their platters)
S('S32', 31, (3.4, 11.0, .4), -25, 24, 3.0, (3.4, 11.0, .4), -18, 24, 2.6, dy=100)                                           # 7:34 from the Israelites (the camp)
S('S33', 32, (3.85, 9.4, .3), -18, 8, 1.2, (3.85, 9.4, .3), -10, 8, 1.0, dy=140)                                             # 7:37 these are the laws (Moses at the door)
S('S34', 33, (3.85, 9.45, .4), 24, 6, .9, (3.85, 9.45, .45), 16, 6, .75, dy=160)                                             # 7:38 the LORD gave Moses (the glory on Moses)
S('S35', 34, (5.0, 5.5, 1.3), 0, 18, 3.6, (5.0, 5.5, 1.4), -6, 18, 3.2, dy=100)                                              # 7:38 on Mount Sinai (the mountain over the camp)
S('S36', 35, (3.8, 11.0, .4), -10, 17, 2.4, (3.8, 11.0, .4), -4, 17, 2.0, dy=120)                                              # 7:38 on the day he commanded Israel (the people gather)
S('S37', 36, (4.0, 10.9, .35), -18, 8, 1.8, (4.0, 10.9, .38), -10, 8, 1.5, dy=140)                                           # 7:38 to bring their offerings (the families come to the altar)
M('S38', 37, [(B[37], (4.0, 10.0, .5), 0, 10, 1.8), (61.9, (4.0, 9.6, .5), 0, 12, 2.6), (E(37), (4.0, 9.2, 1.0), 0, 12, 3.0)], dy=90)   # the cloud over the tent
