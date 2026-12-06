# Camera keys per shot for Episode 80 (Exodus 30): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace and in the court the stage's ground is the level floor (gAt = TFY), so hy is the height above the floor there; the table of the census stands west of the court on the hillside.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud, Moses at its foot (5.45, 5.3); the tent (8.0, 4.95), entrance east at x 9.2; the altar of incense (7.97, 4.95) in front of the veil (x 7.7); the court x 6.3-12.5, z 3.2-6.7, the east gate x 12.5; the burnt altar (10.35, 4.95);
# the table of the census (5.3, 6.25) west of the court, the men stand west of it; the basin (9.72, 4.95); the table of the spices (10.55, 6.12); the row of the five priests z 3.95, x 10.2-11.4; the camp (4.0, 8.9) south-west of the tent.
# Shots: S1 mount, S2 altar, S3 incense, S4 count, S5 coin, S6 ransom, S7 rich, S8 service, S9 basin, S10 wash, S11 oil, S12 spices, S13 tent, S14 ark, S15 priests, S16 recipe, S17 four, S18 grind, S19 covenant, S20 night.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep80')
from data80 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                           # 30:1 the LORD told Moses
S('S2', 1, (7.98, 4.95, .16), 85, 46, .62, (7.98, 4.95, .16), 70, 42, .52, dy=40)                  # 30:1-3 a small altar of acacia wood and gold
S('S3', 2, (7.98, 4.95, .32), 80, 34, 1.1, (7.98, 4.95, .32), 70, 32, .95, dy=40)                  # 30:7-8 incense on it each morning and each evening
S('S4', 3, (4.5, 6.3, .3), 20, 20, 3.2, (4.3, 6.3, .3), 14, 20, 3.0, dy=60)                      # 30:11 a law for counting the people
S('S5', 4, (5.4, 6.25, .3), 350, 18, 1.25, (5.4, 6.25, .3), 342, 18, 1.05, dy=40)                # 30:13 a half-shekel from each one twenty or older
S('S6', 5, (5.35, 6.25, .28), 350, 22, 1.1, (5.35, 6.25, .28), 338, 22, .95, dy=40)                  # 30:12 a ransom for his life
S('S7', 6, (5.0, 6.25, .3), 30, 14, .9, (5.0, 6.25, .3), 22, 14, .8, dy=40)                       # 30:15 the rich shall give no more and the poor no less
S('S8', 7, (5.4, 6.25, .3), 275, 12, 1.2, (5.4, 6.25, .3), 268, 12, 1.0, dy=60)                   # 30:16 for the service of the tent of meeting
S('S9', 8, (9.72, 4.95, .17), 145, 28, .68, (9.72, 4.95, .17), 138, 28, .6, dy=40)                  # 30:18 a bronze basin filled with water
S('S10', 9, (9.72, 4.95, .2), 355, 24, .75, (9.72, 4.95, .2), 5, 22, .65, dy=40)                  # 30:19-20 Aaron and his sons wash their hands and their feet
S('S11', 10, (10.55, 6.0, .25), 0, 42, 1.0, (10.55, 6.0, .25), 8, 42, .9, dy=40)                  # 30:23-24 holy anointing oil: myrrh, cinnamon, fragrant cane, cassia
S('S12', 11, (10.6, 6.1, .25), 8, 42, .9, (10.6, 6.1, .25), 0, 42, .8, dy=40)                     # 30:24-25 with olive oil
S('S13', 12, (9.1, 4.95, .3), 80, 14, 1.6, (9.1, 4.95, .3), 72, 14, 1.4, dy=60)                  # 30:26 with it anoint the tent of meeting
S('S14', 13, (7.3, 4.95, .1), 85, 68, .8, (7.75, 4.95, .1), 90, 62, 1.1, dy=40)                   # 30:26-27 the ark and the altar of incense
S('S15', 14, (10.6, 3.95, .22), 12, 22, 1.6, (10.6, 3.95, .22), 20, 22, 1.45, dy=40)             # 30:30 the priests are anointed; whatever touches them becomes holy
S('S16', 15, (10.6, 5.85, .35), 0, 36, .7, (10.6, 5.85, .35), 8, 36, .6, dy=40)                   # 30:34 the recipe for incense
S('S17', 16, (10.5, 6.1, .22), 8, 40, .75, (10.5, 6.1, .22), 0, 40, .7, dy=40)                    # 30:34 storax, onycha, galbanum, frankincense, in equal parts
S('S18', 17, (10.72, 6.1, .2), 350, 38, .5, (10.72, 6.1, .2), 358, 36, .45, dy=40)               # 30:36 some of it ground fine
S('S19', 18, (7.6, 4.95, .2), 78, 36, 1.0, (7.6, 4.95, .2), 70, 34, .9, dy=40)                    # 30:36 put before the covenant in the tent of meeting
S('S20', 19, (8.0, 4.95, .4), 335, 12, 3.2, (8.0, 4.95, .4), 345, 12, 3.6, dy=150)               # the night over the tent
