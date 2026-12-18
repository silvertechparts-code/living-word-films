# Camera keys per shot for Episode 92 (Leviticus 2): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it, the offering board to the west (2.35, 10.75),
# the oven, the griddle and the pan to the east (5.15 / 5.8 / 6.4, z 11.05), the sheaf of new grain (4.75, 10.7).
# Shots: S1 hook, S2 told, S3 grain, S4 flour, S5 oil, S6 frank, S7 brings, S8 sons, S9 handful, S10 frank2, S11 altar, S12 rest, S13 holy, S14 fire, S15 oven, S16 griddle, S17 pan, S18 unleav, S19 noleav, S20 leaven, S21 salt, S22 covenant,
# S23 first, S24 roasted, S25 crushed, S26 priest, S27 frank3, S28 lord
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep92')
from data92 import B, CAMP, ST, DW
CAMS = {}
import clear92
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear92.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AL, BS = ST['ALT'], ST['BAS']
from data92 import BP, OVEN, GRID, PAN, SHEAF
S('S1', 0, (4.0, 10.15, .35), 0, 6, 1.1, (4.0, 9.2, 1.0), 3, 12, 2.6, dy=60)                                                # the hook: the thread of smoke from the altar, rising to the dwelling and the cloud
S('S2', 1, (3.85, 9.4, .3), 14, 8, 1.2, (3.9, 9.4, .3), 4, 8, 1.0, dy=140)                                                 # 2:1 the LORD told Moses (he stands at the door)
S('S3', 2, (SHEAF[0], SHEAF[1], .25), -30, 8, .9, (SHEAF[0], SHEAF[1], .25), -22, 8, .75, dy=150)                           # 2:1 about the grain offering (the sheaf of new grain)
S('S4', 3, (BP[0], BP[1], .17), 40, 22, .55, (BP[0], BP[1], .17), 32, 22, .45, dy=200)                                    # 2:1 fine flour (the giver sifts it into the bowl)
S('S5', 4, (BP[0], BP[1], .19), 50, 18, .5, (BP[0], BP[1], .19), 44, 18, .42, dy=200)                                     # 2:1 with oil poured on it
S('S6', 5, (BP[0], BP[1], .2), 20, 25, .42, (BP[0], BP[1], .21), 12, 25, .32, dy=200)                                     # 2:1 and frankincense on top
M('S7', 6, [(B[6], (2.6, 10.7, .3), 30, 6, 1.5), (E(6), (3.25, 10.55, .3), 30, 6, 1.3)], dy=140)                         # 2:2 the giver brings it to Aaron's sons
S('S8', 7, (4.0, 10.2, .35), 4, 5, 1.7, (4.0, 10.2, .35), 6, 5, 1.4, dy=100)                                               # 2:2 the priests
S('S9', 8, (3.55, 10.4, .3), 38, 6, .7, (3.55, 10.4, .3), 30, 6, .55, dy=200)                                              # 2:2 one burns a handful of the flour and oil
S('S10', 9, (3.55, 10.4, .38), -20, 10, .5, (3.55, 10.4, .4), -12, 10, .42, dy=220)                                        # 2:2 with all the frankincense
S('S11', 10, (3.9, 10.15, .35), -10, 12, .8, (4.0, 10.15, .4), 0, 14, .7, dy=220)                                          # 2:2 on the altar as a token
S('S12', 11, (4.0, 10.25, .3), 12, 5, 1.5, (4.0, 10.25, .3), 4, 5, 1.25, dy=100)                                            # 2:3 the rest belongs to Aaron and his sons
S('S13', 12, (4.4, 10.4, .3), -30, 10, .55, (4.4, 10.4, .3), -22, 10, .45, dy=200)                                         # 2:3 most holy
S('S14', 13, (4.0, 10.15, .4), 0, 10, 1.1, (4.0, 9.5, 1.0), 0, 10, 2.2, dy=110)                                            # 2:3 from the LORD's offerings by fire (the smoke to the cloud)
S('S15', 14, (OVEN[0], OVEN[1] - .1, .2), -10, 14, .8, (OVEN[0], OVEN[1] - .1, .2), -4, 14, .65, dy=180)                    # 2:4 baked in an oven
S('S16', 15, (GRID[0], GRID[1] - .1, .15), 6, 20, .6, (GRID[0], GRID[1] - .1, .15), 2, 20, .5, dy=190)                      # 2:5 or cooked on a griddle
S('S17', 16, (PAN[0], PAN[1] - .1, .15), 0, 22, .55, (PAN[0], PAN[1] - .1, .15), -4, 22, .45, dy=190)                      # 2:7 or in a pan
S('S18', 17, (BP[0], BP[1], .2), 40, 18, .6, (BP[0], BP[1], .2), 30, 18, .5, dy=200)                                       # 2:4 unleavened, with oil
S('S19', 18, (BP[0], BP[1], .28), 70, 10, .95, (BP[0], BP[1], .28), 62, 10, .8, dy=170)                                    # 2:11 no grain offering to the LORD
S('S20', 19, (BP[0] - .1, BP[1], .15), 20, 14, .62, (BP[0] - .14, BP[1], .15), 14, 14, .5, dy=190)                          # 2:11 may be made with leaven or honey
S('S21', 20, (BP[0] + .2, BP[1] + .02, .3), 22, 20, .85, (BP[0] + .2, BP[1] + .02, .3), 14, 20, .7, dy=200)                                        # 2:13 season every offering with salt
M('S22', 21, [(B[21], (BP[0], BP[1], .3), 25, 12, .8), (E(21), (3.5, 9.8, .7), 8, 10, 2.4)], dy=120)                         # 2:13 the salt of the covenant with your God
S('S23', 22, (5.6, 11.9, .3), 8, 10, 1.5, (5.2, 11.4, .3), 10, 10, 1.2, dy=130)                                            # 2:14 for the first of the harvest (the man brings the sheaf)
S('S24', 23, (GRID[0], GRID[1] - .1, .15), -15, 24, .6, (GRID[0], GRID[1] - .1, .15), -8, 24, .5, dy=200)                    # 2:14 new grain roasted from the ear
S('S25', 24, (PAN[0], PAN[1] - .1, .2), -15, 22, .6, (PAN[0], PAN[1] - .1, .2), -6, 22, .5, dy=200)                         # 2:14-15 crushed, with oil and frankincense
S('S26', 25, (3.7, 10.3, .4), 30, 8, .75, (3.9, 10.2, .4), 20, 8, .6, dy=170)                                              # 2:16 the priest burns a token portion
S('S27', 26, (4.0, 10.15, .4), -6, 12, .8, (4.0, 10.15, .45), 0, 12, .62, dy=220)                                          # 2:16 with all the frankincense
S('S28', 27, (4.0, 10.2, .6), 0, 10, 2.2, (4.0, 10.2, .7), 0, 12, 2.9, dy=60)                                              # 2:16 an offering to the LORD (the smoke rises to the cloud)
