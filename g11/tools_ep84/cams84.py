# Camera keys per shot for Episode 84 (Exodus 34): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, the ledge (5.5, 0.5) where Moses waits; the quarry (4.9, 4.7) at the foot where he cuts the tablets; the camp (4.0, 8.9) with its ten tents; the column of cloud (comes down at 6.5, 0.65, passes to 4.55, 0.6); the tablets lie at (5.16, 0.74).
# Shots: S1 mount, S2 hew, S3 climb, S4 cloud, S5 stood, S6 proclaim, S7 gracious, S8 love, S9 forgive, S10 justice, S11 bowed, S12 prayer, S13 takeus, S14 said, S15 wonders, S16 stayed, S17 days, S18 nights, S19 words, S20 down, S21 radiant, S22 afraid.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep84')
from data84 import B, CAMP, LEDP, QRY
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
def M(n, i, keys, dy=60):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys: K(n, B[i], t, p, az, el, w, dy)
L0 = (LEDP[0], LEDP[1])
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                                  # 34:1 the LORD told Moses (the mountain in its morning cloud)
S('S2', 1, (5.1, 4.7, .25), 0, 8, 1.6, (5.1, 4.7, .25), 10, 8, 1.4)                                     # 34:1 cut two stone tablets like the first ones (the quarry)
M('S3', 2, [(4.9, (5.1, 3.6, .5), 335, 12, 3.2), (6.4, (5.3, 2.1, .5), 345, 12, 2.9), (8.0, (5.45, .9, .5), 0, 12, 2.6)])   # 34:2-4 come up Mount Sinai alone (Moses climbs)
S('S4', 3, (6.0, .55, 1.0), 20, 4, 2.8, (6.0, .55, 1.0), 28, 4, 2.5)                                    # 34:5 the LORD came down in a cloud
M('S5', 4, [(10.2, (6.0, .4, .55), 345, 6, 1.9), (11.8, (5.75, .4, .55), 342, 6, 1.8), (13.9, (5.5, .4, .55), 338, 6, 1.7)])   # 34:5-6 stood with him; passed before him
S('S6', 5, (5.2, .5, .45), 15, 5, 1.3, (5.2, .5, .45), 10, 5, 1.1)   # 34:6 he proclaimed: the LORD, the LORD (Moses' face)
S('S7', 6, (4.2, 8.6, .4), 8, 14, 3.4, (4.2, 8.6, .4), 20, 14, 3.2)   # 34:6 gracious and merciful (the camp below)
M('S8', 7, [(18.3, (7.2, -0.6, 1.4), 8, 4, 6.0), (20.6, (5.4, 4.5, 1.6), 5, 10, 6.5), (23.1, (4.0, 8.4, 1.4), 0, 16, 5.0)])   # 34:6 slow to anger, abounding in love and fidelity (crane from the peak to the camp)
S('S9', 8, (5.4, .5, .45), 330, 6, 1.1, (5.4, .5, .45), 340, 6, .95)                                    # 34:7 he forgives wickedness, rebellion and sin
S('S10', 9, (7.0, .0, 1.0), 18, -4, 5.0, (7.0, .0, 1.0), 8, -8, 4.6)   # 34:7 yet he does not declare the guilty guiltless (low angle on the peak)
S('S11', 10, (5.5, .5, .3), 20, 6, 1.4, (5.5, .5, .3), 30, 6, 1.2)   # 34:8 Moses bowed to the ground
S('S12', 11, (5.5, .5, .3), 300, 8, 1.1, (5.5, .5, .3), 290, 8, .95)                                    # 34:9 go with us, though this is a stiff-necked people
M('S13', 12, [(34.9, (5.0, 4.5, 1.8), 5, 10, 7.4), (38.4, (5.0, 4.5, 1.8), 5, 10, 6.8)])   # 34:9 forgive us and take us as your own (the camp small below, Moses on the ledge)
S('S14', 13, (5.0, .55, .9), 20, 5, 2.0, (5.0, .55, .9), 35, 5, 1.8)                                    # 34:10 the LORD said: I will make a covenant
M('S15', 14, [(41.0, (4.6, 6.5, 1.6), 10, 8, 5.0), (43.2, (4.4, 8.0, 1.7), 5, 14, 5.5), (45.6, (4.0, 8.7, 1.7), 0, 18, 5.2)])   # 34:10 wonders in all the earth (over the camp and the plain)
S('S16', 15, (5.5, .5, .6), 340, 6, 2.0, (5.5, .5, .6), 345, 6, 1.9)   # 34:28 Moses stayed there
S('S17', 16, (5.5, .5, .6), 20, 6, 2.2, (5.5, .5, .6), 15, 6, 2.1)   # 34:28 forty days
S('S18', 17, (6.0, .2, 1.8), 20, 5, 3.5, (6.0, .2, 1.8), 10, 5, 3.2)   # 34:28 forty nights (the stars)
S('S19', 18, (5.16, .74, .1), 0, 14, .5, (5.16, .74, .1), 10, 14, .42)                                  # 34:28 the words of the covenant on the tablets (lines of light)
M('S20', 19, [(53.0, (5.45, 1.6, .5), 0, 16, 1.8), (54.4, (5.3, 2.9, .5), 0, 18, 1.6)])   # 34:29 when he came down (profile)
M('S21', 20, [(54.3, (5.3, 3.0, .45), 350, 6, .9), (55.7, (5.35, 4.3, .45), 345, 6, .9), (57.2, (5.4, 5.7, .45), 340, 6, 1.0)])   # 34:29 his face was radiant, he did not know it
M('S22', 21, [(57.1, (5.4, 6.9, .3), 20, 10, 2.4), (60.0, (5.4, 6.9, .3), 20, 10, 2.3), (62.9, (5.3, 6.9, .3), 22, 10, 2.1)])   # 34:30 the people were afraid to come near
