# Camera keys per shot for Episode 78 (Exodus 28): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace and in the court the stage's ground is the level floor (gAt = TFY), so hy is the height above the floor; in the workshop (WKP) the ground is its level WKY, the table top is .2 above it.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud; Moses at the foot (5.45, 5.3), the five priests come up to the line at z 6.3; the workshop (9.4, 8.0) south of the court (table x 8.55-10.25, loom 10.4, spools x 8.6-9.0, ephod 9.38, breastpiece 9.95);
# the tent (8.0, 4.95), entrance east at x 9.2 (the screen drawn aside to the south), the court x 6.3-12.5, z 3.2-6.7, the altar (10.35, 4.95), Aaron's place in the court (9.85, 4.25), the sons' row z 3.9 x 10.85-11.75.
# Shots: S1 mount, S2 bring, S3 line, S4 workshop, S5 yarns, S6 ephod, S7 onyx, S8 breast, S9 gems, S10 enters, S11 heart, S12 hem, S13 bells, S14 turban, S15 plate, S16 sons, S17 glory, S18 anoint, S19 night.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep78')
from data78 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                           # 28:1 the LORD told Moses: the cloud and the glow over Sinai
S('S2', 1, (5.6, 6.3, .26), 0, 16, 1.7, (5.62, 6.3, .26), 3, 15, 1.5, dy=40)                    # 28:1 bring near Aaron and his sons: they come up to Moses
S('S3', 2, (5.45, 5.9, .26), -6, 6, 1.35, (5.45, 5.9, .26), 4, 6, 1.15, dy=40)                  # 28:1 Nadab, Abihu, Eleazar and Ithamar: the five stand in a line
S('S4', 3, (9.7, 8.0, .2), 24, 30, 3.0, (9.7, 8.0, .2), 12, 28, 2.6, dy=40)                       # 28:3 skilled workers: the workshop
S('S5', 4, (8.55, 8.04, .25), 14, 36, .55, (8.98, 8.04, .25), 20, 36, .5, dy=40)                  # 28:5 gold, violet, purple, scarlet yarn and fine linen
S('S6', 5, (9.38, 8.12, .22), 22, 55, 1.0, (9.38, 8.12, .22), 8, 55, .85, dy=40)                  # 28:6 the ephod
S('S7', 6, (9.38, 7.8, .24), 12, 52, .4, (9.38, 7.8, .24), -6, 52, .3, dy=40)                     # 28:9-12 two onyx stones, six names on each
S('S8', 7, (9.95, 8.04, .23), 20, 60, .62, (9.95, 8.04, .23), 6, 60, .5, dy=40)                   # 28:15-17 the breastpiece, twelve stones in four rows
S('S9', 8, (9.95, 8.04, .24), 10, 46, .42, (9.95, 8.04, .24), -10, 46, .34, dy=40)                # 28:17-21 one for each tribe, each engraved with its name
S('S10', 9, (9.4, 4.9, .25), 88, 40, 1.1, (8.9, 4.9, .25), 100, 40, .95, dy=40)                   # 28:29 Aaron enters the holy place
S('S11', 10, (8.45, 4.95, .26), 80, 54, .55, (8.45, 4.95, .26), 66, 52, .45, dy=40)               # 28:29-30 the names over his heart before the LORD
K('S12', B[11], B[11], (9.0, 4.83, .13), 8, 34, .26, 40); K('S12', B[11], 39.75, (9.7, 4.83, .06), 20, 20, .2, 40); K('S12', B[11], E(11), (9.7, 4.83, .03), 22, 13, .14, 40)   # 28:33-34 on the hem of the robe, bells and pomegranates (he steps out of the door, then the close view)
S('S13', 12, (9.2, 4.85, .2), 92, 52, 1.2, (9.1, 4.85, .2), 104, 52, 1.0, dy=40)                  # 28:35 the sound is heard when he enters and leaves
S('S14', 13, (9.6, 4.5, .32), 14, 8, .5, (9.85, 4.25, .32), 4, 6, .4, dy=40)                     # 28:36-37 the turban
S('S15', 14, (9.85, 4.29, .33), 0, 4, .2, (9.85, 4.29, .33), 0, 4, .17, dy=40)                    # 28:36 a plate of pure gold: Sacred to the LORD
S('S16', 15, (11.3, 3.9, .17), 14, 12, 1.4, (11.3, 3.9, .17), 2, 12, 1.2, dy=40)                  # 28:40 tunics, sashes and caps for his sons
K('S17', B[16], B[16], (11.3, 3.9, .2), 4, 8, .95, 40); K('S17', B[16], 55.2, (11.0, 3.95, .2), 0, 30, 1.0, 40); K('S17', B[16], 55.9, (10.3, 4.1, .22), -10, 30, .8, 40); K('S17', B[16], E(16), (9.85, 4.25, .2), -20, 14, .5, 40)   # 28:40 for glory and splendor: the sons in their garments, then Aaron in his
S('S18', 17, (9.68, 4.25, .26), 12, 24, .5, (9.68, 4.25, .26), 20, 24, .42, dy=40)                 # 28:41 anointed and installed as priests
K('S19', B[18], B[18], (10.2, 4.95, .35), 75, 12, 3.2, 170); K('S19', B[18], E(18), (9.4, 4.95, .6), 55, 11, 5.6, 170)   # the court at night, the lamp lit
