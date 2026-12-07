# Camera keys per shot for Episode 87 (Exodus 37): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 270 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the camp (4.0, 8.9) with its ten tents on an ellipse; the anvil (5.25, 8.3), the forge (2.75, 8.3) with the mould, the bench with the ark (4.0, 8.45), the table (3.0, 9.25), the lampstand (4.0, 9.3), the altar of incense (5.05, 9.25), the perfumer's stool (4.1, 10.0).
# Shots: S1 beat, S2 ark, S3 gold, S4 inside, S5 molding, S6 rings, S7 poles, S8 carry, S9 cover, S10 cherubim, S11 samepiece, S12 face, S13 wings, S14 shield, S15 faces, S16 table, S17 vessels, S18 bowls, S19 lampstand, S20 branches, S21 blossoms, S22 lamps, S23 altar, S24 altargold, S25 horns, S26 perfumer, S27 incense, S28 finale.
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep87')
from data87 import B, CAMP, ST
CAMS = {}
import clear87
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
            if all(not clear87.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
AN, FG, BN, TB, LP, AT, PF = ST['ANV'], ST['FG'], ST['BEN'], ST['TBS'], ST['LPS'], ST['ALT'], ST['PRF']
S('S1', 0, (AN[0], AN[1] - .02, .3), 18, 12, .72, (AN[0], AN[1] - .02, .3), 10, 10, .55)                    # the hook: a mallet beats a sheet of gold on the anvil
S('S2', 1, (BN[0], BN[1], .2), 14, 18, .8, (BN[0], BN[1], .2), -6, 18, .66, dy=90)                         # 37:1 the ark of acacia wood is built
S('S3', 2, (BN[0], BN[1], .18), 38, 14, .62, (BN[0], BN[1], .18), 22, 14, .5, dy=160)                         # 37:2 covered with pure gold (the outer plates)
S('S4', 3, (BN[0], BN[1], .17), 12, 52, .52, (BN[0], BN[1], .17), -10, 50, .46, dy=320)                        # 37:2 inside and out (the inside lined with gold)
S('S5', 4, (BN[0], BN[1], .2), -28, 24, .52, (BN[0], BN[1], .2), -10, 24, .42, dy=200)                         # 37:2 a molding of gold (the four bars drop on)
M('S6', 5, [(B[5], (FG[0] + .08, FG[1], .14), -22, 18, .62), (E(5), (FG[0] + .1, FG[1], .14), 2, 18, .54)], dy=300)      # 37:3 four gold rings were cast (the forge, the mould)
S('S7', 6, (BN[0], BN[1], .14), 32, 18, .78, (BN[0], BN[1], .14), 14, 18, .66, dy=130)                          # 37:4 poles of acacia through the rings
S('S8', 7, (BN[0], BN[1], .22), 12, 14, 1.4, (BN[0], BN[1], .24), -6, 14, 1.12)                             # 37:4-5 poles covered in gold; two lift the ark by the poles (made to carry it)
S('S9', 8, (BN[0], BN[1], .24), -22, 22, .74, (BN[0], BN[1], .24), 0, 22, .56)                              # 37:6 a cover of pure gold
S('S10', 9, (BN[0], BN[1], .26), 16, 10, .62, (BN[0], BN[1], .26), 4, 12, .5)                               # 37:7 two cherubim of beaten gold at its ends
S('S11', 10, (BN[0] - .08, BN[1], .24), 22, 10, .42, (BN[0] - .08, BN[1], .24), 8, 10, .36, dy=230)                 # 37:7 from the same piece (the seam glows)
S('S12', 11, (BN[0], BN[1], .27), 34, 14, .62, (BN[0], BN[1], .27), 16, 14, .52)                            # 37:9 the cherubim face each other
S('S13', 12, (BN[0], BN[1], .3), 26, 16, .6, (BN[0], BN[1], .3), 8, 16, .52)                                # 37:9 wings spread upward
S('S14', 13, (BN[0], BN[1], .3), -26, 30, .54, (BN[0], BN[1], .3), -10, 34, .48)                            # 37:9 shielding the cover with their wings
S('S15', 14, (BN[0] + .06, BN[1], .31), 54, 12, .34, (BN[0] + .06, BN[1], .31), 40, 12, .28)                # 37:9 their faces toward it (a close view of a bowed head)
S('S16', 15, (TB[0], TB[1], .14), -14, 20, .78, (TB[0], TB[1], .14), 6, 20, .6, dy=130)                            # 37:10-11 the table of acacia, overlaid with pure gold
S('S17', 16, (TB[0], TB[1], .18), 12, 32, .56, (TB[0], TB[1], .18), -8, 30, .52, dy=230)                            # 37:16 dishes, cups, pitchers
S('S18', 17, (TB[0] + .04, TB[1], .18), -22, 26, .46, (TB[0] + .04, TB[1], .18), -8, 26, .54, dy=300)                 # 37:16 bowls for drink offerings
S('S19', 18, (LP[0], LP[1], .14), 22, 12, .62, (LP[0], LP[1], .16), 6, 12, .56, dy=320)                              # 37:17 the lampstand of one piece of beaten gold
S('S20', 19, (LP[0], LP[1], .2), -16, 10, .62, (LP[0], LP[1], .2), 0, 10, .52, dy=240)                              # 37:18-19 six branches
S('S21', 20, (LP[0], LP[1], .24), 16, 8, .4, (LP[0], LP[1], .24), 26, 8, .36, dy=330)                               # 37:19-20 almond blossoms
S('S22', 21, (LP[0], LP[1], .25), 0, 6, .44, (LP[0], LP[1], .26), 0, 8, .64, dy=200)                               # 37:23 seven lamps (lit)
S('S23', 22, (AT[0], AT[1], .1), -20, 18, .6, (AT[0], AT[1], .1), -10, 18, .56, dy=330)                             # 37:25 the altar of incense of acacia
S('S24', 23, (AT[0], AT[1], .12), 22, 16, .6, (AT[0], AT[1], .12), 10, 16, .55, dy=330)                             # 37:26 covered in gold
S('S25', 24, (AT[0], AT[1], .17), -12, 22, .58, (AT[0], AT[1], .17), 14, 24, .62, dy=330)                            # 37:25-28 horns at its corners, rings for poles
S('S26', 25, (PF[0], PF[1], .17), 8, 14, .6, (PF[0], PF[1], .17), -8, 14, .5, dy=300)                               # 37:29 a perfumer prepared the holy anointing oil
S('S27', 26, (PF[0] - .04, PF[1], .3), 4, 10, .6, (PF[0] - .04, PF[1], .36), -6, 12, .74)                   # 37:29 the pure, fragrant incense (smoke rises)
M('S28', 27, [(B[27], (BN[0], BN[1], .2), 10, 18, 1.0), (61.4, (BN[0], BN[1] + .3, .22), 2, 26, 1.9), (E(27), (4.0, 9.1, .25), -8, 34, 3.4)])   # the finished ark in a pool of light (crane up over the camp)
