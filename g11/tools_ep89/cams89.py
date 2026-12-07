# Camera keys per shot for Episode 89 (Exodus 39): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 270 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the loom (3.4, 9.3), the stand with the garments (4.2, 9.25), the bench with the breastpiece, the turbans, the sashes and the plate (4.62, 9.3), the engraver (4.4, 9.1), the tent of meeting (2.4, 9.0), Moses (4.15, 9.55), the display row on a rug at z 9.95 (x per ROWX).
# The pieces are small (the loom is .21 high, the bench top is .1 high, the breastpiece is about .1 wide) and the people .4 high: the close-ups have w .2-.5, the people shots w .8-2.2.
# Shots: S1 beat, S2 aaron, S3 moses, S4 ephod, S5 gold, S6 yarns, S7 linen, S8 shoulders, S9 engraved, S10 breast, S11 rows, S12 name, S13 robe, S14 hemwork, S15 hem, S16 tunics, S17 turbans, S18 sashes, S19 plate, S20 sacred, S21 finished, S22 people, S23 brought, S24 tent, S25 ark, S26 table, S27 lamp, S28 altars, S29 basin, S30 garments, S31 inspect, S32 done, S33 blessed
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep89')
from data89 import B, CAMP, ST, ROWX, ROWZ
CAMS = {}
import clear89
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105 (a camera far in the north is inside the mountain)"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear89.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); K(n, B[i], t, p, a, el, w, dy)
LM, SD, BN, TN, EG, MS = ST['LOM'], ST['STD'], ST['BCH'], ST['TNT'], ST['ENG'], ST['MOS']
def R(k, hy=.1): return (ROWX[k], ROWZ, hy)
S('S1', 0, (LM[0], LM[1], .13), 14, 10, .5, (LM[0] + .03, LM[1], .14), 2, 9, .38, dy=140)                          # the hook: a gold thread is woven into the cloth on the loom
S('S2', 1, (4.68, 9.62, .22), -12, 8, .95, (4.68, 9.62, .22), 4, 8, .8, dy=110)                                     # 39:1 for Aaron (the priest is shown, standing)
S('S3', 2, (5.2, 9.5, .24), 16, 8, 1.1, (5.2, 9.5, .24), 2, 8, .9, dy=110)                                          # 39:1 just as the LORD had commanded Moses
S('S4', 3, (SD[0], SD[1], .13), -14, 12, .56, (SD[0], SD[1], .13), 4, 12, .46, dy=150)                              # 39:2 the ephod (the warp hangs from the crossbar)
S('S5', 4, (SD[0], SD[1], .185), 10, 12, .34, (SD[0], SD[1], .18), -6, 12, .28, dy=210)                             # 39:2-3 gold thread (the gold band)
M('S6', 5, [(B[5], (SD[0], SD[1], .16), -12, 12, .34), (10.6, (SD[0], SD[1], .15), 0, 12, .3), (E(5), (SD[0], SD[1], .14), 10, 12, .28)], dy=210)   # 39:2-3 blue, purple, scarlet yarn
S('S7', 6, (SD[0], SD[1], .1), 12, 12, .34, (SD[0], SD[1], .1), -4, 12, .28, dy=210)                                # 39:2-3 fine linen
M('S8', 7, [(B[7], (SD[0], SD[1], .2), -14, 14, .44), (13.8, (SD[0], SD[1], .22), 0, 14, .3), (E(7), (SD[0], SD[1], .225), 10, 14, .26)], dy=200)  # 39:4-7 the shoulder-pieces, the two onyx stones
M('S9', 8, [(B[8], (SD[0] + .056, SD[1], .22), 8, 16, .2), (16.4, (SD[0] - .056, SD[1], .22), -6, 16, .2), (E(8), (SD[0], SD[1], .22), 0, 16, .3)], dy=260)   # 39:6-7 engraved with the names of the sons of Israel
S('S10', 9, (BN[0], BN[1] - .03, .125), 12, 22, .34, (BN[0], BN[1] - .03, .125), -4, 24, .28, dy=210)               # 39:8-9 the breastpiece
S('S11', 10, (BN[0], BN[1] - .03, .13), -10, 26, .3, (BN[0], BN[1] - .03, .13), 8, 28, .24, dy=240)                 # 39:10-14 four rows of stones, one for each tribe
S('S12', 11, (BN[0] - .02, BN[1] - .03, .13), 16, 24, .22, (BN[0] + .03, BN[1] - .03, .13), 0, 24, .2, dy=260)      # 39:14 each engraved with a name
S('S13', 12, (SD[0], SD[1], .12), 12, 12, .42, (SD[0], SD[1], .12), -6, 12, .36, dy=180)                            # 39:22 the robe, woven of violet
S('S14', 13, (SD[0], SD[1], .05), -10, 14, .34, (SD[0], SD[1], .05), 6, 14, .28, dy=220)                            # 39:24-25 pomegranates and golden bells
S('S15', 14, (SD[0], SD[1], .035), 12, 12, .26, (SD[0], SD[1], .035), -4, 12, .2, dy=260)                           # 39:25-26 around its hem
S('S16', 15, (SD[0], SD[1], .12), -10, 12, .44, (SD[0], SD[1], .12), 4, 12, .36, dy=180)                            # 39:27 the tunics
S('S17', 16, (BN[0], BN[1] - .03, .13), 14, 18, .34, (BN[0], BN[1] - .03, .13), -2, 18, .28, dy=210)                # 39:28 the turbans
S('S18', 17, (BN[0] + .05, BN[1] - .03, .12), -12, 18, .3, (BN[0] + .05, BN[1] - .03, .12), 6, 18, .24, dy=210)    # 39:29 the sashes
M('S19', 18, [(B[18], (BN[0], BN[1] - .01, .13), 10, 20, .28), (35.0, (BN[0], BN[1] - .02, .13), 0, 20, .22), (E(18), (BN[0], BN[1] - .04, .15), -8, 20, .2)], dy=250)   # 39:30 the plate of pure gold, engraved
S('S20', 19, (BN[0], BN[1] - .04, .15), -8, 14, .24, (BN[0], BN[1] - .04, .155), 6, 14, .2, dy=270)                 # 39:30 Sacred to the LORD
M('S21', 20, [(B[20], (3.7, 9.3, .2), 10, 14, 1.7), (39.6, (3.5, 9.3, .2), 0, 16, 2.0), (E(20), (3.2, 9.2, .2), -10, 18, 2.2)], dy=90)   # 39:32 all the work on the tent of meeting was finished
M('S22', 21, [(B[21], (3.8, 10.1, .22), 6, 10, 2.2), (44.0, (4.0, 10.0, .22), 0, 10, 1.8), (E(21), (4.1, 9.9, .22), -6, 10, 1.5)], dy=110)   # 39:32 the Israelites had done it just as the LORD had commanded Moses
M('S23', 22, [(B[22], (3.4, 9.8, .22), 14, 8, 1.5), (E(22), (3.4, 9.8, .22), 2, 8, 1.2)], dy=120)                  # 39:33 they brought everything to Moses
S('S24', 23, R('tent', .1), 8, 12, .5, R('tent', .1), -6, 12, .42, dy=200)                                          # 39:33 the tent
S('S25', 24, R('ark', .08), -10, 14, .4, R('ark', .08), 6, 14, .34, dy=210)                                         # 39:35 the ark
S('S26', 25, R('table', .08), 8, 14, .4, R('table', .08), -6, 14, .34, dy=210)                                      # 39:36 the table
S('S27', 26, R('lamp', .12), -8, 14, .42, R('lamp', .12), 6, 14, .36, dy=210)                                       # 39:37 the lampstand
M('S28', 27, [(B[27], R('inc', .08), 10, 14, .5), (51.4, (4.55, ROWZ, .08), 0, 14, .5), (E(27), R('altar', .08), -10, 14, .42)], dy=210)   # 39:38-39 the altars
S('S29', 28, R('basin', .08), 8, 14, .4, R('basin', .08), -6, 14, .34, dy=210)                                      # 39:39 the basin
S('S30', 29, R('gar', .1), -8, 14, .42, R('gar', .1), 6, 14, .34, dy=210)                                           # 39:41 the garments
M('S31', 30, [(B[30], (3.35, 9.75, .2), 12, 10, 1.3), (54.7, (4.0, 9.75, .2), 0, 10, 1.1), (E(30), (4.6, 9.75, .2), -12, 10, 1.0)], dy=130)   # 39:43 Moses inspected the work
M('S32', 31, [(B[31], (4.6, 9.7, .22), 14, 8, 1.05), (E(31), (4.65, 9.7, .22), 0, 8, .85)], dy=120)               # 39:43 it was done just as the LORD had commanded
M('S33', 32, [(B[32], (4.35, 9.6, .26), 6, 10, 1.4), (61.0, (4.25, 9.5, .3), 0, 20, 1.9), (E(32), (4.15, 9.4, .35), -6, 30, 2.8)], dy=70)   # 39:43 and Moses blessed them (crane up)
