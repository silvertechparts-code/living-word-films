# Camera keys per shot for Episode 95 (Leviticus 5): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the herd to the west, the flock to the east;
# the witness (3.95, 11.8) with the two who argue to the west of him, the carcass (5.0, 11.95), the man of the oath (5.7, 11.5), the row of the three (z 11.5), the priest before them (4.0, 10.65), the lamb station (4.95, 10.55), the old man with the doves (3.4, 10.6), the child with the flour (4.15, 10.92).
# Shots: S1 hook, S2 told, S3 sins, S4 hears, S5 witness, S6 silent, S7 guilt, S8 touches, S9 carcass, S10 without, S11 later, S12 rash, S13 harm, S14 forgets, S15 learns2, S16 each, S17 confess, S18 sin, S19 brings, S20 lamb, S21 sinoff, S22 priest,
# S23 afford, S24 bring, S25 doves, S26 pigeons, S27 beyond, S28 tenth, S29 flour, S30 nooil, S31 every, S32 forgiven, S33 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep95')
from data95 import B, CAMP, ST, DW
CAMS = {}
import clear95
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
            if all(not clear95.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)
AL, BS = ST['ALT'], ST['BAS']

S('S1', 0, (4.0, 12.9, .3), -82, 5, 1.7, (4.0, 12.0, .3), -88, 5, 1.3, dy=120)                                                  # 5:1 a man crosses the yard alone, toward the dwelling and the cloud
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                  # 5:1 the LORD spoke (Moses at the door)
S('S3', 2, (3.95, 11.65, .3), -18, 6, .85, (3.95, 11.65, .3), -12, 6, .7, dy=170)                                            # sins that burden the conscience (the man stops and bows his head)
S('S4', 3, (3.4, 11.6, .3), -55, 6, 1.4, (3.4, 11.6, .3), -45, 6, 1.15, dy=150)                                              # 5:1 he hears a public charge (two men argue)
S('S5', 4, (3.95, 11.7, .3), -45, 6, .8, (3.95, 11.7, .3), -40, 6, .7, dy=170)                                               # 5:1 he could witness to it
S('S6', 5, (3.95, 11.7, .32), -30, 6, .6, (3.95, 11.7, .32), -22, 6, .5, dy=200)                                             # 5:1 but stays silent
M('S7', 6, [(B[6], (3.95, 11.7, .3), -25, 6, .6), (10.0, (3.95, 11.65, .3), -55, 8, 1.1), (E(6), (3.9, 11.5, .4), -70, 8, 1.5)], dy=150)   # 5:1 he bears the guilt (the two leave; he stands alone)
M('S8', 7, [(B[7], (6.6, 11.5, .3), -65, 6, 1.2), (E(7), (5.2, 11.7, .3), -60, 6, 1.0)], dy=150)                              # 5:2 he touches something unclean (he walks along the east of the yard)
S('S9', 8, (5.0, 11.9, .1), -35, 14, .6, (5.0, 11.9, .1), -20, 14, .5, dy=200)                                                # 5:2 a carcass, for example
S('S10', 9, (4.3, 12.1, .3), 75, 6, 1.0, (3.7, 12.3, .3), 80, 6, .9, dy=150)                                                 # 5:2 without realizing it (he walks on without a glance)
S('S11', 10, (3.5, 12.3, .3), 40, 5, .75, (3.5, 12.3, .3), 25, 5, .6, dy=180)                                                # 5:3 and later learns of it (he stops and turns)
S('S12', 11, (5.55, 11.55, .3), -75, 14, .75, (5.55, 11.55, .3), -70, 14, .7, dy=170)                                        # 5:4 a rash oath (the raised hand)
S('S13', 12, (5.35, 11.55, .3), 75, 6, 1.0, (5.35, 11.55, .3), 70, 6, .9, dy=150)                                            # 5:4 to do good or to do harm
M('S14', 13, [(B[13], (5.8, 11.7, .3), -80, 14, 1.1), (E(13), (6.2, 11.95, .3), -78, 14, .95)], dy=150)                      # 5:4 and forgets it (he walks away)
S('S15', 14, (6.3, 12.05, .3), -55, 5, .75, (6.3, 12.05, .3), -45, 5, .6, dy=180)                                            # 5:4 and later learns of it (he stops and bows his head)
S('S16', 15, (4.0, 11.3, .28), -50, 6, 1.5, (4.0, 11.2, .28), -42, 6, 1.3, dy=140)                                           # 5:5 in each case (the three stand before the priest)
S('S17', 16, (4.0, 10.9, .3), 25, 7, .85, (4.0, 10.9, .3), 15, 7, .7, dy=150)                                                # 5:5 he must confess (over the shoulder of the man to the priest; the gold motes rise)
S('S18', 17, (4.0, 11.0, .33), 50, 16, .6, (4.0, 11.0, .33), 58, 16, .55, dy=200)                                              # 5:5 the sin he has committed
M('S19', 18, [(B[18], (5.6, 11.3, .28), -40, 14, 1.0), (E(18), (5.1, 10.85, .28), -48, 14, .85)], dy=160)                      # 5:6 then he brings the LORD a lamb
S('S20', 19, (5.0, 10.7, .2), -30, 14, .6, (5.0, 10.7, .2), -22, 14, .5, dy=180)                                               # 5:6 a female lamb or goat
S('S21', 20, (4.75, 10.45, .28), -30, 12, .8, (4.75, 10.45, .28), -22, 12, .7, dy=170)                                         # 5:6 as a sin offering
S('S22', 21, (4.7, 10.4, .33), -15, 12, .75, (4.7, 10.4, .33), -5, 12, .6, dy=210)                                             # 5:6 the priest makes atonement (his hand is raised over the man who bows his head)
S('S23', 22, (2.55, 12.55, .3), 45, 5, .75, (2.6, 12.5, .3), 35, 5, .65, dy=180)                                             # 5:7 if he cannot afford a lamb (the old man, his hands together)
M('S24', 23, [(B[23], (2.7, 12.2, .28), 65, 6, 1.0), (E(23), (3.3, 11.0, .28), 70, 6, .85)], dy=150)                         # 5:7 he may bring (the basket is carried to the altar)
S('S25', 24, (3.66, 10.72, .08), 20, 18, .35, (3.66, 10.72, .08), 12, 18, .3, dy=150)                                         # 5:7 two turtledoves
S('S26', 25, (3.9, 10.5, .15), -8, 26, 1.0, (3.9, 10.5, .15), 0, 26, .9, dy=100)                                            # 5:7 or two pigeons (the old man, the priest, the basket)
S('S27', 26, (4.5, 12.8, .2), -85, 5, .6, (4.5, 12.8, .2), -75, 5, .5, dy=190)                                               # 5:11 if even that is beyond him (the child with the bag)
M('S28', 27, [(B[27], (4.4, 12.2, .2), -35, 14, .9), (E(27), (4.2, 11.2, .2), -30, 14, .8)], dy=150)                            # 5:11 a tenth of an ephah (he walks to the altar)
S('S29', 28, (4.2, 10.95, .18), -20, 8, .45, (4.2, 10.95, .18), -12, 8, .4, dy=200)                                          # 5:11 of fine flour (the bag in both hands)
M('S30', 29, [(B[29], (4.3, 10.8, .2), 20, 26, .6), (E(29), (4.3, 10.8, .22), 5, 26, .7)], dy=170)                          # 5:11 no oil and no frankincense
M('S31', 30, [(B[30], (4.2, 10.75, .25), -20, 14, 1.4), (E(30), (4.2, 10.7, .3), -5, 14, 1.2)], dy=140)                       # 5:10, 5:13 in every case (the three gifts before the altar)
M('S32', 31, [(B[31], (4.3, 10.55, .3), 0, 7, 1.1), (E(31), (4.3, 10.55, .34), -10, 7, .9)], dy=190)                          # 5:10, 5:13 the priest makes atonement, and he is forgiven (the heads lift)
M('S33', 32, [(B[32], (4.0, 10.0, .5), 0, 10, 1.6), (60.9, (4.0, 9.6, .5), 0, 12, 2.4), (E(32), (4.0, 9.2, 1.0), 0, 12, 2.8)], dy=90)   # the cloud over the tent
