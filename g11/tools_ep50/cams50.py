# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west. Camera distance is about 3.85 x w (FOV 26).
# Jacob lies on the bed at (-4.4, 4.15); Joseph (north-facing) leans over him from the south side; Pharaoh sits at (-6.02, -.6) facing east; the road runs east past the ford to the hill; the cave is at (9.45, -5.3), its mouth to the west.
# Joseph (north-facing) stands at about (-3.3, 3.5) and the ten brothers and Benjamin kneel in an arc north of him; the chest of bones stands at (-2.9, 3.62).
# Version 1 (to be tuned with camtry stills).
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
# 1 hook: Joseph falls on his father's face (50:1)
K('S1', 0.0, 0.0, (-4.45, 4.3, .35), 118, 28, 1.7); K('S1', 0.0, 3.3, (-4.45, 4.3, .35), 145, 24, 1.25)
# 2 Egypt mourns (50:3)
K('S2', 3.3, 3.3, (-4.0, 4.2, .35), -30, 30, 3.0); K('S2', 3.3, 6.9, (-4.0, 4.2, .35), -10, 28, 3.8)
# 3 Joseph asks Pharaoh's leave (50:4-5)
K('S3', 6.8, 6.8, (-5.55, -.65, .45), 122, 8, 2.2); K('S3', 6.8, 10.4, (-5.55, -.65, .45), 110, 8, 1.9)
# 4 Pharaoh: go up and bury your father (50:6)
K('S4', 10.3, 10.3, (-6.02, -.6, .55), 100, 6, 1.0); K('S4', 10.3, 13.7, (-6.02, -.6, .55), 92, 6, .85)
# 5 the great company goes up (50:7-9)
K('S5', 13.6, 13.6, (-.6, .9, .3), 25, 11, 5.2); K('S5', 13.6, 16.7, (3.2, .5, .3), 50, 10, 4.6)
# 6 they mourn at the halt (50:10)
K('S6', 16.6, 16.6, (6.6, -2.8, .3), 300, 22, 2.8); K('S6', 16.6, 19.5, (6.9, -3.0, .3), 285, 20, 2.4)
# 7 the cave of Machpelah (50:13)
K('S7', 19.4, 19.4, (8.6, -5.3, .3), 255, 12, 2.4); K('S7', 19.4, 22.0, (8.7, -5.3, .3), 268, 10, 1.9)
# 8 he returned to Egypt (50:14)
K('S8', 21.9, 21.9, (4.0, .6, .4), 105, 14, 3.6); K('S8', 21.9, 24.5, (1.4, 1.1, .4), 85, 14, 3.6)
# 9 the brothers fear (50:15): the huddle on the river bank
K('S9', 24.3, 24.3, (-3.3, 1.7, .45), 75, 16, 1.9); K('S9', 24.3, 27.9, (-3.3, 1.7, .45), 100, 14, 1.5)
# 10 they send word; Joseph weeps (50:16-17)
K('S10', 27.8, 27.8, (-3.35, .9, .55), 100, 8, 1.6); K('S10', 27.8, 32.4, (-3.35, .85, .55), 95, 8, 1.3); K('S10', 27.8, 35.2, (-3.4, .5, .62), 55, 6, .8)
# 11 they fall before him (50:18)
K('S11', 35.1, 35.1, (-3.4, 1.0, .35), 100, 24, 2.8); K('S11', 35.1, 37.6, (-3.4, 1.0, .35), 80, 22, 2.4)
# 12 do not be afraid; am I in the place of God (50:19)
K('S12', 37.5, 37.5, (-3.4, .5, .6), 14, 4, 1.1); K('S12', 37.5, 41.4, (-3.4, .5, .6), 6, 4, .95)
# 13 you meant evil; God meant it for good (50:20)
K('S13', 41.3, 41.3, (-3.4, .45, .62), 30, 3, .65); K('S13', 41.3, 44.0, (-3.4, .45, .62), 15, 3, .58)
# 14 to preserve many people alive (50:20)
K('S14', 43.9, 43.9, (3.5, 5.3, .35), 20, 22, 4.2); K('S14', 43.9, 46.2, (3.5, 5.3, .35), 5, 22, 3.6)
# 15 I will provide for you and your little ones; he spoke kindly (50:21)
K('S15', 46.1, 46.1, (-3.4, .75, .45), 50, 12, 2.2); K('S15', 46.1, 50.3, (-3.4, .75, .45), 70, 12, 1.8)
# 16 Joseph lived 110 years (50:22)
K('S16', 50.2, 50.2, (-3.4, .55, .55), 60, 8, 1.9); K('S16', 50.2, 54.2, (-3.4, .55, .55), 75, 8, 1.6)
# 17 God will bring you up to the land he swore (50:24)
K('S17', 54.1, 54.1, (-3.4, .55, .55), -60, 8, 1.9); K('S17', 54.1, 57.2, (-3.4, .55, .55), -45, 8, 1.6)
# 18 carry up my bones (50:25)
K('S18', 57.1, 57.1, (-3.2, .7, .4), 50, 22, 1.5); K('S18', 57.1, 61.0, (-3.2, .75, .5), 60, 30, 3.0)
