# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 7): Pharaoh's house HSE (-7.5, -1.0) with its door at (-6.55, -1.0); the throne on the portico TH (-6.02, -.6) facing east; the courtyard x -6.1..-3.7, z -2.6..0.6 (low wall, gate at x -3.7, z -1.4..-.6).
# The audience (7:8-13): Moses (-4.45, -1.0) and Aaron (-4.6, -.15) face west toward Pharaoh. Aaron's staff lands at about (-5.1, -.55); the three magicians stand at z .4 and their staffs land north of it.
# The Nile (7:14-25): the river runs north-south, centre x = RV(z) (about .42 at z .8); the west bank's edge is about x -1.0. Pharaoh comes down to the bank (-2.4, .85) facing east; Moses (-1.25, .45) and Aaron (-1.25, 1.2) face west.
# The strike is at the water in front of Aaron, about (-.45, .95); the red spreads north and south from z .95. The Egyptians dig along the west bank (x -1.5..-1.9, z .6..2.5); the tally post stands at (-1.75, 1.0).
# Shots: S1 hook, S2 pharaoh, S3 egypt, S4 brothers, S5 staff, S6 magicians, S7 swallow, S8 hard, S9 nolisten, S10 bank, S11 moses, S12 pharaoh2, S13 raise, S14 strike, S15 fish, S16 same, S17 house, S18 dig, S19 seven.
B = [0.0, 1.9, 4.0, 6.7, 11.0, 15.4, 19.9, 22.9, 25.4, 29.0, 31.7, 35.0, 37.9, 41.0, 46.4, 49.7, 52.6, 55.4, 57.6, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 the LORD said (7:1): the shaft of light on the Nile, the camera drifts up the river
K('S1', B[0], B[0], (.35, 2.6, .35), 0, 4, 2.6); K('S1', B[0], E(0), (.35, .6, .4), 0, 5, 2.0)
# 2 Pharaoh will not listen (7:4): Pharaoh on his throne
K('S2', B[1], B[1], (-5.95, -.6, .5), 28, 3, 1.0); K('S2', B[1], E(1), (-5.95, -.6, .5), 33, 3, .85)
# 3 Egypt will know that I am the LORD (7:5): the river, the land and the house of Pharaoh
K('S3', B[2], B[2], (-2.6, .4, .6), 82, 9, 6.0); K('S3', B[2], E(2), (-2.6, .4, .5), 78, 14, 4.6)
# 4 Moses was eighty and Aaron eighty-three when they spoke to Pharaoh (7:7): the brothers walk in through the gate
K('S4', B[3], B[3], (-3.3, -.95, .45), 25, 5, 2.5); K('S4', B[3], 8.9, (-4.1, -.85, .45), 28, 5, 2.2); K('S4', B[3], E(3), (-4.55, -.65, .5), 30, 4, 1.9)
# 5 Aaron threw down his staff, and it became a snake (7:10): from Aaron down to the snake before Pharaoh
K('S5', B[4], B[4], (-4.6, -.35, .45), 70, 8, 1.4); K('S5', B[4], 12.4, (-4.85, -.45, .3), 85, 10, 1.2); K('S5', B[4], 13.4, (-4.9, -.5, .2), 100, 14, 1.1); K('S5', B[4], E(4), (-4.9, -.5, .2), 105, 14, 1.0)
# 6 Pharaoh's wise men and magicians threw down staffs that became snakes (7:11-12)
K('S6', B[5], B[5], (-5.0, -.3, .3), 20, 14, 2.4); K('S6', B[5], E(5), (-5.0, -.3, .3), 12, 15, 1.9)
# 7 Aaron's staff swallowed theirs (7:12): ground level
K('S7', B[6], B[6], (-5.0, -.35, .25), 175, 21, 1.8); K('S7', B[6], E(6), (-5.0, -.35, .25), 195, 21, 1.6)
# 8 Pharaoh's heart was hard (7:13): Pharaoh from low
K('S8', B[7], B[7], (-5.95, -.6, .5), 12, 2, .9); K('S8', B[7], E(7), (-5.95, -.6, .5), 16, 2, .8)
# 9 he would not listen, as the LORD had said (7:13): the brothers look at him
K('S9', B[8], B[8], (-5.2, -.55, .5), 72, 3, 2.5); K('S9', B[8], E(8), (-5.3, -.55, .5), 78, 3, 2.0)
# 10 Moses met Pharaoh on the bank of the Nile (7:15): over the shoulders of the brothers at Pharaoh
K('S10', B[9], B[9], (-1.8, .8, .45), 92, 6, 3.4); K('S10', B[9], E(9), (-1.8, .8, .45), 98, 6, 2.9)
# 11 the LORD says, let my people go (7:16): Moses speaking
K('S11', B[10], B[10], (-1.8, .65, .5), 205, 6, 1.4); K('S11', B[10], E(10), (-1.8, .65, .5), 215, 6, 1.2)
# 12 by this you will know I am the LORD (7:17): Pharaoh, unmoved
K('S12', B[11], B[11], (-2.4, .85, .5), 114, 3, 1.0); K('S12', B[11], E(11), (-2.4, .85, .5), 110, 3, .85)
# 13 I will strike the Nile, and it will turn to blood (7:17): Aaron raises his staff over the river
K('S13', B[12], B[12], (-1.0, .9, .5), 215, 8, 1.5); K('S13', B[12], E(12), (-1.0, .9, .5), 225, 8, 1.4)
# 14 Aaron struck the Nile, and its water turned to blood (7:20): the strike, then the red spreads up and down the river
K('S14', B[13], B[13], (-1.1, 1.0, .45), 238, 8, 1.5); K('S14', B[13], 43.0, (-1.1, 1.0, .4), 232, 9, 1.45); K('S14', B[13], 43.6, (-1.0, 1.0, .25), 215, 14, 1.3); K('S14', B[13], 44.5, (-.4, 1.0, .15), 200, 22, 3.2); K('S14', B[13], E(13), (.2, .8, .1), 190, 30, 6.0)
# 15 the fish died, and the river stank (7:21): the surface of the river
K('S15', B[14], B[14], (0.0, 1.4, .1), 300, 18, 1.9); K('S15', B[14], E(14), (0.0, 1.5, .1), 312, 20, 1.5)
# 16 the magicians did the same by their magic (7:22)
K('S16', B[15], B[15], (-2.4, 2.15, .15), 95, 32, 1.5); K('S16', B[15], E(15), (-2.4, 2.15, .15), 105, 28, 1.2)
# 17 Pharaoh went into his house, unmoved (7:23): from behind, to the door
K('S17', B[16], B[16], (-5.9, -1.0, .45), 85, 3, 2.0); K('S17', B[16], E(16), (-6.2, -1.0, .45), 85, 3, 1.4)
# 18 the Egyptians dug for water (7:24)
K('S18', B[17], B[17], (-1.7, 1.6, .3), 95, 6, 2.4); K('S18', B[17], E(17), (-1.7, 1.5, .3), 105, 6, 2.0)
# 19 seven days passed (7:25): the tally post, the red river, the camera draws back
K('S19', B[18], B[18], (-1.7, 1.2, .3), 70, 6, 1.4); K('S19', B[18], E(18), (-1.7, 1.2, .3), 55, 6, 1.2)
