# Camera keys per shot for Episode 73 (Exodus 23): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: the meeting ground at the mountain: the seat of Moses (8.6, 6.3) with the people in an arc to the west of him, the camp of Israel (4.0, 8.9), the open ground north of the camp (z about 7), the east edge of the camp (x 8..10); the lane of Goshen (cinematic interpretation of settled life):
# the north row of houses at z about 3 with doors to the south, the step of the hero house (-4.4, 3.82), the door of the neighbor (-2.4, 3.78), the lane axis z about 4.4; the field of grain (x -7.8..-3.4, z 8.0..11.2) south-west of the lane; the three offerings at (6.0, 6.95, 7.9; 7.55); the pillar of light at (9.5, 6.7).
# Shots: S1 hall, S2 report, S3 crowd, S4 court, S5 bribe, S6 stray, S7 return, S8 fallen, S9 stranger, S10 egypt, S11 harvest, S12 fallow, S13 gleaning, S14 work, S15 rest, S16 pilgrims, S17 feasts, S18 angel, S19 follow.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (8.0, 6.4, .5), 270, 10, 3.5, (8.2, 6.4, .5), 262, 8, 3.1)                       # 23:1 (the laws go on) Moses on his stone, the people in an arc
S('S2', 1, (6.25, 7.5, .45), 0, 5, 2.1, (6.4, 7.5, .45), 8, 5, 1.9)                          # 23:1 do not repeat a false report: the whisper goes along the row
S('S3', 2, (6.3, 7.6, .35), 0, 6, 2.3, (6.3, 7.6, .35), 8, 6, 2.1)                            # 23:2 do not follow the crowd: it goes by, one man stands
S('S4', 3, (-3.85, 4.3, .4), 350, 5, 1.8, (-3.85, 4.3, .4), 356, 5, 1.6, dy=-60)  # 23:2-3, 23:6 do not twist justice against the poor in court
S('S5', 4, (-4.0, 4.1, .5), 20, 4, 1.7, (-4.0, 4.1, .5), 12, 4, 1.4)                          # 23:8 never take a bribe
S('S6', 5, (-3.2, 4.4, .3), 15, 8, 3.1, (-3.3, 4.4, .3), 25, 8, 2.7, dy=-60)  # 23:4 your enemy's ox wandering
S('S7', 6, (-3.2, 4.3, .35), 350, 6, 2.4, (-2.9, 4.3, .35), 355, 6, 2.1, dy=-60)  # 23:4 bring it back
S('S8', 7, (-2.55, 4.55, .25), 340, 9, 2.0, (-2.55, 4.55, .3), 352, 8, 2.3, dy=-60)  # 23:5 collapsed under its load, help lift it
S('S9', 8, (8.7, 9.6, .4), 125, 8, 2.3, (8.7, 9.6, .4), 140, 8, 2.0)                          # 23:9 you shall not oppress a foreigner
S('S10', 9, (8.6, 9.8, .45), 150, 8, 2.2, (8.6, 9.8, .45), 165, 8, 1.9)                       # 23:9 you were foreigners in Egypt
S('S11', 10, (-7.0, 9.1, .3), 25, 14, 2.1, (-5.5, 9.1, .3), 35, 12, 1.9)                      # 23:10 six years sow and harvest
S('S12', 11, (-4.5, 9.4, .22), 45, 14, 2.3, (-4.7, 9.4, .22), 55, 14, 2.0)                    # 23:11 the seventh year the land lies fallow
S('S13', 12, (-5.4, 9.7, .3), 12, 12, 2.7, (-5.4, 9.7, .3), 5, 12, 2.3)                       # 23:11 so that the poor may eat from it
S('S14', 13, (-4.2, 4.5, .4), 352, 6, 2.7, (-4.0, 4.5, .4), 358, 6, 2.4, dy=-60)  # 23:12 six days you shall work
K('S15', B[14], B[14], (-2.95, 4.5, .3), 352, 4, 2.4, -60); K('S15', B[14], 44.0, (-3.9, 4.45, .3), 355, 4, 2.1, -60); K('S15', B[14], E(14), (-4.9, 4.4, .3), 360, 4, 1.9, -60)   # 23:12 rest on the seventh: animals, servants, foreigners
K('S16', B[15], B[15], (4.7, 7.8, .4), 348, 7, 2.7); K('S16', B[15], E(15), (6.9, 7.4, .4), 355, 7, 2.5)                                                     # 23:14 three times a year keep a pilgrim feast
K('S17', B[16], B[16], (5.9, 7.55, .25), 0, 14, 1.9); K('S17', B[16], 52.1, (6.7, 7.55, .25), 0, 14, 1.9); K('S17', B[16], 53.1, (7.6, 7.55, .3), 3, 14, 1.9); K('S17', B[16], E(16), (8.0, 7.55, .3), 5, 14, 2.1)   # 23:15-16 unleavened bread, the harvest, the ingathering
S('S18', 17, (7.7, 6.8, .95), 298, 6, 3.3, (7.9, 6.8, 1.0), 290, 6, 3.1)                      # 23:20 I am sending an angel before you
K('S19', B[18], B[18], (7.2, 7.0, .9), 270, 10, 4.6); K('S19', B[18], E(18), (8.4, 6.9, 1.2), 258, 22, 5.8)                                                   # 23:20-21 listen to him: they go on the way
