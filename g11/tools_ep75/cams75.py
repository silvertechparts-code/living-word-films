# Camera keys per shot for Episode 75 (Exodus 25): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north (never: inside the mountain), 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: Mount Sinai (summit 7.2, -0.6, 4.6 high) in its cloud; Moses at the foot (6.2, 5.45); the pile of gifts (6.2, 6.0); the place of the sanctuary (8.0, 4.95) with the ark (8.0, 4.55) at the far end, the table (8.5, 5.12) on the right and the lampstand (7.5, 5.12) on the left; the camp (4.0, 8.9).
# Shots: S1 mount, S2 speak, S3 hearts, S4 metals, S5 cloths, S6 stones, S7 sanct, S8 dwell, S9 ark, S10 gold, S11 covenant, S12 cover, S13 cherubim, S14 meet, S15 voice, S16 table, S17 bread, S18 lampstand, S19 lamps, S20 pattern.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep75')
from data75 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -0.6, 1.9), 12, 3, 10.5, (7.2, -0.6, 1.9), 6, 3, 9.2)                       # 25:1 the LORD spoke to Moses on the mountain: the cloud and the glow over Sinai
S('S2', 1, (6.2, 5.5, .4), 52, 6, 1.6, (6.2, 5.5, .4), 62, 6, 1.4, dy=20)   # 25:2 Moses is told: ask the Israelites for gifts
S('S3', 2, (6.0, 6.5, .3), 95, 14, 4.0, (6.1, 6.3, .3), 105, 14, 3.4)   # 25:2 from everyone whose heart prompts them: the people come from the camp
S('S4', 3, (6.2, 6.0, .2), 106, 18, .95, (6.2, 6.0, .2), 116, 18, .85, dy=-90)   # 25:3 gold, silver and bronze
S('S5', 4, (6.2, 6.0, .2), 92, 17, 1.0, (6.2, 6.0, .2), 82, 17, .9, dy=-90)   # 25:4-6 yarns, linen, acacia wood, oil, spices
S('S6', 5, (6.2, 6.0, .16), 110, 16, 1.0, (6.2, 6.0, .22), 104, 18, 2.0, dy=-40)   # 25:7 precious stones, and the pile grows
S('S7', 6, (7.4, 5.15, .15), 95, 20, 3.0, (7.4, 5.15, .15), 105, 20, 2.6)   # 25:8 let them make me a sanctuary: stakes and a cord
S('S8', 7, (7.6, 5.2, .25), 75, 22, 3.6, (7.6, 5.2, .28), 85, 18, 3.2)   # 25:8 that I may dwell in their midst: a warm light on the floor, the people around it
S('S9', 8, (8.0, 4.55, .13), 20, 24, 1.15, (8.0, 4.55, .13), 28, 24, 1.05)                      # 25:10 an ark of acacia wood
S('S10', 9, (8.0, 4.55, .13), 12, 27, 1.3, (8.0, 4.55, .1), 62, 17, 1.55)                       # 25:11-14 gold inside and out; rings and poles
S('S11', 10, (8.0, 4.55, .1), 0, 62, 1.0, (8.0, 4.55, .1), 10, 58, .9)                        # 25:16 the covenant is put inside
S('S12', 11, (8.0, 4.55, .22), 14, 24, 1.15, (8.0, 4.55, .22), 22, 22, 1.0)                    # 25:17 a cover of pure gold
S('S13', 12, (8.0, 4.55, .3), 0, 9, 1.15, (8.0, 4.55, .3), 14, 8, .95)                        # 25:18-20 two cherubim facing each other, wings spread over the cover
S('S14', 13, (8.0, 4.55, .34), 354, 8, 2.3, (8.0, 4.55, .38), 350, 8, 2.0)                    # 25:22 there I will meet you
S('S15', 14, (8.0, 4.55, .52), 4, 6, 2.5, (8.0, 4.55, .6), 10, 6, 2.2)                         # 25:22 from above the cover I will speak to you
S('S16', 15, (8.5, 5.12, .2), 330, 18, 1.1, (8.5, 5.12, .2), 342, 17, 1.0)                    # 25:23-24 a table of acacia overlaid with gold
S('S17', 16, (8.5, 5.12, .24), 20, 24, .8, (8.5, 5.12, .24), 12, 16, .72)                      # 25:30 bread always before me
S('S18', 17, (7.5, 5.12, .3), 22, 8, .9, (7.5, 5.12, .3), 14, 8, .8, dy=-50)   # 25:31-35 a lampstand of beaten gold
S('S19', 18, (7.5, 5.12, .3), 8, 6, .8, (7.5, 5.12, .3), 0, 6, .7)                             # 25:37 seven lamps
K('S20', B[19], B[19], (7.6, 5.1, .35), 18, 6, 2.2); K('S20', B[19], E(19), (7.4, 3.2, 1.4), 12, 8, 8.2)                                      # 25:40 by the pattern shown you on the mountain
