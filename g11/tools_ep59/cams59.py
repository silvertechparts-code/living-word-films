# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 9): Pharaoh's house HSE (-7.5, -1.0) with its door at (-6.55, -1.0); the throne on the portico TH (-6.02, -.6) facing east; the courtyard x -6.1..-3.7, z -2.6..0.6 (low wall, gate at x -3.7, z -1.4..-.6).
# The kiln KL (-2.35, -1.5) east of the gate; Moses MK (-2.95, -1.0) and Aaron AK (-3.45, -.95) beside it (9:8-10). The court (9:13-35): Moses (-4.25, -1.1) and Aaron (-4.3, -.3) before Pharaoh.
# The fields x -3.3..-1.3, z -.9..1.7 (the herd, 9:3-6; the animals the servants bring in, the animals left in the open, 9:19-21); the barn BN (-1.7, 2.7) with its door on the north face; Goshen's tents south-west around (-3.5, 3.4) (9:26).
# Shots: S1 hook, S2 flock, S3 soot, S4 boils, S5 hard, S6 warn, S7 sky, S8 yard, S9 barn, S10 ignore, S11 staff, S12 storm, S13 struck, S14 goshen, S15 sinned, S16 pray, S17 ask, S18 fear, S19 hands, S20 left.
B = [0.0, 4.0, 7.5, 10.2, 13.4, 16.3, 19.0, 21.0, 24.2, 28.1, 30.5, 32.6, 35.6, 38.4, 40.0, 42.2, 46.1, 49.7, 53.9, 57.1, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 the livestock of Egypt (9:3-6): dawn over the pasture, still shapes lying in the fields, the sun behind them
K('S1', B[0], B[0], (-2.3, .5, .15), 98, 6, 2.9); K('S1', B[0], E(0), (-2.3, .5, .15), 86, 5, 2.3)
# 2 not one animal of Israel's died (9:6): the flock of Goshen, alive
K('S2', B[1], B[1], (-3.9, 3.4, .3), 35, 8, 2.6); K('S2', B[1], E(1), (-3.9, 3.4, .3), 50, 8, 2.4)
# 3 Moses scattered soot toward the sky (9:8-10): the brothers at the kiln
K('S3', B[2], B[2], (-3.0, -1.1, .55), 100, 6, 2.0); K('S3', B[2], E(2), (-3.0, -1.1, .65), 112, 6, 1.8)
# 4 boils on people and animals (9:9-11): the people of the court
K('S4', B[3], B[3], (-4.7, -.8, .3), 70, 14, 3.2); K('S4', B[3], E(3), (-4.7, -.8, .3), 78, 14, 2.4)
# 5 the LORD hardened Pharaoh's heart (9:12): Pharaoh from low
K('S5', B[4], B[4], (-5.95, -.6, .5), 12, 2, .9); K('S5', B[4], E(4), (-5.95, -.6, .5), 18, 2, .8)
# 6 Moses warned: tomorrow (9:13-18)
K('S6', B[5], B[5], (-4.25, -1.1, .55), 25, 4, 1.5); K('S6', B[5], E(5), (-4.25, -1.1, .55), 35, 4, 1.2)
# 7 hail worse than Egypt has ever seen (9:18): the country, the north sky darkening
K('S7', B[6], B[6], (-3.0, .5, .3), 0, 6, 6.5); K('S7', B[6], E(6), (-3.0, .5, .3), 8, 6, 7.5)
# 8 bring your animals in (9:19): the animals in the fields, the barn beyond
K('S8', B[7], B[7], (-2.2, 1.3, .25), 95, 8, 3.0); K('S8', B[7], E(7), (-2.2, 1.4, .25), 110, 9, 2.6)
# 9 some of Pharaoh's servants hurried their animals in (9:20)
K('S9', B[8], B[8], (-1.8, 2.0, .3), 75, 8, 2.8); K('S9', B[8], E(8), (-1.75, 2.25, .3), 62, 8, 2.0)
# 10 others ignored it (9:21): a farmer in the far field who does not look up
K('S10', B[9], B[9], (-2.8, .0, .35), 100, 6, 2.8); K('S10', B[9], E(9), (-2.8, .0, .35), 112, 6, 2.2)
# 11 Moses stretched out his staff toward the sky (9:23)
K('S11', B[10], B[10], (-2.95, -1.0, .8), 95, 3, 2.0); K('S11', B[10], E(10), (-2.95, -1.0, .85), 102, 3, 1.5)
# 12 thunder, hail and lightning struck Egypt (9:23-24): the storm
K('S12', B[11], B[11], (-3.2, .2, .5), 120, 18, 6.0); K('S12', B[11], E(11), (-3.2, .2, .5), 135, 16, 5.0)
# 13 everything left in the open was struck down (9:25): the fields under the hail
K('S13', B[12], B[12], (-2.9, .1, .2), 60, 10, 2.8); K('S13', B[12], E(12), (-2.9, .1, .2), 75, 12, 2.3)
# 14 Goshen was spared (9:26): sunlit tents, the hail beyond
K('S14', B[13], B[13], (-3.5, 3.4, .4), 5, 8, 4.2); K('S14', B[13], E(13), (-3.5, 3.4, .4), 14, 8, 3.6)
# 15 Pharaoh called Moses: I have sinned (9:27)
K('S15', B[14], B[14], (-5.95, -.6, .5), 30, 3, .95); K('S15', B[14], E(14), (-5.95, -.6, .5), 24, 3, .85)
# 16 the LORD is right, I and my people are wrong (9:27): over the brothers' shoulders to Pharaoh
K('S16', B[15], B[15], (-5.0, -.7, .45), 75, 7, 2.4); K('S16', B[15], E(15), (-5.1, -.65, .45), 62, 5, 1.6)
# 17 pray that the hail stops, and I will let you go (9:28)
K('S17', B[16], B[16], (-5.95, -.6, .5), 62, 3, 1.15); K('S17', B[16], E(16), (-5.95, -.6, .5), 36, 3, .85)
# 18 you do not yet fear the LORD God (9:30): Moses in three-quarter view
K('S18', B[17], B[17], (-4.25, -1.1, .55), 25, 4, 1.25); K('S18', B[17], E(17), (-4.25, -1.1, .55), 32, 4, 1.05)
# 19 Moses spread out his hands, and the hail stopped (9:33)
K('S19', B[18], B[18], (-2.95, -1.0, .6), 100, 5, 2.2); K('S19', B[18], E(18), (-2.95, -1.0, .6), 108, 5, 1.7)
# 20 Pharaoh sinned again and hardened his heart (9:34-35)
K('S20', B[19], B[19], (-5.2, -.7, .7), 72, 14, 3.4); K('S20', B[19], 58.6, (-5.5, -.65, .55), 52, 6, 1.8); K('S20', B[19], E(19), (-5.95, -.6, .5), 40, 3, .95)
