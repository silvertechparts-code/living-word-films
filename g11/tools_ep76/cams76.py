# Camera keys per shot for Episode 76 (Exodus 26): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# On the terrace of pale stone the stage's ground is the level floor of the terrace (gAt = TFY), so hy is the height above the floor.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud; Moses at the foot (6.2, 5.45); the tent (8.0, 4.95): west end x 6.8, entrance x 9.2 (east), north wall z 4.475, south wall z 5.425, walls .8 high; the veil at x 7.7; the ark (7.25, 4.95); the table (8.45, 4.725); the lampstand (8.45, 5.175).
# Shots: S1 mount, S2 linen, S3 yarn, S4 woven, S5 goat, S6 skins, S7 frames, S8 gold, S9 bases, S10 bars, S11 setup, S12 mountain, S13 veil, S14 columns, S15 divide, S16 ark, S17 table, S18 lampstand, S19 screen, S20 entrance.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                       # 26:1 the LORD described the tent itself: the cloud and the glow over Sinai
S('S2', 1, (7.5, 4.95, 0), 95, 46, 1.9, (8.4, 4.95, 0), 85, 44, 2.1, dy=40)                  # 26:1 ten sheets of fine linen are laid on the terrace
S('S3', 2, (7.7, 4.95, 0), 100, 40, 1.1, (8.3, 4.95, 0), 86, 40, 1.0, dy=40)                 # 26:1 violet, purple and scarlet yarn run through them
S('S4', 3, (7.9, 4.68, .01), 90, 56, .75, (8.35, 4.68, .01), 90, 52, .7, dy=40)                  # 26:1 cherubim are woven into them
S('S5', 4, (8.0, 4.95, 0), 85, 50, 2.5, (8.0, 4.95, 0), 70, 46, 2.7, dy=40)                  # 26:7-13 eleven sheets of goat hair over it
S('S6', 5, (8.0, 4.95, 0), 70, 40, 2.7, (8.0, 4.95, 0), 58, 34, 2.9, dy=40)                  # 26:14 coverings of red-dyed rams' skins
S('S7', 6, (8.0, 4.95, .2), 40, 28, 3.4, (8.0, 4.95, .2), 55, 28, 3.1)                       # 26:15-17 upright frames of acacia wood rise
S('S8', 7, (7.6, 5.42, .3), 0, 15, 1.9, (8.4, 5.42, .3), 12, 15, 1.7)                         # 26:29 the frames are overlaid with gold
S('S9', 8, (7.4, 5.43, .1), 10, 14, 1.1, (8.4, 5.43, .1), 14, 14, 1.0, dy=-40)               # 26:19 silver bases under the frames
S('S10', 9, (8.0, 5.45, .35), 20, 18, 2.2, (8.0, 5.45, .35), 28, 18, 2.0)                    # 26:26-29 bars hold the frames together
S('S11', 10, (8.0, 4.95, .3), 60, 24, 4.0, (8.0, 4.95, .3), 70, 24, 3.6)                     # 26:30 set up the tent: the sheets are lowered over the frames
S('S12', 11, (7.0, 1.0, .9), 12, 5, 6.0, (7.0, 1.0, .9), 6, 5, 5.2)                          # 26:30 as it was shown you on the mountain
S('S13', 12, (7.7, 4.95, .35), 90, 22, 1.5, (7.7, 4.95, .35), 90, 24, 1.3, dy=40)            # 26:31 inside, hang a veil (the roof is lifted away so that the inside can be seen)
S('S14', 13, (7.7, 4.7, .3), 80, 16, 1.0, (7.7, 4.78, .3), 70, 15, .9, dy=40)                # 26:31-32 woven cherubim, on four gold-covered columns
S('S15', 14, (8.0, 4.95, 0), 90, 62, 1.7, (8.0, 4.95, 0), 90, 52, 1.5, dy=40)                # 26:33 the veil divides the holy place from the holy of holies
S('S16', 15, (7.3, 4.95, .2), 100, 70, 1.15, (7.3, 4.95, .2), 122, 64, 1.0, dy=40)           # 26:34 the ark of the covenant with its cover
S('S17', 16, (8.45, 4.73, .15), 80, 28, .95, (8.45, 4.73, .15), 72, 26, .85, dy=40)          # 26:35 the table on the north side
S('S18', 17, (8.45, 5.175, .3), 100, 32, .62, (8.45, 5.175, .3), 92, 42, .85, dy=40)          # 26:35 the lampstand on the south
S('S19', 18, (9.2, 4.95, .35), 82, 14, 1.9, (9.2, 4.95, .35), 70, 14, 1.7)                   # 26:36 the screen for the entrance
K('S20', B[19], B[19], (9.0, 4.95, .35), 40, 14, 3.0); K('S20', B[19], E(19), (8.2, 4.95, .6), 30, 12, 4.8)   # 26:36-37 on five gold-covered columns: the tent at dusk below the mountain
