# Camera keys per shot for Episode 100 (Leviticus 10): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; Aaron south of the altar (3.75, 11.05) with Eleazar (4.25, 11.25), Nadab (3.05, 10.95) and Abihu (2.55, 11.0) west of him,
# the door of the tent (3.6, 9.5) where the two stand with their censers; Moses comes from the west (3.2, 10.95); the cousins come from the west and carry the bodies west out of the camp; the community stands in two rows to the south (z 12.4, 12.9).
# Shots (43): see data100.py SHOT_IDS
# S31 glory, S32 allpeople, S33 fire, S34 consumed, S35 fat, S36 altar, S37 saw, S38 shouted, S39 fell, S40 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep100')
from data100 import B, CAMP, ST, DW
CAMS = {}
import clear100
def K(n, t0, t, p, az, el, w, dy=60): CAMS[n] = CAMS.get(n, []) + [(t0, t, round(p[0], 3), round(p[1], 3), p[2], az, el, w, dy)]
def E(i): return round(B[i + 1] + (0.1 if i + 1 < len(B) - 1 else 0.0), 2)   # a shot's last key: the next shot's start plus .1 (the last shot ends at 62.9)
def _lerp(a, b, u): return a + (b - a) * u
def _warn(n, p, az, el, w, dy=60):
    """the island ends at r = 15 (the rim fades from 13): warn when the lower edge of the frame sees ground beyond r = 14.3"""
    d = 3.85 * w; ca, ce = math.radians(az), math.radians(el)
    cx, cz = p[0] + d * math.cos(ce) * math.sin(ca), p[1] + d * math.cos(ce) * math.cos(ca); cy = .3 + p[2] + d * math.sin(ce)
    ang = math.radians(el + 13)                      # the lower edge of the frame looks this far below the horizon (vertical FOV 26)
    hit = cy / math.tan(ang) if ang > .01 else 99
    hx, hz = cx - hit * math.sin(ca), cz - hit * math.cos(ca)
    r = math.hypot(hx, hz)
    if r > 14.3: print('WARNING: %s lower edge of the frame sees r = %.1f at az %s w %s (camera at %.1f, %.1f)' % (n, r, az, w, cx, cz))
def fit(p0, az0, el0, w0, p1, az1, el1, w1, lock=False):
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 105"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 105 or abs(a1) > 105: continue
            if all(not clear100.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (3.5, 10.6, .4), 30, 8, 1.6, (3.1, 10.95, .45), 18, 8, 1.0, dy=165)                                                         # 10:1 Nadab (the court, the altar, the two sons)
