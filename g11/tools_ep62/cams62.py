# Camera keys per shot: (t0, t, x, z, hy, az, el, w). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (355 -> 365, never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 12): five small houses of mud brick in Goshen (south-west): the hero house of the family (-4.4, 3.0) (doors of the north row face south onto the lane z about 4.3), the south row (-5.5, 5.6), (-3.3, 5.7) with doors to the north;
# Pharaoh's house and portico (-7.5, -1.0), the court x -6.1..-3.7; the road (y about 1.2) and the ford (.45, 1.3); the walled town of Egypt on the east bank (8.3, .2).
# Shots: S1 lord, S2 lamb, S3 lane, S4 bowl, S5 mark, S6 table, S7 dressed, S8 faces, S9 through, S10 passover, S11 elders, S12 bowed, S13 stayed, S14 midnight, S15 struck, S16 wail, S17 pharaoh, S18 leave, S19 flocks, S20 left, S21 six, S22 children, S23 east.
B = [0.0, 3.4, 7.5, 10.8, 12.3, 14.0, 17.2, 20.2, 22.0, 24.8, 28.0, 30.2, 32.6, 36.0, 38.5, 40.6, 44.0, 47.6, 49.4, 52.3, 54.6, 56.9, 59.0, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (-3.15, 1.85, .62), 200, 3, 1.5, None, 190, 3, 1.3)        # 12:1 the LORD speaks to Moses and Aaron: the first day of the month, the thin crescent
S('S2', 1, (-4.15, 4.0, .3), 25, 4, 2.0, None, 35, 4, 1.6)            # 12:3 the tenth day: a household takes a lamb
S('S3', 2, (-4.6, 4.1, .3), 355, 10, 2.7, None, 365, 10, 2.4)           # 12:6 the fourteenth day, at twilight: the households at their doors
S('S4', 3, (-4.15, 3.85, .28), 20, 12, 1.0, None, 15, 12, .85)        # 12:7 the blood and the hyssop
S('S5', 4, (-4.4, 3.7, .32), 10, 5, 1.25, None, 0, 5, 1.0)            # 12:7 the two doorposts and the lintel
S('S6', 5, (-4.4, 3.0, .3), 0, 28, 2.0, None, 10, 28, 1.7)            # 12:8 the meal, roasted, unleavened bread, bitter herbs (cut-away)
S('S7', 6, (-4.4, 2.6, .5), 355, 8, 1.5, None, 365, 8, 1.2)         # 12:11 dressed for travel: belts, sandals, staff in hand (the family at the table, cut-away)
S('S8', 7, (-4.1, 2.85, .42), 5, 8, 1.0, None, 5, 8, .85)             # 12:11 it is the passover of the LORD: faces by the lamp
S('S9', 8, (2.5, 1.2, .4), 280, 10, 7.5, None, 280, 10, 6.8)          # 12:12 I will pass through the land of Egypt this night
S('S10', 9, (-6.0, 3.7, .35), 5, 4, 1.7, (-3.0, 3.7, .35))            # 12:13 when I see the blood I will pass over you: a slow track past the marked doors
S('S11', 10, (-3.9, 4.35, .42), 40, 4, 1.8, None, 50, 4, 1.5)         # 12:21 Moses summoned the elders
S('S12', 11, (-4.4, 4.4, .3), 85, 22, 3.0, None, 85, 20, 2.4)          # 12:27 the people bowed down and worshiped
S('S13', 12, (-4.4, 3.7, .4), 10, 6, 1.6, None, 10, 6, 2.4)           # 12:22 none of you shall go out of the door until morning
S('S14', 13, (6.0, .2, .9), 300, 3, 8.0, None, 292, 3, 6.6)           # 12:29 at midnight: the town under the full moon
S('S15', 14, (6.2, .2, .7), 285, 5, 3.4, None, 285, 5, 2.8)           # 12:29 the LORD struck down all the firstborn in Egypt: the gate, the first window
S('S16', 15, (8.2, .2, 1.0), 250, 5, 8.6, None, 245, 5, 8.0)          # 12:30 a loud cry, no house without its dead: the town with its torches
S('S17', 16, (-6.15, -1.0, .5), 80, 5, 1.7, None, 70, 5, 1.25)       # 12:31 Pharaoh summoned Moses and Aaron by night
S('S18', 17, (-5.5, -1.0, .45), 60, 6, 1.5, None, 55, 6, 1.3)        # 12:31 rise up, go away from my people
S('S19', 18, (-3.6, 4.1, .3), 100, 5, 2.4, None, 105, 5, 2.0)          # 12:32 take your flocks and your herds
S('S20', 19, (-1.4, 3.0, .3), 70, 10, 2.4, None, 80, 10, 2.0, dy=330)  # 12:37 the Israelites journeyed from Rameses
S('S21', 20, (-0.3, 1.7, .2), 230, 34, 8.0, None, 240, 34, 8.5)       # 12:37 about six hundred thousand men on foot
S('S22', 21, (-1.2, 2.6, .3), 60, 10, 1.5, None, 70, 10, 1.3, dy=260)  # 12:37 besides children
S('S23', 22, (1.0, 1.2, .35), 270, 5, 3.0, None, 280, 5, 3.4)          # 12:38 a mixed crowd went up with them
