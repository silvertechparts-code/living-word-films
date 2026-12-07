# Camera keys per shot for Episode 81 (Exodus 31): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace and in the court the stage's ground is the level floor (gAt = TFY), and the workshop floor is WKY, so hy is the height above that floor.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, Moses at its foot (5.45, 5.3); the tent (8.0, 4.95), entrance east at x 9.2; the ark (7.25, 4.95), the table (8.45, 4.72), the lampstand (8.45, 5.18); the court x 6.3-12.5, z 3.2-6.7; the burnt altar (10.35, 4.95);
# the row of the priests z 3.95, x 10.2-11.4; the workshop (9.4, 8.0): the table x 8.55-10.25, z 7.75-8.25 with the work along its north edge (gems x 8.72, gold 9.07, silver 9.42, bronze 9.77, the board 10.06), the loom east of it (10.42, 7.88); the craftsmen stand north of the table at z 7.58; the camp (4.0, 8.9) south-west of the tent.
# Shots: S1 mount, S2 singled, S3 filled, S4 craft, S5 metals, S6 stones, S7 wood, S8 pair, S9 others, S10 tent, S11 inside, S12 garments, S13 sabbath, S14 sign, S15 six, S16 seventh, S17 sinai, S18 tablets, S19 night.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep81')
from data81 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
def M(n, i, keys, dy=60):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys: K(n, B[i], t, p, az, el, w, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                                  # 31:1 the LORD told Moses
S('S2', 1, (9.4, 7.9, .28), 20, 20, 3.0, (9.35, 7.55, .4), 8, 12, 1.4, dy=60)                          # 31:2 I have singled out Bezalel
S('S3', 2, (9.3, 7.55, .42), 4, 8, 1.05, (9.3, 7.55, .45), 0, 10, .88, dy=60)                          # 31:3 filled with a divine spirit of skill
M('S4', 3, [(11.3, (8.75, 8.0, .2), 10, 34, 1.0), (13.6, (9.5, 8.0, .2), 4, 32, 1.1), (15.5, (10.15, 8.0, .22), 354, 30, 1.2)], dy=40)   # 31:3 every kind of craft: along the table
M('S5', 4, [(15.4, (8.95, 8.0, .22), 8, 40, .78), (16.7, (9.1, 8.0, .22), 6, 40, .72), (17.4, (9.45, 8.0, .22), 4, 40, .72), (18.0, (9.78, 8.0, .22), 2, 40, .72), (18.5, (9.85, 8.0, .22), 2, 40, .74)], dy=40)   # 31:4 gold, silver and bronze
S('S6', 5, (8.76, 8.0, .22), 12, 42, .5, (8.8, 8.0, .22), 6, 40, .42, dy=40)                           # 31:5 cut and set stones
S('S7', 6, (10.04, 7.98, .2), 6, 44, .62, (10.04, 7.98, .2), 0, 42, .5, dy=40)                         # 31:5 carve wood
S('S8', 7, (9.55, 7.55, .4), 14, 12, 1.5, (9.7, 7.55, .42), 4, 10, 1.15, dy=60)                        # 31:6 Oholiab beside him
S('S9', 8, (9.6, 8.2, .36), 0, 9, 3.0, (9.6, 8.2, .38), 0, 9, 3.5, dy=60)                              # 31:6 skill to all the other craftsmen
S('S10', 9, (8.6, 4.95, .45), 68, 22, 3.6, (8.6, 4.95, .5), 62, 20, 3.2, dy=60)                        # 31:7 the tent of meeting
M('S11', 10, [(31.35, (7.3, 4.95, .12), 88, 64, .8), (32.1, (7.38, 4.95, .12), 88, 64, .8), (32.5, (8.35, 4.74, .1), 92, 62, .85), (33.1, (8.4, 4.74, .1), 92, 62, .85), (33.35, (8.4, 5.15, .1), 94, 62, .85), (34.1, (8.45, 5.17, .1), 94, 60, .9)], dy=40)   # 31:7 the ark, the table, the lampstand
M('S12', 11, [(34.0, (10.4, 4.95, .2), 14, 24, 1.0), (34.9, (10.42, 4.9, .2), 14, 24, 1.0), (35.4, (10.6, 3.95, .22), 12, 22, 1.6), (37.8, (10.6, 3.95, .22), 20, 22, 1.45)], dy=40)   # 31:8-10 the altars and the garments for the priests
S('S13', 12, (9.6, 8.2, .36), 0, 9, 2.5, (9.6, 8.2, .38), 0, 9, 2.0, dy=60)                            # 31:13 the sabbath: the tools laid down
S('S14', 13, (4.5, 8.9, .3), 255, 16, 3.8, (4.4, 8.9, .3), 240, 14, 3.4, dy=60)                        # 31:13 a sign for all generations: the lamps of the camp
S('S15', 14, (8.0, 4.95, 1.3), 72, 5, 3.4, (8.0, 4.95, 1.35), 66, 5, 3.0, dy=100)                      # 31:17 in six days
S('S16', 15, (8.0, 4.95, 1.4), 66, 4, 2.6, (8.0, 4.95, 1.5), 62, 4, 2.0, dy=100)                       # 31:17 on the seventh day he rested
S('S17', 16, (7.2, -0.6, 1.9), 355, 3, 9.6, (7.2, -0.6, 1.9), 3, 3, 8.8)                               # 31:18 on Mount Sinai
S('S18', 17, (5.45, 5.3, .55), 0, 6, 1.1, (5.45, 5.3, .58), 0, 5, .82, dy=60)                          # 31:18 two tablets of stone
S('S19', 18, (9.4, 7.6, .4), 325, 11, 2.5, (9.4, 7.6, .44), 330, 10, 2.0, dy=60)                         # the workshop at night
