# Camera keys per shot for Episode 82 (Exodus 32): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, the ledge (5.5, 0.5) with the track that zig-zags down to (5.7, 4.7); the calf and its base at (8.6, 5.6), Aaron north of it at (8.6, 4.85); Moses throws the tablets at (6.55, 4.7), they break at (7.45, 5.15); Moses by the calf at (7.7, 5.95); the camp (4.0, 8.9).
# Shots: S1 mount, S2 people, S3 gold, S4 calf, S5 cry, S6 revel, S7 lord, S8 anger, S9 plead, S10 mind, S11 descend, S12 sees, S13 throw, S14 burn, S15 powder, S16 call, S17 levites, S18 dusk, S19 up, S20 pleads, S21 angel, S22 ahead.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep82')
from data82 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
def M(n, i, keys, dy=60):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys: K(n, B[i], t, p, az, el, w, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                                  # 32:1 Moses was so long on the mountain
S('S2', 1, (8.6, 5.3, .3), 70, 8, 2.4, (8.6, 5.2, .32), 60, 8, 2.0)                                     # 32:1 the people said to Aaron: make us a god
S('S3', 2, (8.6, 5.5, .2), 45, 18, 1.2, (8.6, 5.5, .2), 35, 20, 1.0)                                    # 32:2-3 the gold earrings
S('S4', 3, (8.6, 5.6, .28), 30, 12, 1.3, (8.6, 5.6, .28), 20, 10, 1.1)                                  # 32:4 a calf
S('S5', 4, (8.6, 5.6, .3), 80, 8, 2.0, (8.6, 5.6, .3), 70, 8, 1.8)                                      # 32:4 these are your gods, O Israel
S('S6', 5, (8.6, 5.6, .3), 20, 30, 2.6, (8.6, 5.6, .3), 60, 26, 2.4)                                    # 32:6 they rose up to revel
M('S7', 6, [(15.3, (5.5, .5, .3), 50, 8, 1.1), (E(6), (5.5, .5, .3), 68, 8, .95)])                                                  # 32:7-8 the LORD said: they have acted corruptly
M('S8', 7, [(18.0, (5.5, .5, .32), 66, 6, .95), (E(7), (5.5, .5, .32), 76, 6, .8)])                                                # 32:10 let me alone, so my anger may burn against them
M('S9', 8, [(21.95, (5.5, .5, .28), 42, 9, .85), (E(8), (5.5, .5, .28), 60, 9, .72)])                                                # 32:11-13 Moses pleaded: remember Abraham, Isaac and Israel
M('S10', 9, [(26.45, (5.5, .5, .3), 62, 9, 1.0), (E(9), (5.5, .5, .3), 46, 9, 1.18)])                                              # 32:14 the LORD changed his mind
M('S11', 10, [(30.7, (5.14, .82, .3), 330, 20, 1.3), (31.2, (4.87, 1.06, .3), 330, 20, 1.3), (31.65, (4.6, 1.3, .3), 330, 20, 1.3), (32.4, (5.0, 1.6, .3), 330, 20, 1.3), (E(10), (5.4, 1.9, .3), 330, 20, 1.3)])   # 32:15 Moses came down with the tablets
S('S12', 11, (7.5, 5.0, .55), 280, 5, 2.8, (7.5, 5.0, .55), 280, 5, 2.4)                                                       # 32:19 he saw the calf and the dancing, over his shoulder
S('S13', 12, (6.9, 4.9, .5), 100, 14, 1.5, (6.9, 4.9, .5), 100, 14, 1.35)                                                     # 32:19 he threw the tablets down and broke them (the camera is east, he faces it)
S('S14', 13, (8.1, 5.8, .35), 300, 10, 1.4, (8.1, 5.8, .35), 300, 10, 1.4, dy=60)                       # 32:20 he burned the calf
S('S15', 14, (8.6, 5.6, .12), 330, 25, .9, (8.6, 5.6, .12), 330, 25, .8, dy=60)                         # 32:20 ground it to powder
S('S16', 15, (7.7, 5.95, .4), 20, 6, 1.1, (7.7, 5.95, .4), 20, 6, 1.1, dy=60)                           # 32:26 whoever is for the LORD, come to me
S('S17', 16, (7.7, 6.0, .3), 40, 14, 2.0, (7.7, 6.0, .3), 40, 14, 1.7, dy=60)                           # 32:26 the Levites gathered to him
S('S18', 17, (7.7, 6.0, .3), 100, 20, 4.0, (7.7, 6.0, .3), 100, 20, 3.6)                                                    # 32:28 about three thousand died that day (dusk over the camp)
S('S19', 18, (5.2, 3.8, .35), 330, 14, 1.6, (5.2, 3.0, .35), 330, 14, 1.6, dy=60)                       # 32:30 on the next day Moses went up
M('S20', 19, [(52.9, (5.5, .5, .25), 52, 8, .85), (E(19), (5.5, .5, .25), 66, 8, .72)])                                              # 32:31-32 forgive them, or blot me out of your book
S('S21', 20, (6.5, 2.5, 1.5), 0, 6, 6.5, (6.5, 2.5, 1.5), 0, 6, 6.5, dy=60)                             # 32:34 my angel shall go before you
M('S22', 21, [(58.7, (5.8, 5.4, .6), 270, 6, 2.6), (60.0, (7.2, 5.4, .6), 270, 6, 2.6), (61.5, (8.4, 5.4, .6), 268, 6, 2.6), (62.9, (9.4, 5.4, .6), 266, 6, 2.6)], dy=60)             # the people go on behind the light
