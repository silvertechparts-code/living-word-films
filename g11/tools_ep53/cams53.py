# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26).
# Places (Exodus 3): the bush BUSH (12.15, 5.3) on the plateau of the east hill (ground about .98); Moses stands before it at MP (11.25, 5.3) and walks up the slope from the west (8.0, 4.55) -> (10.3, 5.4);
# the flock gathers at (9.2..10.5, 6.1..6.9); the brick yard of the vision lies west of the plateau: rows of bricks (6.2, 2.0), the unfinished wall (5.1..7.5, 3.7), the mud pit (7.1, 3.3).
# Shots: S1 flock, S2 horeb, S3 fire, S4 notconsumed, S5 turned, S6 called, S7 sandals, S8 godof, S9 hidface, S10 seen, S11 rescue, S12 go, S13 whoami, S14 name, S15 iam, S16 tell, S17 forever.
B = [0.0, 3.6, 7.9, 11.0, 14.5, 17.2, 21.3, 25.0, 28.4, 31.2, 34.5, 37.5, 40.5, 44.3, 48.5, 52.5, 56.5, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
# 1 hook: Moses tends the flock of Jethro (3:1)
K('S1', B[0], B[0], (9.3, 5.1, .45), 250, 7, 2.0); K('S1', B[0], E(0), (9.5, 5.2, .45), 235, 7, 1.5)
# 2 he came to Horeb, the mountain of God (3:1)
K('S2', B[1], B[1], (10.6, 5.5, .3), 300, 22, 4.2); K('S2', B[1], E(1), (10.8, 5.5, .3), 285, 14, 3.4)
# 3 the angel of the LORD appeared as fire in a bush (3:2)
K('S3', B[2], B[2], (12.15, 5.3, .4), 285, 8, 1.5); K('S3', B[2], E(2), (12.15, 5.3, .45), 285, 8, 1.25)
# 4 it burned, but was not consumed (3:2)
K('S4', B[3], B[3], (12.1, 5.3, .45), 300, 4, .9); K('S4', B[3], E(3), (12.1, 5.3, .45), 300, 4, .7)
# 5 Moses turned aside to see (3:3)
K('S5', B[4], B[4], (11.45, 5.3, .7), 160, 8, 1.7); K('S5', B[4], E(4), (11.4, 5.3, .7), 160, 8, 1.5)
# 6 God called: Moses! Moses! He answered: here I am (3:4)
K('S6', B[5], B[5], (11.7, 5.3, .8), 25, 6, 1.5); K('S6', B[5], E(5), (11.55, 5.3, .82), 25, 6, 1.25)
# 7 take off your sandals; this is holy ground (3:5)
K('S7', B[6], B[6], (11.1, 5.35, .35), 35, 14, 1.3); K('S7', B[6], E(6), (11.1, 5.35, .32), 35, 14, .95)
# 8 I am the God of Abraham, Isaac and Jacob (3:6)
K('S8', B[7], B[7], (12.0, 5.3, .9), 320, 3, 2.6); K('S8', B[7], E(7), (12.0, 5.3, .9), 300, 3, 2.3)
# 9 Moses hid his face (3:6)
K('S9', B[8], B[8], (11.6, 5.3, .85), 35, 6, 1.3); K('S9', B[8], E(8), (11.5, 5.3, .85), 40, 6, 1.05)
# 10 I have seen my people's misery and heard their cry (3:7): the vision of the brick yard
K('S10', B[9], B[9], (6.5, 3.2, .3), 110, 16, 3.0); K('S10', B[9], E(9), (6.4, 3.2, .3), 100, 14, 2.4)
# 11 I have come down to rescue them (3:8)
K('S11', B[10], B[10], (11.8, 5.3, .8), 280, 4, 2.0); K('S11', B[10], E(10), (11.8, 5.3, .8), 280, 20, 3.4)
# 12 now go, I am sending you to Pharaoh (3:10)
K('S12', B[11], B[11], (11.7, 5.3, .8), 30, 6, 1.4); K('S12', B[11], E(11), (11.6, 5.3, .8), 30, 6, 1.2)
# 13 who am I? I will be with you (3:11-12)
K('S13', B[12], B[12], (11.5, 5.3, .8), 165, 6, 1.3); K('S13', B[12], E(12), (11.4, 5.3, .8), 160, 6, 1.1)
# 14 if Israel asks your name, what do I say? (3:13)
K('S14', B[13], B[13], (12.0, 5.3, .5), 250, 6, 1.4); K('S14', B[13], E(13), (12.0, 5.3, .5), 255, 6, 1.1)
# 15 I am who I am: I AM has sent me (3:14)
K('S15', B[14], B[14], (12.0, 5.3, .6), 280, 3, 1.3); K('S15', B[14], E(14), (12.0, 5.3, .6), 280, 3, 1.05)
# 16 tell Israel: the LORD, the God of your ancestors, sent me (3:15)
K('S16', B[15], B[15], (11.7, 5.3, .8), 10, 6, 1.8); K('S16', B[15], E(15), (11.6, 5.3, .8), 10, 6, 1.55)
# 17 this is my name forever (3:15)
K('S17', B[16], B[16], (12.0, 5.3, .6), 285, 8, 3.2); K('S17', B[16], E(16), (12.0, 5.3, .6), 285, 30, 4.6)
