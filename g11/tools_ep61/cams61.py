# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 11): Pharaoh's house HSE (-7.5, -1.0) with the throne on the portico TH (-6.02, -.6) facing east; the courtyard x -6.1..-3.7, z -2.6..0.6; Moses (-4.25, -1.1) before Pharaoh (11:4-8), alone.
# The road between the court and Goshen (-2.9, 1.4); Goshen's tents and fire (-3.4, 3.75) south-west (11:7); the walled town on the east bank (8.3, .2) as a picture of Egypt's towns at night; a poor yard with a handmill (3.3, 3.9) and the pen of the animals (4.45, 4.95) on the east bank (11:5).
# Shots: S1 lord, S2 pharaoh, S3 kind, S4 regard, S5 said, S6 lordsays, S7 midnight, S8 night, S9 throne, S10 mill, S11 animals, S12 wail, S13 never, S14 dog, S15 distinct, S16 officials, S17 go, S18 anger, S19 leaving, S20 hard, S21 notgo.
B = [0.0, 3.4, 7.5, 10.6, 13.9, 15.7, 17.5, 20.3, 23.9, 25.9, 28.0, 31.0, 34.2, 38.4, 41.5, 46.6, 49.2, 51.7, 53.8, 55.7, 58.0, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 the LORD said to Moses (11:1): Moses alone before the throne at sunset, the low sun behind the great house
K('S1', B[0], B[0], (-4.25, -1.1, .55), 100, 3, 2.6); K('S1', B[0], E(0), (-4.25, -1.1, .55), 92, 3, 1.9)
# 2 one more blow, and Pharaoh will let you go and drive you out (11:1): over Moses' shoulder to Pharaoh on his throne
K('S2', B[1], B[1], (-5.0, -.7, .45), 80, 6, 2.7); K('S2', B[1], E(1), (-5.0, -.7, .45), 64, 4, 1.7)
# 3 the LORD made the Egyptians favorable toward the people (11:3): Egyptians offering bread and water to Israelites on the road
K('S3', B[2], B[2], (-2.9, 1.4, .35), 20, 5, 2.4); K('S3', B[2], E(2), (-2.9, 1.4, .35), 32, 5, 2.0)
# 4 Moses was held in great regard in Egypt (11:3): Moses, officials with bowed heads
K('S4', B[3], B[3], (-4.5, -1.0, .5), 25, 4, 2.0); K('S4', B[3], E(3), (-4.5, -1.0, .5), 35, 4, 1.6)
# 5 Moses said (11:4): Moses, three-quarter front
K('S5', B[4], B[4], (-4.25, -1.1, .55), 335, 4, 1.8); K('S5', B[4], E(4), (-4.25, -1.1, .55), 340, 4, 1.4)
# 6 thus says the LORD (11:4): Moses close, the lit hall behind him (seen from the south-east so that the court wall does not hide him)
K('S6', B[5], B[5], (-4.25, -1.1, .62), 65, 3, 1.15); K('S6', B[5], E(5), (-4.25, -1.1, .62), 55, 3, .95)
# 7 about midnight I will go out through Egypt (11:4): the moon rises over a town of Egypt, windows lit (seen from the south-west across the river, the camp fire in the foreground)
K('S7', B[6], B[6], (6.0, .2, .9), 300, 3, 8.0); K('S7', B[6], E(6), (6.0, .2, .9), 292, 3, 6.6)
# 8 every firstborn in Egypt shall die (11:5): Pharaoh's house at night under torches, quiet
K('S8', B[7], B[7], (-6.2, -.8, .5), 60, 14, 5.2); K('S8', B[7], E(7), (-6.2, -.8, .5), 78, 17, 4.4)
# 9 from the firstborn of Pharaoh who sits on his throne (11:5): Pharaoh on his throne by torchlight
K('S9', B[8], B[8], (-5.95, -.6, .5), 20, 3, 1.15); K('S9', B[8], E(8), (-5.95, -.6, .5), 13, 3, .95)
# 10 to the firstborn of the female slave who is behind the handmill (11:5): the hands at the handmill in a poor yard
K('S10', B[9], B[9], (3.3, 3.7, .42), 8, 8, 1.3); K('S10', B[9], E(9), (3.3, 3.7, .42), 352, 8, 1.0)
# 11 and all the firstborn of the livestock (11:5): the animals in their pen at night
K('S11', B[10], B[10], (4.45, 4.95, .25), 340, 7, 2.2); K('S11', B[10], E(10), (4.45, 4.95, .25), 322, 7, 1.8)
# 12 there will be a loud cry throughout the whole land of Egypt (11:6): the town of Egypt in the night, from the north, the moon low
K('S12', B[11], B[11], (8.2, .2, 1.0), 185, 3, 9.0); K('S12', B[11], E(11), (8.2, .2, 1.0), 192, 3, 8.2)
# 13 such as has never been before and never will be again (11:6): the land at night from high above
K('S13', B[12], B[12], (-1.5, .3, .3), 100, 36, 9.0); K('S13', B[12], E(12), (-1.5, .3, .3), 108, 44, 10.0)
# 14 but not a dog shall growl at any of the Israelites (11:7): Goshen at night, the dog lying calm by the fire
K('S14', B[13], B[13], (-3.1, 4.0, .25), 140, 20, .9); K('S14', B[13], E(13), (-3.1, 4.0, .25), 130, 19, .78)
# 15 that you may know that the LORD makes a distinction between Egypt and Israel (11:7): from the north, the dark court and the lit camp
K('S15', B[14], B[14], (-4.4, 1.9, .3), 172, 12, 6.4); K('S15', B[14], E(14), (-4.4, 1.9, .3), 163, 14, 5.4)
# 16 all these your servants shall come down to me and bow low (11:8): the officials bow
K('S16', B[15], B[15], (-5.0, -1.0, .4), 40, 5, 2.8); K('S16', B[15], E(15), (-5.0, -1.0, .4), 52, 5, 2.2)
# 17 and say: go out, you and all the people who follow you (11:8)
K('S17', B[16], B[16], (-5.1, -.9, .4), 75, 4, 2.2); K('S17', B[16], E(16), (-5.1, -.9, .4), 62, 4, 1.7)
# 18 and after that I will go out; Moses left Pharaoh in hot anger (11:8): Moses close, fists tight
K('S18', B[17], B[17], (-4.25, -1.1, .6), 20, 3, 1.15); K('S18', B[17], E(17), (-4.25, -1.1, .6), 8, 3, .95)
# 19 Moses leaves the court (11:8): he walks toward us, the great house glowing behind him
K('S19', B[18], B[18], (-3.4, -1.0, .45), 85, 3, 2.6); K('S19', B[18], E(18), (-3.3, -1.0, .45), 92, 3, 3.0)
# 20 the LORD hardened Pharaoh's heart (11:10): Pharaoh from low
K('S20', B[19], B[19], (-5.95, -.6, .5), 12, 2, .9); K('S20', B[19], E(19), (-5.95, -.6, .5), 18, 2, .8)
# 21 and he did not let the people go out of his land (11:10): the people wait in the night, the camp's fire lit, the great house dark beyond
K('S21', B[20], B[20], (-4.5, 1.5, .3), 150, 18, 6.5); K('S21', B[20], E(20), (-4.5, 1.5, .3), 138, 24, 7.8)
