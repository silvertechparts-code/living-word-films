# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26).
# Places (Exodus 5): Pharaoh's throne TH (-6.02, -.6), Pharaoh faces east; Moses (-4.7, -.95) and Aaron (-4.7, -.3) face west before the throne; the officer at (-4.9, 0); the guards at (-6.0, -1.55) and (-6.0, .35);
# the brick yard (5.1..7.9, 1.3..4.3) with the straw heaps at (5.6..7.7, 3.95..4.65), the stubble fields (1.9..6.9, -5..-1); the foremen stand before the throne at x -4.75 (z -.95, -.5, -.05);
# the road where the foremen meet Moses and Aaron: foremen (-3.4, 1.15..2.1), Moses M2 (-2.2, 1.55), Aaron A2 (-2.2, 2.1); Moses' prayer place PRAY (-2.3, 2.0), the shaft of light stands there.
# Shots: S1 hook, S2 lord, S3 who, S4 notknow, S5 three, S6 getback, S7 ordered, S8 nostraw, S9 lazy, S10 heavier, S11 scatter, S12 beaten, S13 cried, S14 nolazy, S15 blamed, S16 prayer.
B = [0.0, 3.6, 8.1, 11.6, 14.4, 17.2, 20.2, 23.3, 28.0, 30.6, 35.0, 38.6, 43.5, 47.2, 51.2, 55.0, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 hook: Moses and Aaron before Pharaoh (5:1), low angle over their shoulders
K('S1', B[0], B[0], (-5.3, -.6, .45), 90, 8, 2.3); K('S1', B[0], E(0), (-5.3, -.6, .45), 88, 6, 1.7)
# 2 thus says the LORD, let my people go, a feast in the wilderness (5:1): Moses and Aaron from the north-west
K('S2', B[1], B[1], (-4.7, -.62, .5), 205, 4, 1.3); K('S2', B[1], E(1), (-4.7, -.62, .5), 215, 4, 1.15)
# 3 who is the LORD? (5:2): Pharaoh close
K('S3', B[2], B[2], (-5.95, -.6, .5), 30, 3, 1.0); K('S3', B[2], E(2), (-5.95, -.6, .5), 36, 3, .85)
# 4 I do not know him, I will not let Israel go (5:2): the confrontation in profile
K('S4', B[3], B[3], (-5.5, -.6, .45), 345, 5, 1.8); K('S4', B[3], E(3), (-5.5, -.6, .45), 350, 5, 1.6)
# 5 a three days' journey to sacrifice (5:3): over Pharaoh's shoulder onto Moses and Aaron
K('S5', B[4], B[4], (-4.7, -.62, .55), 15, 6, 1.3); K('S5', B[4], E(4), (-4.7, -.62, .55), 20, 6, 1.15)
# 6 get back to your work (5:4): Pharaoh from low
K('S6', B[5], B[5], (-5.95, -.6, .5), 12, 2, .9); K('S6', B[5], E(5), (-5.95, -.6, .5), 16, 2, .8)
# 7 that day Pharaoh ordered the taskmasters (5:6): Pharaoh and the officer
K('S7', B[6], B[6], (-5.2, -.1, .45), 60, 6, 1.7); K('S7', B[6], E(6), (-5.2, -.1, .45), 60, 6, 1.45)
# 8 no more straw: the yard (5:7-8)
K('S8', B[7], B[7], (6.5, 3.1, .3), 115, 14, 2.2); K('S8', B[7], E(7), (6.5, 3.1, .3), 120, 14, 1.7)
# 9 they are lazy (5:8): Pharaoh
K('S9', B[8], B[8], (-6.0, -.6, .52), 60, 5, 1.1); K('S9', B[8], E(8), (-6.0, -.6, .52), 60, 5, .95)
# 10 heavier work (5:9): the carriers in the yard
K('S10', B[9], B[9], (6.2, 2.8, .28), 60, 8, 1.6); K('S10', B[9], E(9), (6.2, 2.8, .28), 75, 8, 1.3)
# 11 the people scattered across Egypt to gather stubble (5:12)
K('S11', B[10], B[10], (4.0, -2.2, .2), 140, 14, 2.8); K('S11', B[10], E(10), (4.0, -2.2, .2), 140, 14, 2.4)
# 12 the foremen were beaten (5:14)
K('S12', B[11], B[11], (6.3, 2.2, .3), 160, 8, 1.5); K('S12', B[11], E(11), (6.3, 2.2, .3), 150, 7, 1.25)
# 13 the foremen cried out to Pharaoh (5:15)
K('S13', B[12], B[12], (-5.3, -.5, .5), 75, 6, 1.7); K('S13', B[12], E(12), (-5.3, -.5, .5), 75, 6, 1.45)
# 14 lazy! no straw, the same bricks (5:17-18): Pharaoh
K('S14', B[13], B[13], (-5.95, -.6, .5), 25, 3, .95); K('S14', B[13], E(13), (-5.95, -.6, .5), 25, 3, .8)
# 15 they blamed Moses and Aaron (5:20-21): the road
K('S15', B[14], B[14], (-3.0, 1.5, .4), 100, 6, 1.6); K('S15', B[14], E(14), (-3.0, 1.5, .4), 100, 6, 1.3)
# 16 Moses asked the LORD: why have you mistreated this people? (5:22-23): the shaft of light, dusk
K('S16', B[15], B[15], (-2.3, 2.0, .5), 125, 4, 1.25); K('S16', B[15], 57.2, (-2.3, 2.0, .5), 120, 4, 1.0); K('S16', B[15], E(15), (-2.3, 2.0, 1.7), 112, 2, 3.0)
