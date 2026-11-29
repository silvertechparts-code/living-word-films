# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26).
# Places (Exodus 2): the Goshen camp around (-3.9, 4.4); the mother at (-3.25, 3.1), the basket beside the tent at (-3.4, 3.55); the Nile bank where the basket is set among the reeds BKT (-.55, 3.05);
# the sister watches from (-1.75, 3.95); Pharaoh's daughter comes down the west bank from the north, stops at (-1.2, 1.95); the portico of Pharaoh's house with the throne at (-6.02, -.6);
# the brick yard east of the river: rows of bricks (6.2, 2.0), the unfinished wall (5.1..7.5, 3.7), the mud pit (7.1, 3.3); the east ridge beyond (11, 5).
# Shots: S1 hide, S2 seal, S3 reeds, S4 sister, S5 found, S6 pity, S7 mother, S8 grew, S9 adopt, S10 water, S11 beating, S12 killed, S13 ruler, S14 heard, S15 fled, S16 groan, S17 cry, S18 godheard.
B = [0.0, 3.5, 9.0, 12.2, 16.9, 20.0, 23.9, 26.7, 29.4, 32.8, 35.2, 38.4, 41.3, 45.2, 46.8, 48.9, 51.1, 53.9, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 hook: a Levite woman hid her fine baby for three months (2:2)
K('S1', B[0], B[0], (-3.25, 3.1, .4), 105, 6, .85); K('S1', B[0], E(0), (-3.2, 3.15, .36), 125, 8, 1.45)
# 2 she could hide him no more; she sealed a papyrus basket with pitch (2:3)
K('S2', B[1], B[1], (-3.2, 3.3, .35), 100, 8, 1.5); K('S2', B[1], 6.3, (-3.2, 3.5, .2), 120, 20, 1.2); K('S2', B[1], E(1), (-3.3, 3.55, .12), 130, 34, .9)
# 3 she placed him in it among the Nile reeds (2:3)
K('S3', B[2], B[2], (-2.0, 3.4, .3), 95, 10, 2.2); K('S3', B[2], E(2), (-.8, 3.1, .15), 100, 18, 1.3)
# 4 his sister stood at a distance to see what would happen (2:4); Pharaoh's daughter came down to bathe (2:5)
K('S4', B[3], B[3], (-1.75, 3.95, .22), 80, 6, 1.0); K('S4', B[3], E(3), (-1.45, 3.1, .25), 85, 12, 2.6)
# 5 she saw the basket among the reeds, sent her maid, opened it and saw the child crying (2:5-6)
K('S5', B[4], B[4], (-.9, 2.45, .3), 350, 22, 1.7); K('S5', B[4], E(4), (-.9, 2.45, .3), 350, 22, 1.3)
# 6 she took pity on him (2:6); his sister offered to find a Hebrew nurse (2:7)
K('S6', B[5], B[5], (-1.0, 2.3, .35), 355, 20, 1.2); K('S6', B[5], 22.0, (-1.15, 2.35, .35), 5, 20, 1.5); K('S6', B[5], E(5), (-1.2, 2.4, .3), 20, 18, 1.4)
# 7 the girl went and called the child's mother (2:8)
K('S7', B[6], B[6], (-1.3, 2.3, .3), 350, 20, 1.6); K('S7', B[6], E(6), (-1.3, 2.3, .3), 350, 20, 1.3)
# 8 when the child grew, his mother brought him to Pharaoh's daughter (2:10): the road to the portico
K('S8', B[7], B[7], (-4.9, -.4, .3), 100, 8, 1.7); K('S8', B[7], E(7), (-4.9, -.45, .3), 100, 8, 1.5)
# 9 he became her son; she named him Moses (2:10): the portico
K('S9', B[8], B[8], (-5.1, -.6, .3), 55, 7, 1.4); K('S9', B[8], E(8), (-5.1, -.6, .3), 70, 7, 1.05)
# 10 because I drew him out of the water (2:10): the Nile bank
K('S10', B[9], B[9], (-.85, 2.4, .3), 265, 8, 1.5); K('S10', B[9], E(9), (-.85, 2.4, .3), 255, 8, 1.3)
# 11 Moses went out to his people and saw an Egyptian beating a Hebrew (2:11)
K('S11', B[10], B[10], (5.6, 1.3, .3), 240, 10, 1.7); K('S11', B[10], E(10), (5.6, 1.3, .3), 230, 10, 1.4)
# 12 he looked this way and that, and struck the Egyptian down (2:12): the staff falls in the sand
K('S12', B[11], B[11], (5.5, 1.1, .25), 5, 10, 1.7); K('S12', B[11], 40.1, (5.5, 1.1, .25), 5, 10, 1.7); K('S12', B[11], E(11), (5.6, 1.2, .1), 10, 38, 1.35)
# 13 the next day, a Hebrew: who made you a ruler and judge over us? (2:13-14)
K('S13', B[12], B[12], (5.75, 2.7, .3), 180, 8, 1.7); K('S13', B[12], E(12), (5.75, 2.7, .3), 170, 8, 1.4)
# 14 Pharaoh heard of it (2:15)
K('S14', B[13], B[13], (-6.02, -.6, .6), 95, 7, 1.5); K('S14', B[13], E(13), (-6.02, -.6, .6), 88, 6, 1.2)
# 15 Moses fled from Pharaoh and settled in Midian (2:15)
K('S15', B[14], B[14], (7.6, 2.0, .4), 270, 5, 3.0); K('S15', B[14], E(14), (8.8, 2.4, .4), 270, 5, 3.4)
# 16 the Israelites groaned under their slavery (2:23)
K('S16', B[15], B[15], (6.2, 3.0, .3), 70, 14, 2.4); K('S16', B[15], E(15), (6.2, 3.0, .3), 85, 14, 2.0)
# 17 their cry for help rose up to God (2:23)
K('S17', B[16], B[16], (5.9, 3.0, .5), 110, 3, 1.8); K('S17', B[16], E(16), (5.9, 3.0, .5), 105, 3, 1.6)
# 18 God heard their groaning and remembered his covenant with Abraham, Isaac and Jacob (2:24)
K('S18', B[17], B[17], (-3.3, 4.3, .4), 85, 24, 6.0); K('S18', B[17], E(17), (-3.3, 4.3, .4), 85, 22, 5.0)
