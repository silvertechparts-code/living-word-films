# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 16, the wilderness of Sin): the camp of Israel (4.0, 8.9) with ten tents in a loose ring, Moses at (4.0, 7.3) and Aaron at (4.7, 7.4) on the open north side, the flat stone for the jar (3.5, 7.05),
# the people arrive along the shore from the east (12.0, 5.7) -> (7.6, 7.6) and stand in four arcs in front of Moses; the field where the dew lies and the manna falls is the ellipse round the camp; the sea is north (x 4.2-11, z -5.4 to 5.4).
# Shots: S1 sin, S2 column, S3 moses, S4 ifonly, S5 promise, S6 evening, S7 quail, S8 dew, S9 flakes, S10 what, S11 breadis, S12 gather, S13 spoil, S14 sixth, S15 sabbath, S16 manna, S17 jar, S18 forty.
B = [0.0, 2.6, 5.2, 8.2, 12.2, 19.8, 22.6, 24.3, 28.4, 30.6, 32.7, 37.4, 41.0, 44.4, 48.0, 51.6, 55.0, 57.7, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (7.0, 7.4, .5), 200, 10, 6.0, (6.6, 7.4, .5), 208, 10, 5.0)                    # 16:1 the community of Israel comes into the wilderness of Sin
S('S2', 1, (7.2, 7.4, .5), 255, 20, 3.2, (6.8, 7.4, .5), 250, 18, 2.8)                      # 16:2 the whole community grumbled against Moses and Aaron
S('S3', 2, (4.0, 7.9, .65), 130, 8, 2.6, (4.0, 7.7, .7), 122, 8, 2.1)                         # 16:2 Moses and Aaron face the assembly
S('S4', 3, (4.0, 8.35, .55), 176, 6, 1.9, (4.0, 8.45, .55), 172, 6, 1.6)                  # 16:3 if only we had died in Egypt (the empty pots)
# S5: the LORD speaks (16:4): Moses in the light, then the camera rises over the assembly
K('S5', B[4], B[4], (4.0, 7.3, 1.0), 200, 8, 1.6, 60); K('S5', B[4], 15.6, (4.0, 7.4, 1.3), 250, 12, 2.4, 60); K('S5', B[4], E(4), (4.0, 8.0, 1.0), 150, 26, 4.2, 60)
S('S6', 5, (4.0, 6.0, 2.4), 5, 6, 6.0, (4.0, 6.5, 2.0), 0, 8, 5.2)                        # 16:13 in the evening quail came up and covered the camp
S('S7', 6, (4.2, 9.0, .15), 200, 24, 3.4, (4.2, 9.0, .15), 190, 22, 2.8)                   # 16:13 the quail cover the camp
S('S8', 7, (4.5, 9.4, .05), 250, 14, 2.2, (4.3, 9.3, .05), 245, 14, 1.9)                    # 16:13 in the morning there was a layer of dew round the camp
S('S9', 8, (3.8, 9.0, .02), 20, 28, 2.4, (3.5, 8.7, .02), 25, 36, 3.0)                    # 16:14 the dew lifted, a fine flaky substance, fine as frost on the ground
S('S10', 9, (4.2, 8.7, .5), 192, 10, 3.8, (4.4, 8.6, .5), 182, 10, 3.2)                   # 16:15 they said to one another, what is it?
S('S11', 10, (4.0, 7.3, .85), 20, 4, 1.6, (4.0, 7.3, .88), 26, 5, 1.4)                    # 16:15 Moses said: it is the bread that the LORD has given you
S('S12', 11, (4.2, 9.0, .1), 150, 32, 5.0, (4.3, 9.0, .1), 128, 30, 4.4)                  # 16:16-18 gather as much as each needs
S('S13', 12, (2.4, 7.8, .25), 120, 14, 1.8, (2.4, 7.75, .25), 112, 14, 1.5)                # 16:19-20 some kept it till morning, it bred worms and stank
S('S14', 13, (4.2, 9.2, .2), 200, 24, 4.8, (4.2, 9.2, .2), 212, 22, 4.0)                  # 16:22 on the sixth day they gathered twice as much
S('S15', 14, (4.3, 8.6, .35), 150, 18, 3.6, (4.3, 8.6, .3), 140, 16, 3.2)                 # 16:27 on the seventh day some went out to gather and found none
S('S16', 15, (3.35, 7.95, .42), 20, 12, 1.5, (3.3, 7.95, .4), 14, 10, 1.2)              # 16:31 the house of Israel called it manna
S('S17', 16, (3.75, 6.95, .28), 200, 12, 1.6, (3.7, 6.97, .25), 208, 10, 1.35)             # 16:33-34 a jar of manna set before the LORD, to be kept for the generations
S('S18', 17, (2.0, 8.2, .9), 60, 16, 6.5, (1.4, 8.2, .9), 70, 20, 6.0)                      # 16:35 the Israelites ate manna for forty years
