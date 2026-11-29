# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26).
# Places (Exodus 4): the bush BUSH (12.15, 5.3) on the plateau of the east hill (ground about .98); Moses stands at MP (11.0, 5.28) facing east; the staff falls at PS (11.58, 5.58) and the snake lies along +x from PT (11.32, 5.58);
# the blood patch PB (11.46, 5.5); the slope runs down west from (10.3, 5.4) to (8.0, 4.55); Pharaoh's throne TH (-6.02, -.6); the brick yard (5.1..7.9, 1.3..4.3); the meeting place at the foot of the mountain ME (8.3, 4.66);
# the elders' half-circle east of Aaron at AC (9.5, 5.45).
# Shots: S1 believe, S2 staff, S3 snake, S4 tail, S5 hand, S6 water, S7 blood, S8 slow, S9 whogives, S10 someone, S11 anger, S12 aaron, S13 setout, S14 harden, S15 firstborn, S16 child, S17 kiss, S18 signs, S19 believed.
B = [0.0, 3.4, 5.7, 7.9, 10.8, 14.5, 17.9, 20.0, 22.3, 28.2, 31.1, 32.6, 36.0, 39.2, 43.4, 45.3, 49.5, 52.7, 55.4, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 hook: what if they do not believe me? (4:1)
K('S1', B[0], B[0], (11.6, 5.3, .35), 20, 8, 2.0); K('S1', B[0], E(0), (11.55, 5.3, .35), 12, 8, 1.65)
# 2 throw down your staff (4:3)
K('S2', B[1], B[1], (11.25, 5.45, .28), 335, 10, 1.15); K('S2', B[1], E(1), (11.3, 5.48, .22), 340, 10, .95)
# 3 it became a snake (4:3)
K('S3', B[2], B[2], (11.58, 5.58, .1), 5, 7, 1.0); K('S3', B[2], E(2), (11.58, 5.58, .12), 8, 7, .8)
# 4 take it by the tail, and it became a staff again (4:4)
K('S4', B[3], B[3], (11.2, 5.45, .22), 15, 12, 1.0); K('S4', B[3], E(3), (11.2, 5.42, .3), 18, 12, .88)
# 5 his hand turned white as snow, then healed (4:6-7)
K('S5', B[4], B[4], (11.15, 5.3, .42), 22, 6, .95); K('S5', B[4], E(4), (11.15, 5.3, .42), 28, 6, .78)
# 6 the third sign: Nile water poured on the dry ground (4:9)
K('S6', B[5], B[5], (11.3, 5.45, .2), 20, 14, .95); K('S6', B[5], E(5), (11.35, 5.47, .18), 22, 14, .8)
# 7 it will turn to blood (4:9)
K('S7', B[6], B[6], (11.42, 5.5, .1), 15, 20, .85); K('S7', B[6], E(6), (11.42, 5.5, .08), 15, 22, .68)
# 8 I am slow of speech (4:10)
K('S8', B[7], B[7], (11.0, 5.28, .5), 42, 3, .58); K('S8', B[7], E(7), (11.0, 5.28, .5), 46, 3, .47)
# 9 who gives speech? Is it not I? Go, and I will teach you (4:11-12)
K('S9', B[8], B[8], (11.6, 5.3, .55), 265, 4, 2.9); K('S9', B[8], E(8), (11.6, 5.3, .6), 268, 4, 2.5)
# 10 Lord, send someone else (4:13)
K('S10', B[9], B[9], (11.0, 5.28, .4), 36, 5, .9); K('S10', B[9], E(9), (11.0, 5.28, .4), 38, 5, .72)
# 11 the LORD grew angry (4:14)
K('S11', B[10], B[10], (12.1, 5.3, .5), 285, 4, 1.7); K('S11', B[10], E(10), (12.1, 5.3, .5), 285, 4, 1.35)
# 12 your brother Aaron speaks well, and is coming (4:14)
K('S12', B[11], B[11], (8.4, 4.55, .3), 20, 10, 2.4); K('S12', B[11], E(11), (8.6, 4.62, .3), 20, 10, 2.1)
# 13 Moses set out for Egypt with his wife and sons (4:20)
K('S13', B[12], B[12], (10.1, 5.2, .3), 20, 12, 2.4); K('S13', B[12], E(12), (9.7, 5.05, .3), 20, 12, 2.2)
# 14 I will harden Pharaoh's heart (4:21)
K('S14', B[13], B[13], (-5.7, -.6, .4), 60, 8, 1.9); K('S14', B[13], E(13), (-5.7, -.6, .4), 68, 8, 1.6)
# 15 Israel is my firstborn son (4:22)
K('S15', B[14], B[14], (6.3, 3.0, .25), 120, 16, 2.4); K('S15', B[14], E(14), (6.3, 3.0, .25), 120, 16, 2.2)
# 16 let him go, that he may serve me (4:23)
K('S16', B[15], B[15], (7.95, 2.47, .28), 95, 6, 1.0); K('S16', B[15], E(15), (7.95, 2.47, .28), 95, 6, .8)
# 17 Aaron met Moses at the mountain of God and kissed him (4:27)
K('S17', B[16], B[16], (8.2, 4.6, .3), 345, 8, 1.4); K('S17', B[16], E(16), (8.2, 4.6, .3), 345, 8, 1.05)
# 18 Aaron repeated the LORD's words and did the signs (4:30)
K('S18', B[17], B[17], (9.9, 5.5, .3), 15, 12, 2.0); K('S18', B[17], E(17), (9.9, 5.5, .3), 15, 12, 1.8)
# 19 and the people believed (4:31)
K('S19', B[18], B[18], (9.9, 5.5, .3), 305, 5, 2.8); K('S19', B[18], E(18), (9.9, 5.5, .35), 305, 5, 3.4)
