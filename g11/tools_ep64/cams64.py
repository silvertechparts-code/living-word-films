# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (355 -> 365, never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 14): the rock of Moses at the west shore (4.1, -1.35); the assembly of the people on the west shore (x 2.0-4.1, z -.4 to 1.3); the camp round it; the sea east of x 4.9 (to 11.7), the road across the sea along z .3 (walls of water at z -.85 and z 1.45);
# the east shore (x 11.9-13.5); Pharaoh's chariots come from the west along the road (start x -10) and wait on the west bank (x .1-1.4); the pillar of fire between the camps at (1.3, -.85).
# Shots: S1 lord, S2 camp, S3 pha, S4 cha, S5 cry, S6 graves, S7 fear, S8 still, S9 go, S10 hand, S11 wind, S12 road, S13 walls, S14 follow, S15 panic, S16 fights, S17 dawn, S18 return, S19 believe, S20 end.
B = [0.0, 3.1, 6.2, 9.9, 14.0, 16.9, 20.2, 23.4, 27.2, 30.3, 33.6, 36.5, 38.8, 41.6, 43.4, 46.9, 49.4, 52.0, 56.0, 58.4, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (4.1, -1.35, .95), 250, 6, 1.9, None, 258, 6, 1.6)            # 14:1-2 the LORD told Moses: camp by the sea (Moses on the rock, the golden morning)
S('S2', 1, (3.0, .2, .3), 235, 40, 7.5, None, 232, 38, 7.0)               # 14:2 the camp by the sea: the people arrive and the tents rise (high, from the north-west)
S('S3', 2, (-10.0, .85, .6), 270, 10, 1.9, None, 262, 10, 1.6)                # 14:5 Pharaoh changed his mind (he stands in his chariot)
S('S4', 3, (-4.0, 1.2, .4), 100, 24, 6.0, None, 108, 22, 5.4)               # 14:6-9 he chased Israel with six hundred chosen chariots
S('S5', 4, (3.2, .6, .65), 232, 8, 2.6, None, 240, 8, 2.3)                 # 14:10 the Israelites cried out (the chariots in front, the people beyond)
S('S6', 5, (3.55, .55, .5), 245, 5, 1.4, None, 252, 5, 1.25)              # 14:11 were there no graves in Egypt? (a man and a woman)
S('S7', 6, (4.1, -1.35, .95), 305, 8, 2.0, None, 300, 8, 1.6)             # 14:13-14 Moses said: do not be afraid, stand firm (over the shoulders of the people)
S('S8', 7, (4.4, .3, .2), 280, 22, 7.0, None, 280, 22, 6.0)               # 14:14 keep still: the dim sea ahead (low, over the people)
S('S9', 8, (4.1, -1.35, .95), 50, 5, 1.6, None, 55, 5, 1.35)              # 14:15 the LORD said: tell Israel to go forward (Moses in the light)
S('S10', 9, (4.1, -1.35, 1.0), 255, 3, 2.3, None, 258, 3, 2.0)            # 14:16 stretch out your hand over the sea
S('S11', 10, (7.6, .3, 0), 268, 24, 7.5, None, 268, 24, 6.5)              # 14:21 a strong east wind drove the sea back (the sea opens)
S('S12', 11, (5.4, .3, .55), 268, 7, 2.6, (7.4, .3, .55), 268, 7, 2.6)    # 14:22 the Israelites went into the sea on dry ground
S('S13', 12, (8.0, .3, .5), 85, 12, 2.2, None, 85, 12, 2.6)               # 14:22 the waters were a wall for them on their right and on their left
S('S14', 13, (7.0, .3, -.3), 90, 20, 7.0, None, 90, 18, 6.6)              # 14:23 the Egyptians pursued and went into the sea
S('S15', 14, (6.8, .3, .55), 92, 5, 2.8, None, 105, 5, 2.3)               # 14:24 the LORD threw the Egyptian army into panic
S('S16', 15, (6.3, .75, .75), 100, 12, 1.6, None, 108, 12, 1.4)           # 14:25 the Egyptians said: the LORD fights for them (Pharaoh)
S('S17', 16, (11.9, .3, .7), 255, 10, 2.4, None, 262, 10, 2.2)              # 14:26-27 at daybreak Moses stretched out his hand (the east shore)
S('S18', 17, (7.4, .3, 0), 85, 24, 7.5, None, 85, 26, 8.0)                # 14:27-28 the sea returned and covered the chariots
S('S19', 18, (12.7, .3, .6), 265, 6, 2.0, None, 262, 6, 1.7)              # 14:30-31 Israel saw the great work of the LORD (the faces on the east shore)
S('S20', 19, (9.0, .3, .4), 258, 14, 8.0, None, 262, 14, 9.0)             # 14:31 the people believed in the LORD and in Moses (the calm sea at sunrise)
