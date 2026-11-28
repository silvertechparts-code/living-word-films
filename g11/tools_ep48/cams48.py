# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west. Camera distance is about 3.85 x w (FOV 26).
# Israel sits at the east end of the bed (-3.86, 4.15) facing east; the sons stand east of him; Joseph stands behind them.
# Version 2: S2-S8 re-framed (higher elevation clears the tents; the household is drawn only in the wide shots).
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
# 1 hook: from the golden sky down to the lane between the tents; Joseph walks in with his two sons
K('S1', 0.0, 0.0, (-3.3, 2.6, .3), 25, 32, 6.2); K('S1', 0.0, 3.3, (-3.3, 3.4, .3), 8, 12, 3.2)
# 2 Jacob gathers his strength and sits up
K('S2', 3.2, 3.2, (-4.0, 4.15, .3), 65, 22, 1.3); K('S2', 3.2, 7.7, (-4.0, 4.15, .3), 55, 22, 1.1)
# 3 your two sons are mine (profile two-shot)
K('S3', 7.6, 7.6, (-3.6, 4.15, .4), 25, 25, 1.7); K('S3', 7.6, 12.8, (-3.6, 4.15, .4), 12, 25, 1.4)
# 4 his eyes are dim: Jacob's face
K('S4', 12.7, 12.7, (-3.86, 4.15, .55), 95, -2, .75); K('S4', 12.7, 16.0, (-3.86, 4.15, .55), 108, -2, .62)
# 5 who are these? my sons, whom God gave me (Joseph, over Jacob's shoulder)
K('S5', 15.9, 15.9, (-3.1, 4.15, .5), 232, 10, .85); K('S5', 15.9, 19.7, (-3.1, 4.15, .5), 240, 10, .75)
# 6 I never thought to see your face again: Jacob opens his arms
K('S6', 19.5, 19.5, (-3.8, 4.15, .5), 55, 14, .98); K('S6', 19.5, 24.1, (-3.8, 4.15, .5), 65, 14, .85)
# 7 Joseph bows
K('S7', 23.9, 23.9, (-3.2, 4.15, .4), 35, 22, 1.5); K('S7', 23.9, 27.4, (-3.2, 4.15, .4), 50, 22, 1.35)
# 8 the firstborn at Jacob's right hand
K('S8', 27.2, 27.2, (-3.45, 4.15, .4), 150, 28, 1.15); K('S8', 27.2, 31.2, (-3.45, 4.15, .4), 165, 28, 1.05)
# 9 the hands cross (from above)
K('S9', 31.0, 31.0, (-3.72, 4.15, .42), 80, 58, .8); K('S9', 31.0, 35.7, (-3.72, 4.15, .42), 110, 58, .65)
# 10 the prayer: Jacob's face in the lamplight
K('S10', 35.5, 35.5, (-3.86, 4.15, .52), 30, 6, .6); K('S10', 35.5, 41.9, (-3.86, 4.15, .52), 20, 6, .5)
# 11 Joseph objects
K('S11', 41.7, 41.7, (-3.0, 4.2, .6), 255, 8, .8); K('S11', 41.7, 45.9, (-3.0, 4.2, .6), 265, 8, .7)
# 12 I know, my son
K('S12', 45.7, 45.7, (-3.75, 4.15, .5), 100, 14, .85); K('S12', 45.7, 51.7, (-3.75, 4.15, .5), 115, 14, .75)
# 13 I am dying
K('S13', 51.5, 51.5, (-3.85, 4.15, .5), 8, 7, .75); K('S13', 51.5, 55.7, (-3.85, 4.15, .5), -5, 7, .65)
# 14 God will be with you: Joseph holds his father's hand
K('S14', 55.5, 55.5, (-3.65, 4.4, .38), 130, 10, .9); K('S14', 55.5, 58.3, (-3.65, 4.4, .38), 118, 10, .8)
# 15 the camp at dusk, the lamps lit, the first stars
K('S15', 58.0, 58.0, (-3.3, 3.6, .3), 35, 18, 3.4); K('S15', 58.0, 62.0, (-3.3, 3.6, .3), 15, 34, 6.5)
