# Camera keys per shot for Episode 77 (Exodus 27): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace and in the court the stage's ground is the level floor (gAt = TFY), so hy is the height above the floor.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud; Moses at the foot (5.45, 5.3); the tent (8.0, 4.95), entrance east at x 9.2; the court x 6.3-12.5, z 3.2-6.7 (hangings .5 high), the gate on the east side at x 12.5 (posts at z 4.25-5.65);
# the altar (10.35, 4.95) .62 wide and .38 high; the mat of utensils (10.35, 5.51); the mortar (11.35, 5.82); the lampstand (8.45, 5.175).
# Shots: S1 mount, S2 altar, S3 horns, S4 pots, S5 basins, S6 grating, S7 poles, S8 hollow, S9 mountain, S10 court, S11 hangings, S12 bases, S13 gate, S14 curtain, S15 pegs, S16 bring, S17 olives, S18 lamp, S19 aaron, S20 night.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep77')
from data77 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                        # 27:1 the LORD told Moses: the cloud and the glow over Sinai
S('S2', 1, (10.35, 4.95, .17), 42, 30, 1.5, (10.35, 4.95, .17), 22, 28, 1.3, dy=40)            # 27:1 an altar of acacia wood: five cubits square, three high
S('S3', 2, (10.35, 4.95, .34), 20, 30, 1.05, (10.35, 4.95, .34), 40, 36, .88, dy=40)           # 27:2 a horn at each corner, all of one piece, covered in bronze
S('S4', 3, (10.2, 5.5, .06), 14, 30, .95, (10.45, 5.5, .06), 24, 32, .8, dy=40)               # 27:3 pots for the ashes, shovels
S('S5', 4, (10.35, 5.5, .06), 22, 38, 1.35, (10.35, 5.5, .06), 10, 32, 1.15, dy=40)           # 27:3 basins, forks, fire pans: all of bronze
S('S6', 5, (10.35, 4.95, .15), 28, 24, 1.35, (10.35, 4.95, .15), 14, 24, 1.2, dy=40)          # 27:4 a grating of bronze network under the ledge
S('S7', 6, (10.35, 4.95, .2), 78, 30, 2.1, (10.35, 4.95, .2), 100, 28, 1.9)                    # 27:4-7 rings at the four corners, poles of acacia wood covered in bronze
S('S8', 7, (10.35, 4.95, .3), 18, 62, .95, (10.35, 4.95, .3), 40, 54, .85, dy=40)             # 27:8 hollow, of planks
S('S9', 8, (7.0, 1.6, .9), 12, 6, 6.0, (7.0, 1.6, .9), 4, 6, 5.4)                              # 27:8 as it was shown you on the mountain
S('S10', 9, (9.4, 4.95, .2), 22, 34, 7.8, (9.4, 4.95, .2), 30, 30, 7.2)                        # 27:9 a court for the tent
S('S11', 10, (9.4, 3.2, .25), 55, 26, 5.5, (9.4, 3.2, .25), 40, 24, 4.6)                       # 27:9-15 hangings of fine twisted linen
S('S12', 11, (11.0, 6.65, .22), 178, 20, 1.1, (11.9, 6.65, .25), 170, 20, .9, dy=40)                # 27:10-17 columns on bases of bronze, hooks and bands of silver
S('S13', 12, (12.5, 4.95, .22), 62, 14, 1.8, (12.5, 4.95, .22), 82, 14, 1.5, dy=40)           # 27:16 at the gate of the court
S('S14', 13, (12.5, 4.95, .22), 100, 10, 1.2, (12.5, 4.95, .22), 84, 10, 1.0, dy=40)          # 27:16 a curtain of violet, purple and scarlet yarn and fine linen
S('S15', 14, (7.7, 6.8, .1), 12, 44, 1.5, (10.8, 6.8, .1), 18, 44, 1.5, dy=40)                # 27:19 the pegs of bronze
S('S16', 15, (12.2, 5.1, .35), 298, 16, 1.7, (12.0, 5.25, .35), 292, 16, 1.5, dy=40)             # 27:20 the Israelites bring the oil in at the gate
S('S17', 16, (11.35, 5.82, .12), 140, 32, .75, (11.35, 5.82, .12), 125, 32, .62, dy=40)         # 27:20 clear oil of crushed olives
S('S18', 17, (8.45, 5.175, .3), 100, 58, .9, (8.45, 5.175, .3), 80, 56, .72, dy=40)           # 27:20 to keep a lamp burning continually
S('S19', 18, (8.65, 5.1, .08), 80, 56, .8, (8.65, 5.1, .08), 60, 54, .62, dy=40)              # 27:21 Aaron and his sons tend it from evening to morning
K('S20', B[19], B[19], (10.2, 4.95, .35), 75, 12, 3.2, 170); K('S20', B[19], E(19), (9.2, 4.95, .6), 55, 11, 5.6, 170)   # 27:21 a lasting statute: the court at night, the lamp lit
