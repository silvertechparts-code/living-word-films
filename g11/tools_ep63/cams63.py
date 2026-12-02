# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (355 -> 365, never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 13): Moses' rock at the fork of the roads (5.0, -.3); the assembly of the people west of it (x 2.4-4.0, z -.5 to 1.5); the short road (the continuation of the road) to the north-east, the long road to the south-east;
# the family's house in Goshen (-4.4, 3.0), cut away from the south; the camp at Etham (8.6, 4.4); the pillar of cloud and of fire at (11.2, 4.9).
# Shots: S1 lord, S2 firstborn, S3 speaks, S4 hand, S5 bread, S6 son, S7 father, S8 sign, S9 family, S10 fork, S11 behind, S12 road, S13 chest, S14 arrive, S15 etham, S16 cloud, S17 fire, S18 lit, S19 never, S20 pillar.
B = [0.0, 3.6, 7.6, 11.0, 14.6, 17.7, 19.3, 22.2, 24.1, 27.0, 31.6, 34.4, 38.6, 42.4, 44.6, 47.3, 51.8, 55.6, 57.0, 59.2, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (5.0, -.3, .95), 20, 4, 1.7, None, 5, 4, 1.45)            # 13:1 the LORD spoke to Moses: Moses on the rock at dawn, the golden light
S('S2', 1, (3.5, .9, .3), 250, 36, 3.9, None, 240, 34, 3.2)            # 13:2 consecrate to me every firstborn, of human beings and of animals
S('S3', 2, (3.3, -.1, .45), 100, 8, 1.7, None, 93, 8, 1.45)              # 13:3 Moses said to the people: remember this day (over his shoulder)
S('S4', 3, (5.0, -.3, .85), 245, 5, 1.9, None, 252, 5, 1.5)           # 13:3 the LORD brought you out of slavery by strength of hand
S('S5', 4, (-4.4, 3.0, .3), 0, 28, 2.0, None, 10, 28, 1.7)            # 13:6-7 seven days unleavened bread (cut-away of the house)
S('S6', 5, (-5.08, 3.0, .38), 35, 8, 1.0, None, 40, 8, .85)           # 13:8 when your child asks
S('S7', 6, (-3.7, 3.05, .55), 325, 6, 1.1, None, 330, 6, .9)          # 13:8 you shall tell him what the LORD did for you
S('S8', 7, (-3.7, 3.05, .62), 335, 6, .8, None, 340, 6, .7)           # 13:9 a sign on your hand
S('S9', 8, (-4.4, 3.0, .3), 5, 20, 1.5, None, 0, 24, 2.5)             # 13:9 a reminder on your forehead (the family)
S('S10', 9, (6.4, .6, 0), 250, 30, 6.5, None, 245, 32, 6.0)           # 13:17 God did not lead them by the short road: the fork from above
S('S11', 10, (6.2, -.7, .6), 296, 9, 3.9, None, 300, 9, 3.4, dy=200)  # 13:17 in case war made them turn back (behind Moses)
S('S12', 11, (5.4, 1.5, .3), 235, 36, 4.6, (7.0, 3.1, .3), 225, 36, 4.6)   # 13:18 God led the people by the wilderness road (the column on the long road)
S('S13', 12, (6.5, 2.3, .35), 0, 6, 2.0, (8.1, 3.8, .35), 8, 6, 1.7)   # 13:19 Moses took the bones of Joseph
S('S14', 13, (8.2, 4.0, .4), 85, 5, 3.6, None, 95, 5, 3.2)            # 13:20 they set out from Succoth and camped at Etham (arriving)
S('S15', 14, (9.0, 4.5, .3), 262, 10, 4.6, None, 270, 10, 4.1)        # 13:20 camped at Etham, on the edge of the wilderness
S('S16', 15, (11.0, 4.9, 1.4), 255, 6, 4.2, None, 250, 9, 3.6)        # 13:21 the LORD went in front of them in a pillar of cloud by day
S('S17', 16, (10.4, 4.8, 1.4), 240, 6, 4.6, None, 232, 6, 3.8)        # 13:21 by night in a pillar of fire
S('S18', 17, (10.1, 4.3, .6), 145, 6, .8, None, 152, 6, .7)             # 13:21 to give them light: a face lit by the fire
S('S19', 18, (10.0, 4.7, .6), 245, 24, 5.0, None, 240, 26, 5.4)       # 13:22 it never left its place before the people
S('S20', 19, (10.4, 4.7, 1.3), 250, 10, 6.0, None, 255, 12, 8.0)      # 13:22 the pillar before the people, day and night
