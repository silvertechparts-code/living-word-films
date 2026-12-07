# Camera keys per shot for Episode 83 (Exodus 33): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, the ledge (5.5, 0.5); the camp (4.0, 8.9) with the cloth and the ornaments at (4.2, 9.3); the tent of meeting (10.6, 6.4), its door toward the camp; the pillar of cloud (9.5, 6.8); Moses before it at (8.9, 7.0).
# Shots: S1 mount, S2 land, S3 stiff, S4 mourn, S5 weep, S6 bare, S7 pitch, S8 watch, S9 pillar, S10 face, S11 friend, S12 pray, S13 favor, S14 yours, S15 answer, S16 rest, S17 said, S18 goup, S19 glory, S20 cleft, S21 back.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep83')
from data83 import B, TM, TD, PIL, MS
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
def M(n, i, keys, dy=60):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys: K(n, B[i], t, p, az, el, w, dy)
MID = ((MS[0] + PIL[0]) / 2, (MS[1] + PIL[1]) / 2)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                                  # 33:1 the LORD told Moses: go on (the mountain in its cloud)
S('S2', 1, (9.0, 4.5, .5), 300, 18, 8.0, (9.0, 4.5, .5), 290, 16, 7.2)                                  # 33:1 go on to the promised land (the open country to the east)
S('S3', 2, (5.5, .5, .32), 40, 7, 1.2, (5.5, .5, .32), 55, 7, 1.0)                                      # 33:3 I will not go with you, for you are a stiff-necked people
S('S4', 3, (4.2, 9.3, .35), 20, 10, 2.8, (4.2, 9.3, .35), 35, 10, 2.4)                                  # 33:4 when the people heard this bad news they mourned
S('S5', 4, (4.2, 9.3, .3), 300, 14, 1.6, (4.2, 9.3, .3), 320, 14, 1.4)                                  # 33:4 they mourned (kneeling at the ornaments)
S('S6', 5, (4.2, 9.3, .08), 180, 26, .9, (4.2, 9.3, .08), 165, 26, .8)                                   # 33:4-6 no one wore ornaments (the ornaments laid down)
S('S7', 6, (TM[0], TM[1], .5), 300, 9, 3.4, (TM[0], TM[1], .5), 285, 9, 2.8)                            # 33:7 Moses pitched the tent outside the camp
S('S8', 7, (7.8, 7.4, .45), 300, 10, 3.4, (7.8, 7.4, .45), 292, 10, 3.0)                                    # 33:8 the people stood and watched Moses until he entered the tent
S('S9', 8, (PIL[0], PIL[1], 1.1), 0, 6, 3.4, (PIL[0], PIL[1], 1.1), 20, 6, 3.0)                         # 33:9 the pillar of cloud came down at the entrance
S('S10', 9, (MID[0], MID[1], .75), 0, 5, 1.6, (MID[0], MID[1], .75), 15, 5, 1.4)                         # 33:9 the LORD spoke with Moses
S('S11', 10, (MS[0], MS[1], .78), 50, 7, 1.0, (MS[0], MS[1], .78), 60, 7, .85)                          # 33:11 face to face, as one speaks to a friend
S('S12', 11, (MS[0], MS[1], .4), 300, 10, 1.4, (MS[0], MS[1], .4), 290, 10, 1.3)                        # 33:12-13 Moses prayed (from behind him, the pillar beyond)
S('S13', 12, (MS[0], MS[1], .5), 20, 8, .85, (MS[0], MS[1], .5), 35, 8, .75)                            # 33:13 if I have found favor, show me your ways
S('S14', 13, (MS[0], MS[1], .55), 60, 8, 1.0, (MS[0], MS[1], .55), 70, 8, .9)                           # 33:13 remember that this people is yours
S('S15', 14, (PIL[0], PIL[1], 1.3), 330, 4, 2.4, (PIL[0], PIL[1], 1.3), 350, 4, 2.2)                    # 33:14 the LORD answered: my presence will go with you
S('S16', 15, (PIL[0], PIL[1], .8), 280, 6, 1.9, (PIL[0], PIL[1], .8), 290, 6, 1.7)                      # 33:14 I will give you rest
S('S17', 16, (MS[0], MS[1], .7), 330, 7, 1.2, (MS[0], MS[1], .7), 345, 7, 1.1)                          # 33:15 if your presence does not go with us
S('S18', 17, (7.2, 7.4, .6), 75, 8, 1.5, (7.2, 7.4, .6), 85, 8, 1.4)                                # 33:15-16 do not make us go up from here
S('S19', 18, (5.5, .5, .3), 25, 8, 1.0, (5.5, .5, .3), 40, 8, .9)                                      # 33:18 show me your glory
S('S20', 19, (5.5, .5, .35), 25, 9, 1.2, (5.5, .5, .35), 45, 9, 1.1)                                  # 33:20-22 you cannot see my face; I will cover you with my hand
M('S21', 20, [(58.0, (6.2, 1.1, .8), 245, 12, 2.6), (60.4, (7.0, 1.8, .9), 248, 12, 3.0), (62.9, (7.8, 2.6, 1.0), 250, 12, 3.4)])   # 33:23 you will see my back (the light goes by)
