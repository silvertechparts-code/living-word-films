# Camera keys per shot for Episode 70 (Exodus 20, the foot of Mount Sinai): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x. az keys are plain numbers (never 355 -> 5).
# Places: the mountain SINP (7.2, -.6), 5 high, cloud and smoke over it; the people stand at the foot of the mountain at z 5 to 6.9 facing it (the family at the west end near (4.1, 5.3)); Moses stands in front of them at (7.2, 4.5);
# the camp of Israel (4.0, 8.9) with ten tents to the south; when they are afraid the people stand far off at z 6.5 to 8.5.
# Shots: S1 peak, S2 moses, S3 gods, S4 idols, S5 name, S6 sabbath, S7 honor, S8 land, S9 kill, S10 steal, S11 covet, S12 his, S13 thunder, S14 faroff, S15 told, S16 said, S17 end.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import B
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.2, -.6, 0.8), 12, 3, 12.0, (7.2, -.6, 1.4), 4, 3, 9.6)                      # 20:1 God spoke: the mountain in cloud, smoke and fire; light and thunder
S('S2', 1, (7.2, 4.5, .85), 8, 6, 2.6, (7.2, 4.5, .85), -2, 7, 2.0)                         # 20:2 I am the LORD your God who brought you out of Egypt: Moses at the foot, the mountain above him
S('S3', 2, (7.0, 4.8, .6), 335, 26, 8.5, (7.0, 4.8, .6), 350, 22, 7.2)                      # 20:3 no other gods: the people at the foot of the mountain
S('S4', 3, (4.4, 5.4, .5), 240, 5, 1.7, (4.4, 5.4, .5), 232, 5, 1.4)                         # 20:4-5 no idols, no bowing: a family at the foot, listening
S('S5', 4, (7.2, 4.5, .85), 70, 6, 2.0, (7.2, 4.5, .85), 58, 6, 1.7)                      # 20:7 do not take the LORD's name in vain: Moses listening
S('S6', 5, (4.4, 8.6, .5), 205, 16, 5.0, (4.4, 8.6, .5), 195, 15, 4.4)                      # 20:8-11 the sabbath: the lamps of the camp
S('S7', 6, (4.4, 5.25, .6), 262, 4, 2.0, (4.1, 5.2, .6), 250, 5, 1.5)                        # 20:12 honor your father and your mother
S('S8', 7, (7.0, 5.8, .8), 85, 15, 4.2, (7.0, 5.8, .8), 92, 14, 3.8)                        # 20:12 the land the LORD gives you
S('S9', 8, (6.8, 6.2, .55), 100, 5, 2.2, (5.4, 5.9, .55), 92, 5, 2.2)                      # 20:13-14 you shall not kill, not commit adultery: the faces, a slow track along the people
S('S10', 9, (7.2, 5.6, .6), 0, 10, 4.4, (7.2, 5.6, .6), 8, 9, 4.0)                          # 20:15-16 not steal, not bear false witness: the people against the glow of the mountain
S('S11', 10, (5.8, 8.6, .4), 270, 8, 4.0, (5.6, 8.6, .4), 262, 8, 3.4)                      # 20:17 do not covet your neighbor's house or wife
S('S12', 11, (4.1, 5.1, .55), 238, 4, 1.4, (4.1, 5.1, .55), 230, 4, 1.2)                     # 20:17 or anything that is his
S('S13', 12, (7.2, 1.2, 1.6), 350, 2, 7.5, (7.2, 1.2, 1.6), 5, 2, 6.2)                      # 20:18 the thunder, the lightning, the mountain smoking
S('S14', 13, (7.2, 7.4, .3), 10, 38, 5.4, (7.2, 7.2, .3), -2, 36, 5.0)                      # 20:18 the people stand far off, afraid
S('S15', 14, (7.2, 5.4, .8), 78, 12, 3.4, (7.2, 5.4, .8), 98, 11, 3.0)                        # 20:19 they said to Moses: you speak to us
S('S16', 15, (7.2, 4.9, .85), 4, 7, 2.2, (7.2, 5.2, .85), -4, 7, 1.9)                       # 20:20 Moses: do not be afraid
S('S17', 16, (7.2, 1.6, .2), 355, 11, 7.0, (7.2, 1.6, .4), 0, 11, 9.5)                      # 20:20 God has come to test you: the mountain in fire, Moses and the people
