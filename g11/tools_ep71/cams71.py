# Camera keys per shot for Episode 71 (Exodus 21, the laws): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: the lane of Goshen (cinematic interpretation of settled life): the north row of houses at z about 3 with doors to the south, the master's step at (-4.4, 3.82), the lane axis z about 4.4, the south row at z about 5.6 (hidden in the frontal shots);
# the seat of Moses (8.6, 6.3) facing west with the people in an arc to the west of him, the scale at (7.85, 6.32); the camp of Israel (4.0, 8.9) with the mats MAT1 (4.55, 10.35) and MAT2 (2.72, 7.62); the town gate to the north-east of the runner (6.6, .2).
# Shots: S1 hall, S2 work, S3 free, S4 daughter, S5 denied, S6 leave, S7 kill, S8 refuge, S9 hurt, S10 pay, S11 rod, S12 avenge, S13 day, S14 property, S15 miscarry, S16 husband, S17 scale, S18 eye, S19 out.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (8.0, 6.3, .55), 276, 12, 5.0, (8.3, 6.3, .55), 262, 9, 3.6)                      # 21:1 the LORD gave Moses laws to set before the people: Moses on his stone, the people in an arc
S('S2', 1, (-3.0, 4.2, .5), 8, 5, 3.0, (-3.9, 4.15, .5), 0, 5, 2.4)                         # 21:2 a Hebrew slave serves six years: he carries a bundle along the lane, his master watches
S('S3', 2, (-4.0, 4.2, .5), 335, 5, 2.4, (-3.4, 4.3, .5), 352, 5, 2.6)                       # 21:2 in the seventh year he goes out free, owing nothing
S('S4', 3, (-4.1, 3.7, .45), 345, 4, 1.7, (-4.05, 3.7, .45), 352, 4, 1.4)                    # 21:7 a daughter sold as a slave does not go free as the men do
S('S5', 4, (-4.0, 3.8, .4), 20, 6, 1.5, (-4.0, 3.8, .4), 12, 6, 1.3)                         # 21:10-11 if her master withholds food, clothing or marriage rights
S('S6', 5, (-5.0, 4.4, .5), 82, 5, 3.0, (-5.6, 4.4, .5), 76, 5, 2.8)                          # 21:11 she may leave: she walks away along the lane
S('S7', 6, (8.5, 6.25, .5), 236, 7, 1.25, (8.5, 6.25, .5), 228, 7, 1.0)                       # 21:12 whoever kills a man so that he dies shall be put to death: Moses, grave
S('S8', 7, (3.3, .85, .45), -10, 4, 2.4, (5.5, .35, .45), 4, 4, 2.4)                           # 21:13 whoever did not lie in wait may flee to a place the LORD will appoint
S('S9', 8, (4.6, 10.3, .3), 195, 12, 2.0, (4.6, 10.3, .3), 188, 12, 1.6)                     # 21:18 a quarrel: a man is hurt and keeps his bed
S('S10', 9, (3.9, 10.2, .15), 60, 3, 1.6, (4.4, 10.3, .25), 72, 14, 2.0)                      # 21:19 the attacker pays for his loss of time and has him thoroughly healed
S('S11', 10, (-4.0, 3.8, .25), 15, 12, 1.0, (-3.95, 3.82, .25), 8, 10, 0.8)                  # 21:20 a slave dies under his master's rod: the rod at the doorpost
S('S12', 11, (8.5, 6.3, .5), 272, 4, 1.5, (8.5, 6.3, .5), 282, 4, 1.4)                       # 21:20 the act is avenged: Moses, over the shoulder of one of the people
S('S13', 12, (-4.4, 3.8, .45), 10, 3, 2.2, (-4.4, 3.8, .45), 4, 3, 1.5)                      # 21:21 if the slave lives a day or two, the master is not punished
S('S14', 13, (-4.7, 3.9, .4), 335, 4, 1.5, (-4.7, 3.9, .4), 342, 4, 1.3)                     # 21:21 the slave is his property
S('S15', 14, (2.9, 7.55, .35), 168, 10, 1.8, (2.9, 7.55, .35), 176, 10, 1.5)                   # 21:22 men fight, a pregnant woman is struck and miscarries, but no further injury follows
S('S16', 15, (2.9, 7.6, .4), 110, 5, 1.6, (2.9, 7.6, .4), 100, 5, 1.3)                       # 21:22 the offender pays what her husband demands
S('S17', 16, (8.1, 6.3, .4), 268, 5, .95, (8.1, 6.3, .4), 272, 5, .7)                        # 21:23-25 life for life, eye for eye: the balance before Moses
S('S18', 17, (-4.4, 4.0, .5), 85, 4, 1.35, (-4.4, 4.0, .5), 78, 4, 1.15)                       # 21:26 a master strikes out the eye of his slave...
S('S19', 18, (-3.4, 4.4, .5), 100, 5, 2.6, (-3.2, 4.4, .5), 94, 5, 2.2)                      # 21:26-27 ...the slave goes out free
