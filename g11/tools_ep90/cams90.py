# Camera keys per shot for Episode 90 (Exodus 40): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 270 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (an open-front house of boards, x 3.5-4.5, z 7.7-9.2, 0.62 high; its front, open, faces the camera), the veil at z 8.3, the ark behind it (4.0, 7.98), the table (3.64, 8.95), the lampstand (4.36, 8.95), the altar of incense (4.0, 8.52),
# the basin (4.0, 9.62) and the altar of burnt offering (4.0, 10.15) in the yard. Inside the dwelling the azimuth must stay within about +-20 degrees (the side walls close the view).
# Shots: S1 hook, S2 day1, S3 setup, S4 ark, S5 veil, S6 table, S7 lamp, S8 altar, S9 basin, S10 anoint, S11 wash, S12 dress, S13 priests, S14 obey, S15 tablets, S16 hung, S17 bread, S18 lamps, S19 incense, S20 finished, S21 covers, S22 glory, S23 filled,
# S24 cannot, S25 rested, S26 lifts, S27 setsout, S28 daycloud, S29 nightfire, S30 sight
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep90')
from data90 import B, CAMP, ST, DW
CAMS = {}
import clear90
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
            if all(not clear90.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AR, TB, LP, IN, BS, AL = ST['ARK'], ST['TAB'], ST['LAM'], ST['INC'], ST['BAS'], ST['ALT']
S('S1', 0, (4.0, 9.4, .45), 6, 4, 3.0, (4.0, 9.4, .3), 2, 5, 2.3, dy=60)                                                # the hook: the camp at dawn, the empty place in the middle
S('S2', 1, (4.15, 9.5, .2), 12, 8, 1.7, (4.1, 9.5, .2), -4, 8, 1.4, dy=100)                                             # 40:2 on the first day of the first month (Moses, the marked place)
M('S3', 2, [(B[2], (4.0, 8.9, .3), -14, 14, 1.9), (6.0, (4.0, 8.85, .3), 0, 14, 1.7), (E(2), (4.0, 8.8, .32), 10, 14, 1.5)], dy=100)    # 40:2 set up the dwelling, the tent of meeting (the boards rise, the cloths are spread)
S('S4', 3, (AR[0], AR[1], .1), -8, 14, .34, (AR[0], AR[1], .1), 10, 14, .28, dy=200, lock=True)                          # 40:3 the ark behind the veil
S('S5', 4, (4.0, 8.3, .25), 10, 12, .85, (4.0, 8.3, .25), -6, 12, .72, dy=170, lock=True)                                # 40:3 the four posts of the veil
S('S6', 5, (TB[0], TB[1], .12), 10, 14, .52, (TB[0], TB[1], .12), -4, 14, .44, dy=200, lock=True)                        # 40:22 the table
S('S7', 6, (LP[0], LP[1], .14), -8, 12, .52, (LP[0], LP[1], .14), 6, 12, .46, dy=200, lock=True)                         # 40:24 the lampstand, inside
S('S8', 7, (AL[0], AL[1], .1), 12, 14, .6, (AL[0], AL[1], .1), -8, 14, .46, dy=200)                                      # 40:6 the burnt-offering altar at the entrance
S('S9', 8, (BS[0], BS[1], .1), 22, 16, .52, (BS[0], BS[1], .1), 8, 16, .42, dy=200)                                      # 40:7 the basin with water
S('S10', 9, (4.15, 10.0, .22), -14, 12, .95, (4.15, 10.0, .22), 0, 12, .8, dy=130)                                       # 40:9-10 anoint it all (the altar, the dwelling)
S('S11', 10, (4.0, 9.7, .2), 0, 12, .85, (4.0, 9.7, .2), 8, 12, .72, dy=130)                                             # 40:12 and wash (Aaron and his sons at the basin)
S('S12', 11, (3.7, 9.65, .22), -10, 8, .55, (3.7, 9.65, .22), 4, 8, .48, dy=140)                                         # 40:13 dress (Aaron)
S('S13', 12, (4.35, 10.75, .22), -6, 8, 1.15, (4.35, 10.75, .22), 8, 8, 1.0, dy=120)                                     # 40:13-15 anoint Aaron and his sons as priests
M('S14', 13, [(B[13], (4.0, 10.7, .2), 0, 8, 1.5), (25.0, (4.0, 9.7, .22), 0, 10, 1.2), (E(13), (3.95, 8.7, .2), 6, 12, .8)], dy=120)   # 40:16 Moses did just as the LORD had commanded him (he goes in)
S('S15', 14, (3.88, 8.2, .15), 14, 12, .52, (3.88, 8.2, .15), 18, 16, .42, dy=200, lock=True)                           # 40:20 he put the tablets in the ark
S('S16', 15, (4.0, 8.3, .3), 8, 10, .95, (4.0, 8.3, .3), -4, 10, .82, dy=150, lock=True)                                 # 40:21 and hung the veil before it
S('S17', 16, (TB[0], TB[1], .14), 6, 14, .52, (TB[0], TB[1], .14), -6, 14, .44, dy=200, lock=True)                       # 40:23 he set the bread on the table
S('S18', 17, (LP[0], LP[1], .16), -6, 12, .44, (LP[0], LP[1], .16), 6, 12, .36, dy=200, lock=True)                       # 40:25 lit the lamps
S('S19', 18, (IN[0], IN[1], .16), 0, 12, .46, (IN[0], IN[1], .22), 0, 12, .42, dy=200, lock=True)                        # 40:26-27 and burned incense
M('S20', 19, [(B[19], (4.0, 9.0, .3), -12, 10, 1.7), (E(19), (4.0, 9.0, .3), 8, 10, 2.0)], dy=90)                        # 40:33 so Moses finished the work
S('S21', 20, (4.0, 8.6, .5), 4, 12, 2.0, (4.0, 8.6, .55), -6, 12, 2.2, dy=90)                                            # 40:34 then the cloud covered the tent of meeting
S('S22', 21, (4.0, 8.6, .35), 0, 8, 1.6, (4.0, 8.6, .35), 0, 8, 1.2, dy=110)                                             # 40:34 and the glory of the LORD
S('S23', 22, (4.0, 8.7, .3), 0, 8, .95, (4.0, 8.7, .3), -4, 8, .8, dy=120, lock=True)                                    # 40:34 filled the dwelling
S('S24', 23, (4.3, 9.5, .22), -14, 8, 1.0, (4.3, 9.5, .22), -4, 8, 1.1, dy=120)                                          # 40:35 Moses could not enter the tent
S('S25', 24, (4.0, 8.6, .6), 12, 6, 2.2, (4.0, 8.6, .6), 0, 8, 1.8, dy=80)                                               # 40:35 because the cloud rested on it
M('S26', 25, [(B[25], (4.0, 9.0, .9), 0, 10, 2.2), (E(25), (4.5, 9.0, 1.3), 8, 8, 2.6)], dy=70)                          # 40:36-37 whenever the cloud lifted
M('S27', 26, [(B[26], (5.0, 11.3, .3), -10, 8, 1.8), (E(26), (6.6, 11.4, .3), -24, 8, 1.8)], dy=100)                    # 40:36 Israel set out
S('S28', 27, (4.5, 10.0, .8), 5, 14, 3.0, (4.5, 10.0, .9), 12, 14, 3.2, dy=60)                                           # 40:38 by day the cloud
M('S29', 28, [(B[28], (4.0, 8.45, 1.0), 0, 10, 2.0), (E(28), (4.0, 8.45, 1.1), 6, 14, 2.6)], dy=60)                      # 40:38 and by night fire
S('S30', 29, (4.2, 9.6, .9), 0, 14, 3.6, (4.2, 9.6, .9), 8, 16, 4.2, dy=40)                                              # 40:38 in the sight of all Israel
