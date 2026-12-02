# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 8): Pharaoh's house HSE (-7.5, -1.0) with its door at (-6.55, -1.0); the throne on the portico TH (-6.02, -.6) facing east; the courtyard x -6.1..-3.7, z -2.6..0.6 (low wall, gate at x -3.7, z -1.4..-.6).
# The court (8:4-9, 8:25-28): Moses (-4.25, -1.1) and Aaron (-4.3, -.3) stand before Pharaoh. The Nile (8:1-3): the river runs north-south, centre x = RV(z) (about .42 at z .8); the west bank's edge is about x -1.0; Moses (-1.25, .45), Aaron (-1.2, 1.15), the magicians (-1.65, 2.2..3.2).
# The dust (8:12-15): Aaron (-2.2, -.95) strikes at (-2.2, -.15); Moses (-3.0, -1.0); the magicians stand in a row at z .5 facing north. Goshen (8:18): the tents south of the court, around (-3.5, 3.4).
# Shots: S1 hook, S2 warn, S3 refuse, S4 stretch, S5 cover, S6 magicians, S7 ask, S8 when, S9 tomorrow, S10 stink, S11 hard, S12 dust, S13 finger, S14 nolisten, S15 flies, S16 goshen, S17 sacrifice, S18 agreed, S19 promise, S20 left.
B = [0.0, 2.9, 5.0, 9.3, 11.0, 12.8, 14.8, 18.9, 20.6, 22.3, 24.9, 27.7, 30.2, 35.6, 37.4, 40.0, 43.0, 48.2, 51.6, 56.1, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 the LORD said to Moses (7:26): a lone frog on the bank of the Nile at dawn, the shaft of light behind it
K('S1', B[0], B[0], (-1.55, 1.7, .04), 283, 3, .55); K('S1', B[0], E(0), (-1.3, 1.4, .22), 275, 6, 2.2)
# 2 Moses speaks before Pharaoh: let my people go (7:26)
K('S2', B[1], B[1], (-5.0, -.8, .6), 58, 5, 2.7); K('S2', B[1], E(1), (-4.75, -.85, .6), 66, 5, 2.1)
# 3 or frogs will fill your palace and your bed; Pharaoh refused (7:27-29, 8:2): Pharaoh from the side, a slow push
K('S3', B[2], B[2], (-5.95, -.6, .5), 62, 3, 1.15); K('S3', B[2], E(2), (-5.95, -.6, .5), 36, 3, .85)
# 4 Aaron stretched out his hand over the waters (8:2): the brothers at the Nile, the frogs coming up
K('S4', B[3], B[3], (-1.0, .9, .5), 215, 8, 1.5); K('S4', B[3], E(3), (-1.0, .9, .5), 225, 8, 1.4)
# 5 the frogs covered Egypt (8:2): a wide crane over the land
K('S5', B[4], B[4], (-3.0, .9, .2), 100, 22, 4.6); K('S5', B[4], E(4), (-3.0, .9, .2), 112, 28, 4.0)
# 6 the magicians did the same (8:3)
K('S6', B[5], B[5], (-1.7, 2.65, .4), 100, 8, 2.8); K('S6', B[5], E(5), (-1.7, 2.65, .4), 110, 8, 2.3)
# 7 Pharaoh asked: pray that the frogs leave (8:4-5): over the shoulders of the brothers, frogs on the court
K('S7', B[6], B[6], (-5.0, -.7, .4), 72, 7, 2.8); K('S7', B[6], E(6), (-5.1, -.65, .45), 55, 5, 2.1)
# 8 Moses asked when (8:5)
K('S8', B[7], B[7], (-4.3, -.95, .55), 52, 4, 1.2); K('S8', B[7], E(7), (-4.3, -.95, .55), 60, 4, 1.05)
# 9 tomorrow, said Pharaoh (8:6)
K('S9', B[8], B[8], (-5.95, -.6, .5), 80, 4, 1.05); K('S9', B[8], E(8), (-5.95, -.6, .5), 68, 4, .85)
# 10 the frogs died and Egypt stank (8:9-10): the heaps in the court in the morning
K('S10', B[9], B[9], (-4.7, -.9, .1), 72, 14, 3.2); K('S10', B[9], E(9), (-4.7, -.9, .1), 85, 16, 2.6)
# 11 Pharaoh saw relief and hardened his heart (8:11): Pharaoh from low
K('S11', B[10], B[10], (-5.95, -.6, .5), 12, 2, .9); K('S11', B[10], E(10), (-5.95, -.6, .5), 18, 2, .8)
# 12 Aaron struck the dust, and it became gnats (8:12-13)
K('S12', B[11], B[11], (-2.2, -.5, .3), 15, 10, 2.4); K('S12', B[11], E(11), (-2.2, -.4, .25), 25, 12, 2.0)
# 13 the magicians tried and failed; the finger of God (8:14-15)
K('S13', B[12], B[12], (-2.2, .5, .45), 160, 8, 3.2); K('S13', B[12], 33.0, (-2.2, .5, .45), 155, 7, 2.2); K('S13', B[12], E(12), (-2.2, .5, .5), 150, 6, 1.5)
# 14 Pharaoh would not listen (8:15)
K('S14', B[13], B[13], (-5.95, -.6, .5), 28, 2, .95); K('S14', B[13], E(13), (-5.95, -.6, .5), 22, 2, .85)
# 15 flies swarmed his house and ruined the land (8:20)
K('S15', B[14], B[14], (-5.0, -.8, .9), 70, 16, 6.0); K('S15', B[14], E(14), (-4.6, -.8, .9), 80, 20, 5.2)
# 16 but not Goshen, where Israel lived (8:18)
K('S16', B[15], B[15], (-3.5, 3.4, .4), 10, 10, 5.2); K('S16', B[15], E(15), (-3.5, 3.4, .4), 22, 12, 4.2)
# 17 sacrifice here; three days into the wilderness (8:21-23)
K('S17', B[16], B[16], (-5.0, -.75, .45), 75, 6, 2.6); K('S17', B[16], 45.6, (-4.5, -.9, .5), 62, 5, 1.7); K('S17', B[16], E(16), (-4.3, -.95, .55), 55, 4, 1.3)
# 18 Pharaoh agreed, not too far, and asked for prayer (8:24)
K('S18', B[17], B[17], (-5.95, -.6, .5), 40, 3, 1.0); K('S18', B[17], E(17), (-5.95, -.6, .5), 30, 3, .88)
# 19 Moses promised to pray and warned: do not deceive us again (8:25)
K('S19', B[18], B[18], (-4.3, -.95, .55), 55, 4, 1.5); K('S19', B[18], 54.1, (-4.3, -.95, .55), 60, 4, 1.25); K('S19', B[18], E(18), (-4.3, -.95, .55), 68, 4, 1.05)
# 20 the flies left; Pharaoh hardened his heart again (8:27-28)
K('S20', B[19], B[19], (-5.2, -.7, .7), 72, 14, 4.6); K('S20', B[19], 57.6, (-5.5, -.65, .55), 50, 6, 2.4); K('S20', B[19], E(19), (-5.95, -.6, .5), 20, 3, .9)
