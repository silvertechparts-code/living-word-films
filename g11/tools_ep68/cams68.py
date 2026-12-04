# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places (Exodus 18, the mountain of God): the camp of Israel (4.0, 8.9); Moses' place (4.0, 7.3); Jethro comes down from the hill (11.3, 4.9) and meets Moses at (8.0, 6.8);
# the altar is at (10.0, 6.9), the meal under the awning at (8.3, 9.4); Moses judges seated at (8.6, 6.3) and the people queue westward along z about 6.3; the leaders gather at z about 6.75 (x 6.4 to 2.8).
# Shots: S1 hill, S2 heard, S3 come, S4 meet, S5 tell, S6 rejoice, S7 altar, S8 meal, S9 morning, S10 evening, S11 ask, S12 reply, S13 wise, S14 advise, S15 leaders, S16 cases, S17 listen.
B = [0.0, 4.1, 6.85, 11.3, 14.2, 17.45, 22.36, 24.6, 27.35, 29.6, 31.22, 34.45, 39.0, 43.9, 49.5, 52.85, 56.7, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (11.3, 4.9, .8), 120, 9, 2.4, (11.3, 4.9, .8), 128, 9, 2.0)                       # 18:1 Jethro heard what God had done (over his shoulder, the camp below)
S('S2', 1, (11.2, 5.0, .8), 300, 6, 1.5, (11.2, 5.0, .8), 295, 6, 1.3)                       # 18:1 close on Jethro
S('S3', 2, (9.9, 5.9, .5), 30, 10, 3.4, (8.8, 6.6, .5), 20, 10, 3.0)                         # 18:5-6 he came with Moses' wife and sons
S('S4', 3, (8.0, 6.8, .6), 180, 7, 1.9, (8.0, 6.8, .6), 175, 7, 1.5)                         # 18:7 Moses bowed and kissed him
S('S5', 4, (8.35, 6.8, .7), 250, 6, 1.5, (8.35, 6.8, .7), 245, 6, 1.3)                       # 18:8 Moses told him all the LORD had done
S('S6', 5, (8.35, 6.8, .7), 215, 2, 1.5, (8.35, 6.8, .7), 205, 2, 1.2)                       # 18:9-11 Jethro rejoiced; the LORD is greater than all gods
S('S7', 6, (9.9, 6.9, .4), 70, 9, 1.8, (9.9, 6.9, .4), 76, 9, 1.5)                           # 18:12 he offered a burnt offering and sacrifices
S('S8', 7, (8.5, 9.55, .55), 325, 6, 2.2, (8.55, 9.55, .55), 302, 8, 2.3)                        # 18:12 Aaron and all the elders ate with him before God
S('S9', 8, (5.0, 6.3, .4), 285, 8, 4.0, (5.2, 6.3, .4), 282, 8, 3.6)                         # 18:13 next day Moses sat to judge the people, from morning until evening
S('S10', 9, (8.6, 6.3, .6), 260, 6, 2.2, (8.6, 6.3, .6), 255, 6, 1.9)                        # 18:13 Moses seated, the people stood about him
S('S11', 10, (9.15, 6.95, .7), 225, 6, 1.6, (9.15, 6.95, .7), 205, 6, 1.4)                   # 18:14 Jethro asked: why do you sit alone?
S('S12', 11, (8.55, 6.3, .6), 18, 6, 1.7, (8.55, 6.3, .6), 28, 7, 1.45)                       # 18:15-16 Moses answered
S('S13', 12, (9.15, 6.95, .7), 160, 8, 1.6, (7.0, 6.4, .4), 160, 25, 3.4)                    # 18:17-18 this is not wise; too heavy for you alone
S('S14', 13, (8.7, 6.6, .65), 235, 6, 2.0, (8.7, 6.6, .65), 228, 6, 1.6)                     # 18:19-20 teach them the statutes
S('S15', 14, (4.8, 6.6, .5), 5, 8, 4.0, (4.8, 6.6, .5), 12, 8, 3.4)                          # 18:21 leaders of thousands, hundreds, fifties and tens
S('S16', 15, (5.5, 6.4, .5), 320, 8, 3.4, (6.0, 6.4, .5), 285, 8, 3.0)                     # 18:22 they judge the small cases; the hard ones come to Moses
S('S17', 16, (8.5, 6.55, .65), 250, 5, 1.8, (8.2, 6.6, .6), 235, 12, 4.2)                    # 18:24 Moses listened and did all that Jethro said
