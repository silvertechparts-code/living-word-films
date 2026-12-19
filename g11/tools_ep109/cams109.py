# Camera keys per shot for Episode 109 (Leviticus 19): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the dwelling (open front facing south, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it and the altar (4.0, 10.15); Moses at (3.25, 9.85) and the people in the yard south of him; the home of the family (centre 5.3, 11.0, awning open to the south);
# the home of the neighbours (centre 1.5, 11.0) with the low wall between the two homes (x 3.4, z 10.5-12.5); the barley field on the plain south-west of the camp (x -8.8 to -3.2, z 5.8 to 9.9, the strip left standing is its south edge z 8.75-9.9); the road (z about 11.6-12.7, x -4.5 to 1);
# the houses of Goshen (west, x -6.5 to -2.4, z 3 to 5.7); the walled town on the plain north-west of the camp (centre -8.2, -0.2) with the judge's seat outside its gate (-11.85, -0.2). Ring tents 1, 2, 3 and 4 (south) are hidden.
# Shots (33): see data109.py SHOT_IDS
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep109')
from data109 import B, CAMP, ST, DW
CAMS = {}
import clear109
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
    """the azimuths (shifted together by the smallest offset) at which no tent of the ring stands between the camera and the target along the whole move; |az| <= 106"""
    if lock: return az0, az1
    for d in range(0, 140, 2):
        for sg in ((1, -1) if d else (1,)):
            a0, a1 = az0 + sg * d, az1 + sg * d
            if abs(a0) > 106 or abs(a1) > 106: continue
            if all(not clear109.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=True):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=True):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (3.9, 10.0, .5), -48, 18, 3.4, (3.7, 9.9, .5), -44, 16, 2.7, dy=90)                                                                 # 19:1 the LORD told Moses (the camp at golden hour, the people gather)
