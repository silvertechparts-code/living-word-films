# Camera keys per shot for Episode 99 (Leviticus 9): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; Moses at the door (3.78, 9.42) and then west of the altar (3.2, 9.9), Aaron at the west side of the altar (3.62, 10.05);
# Aaron's sons south-west (2.6-3.3, 10.5), the elders south-east of the altar (5.0-5.35, 10-11), Aaron's calf and ram west (2.0, 10.0-10.55), the animals of the people south-west (2.25-3.35, 11.0), the community in three rows to the south (z 12.0, 12.5, 13.0).
# Shots: S1 hook, S2 called, S3 sons, S4 elders, S5 assemble, S6 told, S7 calf, S8 ram, S9 burnt, S10 without, S11 turns, S12 tell, S13 bring, S14 today, S15 stood, S16 moses, S17 doas, S18 gloryfore, S19 wait, S20 made, S21 first, S22 then, S23 commanded, S24 raised, S25 blessed, S26 moses2, S27 went, S28 inside, S29 came, S30 blessed2,
# S31 glory, S32 allpeople, S33 fire, S34 consumed, S35 fat, S36 altar, S37 saw, S38 shouted, S39 fell, S40 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep99')
from data99 import B, CAMP, ST, DW
CAMS = {}
import clear99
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
            if all(not clear99.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)


