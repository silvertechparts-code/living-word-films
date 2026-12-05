# Camera keys per shot for Episode 74 (Exodus 24): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high); the ledge (5.5, 0.5) on its south-west flank and the zig-zag climb from (5.7, 4.7) up to it; the foot of the mountain where the people stand in three arcs (z 5.6 to 7.4); the altar (7.2, 4.95) with the twelve pillars behind it;
# where Moses stands to speak, to read and to sprinkle (7.2, 5.5); the seat and the lamp of the writing (8.9, 5.3); the vision of the elders over the ledge (north-east of it); the camp (4.0, 8.9).
# Shots: S1 mount, S2 summons, S3 distance, S4 alone, S5 tell, S6 answer, S7 write, S8 altar, S9 book, S10 hear, S11 blood, S12 covenant, S13 ascend, S14 sapphire, S15 meal, S16 called, S17 climb, S18 left, S19 cloud, S20 forty.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.4), 12, 3, 10.0, (7.2, -0.6, 1.6), 6, 3, 8.8)                      # 24:1 the LORD speaks from the mountain: the glow over the summit
S('S2', 1, (7.0, 4.9, .55), 55, 7, 3.8, (7.0, 4.9, .55), 62, 7, 3.4)                          # 24:1 come up with Aaron, Nadab, Abihu and seventy elders
S('S3', 2, (6.9, 4.8, .3), 82, 5, 3.4, (6.7, 4.8, .3), 90, 5, 3.0)                            # 24:1 worship from a distance
S('S4', 3, (5.3, 3.7, .55), 335, 10, 3.2, (5.2, 3.3, .6), 330, 11, 2.8)                       # 24:2 only Moses comes near
S('S5', 4, (7.35, 5.8, .35), 100, 5, 3.6, (7.3, 5.8, .35), 108, 5, 3.2)                       # 24:3 Moses told the people all the words of the LORD
S('S6', 5, (7.2, 6.8, .45), 0, 6, 4.2, (7.2, 6.7, .45), 8, 6, 3.7)                            # 24:3 all the people answered: we will do everything
S('S7', 6, (8.9, 5.3, .3), 46, 8, 1.05, (8.9, 5.3, .3), 54, 7, .9, dy=220)               # 24:4 Moses wrote down all the words of the LORD
S('S8', 7, (7.2, 5.0, .3), 40, 13, 2.7, (7.2, 5.0, .3), 52, 14, 2.4)                        # 24:4 an altar and twelve pillars, one for each tribe
S('S9', 8, (7.2, 5.55, .42), 72, 5, 2.0, (7.2, 5.55, .42), 80, 5, 1.8)                        # 24:7 the book of the covenant read aloud
S('S10', 9, (7.2, 6.7, .45), 12, 7, 4.0, (7.2, 6.6, .45), 4, 7, 3.6)                          # 24:7 we will hear and do
S('S11', 10, (7.2, 5.7, .5), 85, 5, 2.5, (7.2, 5.7, .5), 95, 5, 2.2)                        # 24:8 Moses took the blood and sprinkled it on the people
S('S12', 11, (7.2, 5.62, .48), 22, 4, 1.9, (7.2, 5.62, .5), 14, 4, 1.7, dy=-60)               # 24:8 the blood of the covenant
S('S13', 12, (5.2, 2.7, 1.0), 340, 9, 4.8, (5.1, 2.4, 1.1), 345, 10, 4.4)                     # 24:9 they went up
S('S14', 13, (5.8, .45, 1.15), 305, 4, 3.0, (5.8, .45, 1.2), 312, 5, 2.6)                     # 24:10 they saw the God of Israel, with a pavement of sapphire beneath his feet
S('S15', 14, (5.6, .6, .7), 42, 9, 2.4, (5.6, .6, .7), 52, 9, 2.1)                            # 24:11 they ate and drank
S('S16', 15, (5.7, .65, .85), 28, 8, 2.5, (5.8, .55, .9), 20, 9, 2.2)                         # 24:12 the LORD called Moses higher
S('S17', 16, (5.95, .1, .7), 335, 8, 2.2, (6.4, -.3, .85), 328, 9, 1.9)                       # 24:13 Moses and his assistant Joshua go up
S('S18', 17, (6.2, -.05, 1.0), 318, 6, 3.6, (6.5, -.25, 1.05), 312, 6, 3.3)                   # 24:14 Aaron and Hur are with you
K('S19', B[18], B[18], (7.2, -.3, 1.8), 22, 4, 9.0); K('S19', B[18], E(18), (7.2, -.3, 1.8), 14, 5, 7.6)                                       # 24:15-17 the cloud covered the mountain; the glory of the LORD like a consuming fire
K('S20', B[19], B[19], (7.2, 1.0, 1.8), 15, 5, 9.0); K('S20', B[19], E(19), (7.0, 1.4, 1.8), 8, 5, 9.8)                                    # 24:18 forty days and forty nights
