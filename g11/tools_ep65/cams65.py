# Camera keys per shot: (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az keys are interpolated as plain numbers (355 -> 365, never 355 -> 5, which would swing the camera through the north)
# az: 90 = camera east of the target looking west, 0 = camera south looking north, 180 = camera north, 270 = camera west looking east. Camera distance is about 3.85 x w (FOV 26). North is -z, east is +x.
# Places (Exodus 15): the sea (x 4.2-11.0, z -5.4 to 5.4), the rock of Moses on the east shore (11.95, .35), the people on the shore (x 12.5-13.7, z -.9 to 1.3), the ring of the dance (12.95, 3.0), the column's road south
# (12.3,2.3) (12.4,4.6) (11.2,6.6) (9.9,7.9), the pool of Marah (8.0, 8.2), Moses on its east bank (9.45, 8.15), the oasis of Elim (4.0, 8.9).
# Shots: S1 sea, S2 moses, S3 timbers, S4 sing, S5 gods, S6 miriam, S7 dance, S8 shur, S9 three, S10 marah, S11 grumble, S12 cry, S13 throw, S14 fresh, S15 lord, S16 drink, S17 healer, S18 elim, S19 camp.
B = [0.0, 3.9, 5.3, 9.6, 12.7, 16.0, 19.7, 24.0, 27.0, 30.4, 33.0, 36.8, 40.3, 41.8, 44.8, 46.2, 51.7, 54.4, 58.2, 60.6]
CAMS = {}
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 2), round(p[1], 2), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 60.6)
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60):
    K(n, B[i], B[i], p0, az0, el0, w0, dy); K(n, B[i], E(i), p1 or p0, az0 if az1 is None else az1, el0 if el1 is None else el1, w0 if w1 is None else w1, dy)
S('S1', 0, (12.0, .6, .5), 100, 26, 6.5, None, 106, 24, 5.6)               # 15:1 the song at the sea (the calm sea, the shore, Moses on the rock)
S('S2', 1, (11.95, .35, .95), 275, 6, 1.5, None, 280, 6, 1.35)             # 15:1 Moses sang to the LORD
S('S3', 2, (9.6, .3, 0), 85, 24, 5.0, None, 85, 24, 4.4)                   # 15:1, 15:4 the horses and chariots are in the sea (floating timbers)
S('S4', 3, (13.0, .2, .6), 268, 6, 3.2, None, 268, 6, 2.8)                 # 15:2 the people sang: the LORD is my strength and my refuge
S('S5', 4, (11.95, .35, .95), 285, 2, 1.9, None, 283, 2, 1.65)             # 15:11 who among the gods is like you? (Moses, low)
S('S6', 5, (12.95, 3.0, .55), 340, 12, 1.3, None, 332, 11, 1.15)              # 15:20 Miriam the prophet took a tambourine
S('S7', 6, (12.9, 3.0, .1), 250, 40, 3.0, None, 215, 38, 2.6)             # 15:20 all the women went out after her dancing
S('S8', 7, (12.0, .9, .9), 300, 6, 3.0, (12.4, 4.4, .9), 300, 6, 3.0)      # 15:22 Moses led Israel onward into the wilderness of Shur
S('S9', 8, (11.0, 6.2, .1), 150, 22, 6.0, None, 160, 20, 5.4)                # 15:22 three days in the wilderness and no water
S('S10', 9, (8.6, 8.0, .3), 270, 10, 3.2, None, 270, 10, 3.6)              # 15:23 Marah: the water was bitter
S('S11', 10, (9.5, 7.8, .55), 270, 6, 2.6, None, 272, 6, 2.3)              # 15:24 the people complained: what shall we drink?
S('S12', 11, (9.45, 8.15, .95), 255, 5, 1.6, None, 258, 5, 1.4)            # 15:25 Moses cried out to the LORD
S('S13', 12, (9.0, 8.3, .5), 180, 12, 2.2, None, 190, 12, 1.95)            # 15:25 the LORD showed him a piece of wood; he threw it into the water
S('S14', 13, (8.0, 8.2, 0), 270, 55, 2.8, None, 270, 55, 2.8)              # 15:25 the water became sweet
S('S15', 14, (9.45, 8.15, .95), 265, 11, 1.4, None, 262, 11, 1.25)           # 15:26 the LORD said: if you listen
S('S16', 15, (9.0, 7.9, .3), 250, 14, 4.4, (9.1, 8.5, .35), 250, 14, 3.0)  # 15:25-26 they drank
S('S17', 16, (9.45, 8.15, .85), 268, 11, 1.5, None, 268, 11, 1.3)            # 15:26 I am the LORD who heals you
S('S18', 17, (4.2, 8.9, .35), 275, 22, 3.8, None, 275, 20, 4.4)             # 15:27 they came to Elim: twelve springs and seventy palm trees
S('S19', 18, (4.0, 8.9, .35), 100, 20, 5.0, None, 100, 10, 6.0)            # 15:27 they camped there by the water
