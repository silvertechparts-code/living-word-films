# Camera keys per shot for Episode 107 (Leviticus 17): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the laver (4.0, 9.62) and the altar of burnt offering (4.0, 10.15); the yard to the south (z 10.4-12.5) with the givers, the priests and the people;
# the plain west of the camp with the post of the goat demons (-1.9, 11.3) and the hunter (-3.2, 10.5); the east edge of the camp (8.2, 11.4). Tents 2, 3 and 4 (south) are hidden.
# Shots (35): see data107.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep107')
from data107 import B, CAMP, ST, DW
CAMS = {}
import clear107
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
            if all(not clear107.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)



S('S1', 0, (4.0, 9.9, .5), 0, 24, 3.2, (4.0, 9.6, .6), 0, 18, 2.5, dy=100)                                                                   # 17:1 the camp at golden hour; the LORD told Moses
S('S2', 1, (4.0, 10.9, .3), 30, 12, 1.8, (4.0, 10.9, .3), 26, 12, 1.5, dy=130)                                                                  # 17:2 to speak to Aaron (Moses and Aaron face each other)
S('S3', 2, (5.5, 10.9, .3), 14, 8, 1.4, (5.4, 10.9, .3), 8, 8, 1.15, dy=140)                                                                # 17:2 his sons
S('S4', 3, (3.6, 11.0, .5), -60, 14, 3.0, (4.2, 11.0, .5), -52, 18, 3.8, dy=110)                                                                # 17:2 and all Israel (the people gather in the yard)
S('S5', 4, (0.9, 11.2, .22), 40, 6, 1.5, (1.6, 11.0, .22), 34, 6, 1.2, dy=140)                                                              # 17:3 anyone who slaughters an ox
S('S6', 5, (2.4, 11.6, .2), -35, 6, 1.0, (2.5, 11.5, .2), -28, 6, .85, dy=150)                                                              # 17:3 a lamb
S('S7', 6, (5.9, 11.7, .22), 30, 6, 1.0, (5.8, 11.6, .22), 22, 6, .85, dy=150)                                                              # 17:3 or a goat must first
S('S8', 7, (2.6, 11.0, .3), 74, 8, 2.0, (3.3, 10.85, .3), 66, 8, 1.7, dy=130)                                                                # 17:4 bring it to the tent of meeting
S('S9', 8, (4.0, 10.6, .3), -62, 8, 2.4, (4.0, 10.6, .3), -52, 8, 2.0, dy=130)                                                              # 17:4 as an offering (at the entrance of the tent of meeting)
S('S10', 9, (4.0, 10.2, .25), -62, 6, .95, (4.0, 10.2, .25), -42, 6, .8, dy=210)                                                             # 17:6 the priest splashes the blood on the altar
S('S11', 10, (4.0, 10.15, .22), -32, 8, .5, (4.0, 10.15, .22), -22, 8, .42, dy=230)                                                          # 17:6 the altar (the horn and the stain)
S('S12', 11, (3.62, 10.3, .35), 30, 6, .7, (3.62, 10.3, .35), 20, 6, .55, dy=220)                                                            # 17:6 and burns the fat
S('S13', 12, (4.0, 10.15, .4), 0, 8, .9, (4.0, 9.6, 1.1), 0, 12, 2.4, dy=110)                                                                # 17:6 as a pleasing aroma to the LORD (the smoke to the cloud)
S('S14', 13, (0.0, 11.4, .25), 52, 10, 1.5, (-1.0, 11.3, .25), 46, 8, 1.3, dy=130)     # 17:7 they must no longer sacrifice
S('S15', 14, (-1.9, 11.3, .3), 40, 12, 1.0, (-1.9, 11.3, .33), 30, 10, .8, dy=170)     # 17:7 to the goat demons (the post)
S('S16', 15, (4.0, 10.1, .3), 0, 8, 1.9, (4.0, 10.0, .35), 0, 10, 1.6, dy=130)                                                              # 17:7 a lasting law
S('S17', 16, (5.3, 11.5, .3), -40, 8, 1.4, (5.3, 11.3, .3), -34, 8, 1.7, dy=130)                                                                 # 17:7 for all generations
S('S18', 17, (5.6, 11.8, .35), -30, 6, .8, (5.6, 11.8, .35), -22, 6, .7, dy=150)                                                             # 17:10 anyone, Israelite
S('S19', 18, (6.1, 11.8, .35), -34, 6, .8, (6.1, 11.8, .35), -26, 6, .7, dy=150)                                                             # 17:10 or foreigner
S('S20', 19, (9.1, 10.1, .22), -55, 8, 1.0, (9.2, 10.05, .22), -45, 8, .8, dy=160)     # 17:10 who eats blood
S('S21', 20, (8.5, 10.7, .3), -78, 10, 2.4, (7.0, 10.8, .5), -66, 22, 4.6, dy=120)     # 17:10 will be cut off from his people
S('S22', 21, (4.82, 10.45, .22), 42, 6, .62, (4.7, 10.45, .22), 34, 6, .5, dy=200)                                                           # 17:11 for the life of the flesh (a hand on the lamb)
S('S23', 22, (4.25, 10.25, .25), 48, 6, .8, (4.2, 10.2, .25), 38, 6, .65, dy=210)                                                            # 17:11 is in the blood (the bowl)
S('S24', 23, (4.3, 10.6, .28), -10, 8, 1.2, (4.3, 10.6, .28), 0, 8, 1.0, dy=150)                                                              # 17:11 I have given it to you
S('S25', 24, (4.25, 10.25, .25), 50, 6, .95, (4.1, 10.2, .25), 36, 6, .75, dy=200)                                                           # 17:11 to make atonement for your lives
S('S26', 25, (5.0, 11.6, .35), -50, 10, 1.6, (5.3, 11.7, .35), -44, 14, 1.9, dy=120)                                                             # 17:11 the giver goes home in peace
S('S27', 26, (-2.1, 10.6, .3), -6, 8, 1.8, (-2.5, 10.55, .3), -8, 8, 1.4, dy=130)     # 17:13 a hunter who catches an animal
S('S28', 27, (-2.55, 10.5, .35), -8, 6, 1.0, (-2.6, 10.5, .35), -14, 6, .85, dy=170)     # 17:13 or a bird fit to eat
S('S29', 28, (-2.85, 10.45, .2), -8, 6, 1.0, (-2.9, 10.42, .2), -12, 8, .85, dy=170)     # 17:13 must pour out its blood
S('S30', 29, (-2.85, 10.4, .15), -6, 8, 1.0, (-2.9, 10.4, .12), 0, 12, .8, dy=200)     # 17:13 and cover it with earth
S('S31', 30, (0.7, 11.2, .3), -20, 6, .75, (0.7, 11.2, .3), -12, 6, .62, dy=170)                                                             # 17:14 the life of every creature (a child with a dove)
M('S32', 31, [(53.6, (0.7, 11.2, .3), -14, 6, .8), (55.5, (0.3, 10.5, 1.4), -8, 26, 2.8)], dy=120)                                          # 17:14 is its blood (the dove flies up)
S('S33', 32, (4.0, 8.5, .6), 0, 12, 2.4, (4.0, 8.4, .7), 0, 14, 1.8, dy=100)                                                                # 17:14 so the LORD said (the dwelling and the cloud)
S('S34', 33, (4.0, 11.4, .3), -50, 10, 2.2, (4.0, 11.2, .35), -44, 12, 2.6, dy=120)                                                                # 17:14 you shall not eat the blood of any creature (the people stand in reverence)
M('S35', 34, [(59.5, (4.0, 10.5, .6), -50, 18, 3.4), (62.9, (2.0, 9.8, 1.0), -40, 28, 5.4)], dy=100)                                           # (the camp at sunset, the dove high over it)
