# Camera keys per shot for Episode 79 (Exodus 29): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace and in the court the stage's ground is the level floor (gAt = TFY), so hy is the height above the floor.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, Moses at its foot (5.45, 5.3); the tent (8.0, 4.95), entrance east at x 9.2; the court x 6.3-12.5, z 3.2-6.7, the east gate x 12.5; the altar (10.35, 4.95);
# Aaron's place (9.85, 4.25) and Moses' place (9.45, 4.25) for the washing, the dressing and the anointing; the row of the five priests z 3.95, x 10.2-11.4; the lambs (9.6, 5.06) and (9.56, 4.8); the stand with the flour (9.72, 4.2); the camp (4.0, 8.9) south-west of the tent.
# Shots: S1 mount, S2 come, S3 wash, S4 dress, S5 oil, S6 tunics, S7 caps, S8 statute, S9 seven, S10 consecrated, S11 lambs, S12 morning, S13 twilight, S14 flour, S15 wine, S16 meet, S17 glory, S18 dwell, S19 out, S20 among.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep79')
from data79 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                           # 29:1 the LORD gave Moses the rite: the cloud and the glow over Sinai
S('S2', 1, (10.3, 4.3, .2), 120, 16, 1.2, (10.2, 4.3, .2), 108, 16, 1.05, dy=40)                  # 29:1 the rite for making Aaron and his sons priests: they come into the court
S('S3', 2, (9.65, 4.25, .27), 5, 16, .8, (9.65, 4.25, .27), 12, 16, .7, dy=40)                  # 29:4 washed with water at the entrance of the tent
S('S4', 3, (9.85, 4.25, .22), 350, 14, .62, (9.85, 4.25, .22), 348, 14, .55, dy=40)                   # 29:5-6 Aaron is dressed in the sacred garments
S('S5', 4, (9.68, 4.25, .26), 8, 24, .5, (9.68, 4.25, .26), 14, 24, .45, dy=40)                  # 29:7 the anointing oil is poured on his head
S('S6', 5, (11.0, 3.95, .17), 14, 12, 1.3, (11.0, 3.95, .17), 2, 12, 1.15, dy=40)                  # 29:8 his sons in tunics
S('S7', 6, (10.95, 3.95, .2), 18, 14, 1.2, (10.95, 3.95, .2), 26, 14, 1.1, dy=40)                   # 29:9 sashes and caps
S('S8', 7, (10.8, 3.95, .2), 0, 20, 1.5, (10.8, 3.95, .2), 8, 20, 1.3, dy=40)                     # 29:9 the priesthood theirs by a perpetual statute
S('S9', 8, (10.35, 4.95, .45), 335, 14, 1.3, (10.35, 4.95, .45), 345, 18, 1.1, dy=40)             # 29:35-37 seven days of offerings
S('S10', 9, (10.8, 3.95, .22), 0, 8, 1.5, (10.8, 3.95, .22), 0, 8, 1.25, dy=40)                   # 29:35 the priests are consecrated
S('S11', 10, (9.6, 4.93, .12), 25, 20, .9, (9.6, 4.93, .12), 32, 20, .8, dy=40)                 # 29:38 two yearling lambs a day, at the entrance of the tent
S('S12', 11, (9.78, 4.78, .2), 15, 22, .9, (9.78, 4.78, .2), 10, 22, .8, dy=40)                                                # 29:39 one in the morning
S('S13', 12, (9.78, 4.78, .2), 5, 18, .9, (9.78, 4.78, .2), 10, 18, .8, dy=40)                # 29:39 one at twilight
S('S14', 13, (9.9, 4.2, .2), 355, 22, .65, (9.9, 4.2, .2), 355, 22, .55, dy=40)                  # 29:40 fine flour mixed with crushed olive oil
S('S15', 14, (9.95, 4.7, .2), 345, 20, .65, (9.95, 4.7, .2), 345, 20, .55, dy=40)                                                 # 29:40 a drink offering of wine
S('S16', 15, (9.5, 4.95, .25), 125, 20, 1.4, (9.5, 4.95, .25), 115, 20, 1.2, dy=40)               # 29:42 there the LORD will meet and speak
S('S17', 16, (8.6, 4.95, .55), 90, 18, 2.6, (8.6, 4.95, .55), 75, 18, 2.2, dy=60)                 # 29:43 my glory will make the place holy
S('S18', 17, (8.5, 4.95, .5), 50, 22, 3.6, (8.5, 4.95, .5), 30, 30, 4.4, dy=100)                  # 29:45 I will dwell among the Israelites
S('S19', 18, (6.0, 6.8, .3), 120, 18, 5.0, dy=120)                                                # 29:46 they shall know that I brought them out of Egypt
S('S20', 19, (8.0, 4.95, .4), 335, 14, 3.5, (8.0, 4.95, .4), 345, 14, 3.9, dy=150)                # 29:46 to dwell among them
