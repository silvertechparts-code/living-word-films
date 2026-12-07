# Camera keys per shot for Episode 85 (Exodus 35): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (a camera far north of the camp is inside the mountain, so wide shots from the north are kept high), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers.
# Places: the camp (4.0, 8.9) with its ten tents on an ellipse (about 3 wide, 2.3 deep); Moses at MC (4.0, 7.85) on the north side; the spread cloth of the offering at OC (4.0, 8.75), 2.3 long, the seven stones of the sabbath on it from 8.3; the people in two arcs round it on the south side; the spinning women at the tent in the east (5.05-5.6, 7.7-8.2); Bezalel (3.5, 8.15) and Oholiab (4.5, 8.15) beside Moses.
# Shots: S1 gather, S2 whole, S3 commanded, S4 six, S5 seventh, S6 rest, S7 contrib, S8 heart, S9 metals, S10 fabrics, S11 wood, S12 spices, S13 skilled, S14 make, S15 left, S16 moved, S17 brought, S18 brooches, S19 gold, S20 spin, S21 goathair, S22 singled, S23 skill, S24 teach, S25 finale.
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep85')
from data85 import B, CAMP, OC, MC, SLOT, SPN
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
def M(n, i, keys, dy=60):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys: K(n, B[i], t, p, az, el, w, dy)
OX, OZ = OC; MX, MZ = MC
s19 = SLOT[19]
S('S1', 0, (4.0, 8.6, .3), 16, 22, 4.6, (4.0, 8.6, .3), 4, 20, 3.9)                                     # 35:1 Moses gathered the whole community (the camp at dawn, the people come out of their tents)
S('S2', 1, (4.0, 9.0, .3), 80, 14, 4.4, (4.0, 9.0, .3), 62, 14, 3.9)                                   # 35:1 the whole Israelite community (they stream to Moses)
S('S3', 2, (MX, MZ, .45), 10, 12, 1.3, (MX, MZ, .45), 20, 12, 1.05)                                      # 35:1 these are the things the LORD has commanded (Moses, the people before him)
S('S4', 3, (OX - .3, OZ, .06), 25, 40, 2.4, (OX - .3, OZ, .06), 40, 40, 2.2)                           # 35:2 six days you shall work (six stones, lit one after another)
S('S5', 4, (OX + .9, OZ, .5), 320, 14, 1.7, (OX + .9, OZ, .5), 330, 14, 1.5)                             # 35:2 the seventh is a holy day (the seventh stone in a column of light)
M('S6', 5, [(11.7, (OX, OZ + .2, .25), 10, 30, 5.2), (13.0, (OX, OZ + .2, .25), 6, 30, 5.9), (14.3, (OX, OZ + .2, .25), 0, 30, 6.6)])   # 35:2-3 a sabbath of complete rest (calm, wide, from the south)
S('S7', 6, (OX, OZ - .1, .2), 40, 26, 2.6, (OX, OZ - .1, .2), 24, 26, 2.2)                              # 35:5 take up a contribution (the cloth is spread)
S('S8', 7, (s19[0], s19[1], .38), 150, 12, 1.1, (s19[0], s19[1], .38), 165, 12, .95)                   # 35:5 everyone whose heart prompts them (the glow on his heart)
S('S9', 8, (OX - .8, OZ - .14, .03), 20, 38, 1.1, (OX - .8, OZ - .14, .03), 10, 38, 1.0)               # 35:5 gold, silver and bronze
S('S10', 9, (OX - .1, OZ - .14, .03), 335, 38, 1.5, (OX - .05, OZ - .14, .03), 345, 38, 1.35)             # 35:6 yarns, linen, goat hair, skins
S('S11', 10, (OX + .42, OZ - .14, .04), 15, 36, .75, (OX + .42, OZ - .14, .04), 28, 36, .7)             # 35:7 acacia wood
S('S12', 11, (OX + .85, OZ - .14, .04), 350, 36, .85, (OX + .85, OZ - .14, .04), 340, 36, .8)            # 35:8-9 oil, spices and gems
S('S13', 12, (OX, OZ - .15, .3), 25, 14, 3.0, (OX, OZ - .15, .3), 40, 14, 2.6)                          # 35:10 every skilled person among you (they step forward)
S('S14', 13, (MX, MZ, .45), -5, 12, 1.4, (MX, MZ, .45), 10, 12, 1.25)                                  # 35:10-19 and make what the LORD has commanded
S('S15', 14, (4.0, 8.9, .3), 120, 26, 6.6, (4.0, 8.9, .3), 100, 26, 6.0)                                # 35:20 the people left Moses
S('S16', 15, (4.0, 9.4, .3), 25, 18, 4.0, (4.0, 9.4, .3), 40, 18, 3.5)                                  # 35:21 everyone whose heart and spirit moved them (the camp, the people at their tents)
S('S17', 16, (OX, OZ + .2, .2), 40, 24, 3.8, (OX, OZ + .2, .2), 62, 24, 3.4)                            # 35:21-22 came and brought a contribution (bundles laid on the cloth)
S('S18', 17, (OX - .5, OZ + .16, .04), 160, 36, 1.1, (OX - .5, OZ + .16, .04), 172, 36, 1.0)           # 35:22 brooches, earrings
S('S19', 18, (OX + .35, OZ + .16, .04), 200, 34, 1.2, (OX + .35, OZ + .16, .04), 215, 34, 1.1)           # 35:22 rings, necklaces of gold
S('S20', 19, (5.3, 7.9, .3), 335, 16, 1.8, (5.3, 7.9, .3), 348, 16, 1.6)                                # 35:25 skilled women spun yarn and linen by hand
S('S21', 20, (5.2, 8.0, .15), 320, 18, 1.0, (5.2, 8.0, .15), 335, 18, .9)                               # 35:26 and spun goat hair
M('S22', 21, [(50.8, (4.0, 8.0, .45), 10, 12, 2.4), (53.4, (4.0, 8.0, .45), 5, 12, 1.9), (55.9, (4.0, 8.0, .45), 0, 12, 1.7)])   # 35:30-34 the LORD singled out Bezalel and Oholiab
S('S23', 22, (4.0, 8.15, .45), 8, 10, 1.5, (4.0, 8.15, .45), 0, 10, 1.3)                                # 35:31 filled them with skill
S('S24', 23, (3.4, 8.3, .3), 350, 18, 1.6, (3.4, 8.3, .3), 2, 18, 1.4)                                   # 35:34 the gift to teach
M('S25', 24, [(60.4, (4.0, 8.6, .3), 20, 18, 5.0), (62.9, (4.0, 8.6, .3), 8, 26, 7.5)])                 # the camp at work (crane up)
