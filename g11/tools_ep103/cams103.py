# Camera keys per shot for Episode 103 (Leviticus 13): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15); Moses (3.2, 10.95) and Aaron the priest (3.75, 11.05) south of the altar;
# the man who is examined stands before the priest at (4.16, 11.12) and faces west; the first man waits at (5.3, 11.7), the woman with the rash at (3.2, 12.0), the second man at (2.3, 11.8); the shelter apart (1.3, 11.1) with the seven stones (z 12.05, x 0.75-1.95);
# the trough (6.3, 11.95) and the clothesline (7.15, 11.55); the third man alone in the yard at (5.1, 11.6); the lone shelter outside the camp (8.4, 10.45) opening west, and where he stands (7.7, 10.55).
# Shots (44): see data103.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep103')
from data103 import B, CAMP, ST, DW
CAMS = {}
import clear103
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
            if all(not clear103.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (4.0, 9.6, .7), 0, 20, 3.4, (3.9, 10.0, .6), 0, 18, 2.7, dy=100)                                                           # 13:1 the LORD (the finished dwelling with the cloud)
S('S2', 1, (3.2, 10.95, .45), 30, 8, 1.2, (3.2, 10.95, .45), 20, 8, 1.0, dy=165)                                                       # 13:1 Moses
S('S3', 2, (3.75, 11.05, .45), -35, 8, 1.1, (3.75, 11.05, .45), -30, 8, .95, dy=165)                                                   # 13:1 and Aaron
S('S4', 3, (5.3, 11.7, .42), -30, 8, 1.1, (5.3, 11.7, .42), -25, 8, .9, dy=165)                                                         # 13:2 skin diseases (the first man, worried)
S('S5', 4, (3.7, 11.8, .35), -62, 11, 3.0, (3.6, 11.8, .35), -70, 12, 2.6, dy=115)   # 13:2 anyone (the yard)
S('S6', 5, (5.3, 11.7, .3), -30, 8, .7, (5.3, 11.7, .3), -26, 8, .6, dy=150)                                                            # 13:2 a swelling (the forearm)
S('S7', 6, (3.2, 12.0, .3), -30, 8, .7, (3.2, 12.0, .3), -24, 8, .6, dy=150)                                                            # 13:2 a rash (the arm of the woman)
S('S8', 7, (2.3, 11.8, .3), -30, 8, .7, (2.3, 11.8, .3), -24, 8, .6, dy=150)                                                            # 13:2 a spot (the forearm of the second man)
S('S9', 8, (2.3, 11.8, .42), -30, 6, 1.0, (2.3, 11.8, .42), -25, 6, .85, dy=165)                                                         # 13:2 may be serious (his face)
S('S10', 9, (4.9, 11.6, .35), -55, 10, 2.0, (4.3, 11.2, .35), -50, 10, 1.6, dy=140)                                                      # 13:2 brought to the priest (he walks to him)
S('S11', 10, (4.1, 11.12, .4), -15, 8, 1.3, (4.1, 11.12, .4), -10, 8, 1.1, dy=145)                                                      # 13:3 the priest examines (the two men)
S('S12', 11, (4.15, 11.15, .35), 10, 8, .55, (4.15, 11.15, .35), 14, 8, .45, dy=150)                                                    # 13:3 the mark
S('S13', 12, (3.9, 11.08, .5), 45, 6, .7, (3.9, 11.08, .5), 40, 6, .6, dy=165)                                                           # 13:3 it looks like the disease (the priest's face)
S('S14', 13, (4.0, 11.1, .45), 25, 4, 1.0, (4.0, 11.1, .45), 20, 4, .9, dy=165)                                                          # 13:3 he declares (the priest's hand)
S('S15', 14, (4.4, 11.2, .4), -60, 8, 1.0, (4.4, 11.2, .4), -55, 8, .9, dy=165)                                                         # 13:3 unclean (the man lowers his head)
S('S16', 15, (4.1, 11.12, .4), -20, 8, 1.4, (4.1, 11.12, .4), -14, 8, 1.2, dy=145)                                                      # 13:4 not clear (the priest and the second man)
S('S17', 16, (3.3, 11.5, .4), -45, 8, 2.0, (2.0, 11.3, .4), -38, 8, 1.8, dy=140)                                                         # 13:4 keeps him apart (he walks west)
S('S18', 17, (1.3, 11.25, .35), -15, 8, 1.6, (1.3, 11.25, .35), -10, 8, 1.3, dy=145)                                                    # 13:4 apart (the shelter)
S('S19', 18, (1.35, 12.05, .1), -30, 24, 1.6, (1.35, 12.05, .1), -24, 24, 1.4, dy=150)                                                   # 13:4 seven days (the seven stones)
S('S20', 19, (4.1, 11.12, .4), 10, 8, 1.3, (4.1, 11.12, .4), 14, 8, 1.1, dy=145)                                                         # 13:5 examines him again
S('S21', 20, (4.15, 11.15, .35), 10, 8, .55, (4.15, 11.15, .35), 14, 8, .5, dy=150)                                                     # 13:6 the mark
S('S22', 21, (4.15, 11.15, .33), 15, 8, .45, (4.15, 11.15, .33), 8, 8, .4, dy=150)                                                      # 13:6 it has faded and not spread
S('S23', 22, (3.9, 11.08, .5), 45, 6, .75, (3.9, 11.08, .5), 40, 6, .65, dy=165)                                                         # 13:6 declared clean
S('S24', 23, (4.4, 11.2, .4), -65, 6, 1.0, (4.4, 11.2, .4), -60, 6, .85, dy=165)                                                         # 13:6 only a scab (his relief)
S('S25', 24, (6.3, 11.8, .3), -70, 16, 1.5, (6.3, 11.8, .3), -64, 16, 1.3, dy=145)                                                       # 13:6 he washes his clothes (the trough)
S('S26', 25, (4.15, 11.15, .35), 10, 8, .6, (4.15, 11.15, .35), 14, 8, .5, dy=150)                                                       # 13:7 it has spread (the third man's forearm)
S('S27', 26, (4.16, 11.12, .42), -75, 6, 1.0, (4.16, 11.12, .42), -70, 6, .9, dy=160)                                                    # 13:8 the priest declares him unclean (over the priest's shoulder)
S('S28', 27, (4.4, 11.2, .4), -60, 8, .95, (4.4, 11.2, .4), -55, 8, .85, dy=165)                                                        # 13:8 unclean (the man lowers his head)
S('S29', 28, (4.1, 11.1, .4), -45, 10, 2.2, (4.1, 11.1, .4), -40, 10, 1.9, dy=140)                                                       # 13:18 the same careful examination
S('S30', 29, (4.15, 11.1, .3), 8, 8, .55, (4.15, 11.1, .3), 12, 8, .5, dy=150)                                                           # 13:18 boils (the upper arm)
S('S31', 30, (4.15, 11.15, .3), 8, 8, .6, (4.15, 11.15, .3), 12, 8, .5, dy=150)                                                         # 13:24 burns (the forearm)
S('S32', 31, (4.16, 11.12, .47), -60, 6, .55, (4.16, 11.12, .47), -55, 6, .5, dy=160)                                                    # 13:29 sores on the head
S('S33', 32, (4.16, 11.12, .41), -60, 6, .5, (4.16, 11.12, .41), -55, 6, .45, dy=160)                                                    # 13:29 or beard
S('S34', 33, (4.8, 11.5, .35), -60, 12, 3.0, (4.8, 11.5, .35), -64, 12, 2.6, dy=130)                                                     # 13:45 the person with the disease (alone in the yard)
S('S35', 34, (5.1, 11.6, .15), -10, 6, .6, (5.1, 11.6, .15), -5, 6, .55, dy=150)                                                         # 13:45 torn clothes (the hem)
S('S36', 35, (5.1, 11.6, .47), -25, 6, .6, (5.1, 11.6, .47), -20, 6, .5, dy=160)                                                         # 13:45 hair hanging loose
S('S37', 36, (5.1, 11.6, .47), -30, 6, .5, (5.1, 11.6, .47), -25, 6, .45, dy=160)                                                        # 13:45 cover his upper lip
S('S38', 37, (5.1, 11.6, .5), -45, 4, 1.2, (5.1, 11.6, .5), -40, 4, 1.0, dy=160)                                                         # 13:45 cry out (low angle, one hand raised)
S('S39', 38, (5.0, 11.6, .4), -60, 10, 2.4, (5.0, 11.6, .4), -56, 10, 2.2, dy=140)                                                       # 13:45 unclean, unclean (wide)
S('S40', 39, (5.6, 11.5, .4), -70, 10, 2.0, (6.6, 11.2, .4), -66, 10, 1.8, dy=140)                                                       # 13:46 as long as he has the disease (he walks away)
S('S41', 40, (6.6, 11.2, .4), -65, 10, 1.8, (7.4, 10.8, .4), -60, 10, 1.6, dy=140)                                                       # 13:46 he is unclean
S('S42', 41, (7.7, 10.55, .45), 0, 8, 1.4, (7.7, 10.55, .45), -6, 8, 1.2, dy=150)                                                         # 13:46 he lives alone (at his shelter)
S('S43', 42, (7.6, 10.5, .4), -95, 20, 3.6, (7.6, 10.5, .4), -100, 20, 3.2, dy=130)                                                        # 13:46 outside (the shelter, the camp behind)
S('S44', 43, (7.9, 10.5, .5), -90, 14, 2.5, (7.9, 10.5, .5), -102, 24, 5.0, dy=120)                                                        # 13:46 outside the camp (slow pull-back)