S('S1', 0, (4.0, 10.15, .25), 20, 8, .7, (4.0, 10.0, .4), 10, 20, 1.2, dy=170)                                                    # the altar fire in the first light, the camera rises (the hook)
S('S2', 1, (3.9, 9.9, .3), 10, 10, 1.9, (3.85, 9.9, .3), 0, 10, 1.6, dy=150)                                                       # 9:1 on the eighth day Moses called Aaron (Moses at the door, Aaron comes)
S('S3', 2, (1.9, 10.8, .3), 25, 10, 1.5, (2.7, 10.6, .3), 15, 10, 1.4, dy=150)                                                     # 9:1 his sons (they come from the west)
S('S4', 3, (5.6, 10.4, .3), -12, 10, 1.5, (5.0, 10.5, .3), -5, 10, 1.4, dy=150)                                                    # 9:1 and the elders of Israel (they come from the east)
S('S5', 4, (3.2, 11.8, .2), -62, 20, 3.0, (3.6, 11.7, .2), -52, 18, 2.6, dy=115)                                                      # 9:1 of Israel (the community comes into the yard, from the west)
S('S6', 5, (3.4, 9.98, .38), 8, 8, 1.1, (3.4, 9.98, .38), -4, 8, .9, dy=160)                                                       # 9:2 he told Aaron
M('S7', 6, [(B[6], (1.0, 10.0, .2), 15, 8, 1.5), (E(6), (2.2, 10.0, .25), 5, 8, 1.2)], dy=150)                                    # 9:2 take a bull calf for a sin offering
S('S8', 7, (1.8, 10.55, .2), 12, 8, 1.0, (2.05, 10.55, .22), 6, 8, .9, dy=160)                                                     # 9:2 and a ram
S('S9', 8, (4.0, 10.15, .22), -20, 12, 1.0, (4.0, 10.15, .25), -10, 12, .8, dy=160)                                                # 9:2 for a burnt offering (the altar)
S('S10', 9, (2.1, 10.3, .25), 20, 7, 1.3, (2.1, 10.3, .25), 10, 7, 1.05, dy=160)                                                   # 9:3 both without blemish
S('S11', 10, (3.4, 10.0, .4), 30, 6, 1.1, (3.4, 10.0, .4), 15, 6, 1.3, dy=150)                                                     # 9:3 Moses turns to the people
S('S12', 11, (3.3, 9.95, .4), -8, 7, .9, (3.3, 9.95, .4), -2, 7, .8, dy=170)                                                       # 9:3 tell the Israelites
S('S13', 12, (2.2, 11.5, .2), -55, 14, 2.2, (2.9, 11.3, .2), -45, 13, 1.9, dy=135)                                                  # 9:4 to bring their offerings (the goat, the calf and the lamb)
S('S14', 13, (4.0, 9.6, .5), -35, 8, 3.0, (4.0, 9.3, .6), -20, 12, 2.3, dy=110)                                                    # 9:4 for today the LORD will appear to you (the light grows over the tent)
S('S15', 14, (3.4, 12.3, .3), -75, 12, 2.6, (3.6, 12.2, .3), -62, 12, 2.8, dy=125)                                                 # 9:5 the community stood before the LORD
S('S16', 15, (3.3, 10.0, .4), -10, 7, .9, (3.3, 10.0, .42), -2, 7, .8, dy=170)                                                     # 9:6 Moses said
S('S17', 16, (3.5, 10.2, .35), 35, 8, 1.3, (3.4, 10.2, .35), 25, 8, 1.1, dy=160)                                                   # 9:6 do as he commanded
S('S18', 17, (4.0, 9.2, .5), -5, 16, 2.8, (4.0, 8.9, .7), 5, 22, 2.2, dy=100)                                                      # 9:6 and his glory will appear to you (up to the cloud)
S('S19', 18, (3.3, 12.0, .35), 80, 6, 1.3, (4.2, 12.0, .35), 75, 6, 1.2, dy=150)                                                   # the quiet (the faces of the people)
S('S20', 19, (3.75, 10.1, .38), 55, 8, 1.2, (3.8, 10.12, .4), 45, 8, 1.0, dy=160)                                                  # 9:8 Aaron made the offerings
S('S21', 20, (3.85, 10.15, .3), 30, 12, .8, (3.9, 10.15, .3), 20, 12, .65, dy=170)                                                 # 9:8-14 first for himself
S('S22', 21, (3.5, 10.9, .3), 20, 10, 1.7, (3.5, 10.8, .3), 10, 10, 1.5, dy=150)                                                   # 9:15-21 then for the people
S('S23', 22, (4.0, 10.2, .5), -35, 16, 2.6, (4.0, 10.2, .7), -25, 20, 2.9, dy=120)                                                 # 9:7-21 as commanded (the altar with the offerings)
S('S24', 23, (3.62, 10.05, .5), 8, 2, .85, (3.62, 10.05, .55), 0, 5, .95, dy=190)                                                  # 9:22 Aaron raised his hands
S('S25', 24, (3.2, 11.0, .4), 100, 8, 2.2, (3.6, 11.5, .4), 95, 8, 2.4, dy=140)                                                    # 9:22 and blessed the people
S('S26', 25, (3.4, 9.98, .42), -20, 8, 1.1, (3.4, 9.98, .42), -8, 8, .95, dy=160)                                                  # 9:23 Moses and Aaron
M('S27', 26, [(B[26], (3.4, 9.85, .4), -25, 8, 1.6), (E(26), (3.85, 9.2, .4), -8, 8, 1.3)], dy=150)                              # 9:23 went into the tent of meeting
S('S28', 27, (4.0, 8.85, .3), 32, 8, 1.0, (4.0, 8.85, .3), 24, 8, .85, dy=165)                                                      # 9:23 inside the tent
S('S29', 28, (3.95, 9.1, .4), -12, 8, 1.5, (4.0, 9.5, .4), -6, 8, 1.3, dy=150)                                                     # 9:23 and came out
S('S30', 29, (3.9, 10.4, .4), 20, 10, 1.9, (3.9, 10.4, .45), 10, 12, 1.7, dy=140)                                                  # 9:23 and blessed the people
S('S31', 30, (4.0, 8.8, .55), 0, 8, 2.6, (4.0, 8.6, .7), 0, 14, 2.2, dy=110)                                                       # 9:23 the glory of the LORD appeared
M('S32', 31, [(B[31], (3.0, 12.2, .35), 90, 6, 1.6), (E(31), (4.3, 12.0, .35), 78, 6, 1.5)], dy=150)                              # 9:23 to all the people
S('S33', 32, (4.0, 9.7, .3), 75, 8, 1.9, (4.0, 9.9, .3), 65, 8, 1.5, dy=150)                                                       # 9:24 fire came out from before him
S('S34', 33, (4.0, 10.15, .35), 30, 10, .95, (4.0, 10.15, .4), 20, 12, .8, dy=170)                                                 # 9:24 and consumed
S('S35', 34, (4.0, 10.15, .3), -25, 16, .6, (4.0, 10.15, .35), -12, 18, .5, dy=180)                                                # 9:24 the offering and the fat
S('S36', 35, (4.0, 9.7, .5), -25, 4, 2.4, (4.0, 9.6, .9), -12, 10, 2.2, dy=110)                                                      # 9:24 on the altar (the sparks rise to the glory)
S('S37', 36, (3.6, 12.1, .4), -75, 5, 1.2, (3.8, 12.1, .4), -70, 5, 1.1, dy=160)                                                   # 9:24 when all the people saw it
S('S38', 37, (3.5, 12.2, .45), -62, 6, 2.0, (3.7, 12.2, .45), -52, 6, 1.8, dy=150)                                                 # 9:24 they shouted for joy
S('S39', 38, (3.6, 12.4, .1), -60, 36, 2.8, (3.8, 12.4, .1), -50, 44, 2.8, dy=100)                                                 # 9:24 and fell on their faces (from above)
M('S40', 39, [(B[39], (3.9, 10.6, .45), -50, 10, 2.9), (E(39), (3.9, 10.5, .55), -35, 14, 3.4)], dy=110)                          # the glory over the people