S('S2', 1, (2.6, 11.0, .45), 30, 8, 1.0, (2.65, 11.0, .45), 20, 8, .85, dy=165)                                                        # 10:1 and Abihu
S('S3', 2, (3.5, 11.05, .45), 45, 8, 1.6, (3.4, 11.05, .45), 35, 8, 1.35, dy=150)                                                      # 10:1 Aaron's sons (Aaron watches them)
S('S4', 3, (2.8, 10.95, .35), 22, 8, 1.2, (2.85, 10.95, .35), 14, 8, 1.0, dy=160)                                                      # 10:1 each took a censer
S('S5', 4, (3.05, 10.95, .3), 15, 8, .65, (3.05, 10.95, .3), 8, 8, .55, dy=175)                                                        # 10:1 with fire (the coals glow)
S('S6', 5, (2.85, 10.95, .55), 10, 6, 1.1, (2.9, 10.95, .6), 0, 8, 1.45, dy=160)                                                       # 10:1 and incense (the smoke rises)
S('S7', 6, (3.3, 10.2, .3), 2, 10, 2.0, (3.4, 9.9, .3), 0, 10, 1.6, dy=140)                                                            # 10:1 and offered (the two walk to the door of the tent, seen from behind)
S('S8', 7, (3.4, 9.55, .5), 8, 12, 1.9, (3.4, 9.55, .5), 2, 12, 1.7, dy=130)                                                           # 10:1 before the LORD (the tent with the cloud, the censers lifted)
S('S9', 8, (3.4, 9.55, .4), -15, 8, 1.3, (3.4, 9.55, .4), -8, 8, 1.1, dy=150)                                                          # 10:1 a fire he had not commanded
S('S10', 9, (3.5, 9.9, .5), 0, 14, 2.6, (3.5, 9.9, .5), 0, 14, 2.3, dy=120)                                                            # the quiet before the fire
S('S11', 10, (3.4, 9.55, .35), 10, 8, 1.55, (3.45, 9.55, .35), 20, 8, 1.4, dy=150)                                                     # 10:2 fire came out from the LORD (two lines of light from the door)
S('S12', 11, (3.4, 9.55, .3), 15, 12, 1.2, (3.4, 9.55, .3), 22, 14, 1.4, dy=150)                                                       # 10:2 and consumed them (the flash; they fall in the light)
S('S13', 12, (3.3, 10.0, .3), -30, 14, 2.4, (3.3, 10.0, .3), -22, 14, 2.0, dy=120)                                                     # 10:2 and they died before the LORD (cloth over them; Moses comes)
S('S14', 13, (3.2, 10.95, .45), 40, 8, 1.1, (3.25, 10.95, .45), 30, 8, .95, dy=165)                                                    # 10:3 Moses told Aaron
S('S15', 14, (3.75, 11.05, .45), -50, 8, .9, (3.75, 11.05, .45), -42, 8, .8, dy=175)                                                   # 10:3 Aaron
S('S16', 15, (3.5, 11.0, .4), 5, 8, 1.5, (3.5, 11.0, .4), -5, 8, 1.3, dy=155)                                                          # 10:3 this is what the LORD meant (the two together)
S('S17', 16, (3.6, 10.4, .5), 20, 22, 2.8, (3.6, 10.4, .5), 14, 22, 2.5, dy=115)                                                       # 10:3 among those who are near me
S('S18', 17, (4.0, 8.9, .7), 0, 12, 2.6, (4.0, 8.7, .8), 0, 18, 2.2, dy=105)                                                           # 10:3 I will be shown holy (the glory)
S('S19', 18, (3.75, 11.05, .5), -45, 6, 1.0, (3.75, 11.05, .5), -30, 6, .6, dy=195)                                                    # 10:3 and Aaron was silent (the slow push in)
S('S20', 19, (3.6, 10.8, .4), 50, 26, 3.0, (3.6, 10.8, .4), 42, 26, 2.8, dy=115)                                                       # the stillness (the cousins come from the west)
S('S21', 20, (3.4, 10.0, .35), 40, 8, 1.4, (3.4, 10.0, .35), 34, 8, 1.2, dy=150)                                                       # 10:4 their cousins
S('S22', 21, (3.3, 10.1, .35), 35, 8, 1.1, (3.0, 10.3, .35), 25, 8, 1.2, dy=155)                                                       # 10:4 carried the bodies
S('S23', 22, (2.0, 10.6, .35), 50, 8, 2.0, (1.2, 10.8, .35), 55, 8, 2.0, dy=140)                                                       # 10:4 out of the camp (they walk away west)
S('S24', 23, (4.0, 11.15, .45), 10, 8, 1.5, (3.95, 11.15, .45), 5, 8, 1.3, dy=150)                                                     # 10:6 Aaron and his sons were told
S('S25', 24, (3.9, 11.1, .45), 6, 8, 1.1, (3.9, 11.1, .45), 0, 8, 1.0, dy=165)                                                         # 10:6 not to show mourning
S('S26', 25, (3.6, 12.5, .35), -72, 12, 2.8, (3.8, 12.5, .35), -64, 12, 2.5, dy=125)                                                   # 10:6 but all Israel could mourn
S('S27', 26, (3.8, 9.6, .55), 5, 10, 2.2, (3.8, 9.6, .55), 0, 10, 1.8, dy=125)                                                         # 10:8 then the LORD spoke (Aaron before the tent, the glow)
S('S28', 27, (3.62, 10.1, .45), -60, 6, .9, (3.62, 10.1, .45), -55, 6, .8, dy=175)                                                     # 10:8 to Aaron (he listens)
S('S29', 28, (3.4, 10.2, .2), 30, 18, 1.1, (3.45, 10.2, .25), 20, 16, .95, dy=150)                                                     # 10:9 no wine or strong drink (the jar and the cup)
S('S30', 29, (3.8, 9.7, .5), 0, 8, 1.5, (3.8, 9.65, .5), 0, 8, 1.3, dy=150)                                                            # 10:9 when you enter the tent of meeting
S('S31', 30, (4.0, 8.8, .7), 8, 16, 2.0, (4.0, 8.8, .7), 4, 16, 1.7, dy=115)                                                           # 10:10 the holy (the glory)
S('S32', 31, (3.0, 10.0, .3), 60, 24, 3.2, (3.0, 10.0, .3), 52, 24, 3.0, dy=115)                                                       # 10:10 from the common (the camp, the tents)
S('S33', 32, (4.0, 9.62, .35), -30, 22, 1.0, (4.0, 9.62, .35), -22, 22, .9, dy=150)                                                    # 10:10 and the clean (the basin glows)
S('S34', 33, (-1.5, 10.8, .2), 60, 12, 2.5, (-1.5, 10.8, .2), 52, 12, 2.7, dy=120)                                                     # 10:10 from the unclean (the empty rough ground outside the camp)
S('S35', 34, (3.6, 11.6, .45), -50, 10, 2.2, (3.6, 11.6, .45), -42, 10, 1.9, dy=140)                                                   # 10:11 teach the Israelites
S('S36', 35, (3.78, 9.42, .5), 20, 8, 1.4, (3.78, 9.42, .5), 14, 8, 1.2, dy=150)                                                       # 10:11 all the laws (Moses at the door of the tent)
S('S37', 36, (3.78, 9.42, .55), 5, 6, .9, (3.78, 9.42, .55), 0, 6, .8, dy=175)                                                         # 10:11 through Moses
S('S38', 37, (3.6, 10.8, .4), 25, 34, 3.0, (3.6, 10.8, .4), 20, 34, 2.8, dy=110)                                                       # later (time passes; the long shadows)
S('S39', 38, (3.2, 10.95, .45), 50, 8, .95, (3.2, 10.95, .45), 44, 8, .85, dy=170)                                                     # 10:16 Moses questioned
S('S40', 39, (4.0, 10.15, .4), -25, 14, 1.2, (4.0, 10.15, .4), -18, 14, 1.0, dy=160)                                                   # 10:16-18 how a sin offering had been handled (the altar, the smoke)
S('S41', 40, (3.75, 11.05, .45), -45, 6, .9, (3.75, 11.05, .45), -38, 6, .8, dy=175)                                                   # 10:19 Aaron answered
S('S42', 41, (3.2, 10.95, .45), 45, 8, .9, (3.2, 10.95, .45), 40, 8, .85, dy=175)                                                      # 10:20 and Moses
S('S43', 42, (3.5, 11.0, .45), 0, 8, 1.5, (3.5, 11.0, .45), -4, 10, 1.9, dy=140)                                                       # 10:20 accepted it (the two side by side, the light softens)
