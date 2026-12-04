# Camera keys per shot for Episode 69 (Exodus 19, Mount Sinai): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places (Exodus 19): the mountain SINP (7.2, -.6), 5 high; the ledge LEDP (5.5, 0.5) high on its south-west flank and the zig-zag climb to it from (5.7, 4.7); the camp of Israel (4.0, 8.9) to the south; the people stand at the foot of the mountain at z 5 to 6.6;
# the washing place (8.2, 8.4); the ring of stakes at 4.7 from the summit (z about 4.1 at the middle); the horn is held at (5.9, 5.2).
# Shots: S1 peak, S2 camp, S3 climb, S4 ledge, S5 hear, S6 nation, S7 elders, S8 answer, S9 wash, S10 limits, S11 horn, S12 dawn, S13 blast, S14 tremble, S15 smoke, S16 answerth, S17 end.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep69')
from data69 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -.6, -2.6), 15, 2, 11.0, (7.2, -.6, -2.4), 8, 3, 9.2)                      # 19:1-2 the third month: Israel camped before the mountain
S('S2', 1, (5.0, 5.8, .9), 20, 8, 3.6, (5.3, 5.0, .9), 12, 9, 3.2)                          # 19:2 Moses goes up to God: leaving the camp, the mountain ahead
S('S3', 2, (5.1, 3.4, .7), 25, 10, 3.6, (5.0, 1.4, .8), 30, 10, 3.2)                        # 19:3 the climb
S('S4', 3, (5.5, .5, .9), 25, 6, 3.0, (5.5, .5, .9), 15, 5, 2.3)                          # 19:3-4 the LORD calls to Moses from the mountain: you saw what I did to Egypt
S('S5', 4, (5.5, .5, .8), 340, 5, 1.5, (5.5, .5, .8), 330, 4, 1.3)                        # 19:5-6 a treasured possession, a kingdom of priests, a holy nation
S('S6', 5, (6.1, 4.7, .9), 5, 15, 4.8, (6.4, 4.6, .9), -5, 14, 4.0)                          # 19:7 Moses comes down to the people at the foot of the mountain
S('S7', 6, (6.9, 5.1, .6), 340, 18, 2.6, (6.9, 5.1, .6), 330, 17, 2.2)                      # 19:7 Moses told the elders
S('S8', 7, (7.2, 5.9, .9), 350, 16, 5.5, (7.2, 5.9, .9), 355, 15, 4.8)                        # 19:8 all the people answered together: everything the LORD has said we will do
S('S9', 8, (8.2, 8.4, .35), 250, 10, 3.0, (8.2, 8.3, .35), 235, 11, 2.6)                    # 19:10, 19:14 they washed their clothes
S('S10', 9, (7.2, 3.9, .3), 35, 8, 5.6, (7.2, 3.9, .3), 25, 8, 4.8)                         # 19:12 limits set around the mountain
S('S11', 10, (5.9, 5.2, .9), 345, 12, 2.2, (6.0, 5.2, 1.0), 355, 11, 1.9)                    # 19:13 only when the ram's horn sounds may they go up
S('S12', 11, (7.2, -.6, -2.4), 335, 4, 8.0, (7.2, -.6, -2.2), 345, 4, 7.0)                  # 19:16 the third morning: thunder, lightning, a thick cloud
S('S13', 12, (7.2, -.6, -1.8), 25, 3, 7.0, (7.2, -.6, -1.8), 15, 3, 6.4)                    # 19:16 lightning over the mountain; a very loud horn
S('S14', 13, (7.2, 5.8, .7), 350, 15, 3.2, (7.0, 5.6, .7), 358, 14, 2.6)                      # 19:16 the whole camp trembled
S('S15', 14, (7.2, -.6, -.4), 320, 6, 6.0, (7.2, -.6, -.4), 330, 6, 5.0)                    # 19:18 smoke covered Sinai: the LORD had come down in fire; the mountain shook
S('S16', 15, (7.2, 4.4, 1.1), 335, 13, 2.5, (7.2, 4.4, 1.1), 345, 12, 2.0)                    # 19:19 Moses spoke, and God answered in thunder
S('S17', 16, (7.2, 1.2, -.5), 0, 12, 5.5, (7.2, 1.2, -.5), 0, 12, 9.0)                      # the mountain in fire, the people below
