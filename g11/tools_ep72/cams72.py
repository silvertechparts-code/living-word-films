# Camera keys per shot for Episode 72 (Exodus 22): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: the lane of Goshen (cinematic interpretation of settled life): the north row of houses at z about 3 with doors to the south, the step of the hero house (-4.4, 3.82), the lane axis z about 4.4, the south row (hidden in the frontal shots);
# the field of grain of the neighbor (x -7.8..-3.4, z 8.0..11.2) south-west of the lane; the seat of Moses (8.6, 6.3) with the people in an arc to the west of him; the camp of Israel (4.0, 8.9): the tent of the widow at (4.7, 10.45), the east edge of the camp (x 8..10).
# Shots: S1 hall, S2 thief, S3 graze, S4 fire, S5 good, S6 care, S7 swear, S8 turn, S9 stranger, S10 egypt, S11 widow, S12 cry, S13 listen, S14 lend, S15 pledge, S16 sunset, S17 sleep, S18 cry2, S19 equal.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (8.0, 6.3, .55), 276, 12, 5.0, (8.3, 6.3, .55), 262, 9, 3.6)                      # 22:1 (the LORD gave Moses more laws) Moses on his stone, the people in an arc
S('S2', 1, (-3.0, 4.2, .5), 8, 5, 3.0, (-3.9, 4.15, .5), 0, 5, 2.4)                         # 22:1-4 a thief pays back: he brings what he took to its owner on the lane
S('S3', 2, (-5.5, 9.6, .25), 30, 46, 3.3, (-5.5, 9.6, .25), 42, 40, 2.9)                     # 22:5 animals graze in a neighbor's field
S('S4', 3, (-5.2, 9.5, .35), 62, 28, 4.6, (-5.2, 9.5, .35), 48, 24, 4.0)                     # 22:6 a fire spreads and burns the grain
S('S5', 4, (-4.3, 9.3, .35), 85, 17, 2.7, (-4.3, 9.3, .35), 97, 15, 2.3)                       # 22:5-6 the one who did the damage makes it good
S('S6', 5, (-4.0, 3.85, .4), 345, 4, 2.0, (-4.0, 3.85, .4), 352, 4, 1.7)                     # 22:7 goods left in someone's care go missing
S('S7', 6, (-4.4, 3.82, .5), 10, 2, 1.5, (-4.4, 3.82, .5), 4, 2, 1.2)                        # 22:8-10 he swears before God that he did not take them
S('S8', 7, (5.5, 9.0, .3), 200, 22, 7.5, (5.5, 9.0, .3), 190, 17, 6.5)                      # 22:21-24 the laws turn to those no one protects: the camp from above
S('S9', 8, (8.7, 9.6, .4), 125, 8, 2.5, (8.7, 9.6, .4), 140, 8, 2.2)                           # 22:21 you shall not oppress a foreigner
S('S10', 9, (8.6, 9.8, .45), 150, 8, 2.4, (8.6, 9.8, .45), 165, 8, 2.0)                      # 22:21 for you were foreigners in Egypt
S('S11', 10, (4.7, 10.3, .3), 195, 12, 2.0, (4.7, 10.3, .3), 188, 12, 1.6)                   # 22:22 you shall not wrong any widow or orphan
S('S12', 11, (4.8, 10.4, .5), 190, 3, 1.4, (4.8, 10.4, .5), 185, 3, 1.2)                     # 22:23 if they cry out to me
S('S13', 12, (4.8, 10.4, .7), 185, 3, 1.5, (4.8, 10.4, .6), 182, 11, 3.3)                    # 22:23 I will surely listen
S('S14', 13, (-3.4, 4.2, .45), 335, 5, 2.0, (-3.4, 4.2, .45), 350, 5, 1.7)                   # 22:25 you lend money to a poor neighbor: no interest
S('S15', 14, (-3.3, 4.25, .5), 15, 5, 1.5, (-3.3, 4.25, .5), 5, 5, 1.2)                      # 22:26 you take his cloak as a pledge
S('S16', 15, (-3.3, 4.3, .45), 78, 5, 1.8, (-3.6, 4.25, .45), 90, 5, 1.5)                   # 22:26 return it before sunset
S('S17', 16, (-4.35, 3.85, .35), 345, 6, 1.4, (-4.35, 3.85, .35), 355, 6, 1.2)               # 22:27 it is his only covering for sleeping
S('S18', 17, (-4.4, 3.85, .55), 10, 2, 1.2, (-4.4, 3.85, .55), 3, 2, 1.0)                    # 22:27 if he cries out to me, I will listen, for I am compassionate
S('S19', 18, (5.8, 9.3, .5), 195, 12, 6.0, (5.8, 9.3, .5), 207, 17, 7.6)                     # 22:21-27 the widow, the foreigner, the poor man: the same light on all of them