S('S2', 1, (3.25, 9.9, .35), -22, 9, 1.5, (3.25, 9.9, .35), -16, 9, 1.25, dy=100)                                                             # 19:2 to speak to all the people (Moses before the dwelling)
S('S3', 2, (3.3, 10.8, .4), 0, 17, 2.6, (3.3, 10.6, .4), 8, 17, 2.3, dy=110)                                                               # 19:2 be holy (the people of the camp listen)
S('S4', 3, (3.6, 9.2, .5), -35, 12, 2.3, (3.6, 9.2, .5), -28, 12, 1.9, dy=120)                                                             # 19:2 for I, the LORD your God, am holy (the glow of the dwelling)
S('S5', 4, (5.0, 11.5, .3), 22, 18, 1.8, (5.0, 11.5, .3), 18, 18, 1.55, dy=80)                                                           # 19:3 revere your mother and father (the son bows)
S('S6', 5, (5.3, 11.1, .3), 0, 26, 1.9, (5.3, 11.1, .3), 0, 24, 1.6, dy=-70)                                                               # 19:3 keep my sabbaths (the family at rest around the lamp)
S('S7', 6, (7.1, 10.1, .3), 75, 14, 1.9, (7.0, 10.1, .3), 80, 14, 1.65, dy=90)                                                              # 19:4 do not turn to idols (the man passes the idol toward the dwelling)
S('S8', 7, (-6.3, 7.3, .3), 70, 12, 2.6, (-6.4, 7.3, .3), 76, 12, 2.2, dy=90)                                                              # 19:9 when you harvest (the reapers in the barley)
S('S9', 8, (-5.0, 8.4, .3), 12, 8, 2.6, (-5.0, 8.4, .3), 6, 8, 2.3, dy=90)                                                                 # 19:9 do not reap to the edge of your field (the strip left standing)
S('S10', 9, (-5.2, 10.0, .2), 22, 20, 1.5, (-5.2, 10.0, .2), 16, 20, 1.3, dy=40)                                                             # 19:9-10 leave the gleanings (the widow)
S('S11', 10, (-4.1, 10.0, .2), -25, 20, 1.5, (-4.1, 10.0, .2), -20, 20, 1.3, dy=40)                                                         # 19:10 for the poor and the foreigner (the foreign mother and child)
S('S12', 11, (-5.3, 10.6, .25), -15, 14, 2.0, (-5.2, 10.6, .25), -10, 14, 1.6, dy=50)                                                            # 19:11 do not steal (the basket at the edge of the field)
S('S13', 12, (-3.05, 7.4, .3), 0, 12, 1.7, (-3.05, 7.4, .3), 0, 12, 1.5, dy=60)                                                            # 19:11 lie or deceive (two men at the boundary stone)
S('S14', 13, (-.9, 12.4, .3), -12, 14, 1.8, (-.1, 12.35, .3), -4, 14, 1.4, dy=60)                                                           # 19:13 do not withhold a worker's wages (the worker comes at evening)
S('S15', 14, (.28, 12.3, .3), 4, 10, 1.3, (.28, 12.3, .3), 0, 10, 1.05, dy=60)                                                             # 19:13 overnight (the wages are paid)
S('S16', 15, (-2.3, 11.6, .3), 10, 10, 1.2, (-2.3, 11.6, .3), 6, 10, 1.0, dy=50)                                                           # 19:14 do not curse the deaf (the old man and the young man who speaks clearly)
S('S17', 16, (-1.6, 11.85, .25), 0, 14, 1.6, (-1.6, 11.85, .25), 0, 14, 1.35, dy=50)                                                        # 19:14 or put a stumbling block (the stone is lifted from the road)
S('S18', 17, (-2.2, 11.75, .3), 0, 10, 1.6, (-1.3, 11.75, .3), 0, 10, 1.5, dy=60)                                                          # 19:14 before the blind (the blind man walks on)
S('S19', 18, (-12.0, -.2, .4), -70, 12, 1.4, (-12.0, -.2, .4), -64, 12, 1.15, dy=60)                                                     # 19:15 judge fairly (the judge at the gate)
S('S20', 19, (-12.5, -1.0, .3), -70, 16, 1.4, (-12.5, -1.0, .3), -64, 16, 1.2, dy=40)                                                      # 19:15 no partiality to the poor
S('S21', 20, (-12.5, .6, .3), -45, 16, 1.4, (-12.5, .6, .3), -40, 16, 1.2, dy=40)                                                          # 19:15 or deference to the great
S('S22', 21, (-1.6, 12.2, .25), 25, 12, 2.4, (-3.0, 11.7, .25), 12, 12, 1.7, dy=60)                                                            # 19:16 do not stand by (a neighbor runs)
S('S23', 22, (-3.35, 11.65, .2), 10, 12, 1.6, (-3.3, 11.65, .2), 6, 12, 1.2, dy=40)                                                        # 19:16 when your neighbor's life is at stake (the fallen man is lifted)
S('S24', 23, (3.4, 11.5, .3), 16, 14, 1.8, (3.4, 11.5, .3), 12, 14, 1.6, dy=60)                                                              # 19:17 do not hate your brother in your heart (two neighbors at the wall)
S('S25', 24, (3.7, 11.5, .35), 20, 10, 1.2, (3.7, 11.5, .35), 14, 10, 1.0, dy=50)                                                          # 19:18 do not take revenge or bear a grudge
S('S26', 25, (3.4, 11.5, .3), -25, 10, 1.3, (3.4, 11.5, .3), -20, 10, 1.1, dy=50)                                                          # 19:18 love (the loaf)
S('S27', 26, (3.4, 11.45, .3), 0, 8, 1.1, (3.4, 11.45, .3), 0, 8, .85, dy=50)                                                              # 19:18 your neighbor as yourself (the loaf is taken)
S('S28', 27, (5.5, 12.4, .25), 75, 16, 1.8, (5.5, 12.4, .25), 70, 16, 1.6, dy=60)                                                        # 19:32 stand up before the aged
S('S29', 28, (2.4, 12.7, .3), 60, 14, 1.9, (2.4, 12.7, .3), 55, 14, 1.65, dy=60)                                                            # 19:33 do not mistreat the foreigner among you (the foreign family is welcomed)
S('S30', 29, (1.5, 12.3, .2), 0, 22, 1.5, (1.5, 12.3, .2), 0, 22, 1.3, dy=40)                                                              # 19:34 love him as yourself (they share bread)
S('S31', 30, (4.0, 12.8, .4), -60, 8, 1.1, (4.0, 12.8, .4), -54, 8, .95, dy=100)                                                           # 19:34 for you were foreigners (the elder looks west)
S('S32', 31, (-4.4, 4.2, .4), 8, 10, 4.6, (-4.4, 4.2, .4), 12, 10, 3.9, dy=110)                                                            # 19:34 in Egypt (the houses of Goshen)
M('S33', 32, [(60.7, (-4.6, 9.9, .3), 50, 14, 2.6), (62.9, (-4.6, 9.6, .3), 28, 30, 4.4)], dy=90)                                          # (the unharvested edge of the field at sunset)
