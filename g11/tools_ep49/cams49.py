# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west. Camera distance is about 3.85 x w (FOV 26).
# Israel sits at the east end of the bed (-3.86, 4.15) facing east; the twelve sons stand in two arcs east of him facing him; the staff is at the bed's north side, the bow on a post to the south-east.
# Version 1 (to be tuned with camtry stills).
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
# 1 hook: from the golden sky down to the lane between the tents; the sons walk in
K('S1', 0.0, 0.0, (-3.3, 1.8, .3), 25, 30, 6.0); K('S1', 0.0, 3.3, (-3.3, 3.3, .3), 10, 14, 3.4)
# 2 Jacob calls his sons
K('S2', 3.2, 3.2, (-3.6, 4.15, .35), 120, 32, 1.8); K('S2', 3.2, 6.9, (-3.7, 4.15, .35), 150, 30, 1.6)
# 3 to Reuben (over Jacob's shoulder)
K('S3', 6.8, 6.8, (-3.65, 4.15, .4), 5, 22, 1.3); K('S3', 6.8, 10.2, (-3.65, 4.15, .4), -15, 22, 1.1)
# 4 unstable as water: Reuben lowers his eyes
K('S4', 10.0, 10.0, (-3.38, 4.15, .5), 252, 8, .75); K('S4', 10.0, 13.5, (-3.38, 4.15, .45), 262, 8, .62)
# 5 Simeon and Levi stand apart
K('S5', 13.3, 13.3, (-3.4, 4.6, .35), 250, 26, 1.8); K('S5', 13.3, 17.0, (-3.35, 4.8, .35), 235, 26, 1.5)
# 6 I will scatter them: Jacob's face
K('S6', 16.9, 16.9, (-3.86, 4.15, .55), 95, -2, .75); K('S6', 16.9, 21.5, (-3.86, 4.15, .55), 108, -2, .62)
# 7 Judah and the carved staff
K('S7', 21.3, 21.3, (-3.7, 3.85, .4), 30, 22, 1.4); K('S7', 21.3, 25.0, (-3.7, 3.85, .4), 65, 16, 1.15)
# 8 your brothers will praise you
K('S8', 24.9, 24.9, (-3.25, 4.1, .35), 255, 24, 2.0); K('S8', 24.9, 28.8, (-3.25, 4.1, .35), 240, 22, 1.7)
# 9 the prayer: Jacob's face in the lamplight
K('S9', 28.6, 28.6, (-3.86, 4.15, .52), 5, 8, .62); K('S9', 28.6, 33.6, (-3.86, 4.15, .52), -12, 8, .52)
# 10 Joseph, the bow behind him
K('S10', 33.5, 33.5, (-3.0, 4.5, .4), 262, 10, 1.1); K('S10', 33.5, 38.0, (-3.0, 4.5, .4), 275, 10, .95)
# 11 his bow stayed firm (low angle)
K('S11', 37.9, 37.9, (-3.06, 4.52, .45), 245, -4, .7); K('S11', 37.9, 41.9, (-3.06, 4.52, .45), 232, -2, .62)
# 12 the twelve tribes (from above)
K('S12', 41.7, 41.7, (-3.5, 4.2, .3), 85, 58, 2.6); K('S12', 41.7, 47.0, (-3.5, 4.2, .3), 110, 58, 2.2)
# 13 the charge: Jacob's open hands
K('S13', 46.9, 46.9, (-3.75, 4.15, .5), 100, 14, .85); K('S13', 46.9, 51.0, (-3.75, 4.15, .5), 115, 14, .75)
# 14 the cave of Machpelah (a picture of the place)
K('S14', 50.8, 50.8, (9.3, -5.3, .2), 255, 10, 1.4); K('S14', 50.8, 54.4, (9.3, -5.3, .2), 270, 8, 1.1)
# 15 he drew his feet into the bed
K('S15', 54.3, 54.3, (-4.0, 4.15, .3), 30, 30, 1.4); K('S15', 54.3, 58.0, (-4.0, 4.15, .3), 42, 28, 1.15)
# 16 the camp at dusk, the lamps lit, the first stars
K('S16', 57.9, 57.9, (-3.3, 3.6, .3), 35, 18, 3.4); K('S16', 57.9, 62.0, (-3.3, 3.6, .3), 15, 34, 6.5)
