# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 10): Pharaoh's house HSE (-7.5, -1.0) with the throne on the portico TH (-6.02, -.6) facing east; the courtyard x -6.1..-3.7, z -2.6..0.6; Moses (-4.25, -1.1) and Aaron (-4.3, -.3) before Pharaoh (10:1-29).
# The servants of Pharaoh stand beside the throne (10:7). The fields and trees of the country; the swarm comes from the east on the east wind (10:13) and the west wind sweeps it away (10:19); Goshen's tents and flock south-west around (-3.7, 3.9) (10:23, 10:9, 10:24, 10:26).
# Shots (S20 hoof looks at Goshen from the south-east, from where the flock and the people stand clear): S1 warn, S2 tomorrow, S3 servants, S4 ruined, S5 asks, S6 allofus, S7 young, S8 onlymen, S9 wind, S10 morning, S11 eaten, S12 sinned, S13 westwind, S14 refuse, S15 dark, S16 groping, S17 goshen, S18 go, S19 moses, S20 hoof, S21 hard, S22 never, S23 asyousay.
B = [0.0, 4.3, 7.5, 10.0, 12.7, 14.6, 16.3, 18.4, 21.0, 23.0, 24.7, 27.9, 31.2, 33.9, 36.8, 39.5, 41.5, 44.9, 48.8, 49.98, 52.8, 55.0, 57.9, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 Moses and Aaron warned Pharaoh (10:3-4): over the brothers' shoulders to Pharaoh on his throne
K('S1', B[0], B[0], (-5.0, -.7, .45), 80, 6, 2.7); K('S1', B[0], E(0), (-5.0, -.7, .45), 64, 4, 1.7)
# 2 tomorrow I will bring locusts into your country (10:4): the green land in the morning haze, the sun low over the east
K('S2', B[1], B[1], (-1.0, .6, .3), 272, 8, 6.2); K('S2', B[1], E(1), (-1.0, .6, .3), 262, 7, 5.3)
# 3 the servants of Pharaoh said to him (10:7): the courtiers beside the throne
K('S3', B[2], B[2], (-5.3, -.95, .4), 25, 5, 2.5); K('S3', B[2], E(2), (-5.3, -.95, .4), 38, 5, 2.0)
# 4 do you not yet understand that Egypt is ruined? (10:7): two courtiers close
K('S4', B[3], B[3], (-5.2, -1.0, .45), 55, 3, 1.4); K('S4', B[3], E(3), (-5.2, -1.0, .45), 66, 3, 1.1)
# 5 Pharaoh asked who would go (10:8): Pharaoh from low
K('S5', B[4], B[4], (-5.95, -.6, .5), 12, 2, .9); K('S5', B[4], E(4), (-5.95, -.6, .5), 18, 2, .8)
# 6 Moses: we will go with our young and our old (10:9)
K('S6', B[5], B[5], (-4.25, -1.1, .55), 25, 4, 1.5); K('S6', B[5], E(5), (-4.25, -1.1, .55), 35, 4, 1.2)
# 7 with our sons and daughters, with our flocks and herds (10:9): Israel gathered, the flock beside them
K('S7', B[6], B[6], (-3.7, 3.9, .4), 8, 8, 4.0); K('S7', B[6], E(6), (-3.7, 3.9, .4), 14, 8, 3.3)
# 8 only the men may go (10:11): Pharaoh
K('S8', B[7], B[7], (-5.95, -.6, .5), 32, 3, .95); K('S8', B[7], E(7), (-5.95, -.6, .5), 24, 3, .85)
# 9 the LORD brought an east wind all that day and all that night (10:13): the land in the dark, the wind
K('S9', B[8], B[8], (-1.5, .3, .4), 296, 8, 5.2); K('S9', B[8], E(8), (-1.5, .3, .4), 286, 8, 4.6)
# 10 when it was morning the east wind had brought the locusts (10:13): the swarm over the land, from the east
K('S10', B[9], B[9], (1.0, .5, .8), 266, 6, 6.6); K('S10', B[9], E(9), (1.0, .5, .8), 258, 6, 6.2)
# 11 they ate all the plants and all the fruit of the trees that the hail had left (10:15): the land stripped
K('S11', B[10], B[10], (-2.0, .8, .45), 84, 7, 3.4); K('S11', B[10], E(10), (-2.0, .8, .45), 96, 7, 2.6)
# 12 I have sinned against the LORD your God and against you; forgive my sin just this once (10:16-17)
K('S12', B[11], B[11], (-5.95, -.6, .5), 30, 3, .95); K('S12', B[11], E(11), (-5.95, -.6, .5), 23, 3, .82)
# 13 the LORD turned a very strong west wind, which lifted the locusts and drove them into the Red Sea (10:19): the swarm carried away to the east
K('S13', B[12], B[12], (-1.0, -.2, .3), 8, 9, 6.0); K('S13', B[12], E(12), (-1.0, -.2, .3), 18, 9, 6.8)
# 14 but the LORD hardened Pharaoh's heart, and he would not let the Israelites go (10:20): Pharaoh turns away
K('S14', B[13], B[13], (-5.95, -.6, .5), 52, 1, .85); K('S14', B[13], E(13), (-5.95, -.6, .5), 44, 2, .8)
# 15 there was dense darkness in all the land of Egypt for three days (10:22): the darkness comes over the land
K('S15', B[14], B[14], (-2.5, .3, .3), 90, 10, 7.0); K('S15', B[14], E(14), (-2.5, .3, .3), 104, 10, 6.0)
# 16 people could not see one another (10:23): the people of the court, hands out
K('S16', B[15], B[15], (-4.8, -.9, .3), 60, 12, 3.0); K('S16', B[15], E(15), (-4.8, -.9, .3), 72, 12, 2.4)
# 17 all the Israelites had light where they lived (10:23): Goshen in the light
K('S17', B[16], B[16], (-3.7, 3.9, .4), 4, 7, 4.4); K('S17', B[16], E(16), (-3.7, 3.9, .4), 10, 7, 3.3)
# 18 go, serve the LORD; only your flocks and herds shall remain behind; your children may go with you (10:24): Pharaoh
K('S18', B[17], B[17], (-5.5, -.65, .5), 84, 4, 1.9); K('S18', B[17], E(17), (-5.5, -.65, .5), 76, 4, 1.4)
# 19 but Moses said (10:25): Moses
K('S19', B[18], B[18], (-4.25, -1.1, .55), 25, 4, 1.25); K('S19', B[18], E(18), (-4.25, -1.1, .55), 29, 4, 1.1)
# 20 not a hoof shall be left behind (10:26): Moses, and Goshen beyond him
K('S20', B[19], B[19], (-3.7, 3.9, .45), 62, 5, 2.5); K('S20', B[19], E(19), (-3.7, 3.9, .45), 52, 5, 1.95)
# 21 but the LORD hardened Pharaoh's heart, and he was not willing to let them go (10:27)
K('S21', B[20], B[20], (-5.95, -.6, .5), 12, 2, .9); K('S21', B[20], E(20), (-5.95, -.6, .5), 18, 2, .8)
# 22 Pharaoh said to him: get away from me! Never see my face again (10:28): over the brothers' shoulders to Pharaoh
K('S22', B[21], B[21], (-5.0, -.7, .45), 75, 7, 2.4); K('S22', B[21], E(21), (-5.1, -.65, .45), 62, 5, 1.6)
# 23 Moses said: Just as you say! I will never see your face again (10:29)
K('S23', B[22], B[22], (-4.25, -1.1, .55), 25, 4, 1.25); K('S23', B[22], E(22), (-4.25, -1.1, .55), 33, 4, 1.05)
