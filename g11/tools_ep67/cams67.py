# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 17, Rephidim): the camp of Israel (4.0, 8.9), Moses at (4.0, 7.3), Aaron (4.7, 7.4), Hur (3.3, 7.45); the dry basin lies north-east of the camp and the rock at Horeb on its west edge (4.5, 3.7), Moses stands at the front of it (5.78, 3.7);
# the water runs from the east face of the rock to the pool (6.8, 2.7); the battle is on the plain south-east of the camp (7.5 to 9, z 7 to 9.6) and Moses sits on the hilltop (10.7, 5.9) with Aaron and Hur; the altar is at (11.8, 4.9).
# Shots: S1 dry, S2 assembly, S3 cry, S4 stone, S5 take, S6 strike, S7 water, S8 massah, S9 tested, S10 amalek, S11 joshua, S12 fight, S13 hands, S14 down, S15 tired, S16 held, S17 victory, S18 altar.
B = [0.0, 4.3, 7.2, 9.4, 12.3, 15.8, 17.8, 20.6, 23.6, 26.1, 27.6, 33.9, 38.0, 41.2, 44.2, 48.0, 52.4, 55.4, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (6.4, 5.2, .4), 200, 11, 6.2, (6.2, 5.9, .4), 208, 11, 5.2)                      # 17:1 at Rephidim there was no water for the people to drink
S('S2', 1, (4.0, 8.7, .5), 155, 12, 3.6, (4.1, 8.6, .5), 145, 12, 2.9)                      # 17:2-3 the people said to Moses: did you bring us here to die of thirst?
S('S3', 2, (4.0, 7.3, .75), 12, 14, 1.9, (4.0, 7.3, .78), 8, 14, 1.6)                         # 17:4 Moses cried out to the LORD
S('S4', 3, (4.5, 8.8, .55), 178, 10, 2.6, (4.3, 8.8, .55), 172, 10, 2.1)                   # 17:4 they are almost ready to stone me (over the shoulder of Moses)
K('S5', B[4], B[4], (4.0, 7.3, .8), 15, 6, 1.7); K('S5', B[4], 14.4, (4.2, 6.9, .7), 20, 9, 2.4); K('S5', B[4], E(4), (4.9, 5.6, .5), 25, 14, 3.4)   # 17:5 take your staff and some elders
S('S6', 5, (5.6, 3.7, .55), 20, 16, 1.8, (5.6, 3.7, .55), 14, 16, 1.5)                      # 17:6 strike the rock at Horeb
S('S7', 6, (5.9, 3.4, .35), 20, 16, 2.0, (6.2, 3.2, .3), 28, 16, 3.0)                       # 17:6 water will come out of it
S('S8', 7, (6.8, 2.9, .2), 355, 16, 3.6, (6.8, 2.9, .2), 10, 18, 4.2)                      # 17:7 the place was called Massah and Meribah
S('S9', 8, (5.78, 3.7, .72), 120, 6, 1.5, (5.78, 3.7, .74), 112, 6, 1.25)                   # 17:7 is the LORD among us or not?
S('S10', 9, (10.0, 8.0, .3), 250, 10, 3.6, (9.5, 7.8, .35), 262, 10, 3.0)                    # 17:8 Amalek came and fought with Israel at Rephidim
S('S11', 10, (6.3, 4.0, .6), 200, 8, 2.1, (6.4, 4.0, .6), 180, 8, 1.7)                      # 17:9 tomorrow I will stand on the top of the hill with the staff of God
S('S12', 11, (7.9, 8.2, .35), 100, 12, 3.4, (8.0, 8.2, .35), 92, 12, 3.0)                  # 17:10 Joshua fought with Amalek
S('S13', 12, (10.7, 5.9, .7), 325, 5, 1.7, (10.7, 5.9, .78), 320, 4, 1.45)                  # 17:10-11 Moses, Aaron and Hur went up to the top of the hill; Moses held up his hand and Israel prevailed
S('S14', 13, (10.7, 5.9, .7), 325, 8, 1.6, (9.2, 7.4, .5), 305, 12, 3.4)                    # 17:11 whenever he lowered his hand, Amalek prevailed
S('S15', 14, (10.7, 5.9, .7), 335, 5, 1.35, (10.7, 5.9, .62), 330, 5, 1.15)                 # 17:12 Moses' hands grew weary
S('S16', 15, (10.7, 5.9, .72), 312, 6, 2.0, (10.7, 5.9, .78), 318, 8, 1.6)                  # 17:12 Aaron and Hur held up his hands, one on one side and one on the other
S('S17', 16, (8.6, 8.0, .4), 300, 10, 3.2, (8.8, 7.9, .4), 295, 10, 2.6)                    # 17:13 Joshua defeated Amalek with the sword
S('S18', 17, (11.7, 5.1, .5), 325, 8, 3.4, (11.7, 5.0, .55), 330, 12, 2.7)                  # 17:15 Moses built an altar and called it The LORD is my banner
