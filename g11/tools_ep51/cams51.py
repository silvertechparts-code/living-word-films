# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west. Camera distance is about 3.85 x w (FOV 26).
# Places: Joseph's coffin at (-2.98, .72); the Goshen camp around (-3.9, 4.4) with the bed at (-4.2, 4.15); the new king on the throne at (-6.02, -.6) facing east, the midwives stand east of him at (-5.1, -.95) and (-5.1, -.25);
# the brick yard east of the river: mud pit (7.1, 3.3), rows of bricks (6.2, 2.0), unfinished wall (5.1..7.5, 3.7); the granary yard (store cities) at (3.3, 3.4); the Nile runs north to south at x of about .5.
# Version 2: tuned with camtry stills (Ep51 shots 5, 8-16 re-framed; the midwives stand side by side on the road; the families gather by the river bank).
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
# 1 hook: the coffin of Joseph at dawn; the camera rises and the camp is seen beyond (1:6)
K('S1', 0.0, 0.0, (-2.98, .75, .12), 175, 7, .9); K('S1', 0.0, 3.6, (-3.7, 3.0, .3), 172, 28, 5.2)
# 2 the Israelites multiplied, the land was filled with them (1:7)
K('S2', 3.5, 3.5, (-3.9, 4.2, .3), 70, 26, 5.6); K('S2', 3.5, 8.7, (-3.9, 4.2, .3), 100, 22, 4.6)
# 3 a new king arose who did not know Joseph (1:8)
K('S3', 8.6, 8.6, (-5.6, -.65, .5), 120, 8, 3.0); K('S3', 8.6, 12.3, (-5.6, -.65, .5), 108, 8, 2.4)
# 4 he said: the Israelites are more numerous than we are (1:9)
K('S4', 12.2, 12.2, (-6.02, -.6, .6), 102, 6, 1.3); K('S4', 12.2, 15.9, (-6.02, -.6, .6), 92, 6, 1.05)
# 5 taskmasters forced them into hard labor (1:11): the brick yard
K('S5', 15.8, 15.8, (5.2, 3.0, .25), 80, 28, 3.6); K('S5', 15.8, 19.4, (5.2, 3.0, .25), 100, 24, 3.2)
# 6 they built the store cities Pithom and Raamses (1:11)
K('S6', 19.3, 19.3, (5.7, 3.6, .3), 60, 14, 2.8); K('S6', 19.3, 22.9, (5.7, 3.6, .3), 78, 12, 2.3)
# 7 the more they were oppressed, the more they multiplied (1:12): two Egyptians watch the camp
K('S7', 22.8, 22.8, (-3.8, 3.8, .3), 175, 22, 4.4); K('S7', 22.8, 26.2, (-3.8, 3.8, .3), 160, 20, 4.0)
# 8 the Egyptians made their lives bitter, mortar and brick (1:14): the pit
K('S8', 26.1, 26.1, (6.6, 3.35, .35), 125, 30, 1.7); K('S8', 26.1, 29.6, (6.6, 3.35, .35), 100, 24, 1.45)
# 9 the king ordered the Hebrew midwives, Shiphrah and Puah (1:15)
K('S9', 29.5, 29.5, (-4.7, -.6, .45), 108, 8, 1.9); K('S9', 29.5, 33.2, (-4.7, -.6, .45), 98, 8, 1.65)
# 10 kill the boys at birth, but let the girls live (1:16)
K('S10', 33.1, 33.1, (-5.6, -.6, .5), 95, 7, 1.25); K('S10', 33.1, 36.8, (-5.6, -.6, .5), 100, 6, 1.05)
# 11 the midwives feared God (1:17): dusk on the road
K('S11', 36.7, 36.7, (-3.1, 1.0, .45), 78, 6, 1.9); K('S11', 36.7, 38.5, (-2.5, 1.1, .45), 82, 5, 1.55); K('S11', 36.7, 40.4, (-2.1, 1.2, .45), 88, 5, 1.3)
# 12 they let the boys live (1:17): the lamp-lit room
K('S12', 40.3, 40.3, (-4.15, 4.3, .3), 125, 24, 1.8); K('S12', 40.3, 43.5, (-4.15, 4.3, .3), 150, 26, 1.5)
# 13 the king asked why (1:18)
K('S13', 43.4, 43.4, (-5.5, -.6, .5), 100, 8, 1.9); K('S13', 43.4, 47.0, (-5.5, -.6, .5), 94, 8, 1.65)
# 14 the Hebrew women are strong (1:19)
K('S14', 46.9, 46.9, (-5.1, -.6, .55), 52, 5, 1.55); K('S14', 46.9, 50.6, (-5.1, -.6, .55), 68, 5, 1.35)
# 15 God gave them families (1:20-21)
K('S15', 50.5, 50.5, (-3.0, 1.05, .35), 95, 12, 2.6); K('S15', 50.5, 54.0, (-3.0, 1.05, .35), 105, 12, 2.3)
# 16 Pharaoh ordered (1:22)
K('S16', 53.9, 53.9, (-6.02, -.6, .6), 62, 4, 1.4); K('S16', 53.9, 57.0, (-6.02, -.6, .6), 82, 3, 1.12)
# 17 every newborn Hebrew boy into the Nile (1:22): the empty river at dusk
K('S17', 56.9, 56.9, (.35, -.5, .12), 0, 5, 3.2); K('S17', 56.9, 60.6, (.35, -.5, .12), 0, 6, 2.5)
