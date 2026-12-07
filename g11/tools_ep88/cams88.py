# Camera keys per shot for Episode 88 (Exodus 38): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 270 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the camp (4.0, 8.9) with its ten tents on an ellipse (the two south-west ones are not drawn); the anvil (5.25, 8.3), the altar (4.0, 8.6), the tent of meeting (2.4, 9.0), the basin (3.25, 9.5), the bench of Oholiab (4.75, 9.05),
# the court (columns from (4.41, 9.6) to (6.09, 9.6) and up the east side), the table of the accounts (4.4, 10.0), the heap (3.1, 10.35), Bezalel's place (3.4, 8.6), the pegs along the foot of the hangings (z 9.72).
# Shots: S1 beat, S2 altar, S3 wood, S4 bronze, S5 horns, S6 basin, S7 mirrors, S8 women, S9 meeting, S10 court, S11 linen, S12 columns, S13 hooks, S14 accounts, S15 command, S16 ithamar, S17 bezalel, S18 commanded, S19 oholiab, S20 engraver, S21 embroiderer, S22 gold, S23 silver, S24 shekel, S25 twenty, S26 bronzegift, S27 altar2, S28 pegs, S29 finale
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep88')
from data88 import B, CAMP, ST
CAMS = {}
import clear88
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105 (a camera far in the north is inside the mountain)"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear88.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AN, AT, TN, BS, OB, CR, AC, HG, HZ = ST['ANV'], ST['ALT'], ST['TNT'], ST['BAS'], ST['OHB'], ST['CRT'], ST['ACC'], ST['HG'], ST['HBZ']
S('S1', 0, (AN[0], AN[1] - .02, .3), 18, 12, .72, (AN[0], AN[1] - .02, .3), 10, 10, .55)                         # the hook: a mallet beats a sheet of bronze on the anvil
S('S2', 1, (AT[0], AT[1], .1), -14, 16, .62, (AT[0], AT[1], .1), 6, 16, .5, dy=110)                              # 38:1 the altar for burnt offerings (the wall of acacia wood rises)
S('S3', 2, (AT[0], AT[1], .1), 30, 14, .6, (AT[0], AT[1], .1), 14, 14, .5, dy=160)                               # 38:1 of acacia wood (the ledge and the core)
S('S4', 3, (AT[0], AT[1], .1), -26, 16, .56, (AT[0], AT[1], .1), -8, 18, .48, dy=160)                           # 38:2 covered in bronze (the plates go on, one after another)
M('S5', 4, [(B[4], (AT[0], AT[1], .15), 26, 24, .54), (7.4, (AT[0], AT[1], .16), 6, 24, .48), (E(4), (AT[0], AT[1], .16), -14, 22, .44)], dy=200)   # 38:2 a horn at each of its four corners
S('S6', 5, (BS[0], BS[1], .1), 20, 38, .6, (BS[0], BS[1], .1), 2, 34, .52, dy=110)                              # 38:8 the bronze basin and its stand
S('S7', 6, (2.65, 9.75, .25), 12, 12, 1.5, (2.7, 9.75, .25), -4, 12, 1.25, dy=120)                                # 38:8 the women hold up their mirrors; they go into the basin
S('S8', 7, (2.4, 9.95, .3), -10, 8, .95, (2.4, 9.95, .3), 6, 8, .8, dy=130)                                      # 38:8 the women who served at the entrance of the tent
S('S9', 8, (TN[0], TN[1] + .2, .3), 20, 14, 1.5, (TN[0], TN[1] + .2, .3), 6, 14, 1.25, dy=90, lock=True)                    # 38:8 the tent of meeting
S('S10', 9, (CR[0] - .3, CR[1] - .05, .12), 50, 10, 1.1, (CR[0] - .3, CR[1] - .05, .12), 34, 10, .9, dy=150)           # 38:9 the court: the columns rise
S('S11', 10, (CR[0] - .05, CR[1], .15), 28, 12, 1.0, (CR[0] - .05, CR[1], .15), 14, 12, .85, dy=160)             # 38:9 hangings of fine linen
M('S12', 11, [(B[11], (CR[0] - .35, CR[1], .08), -24, 10, .8), (E(11), (CR[0] - .35, CR[1], .08), -8, 10, .6)], dy=200)   # 38:10-11 on columns with bronze bases
S('S13', 12, (CR[0] + .05, CR[1], .27), 20, 8, .5, (CR[0] + .05, CR[1], .27), 8, 8, .42, dy=260)                 # 38:10-11 silver hooks and fillets
S('S14', 13, (AC[0], AC[1], .17), 8, 30, .6, (AC[0], AC[1], .17), -6, 34, .52, dy=220)                          # 38:21 the accounts of the tent (the scroll)
S('S15', 14, (AC[0] + .15, AC[1] - .05, .25), 40, 8, 1.0, (AC[0] + .15, AC[1] - .05, .25), 22, 8, .85, dy=130)   # 38:21 at Moses' command
M('S16', 15, [(B[15], (AC[0] - .15, AC[1] - .15, .22), 12, 8, .95), (30.6, (AC[0] - .15, AC[1] - .15, .22), 0, 8, .8), (E(15), (AC[0] - .15, AC[1] - .15, .22), -10, 8, .7)], dy=130)   # 38:21 under Ithamar, son of Aaron the priest
S('S17', 16, (HZ[0], HZ[1], .28), -12, 8, .7, (HZ[0], HZ[1], .28), 4, 8, .55, dy=100)                            # 38:22 Bezalel, of the tribe of Judah
M('S18', 17, [(B[17], (HZ[0] + .2, HZ[1] + .04, .27), -22, 10, .95), (E(17), (HZ[0] + .2, HZ[1] + .04, .27), 0, 10, .8)], dy=110)   # 38:22 all that the Lord had commanded Moses
S('S19', 18, (OB[0] - .1, OB[1] - .05, .25), 14, 10, .95, (OB[0] - .1, OB[1] - .05, .25), 0, 10, .75, dy=120)    # 38:23 Oholiab, of Dan, worked with him
S('S20', 19, (OB[0] - .08, OB[1], .2), 10, 22, .5, (OB[0] - .08, OB[1], .2), -6, 22, .42, dy=260)                # 38:23 engraver (the bronze plate)
S('S21', 20, (OB[0] + .09, OB[1], .2), -14, 14, .48, (OB[0] + .09, OB[1], .2), 4, 14, .4, dy=260)                # 38:23 embroiderer (the frame)
M('S22', 21, [(B[21], (HG[0], HG[1], .18), 14, 22, 1.15), (45.4, (HG[0], HG[1], .18), 0, 28, 1.0), (E(21), (HG[0], HG[1], .18), -12, 34, .85)], dy=200)   # 38:24 the gold of the offering
M('S23', 22, [(B[22], (AC[0] + .5, AC[1] - .1, .22), 30, 14, 1.6), (48.0, (AC[0] + .15, AC[1] - .02, .2), 16, 14, 1.0), (E(22), (AC[0] + .1, AC[1], .2), 8, 16, .85)], dy=150)   # 38:25 the silver of the census (a line of men at the table)
S('S24', 23, (AC[0] + .12, AC[1] - .02, .22), -26, 12, .6, (AC[0] + .12, AC[1] - .02, .22), -10, 12, .5, dy=300)              # 38:26 a half-shekel from each man (a coin into the bowl)
S('S25', 24, (AC[0] + .45, AC[1] + .1, .22), -16, 8, 1.1, (AC[0] + .45, AC[1] + .1, .22), 0, 8, .95, dy=150)     # 38:26 twenty years old or more (the children stand aside)
S('S26', 25, (HG[0], HG[1], .18), -12, 26, 1.0, (HG[0], HG[1], .18), 8, 30, .85, dy=200)                         # 38:29 the bronze of the offering
M('S27', 26, [(B[26], (3.7, 9.3, .2), 4, 22, 1.6), (56.2, (AT[0], AT[1], .15), 0, 22, .95), (E(26), (AT[0], AT[1], .12), -8, 22, .65)], dy=120)   # 38:30 it all went into the altar
M('S28', 27, [(B[27], (5.3, 9.78, .1), 60, 14, 1.4), (58.5, (5.3, 9.78, .1), 40, 14, 1.1), (E(27), (5.3, 9.78, .1), 20, 14, .9)], dy=130)   # 38:31 the pegs
M('S29', 28, [(B[28], (3.9, 9.4, .25), 8, 12, 1.5), (61.4, (3.9, 9.3, .35), 0, 22, 2.2), (E(28), (4.0, 9.0, .3), -8, 30, 3.4)], dy=60)   # the finished work in a pool of light (crane up over the camp)
