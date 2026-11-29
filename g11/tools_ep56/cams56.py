# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26).
# Places (Exodus 6): Moses' prayer place PRAY (-2.3, 2.0), where the shaft of light stands; Moses faces east there. The three altars of the fathers ALT (-3.9, 3.0), (-3.3, 3.3), (-2.7, 3.6) on the meadow south-west of PRAY.
# Pharaoh's throne TH (-6.02, -.6). The road where Moses speaks to the people: Moses M2 (-2.2, 1.55) faces west; the people stand at x -3.3..-4.9, z .8..2.7 and face him. The brick yard (5.1..7.9, 1.3..4.3).
# Aaron stands beside Moses at the end: (-2.3, 2.6), facing east.
# Shots: S1 hook, S2 pharaoh, S3 altars, S4 name, S5 covenant, S6 groan, S7 burdens, S8 arm, S9 people, S10 faces, S11 land, S12 told, S13 worn, S14 go, S15 howwill, S16 pharaoh2, S17 family.
B = [0.0, 3.0, 6.0, 11.9, 16.1, 19.1, 22.2, 27.2, 30.8, 34.0, 37.5, 41.1, 44.0, 47.0, 50.1, 52.4, 54.8, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 the LORD said: you will see what I will do to Pharaoh (6:1): Moses at the shaft of light, low angle
K('S1', B[0], B[0], (-2.3, 2.0, .8), 128, 10, 1.6); K('S1', B[0], E(0), (-2.3, 2.0, .7), 118, 10, 1.3)
# 2 what I will do to Pharaoh, he will let them go (6:1): Pharaoh on his throne
K('S2', B[1], B[1], (-5.95, -.6, .5), 25, 3, .95); K('S2', B[1], E(1), (-5.95, -.6, .5), 30, 3, .8)
# 3 I am the LORD, I appeared to Abraham, Isaac and Jacob as God Almighty (6:2-3): the three altars, the shaft of light on the middle one
K('S3', B[2], B[2], (-3.9, 3.0, .35), 140, 6, 1.5); K('S3', B[2], 7.9, (-3.9, 3.0, .35), 140, 6, 1.4); K('S3', B[2], 9.4, (-3.3, 3.3, .5), 140, 6, 1.4); K('S3', B[2], 11.0, (-2.7, 3.6, .4), 140, 6, 1.4); K('S3', B[2], E(2), (-2.7, 3.6, .4), 140, 6, 1.3)
# 4 by my name, the LORD, I was not known to them (6:3): Moses close
K('S4', B[3], B[3], (-2.3, 2.0, .5), 135, 3, .8); K('S4', B[3], E(3), (-2.3, 2.0, .5), 125, 3, .7)
# 5 I made my covenant with them and I remember it (6:4-5): Moses, the altars behind him
K('S5', B[4], B[4], (-2.9, 2.7, .4), 138, 6, 2.1); K('S5', B[4], E(4), (-2.9, 2.7, .4), 150, 6, 1.8)
# 6 I have heard Israel's groaning (6:5): the brick yard
K('S6', B[5], B[5], (6.3, 2.8, .3), 60, 8, 1.6); K('S6', B[5], E(5), (6.3, 2.8, .3), 75, 8, 1.3)
# 7 tell them: I will free you from Egypt's burdens (6:6): from behind Moses onto the people with their loads
K('S7', B[6], B[6], (-3.0, 1.5, .4), 100, 6, 1.6); K('S7', B[6], E(6), (-3.0, 1.5, .4), 100, 6, 1.3)
# 8 redeem you with an outstretched arm (6:6): Moses in profile, arm out toward the people
K('S8', B[7], B[7], (-3.0, 1.6, .5), 0, 5, 2.4); K('S8', B[7], E(7), (-3.0, 1.6, .5), 8, 5, 2.0)
# 9 I will take you as my people, and be your God (6:7): the people, hands raised
K('S9', B[8], B[8], (-3.9, 1.5, .5), 80, 5, 1.9); K('S9', B[8], E(8), (-3.9, 1.5, .5), 80, 5, 1.6)
# 10 you will know I am the LORD who freed you (6:7): faces
K('S10', B[9], B[9], (-3.85, 1.3, .55), 85, 4, 1.0); K('S10', B[9], E(9), (-3.85, 1.85, .55), 85, 4, 1.0)
# 11 I will bring you to the land I swore to give your ancestors (6:8): the land beyond the river
K('S11', B[10], B[10], (2.0, 0.0, .3), 270, 10, 7.0); K('S11', B[10], E(10), (2.0, 0.0, .3), 270, 10, 5.5)
# 12 Moses told them (6:9): Moses speaking, from the north-west
K('S12', B[11], B[11], (-2.3, 1.55, .7), 288, 8, 2.7); K('S12', B[11], E(11), (-2.3, 1.55, .7), 282, 8, 2.3)
# 13 they did not listen, worn down by slavery (6:9): the people turn away
K('S13', B[12], B[12], (-4.1, 1.6, .3), 100, 20, 2.6); K('S13', B[12], E(12), (-4.1, 1.6, .3), 90, 20, 3.0)
# 14 go to Pharaoh, said the LORD (6:11): Moses at the shaft of light
K('S14', B[13], B[13], (-2.3, 2.0, .5), 125, 4, 1.25); K('S14', B[13], E(13), (-2.3, 2.0, .5), 118, 2, 1.1)
# 15 Moses said: Israel did not listen (6:12): Moses from the north
K('S15', B[14], B[14], (-2.3, 2.0, .55), 175, 3, .9); K('S15', B[14], E(14), (-2.3, 2.0, .55), 165, 3, .85)
# 16 how will Pharaoh listen to me? (6:12): Pharaoh from low
K('S16', B[15], B[15], (-5.95, -.6, .5), 12, 2, .9); K('S16', B[15], E(15), (-5.95, -.6, .5), 16, 2, .8)
# 17 the family of Aaron and Moses (6:14-27): the brothers side by side, the camera draws back into the night
K('S17', B[16], B[16], (-2.3, 2.3, .5), 105, 3, 1.5); K('S17', B[16], 58.0, (-2.3, 2.3, .55), 102, 5, 2.3); K('S17', B[16], E(16), (-2.3, 2.3, .9), 100, 8, 3.6)
