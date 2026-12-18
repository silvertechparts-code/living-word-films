# Camera keys per shot for Episode 98 (Leviticus 8): (t0, t, x, z, hy, az, el, w, dy). t0 = shot start, t = key time (absolute), target = ground(x, z) + hy, w = frame width at the target.
# az: 0 = camera south of the target looking north, 90 = camera east looking west, -90 = camera west looking east (a camera far north of the camp is inside the mountain, so |az| <= 105). Camera distance is about 3.85 x w (FOV 26). North is -z, east +x.
# Places: the finished dwelling (open front facing the camera, x 3.5-4.5, z 7.7-9.2) with the cloud at rest over it, the altar of burnt offering (4.0, 10.15) and the basin (4.0, 9.62) in the yard before it; the row of the stage at z 9.95: the three sons (2.1, 2.5, 2.9), Moses (3.3), Aaron (3.68);
# the cloth with the garments (3.1, 10.65) in front of the row; the bull and the two rams west of the cloth (2.3, 10.8 / 1.75, 11.15 / 1.4, 10.85); the community in two rows to the south (z 12.0 and 12.45); the door of the tent (3.78, 9.42) and the seats before the entrance (z 9.5-9.62).
# Shots: S1 hook, S2 told, S3 gather, S4 aaron, S5 garments, S6 oilbull, S7 ramsbread, S8 washed, S9 dressed, S10 tunicsash, S11 robe, S12 ephodbreast, S13 turban, S14 plate, S15 front, S16 anoint, S17 allinit, S18 poured, S19 onhead, S20 consecrate, S21 sons, S22 sashheads,
# S23 offerings, S24 ram, S25 ear, S26 thumb, S27 toe, S28 sprinkled, S29 garments2, S30 oilblood, S31 consecrated, S32 stay, S33 seven, S34 aaronsons, S35 didall, S36 reach
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep98')
from data98 import B, CAMP, ST, DW
CAMS = {}
import clear98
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
            if all(not clear98.blocked(_lerp(p0[0], p1[0], u), _lerp(p0[1], p1[1], u), _lerp(p0[2], p1[2], u), _lerp(a0, a1, u), _lerp(el0, el1, u), _lerp(w0, w1, u)) for u in (0, .2, .4, .6, .8, 1)): return a0, a1
    print('WARNING: no clear azimuth for', p0, az0, el0, w0); return az0, az1
def S(n, i, p0, az0, el0, w0, p1=None, az1=None, el1=None, w1=None, dy=60, lock=False):
    p1 = p1 or p0; az1 = az0 if az1 is None else az1; el1 = el0 if el1 is None else el1; w1 = w0 if w1 is None else w1
    a0, a1 = fit(p0, az0, el0, w0, p1, az1, el1, w1, lock)
    _warn(n + 'a', p0, a0, el0, w0); _warn(n + 'b', p1, a1, el1, w1)
    K(n, B[i], B[i], p0, a0, el0, w0, dy); K(n, B[i], E(i), p1, a1, el1, w1, dy)
def M(n, i, keys, dy=60, lock=False):   # keys: [(t, p, az, el, w), ...] from the shot start to its end
    for (t, p, az, el, w) in keys:
        a, _ = fit(p, az, el, w, p, az, el, w, lock); _warn(n, p, a, el, w); K(n, B[i], t, p, a, el, w, dy)

S('S1', 0, (3.18, 10.68, .04), 12, 30, .42, (3.18, 10.68, .04), 2, 24, .32, dy=190)                                                 # the breastpiece with its twelve gems on the cloth in the first light (the hook)
S('S2', 1, (3.8, 9.4, .3), 12, 8, 1.1, (3.8, 9.4, .3), 4, 8, .9, dy=140)                                                       # 8:1 the LORD told Moses (Moses at the door)
S('S3', 2, (3.5, 11.0, .35), -22, 22, 2.8, (3.5, 11.0, .35), -14, 22, 2.5, dy=110)                                              # 8:3 gather the community at the tent of meeting (the people come in)
S('S4', 3, (3.0, 10.35, .3), -6, 14, 2.3, (3.0, 10.3, .3), -4, 14, 2.0, dy=120)                                                 # 8:2 bring Aaron and his sons (they come to the stage)
S('S5', 4, (3.1, 10.65, .04), 8, 24, .95, (3.1, 10.65, .04), -6, 24, .8, dy=170)                                                # 8:2 their garments (on the cloth)
S('S6', 5, (2.7, 10.75, .15), 10, 10, 1.5, (2.7, 10.75, .15), 4, 10, 1.35, dy=170)                                              # 8:2 the anointing oil, a bull (the jar on the cloth, the bull)
M('S7', 6, [(B[6], (1.95, 11.0, .15), 8, 9, 1.3), (E(6), (2.75, 10.8, .12), 0, 12, 1.1)], dy=170)                              # 8:2 two rams and a basket of bread
M('S8', 7, [(B[7], (3.5, 10.0, .36), 8, 8, 1.1), (12.4, (3.5, 10.0, .36), 4, 8, 1.2), (E(7), (3.1, 10.0, .34), 0, 9, 1.7)], dy=150)   # 8:6 Moses washed Aaron and his sons
S('S9', 8, (3.5, 9.95, .4), 0, 8, 1.3, (3.55, 9.95, .42), -6, 8, 1.0, dy=160)                                                   # 8:7 and dressed Aaron
S('S10', 9, (3.68, 9.95, .3), -12, 8, 1.0, (3.68, 9.95, .3), -4, 8, .85, dy=160)                                                # 8:7 in the tunic, the sash
S('S11', 10, (3.68, 9.95, .28), -10, 6, .95, (3.68, 9.95, .28), -4, 6, .85, dy=160)                                             # 8:7 the robe
S('S12', 11, (3.68, 9.95, .45), 6, 8, .6, (3.68, 9.95, .45), -6, 8, .48, dy=170)                                                # 8:7-8 the ephod and the breastpiece
S('S13', 12, (3.68, 9.95, .52), -10, 8, .55, (3.68, 9.95, .52), 0, 8, .42, dy=180)                                              # 8:9 he set the turban on Aaron's head
S('S14', 13, (3.68, 9.95, .52), 4, 7, .55, (3.68, 9.95, .53), 0, 6, .34, dy=190)                                                # 8:9 with the gold plate
S('S15', 14, (3.68, 9.95, .32), -6, 5, .9, (3.68, 9.95, .34), -2, 6, 1.15, dy=150)                                              # 8:9 in front (Aaron in his garments)
S('S16', 15, (3.7, 9.45, .4), -22, 12, 2.2, (3.7, 9.35, .42), -14, 13, 1.8, dy=130)                                             # 8:10 Moses anointed the tabernacle
S('S17', 16, (4.0, 9.9, .25), -24, 16, 1.5, (4.0, 9.9, .25), -16, 16, 1.3, dy=150)                                              # 8:10 and all in it (the glow over the altar and the basin)
S('S18', 17, (3.5, 9.95, .5), 6, 6, .85, (3.55, 9.95, .5), -2, 6, .65, dy=170)                                                  # 8:12 and poured oil (Moses lifts the jar)
S('S19', 18, (3.66, 10.0, .5), 8, 9, .42, (3.66, 10.0, .5), 0, 9, .34, dy=190)                                                  # 8:12 on Aaron's head
S('S20', 19, (3.5, 9.95, .35), -6, 6, .8, (3.4, 9.8, .5), -6, 10, 1.6, dy=150)                                                  # 8:12 to consecrate him (the glory)
S('S21', 20, (2.5, 9.95, .32), 4, 15, 1.35, (2.5, 9.95, .34), -4, 15, 1.1, dy=160)                                              # 8:13 he clothed Aaron's sons in tunics (seen over the people)
S('S22', 21, (2.5, 9.95, .34), -6, 15, 1.2, (2.5, 9.95, .34), 2, 15, 1.05, dy=170)                                              # 8:13 sashes and headbands
S('S23', 22, (3.75, 10.15, .35), -14, 10, 1.4, (3.8, 10.15, .4), -8, 11, 1.15, dy=150)                                          # 8:14-21 offerings were made (the altar fire)
S('S24', 23, (3.2, 10.3, .3), 8, 18, 1.7, (3.2, 10.2, .32), 0, 18, 1.35, dy=150)                                               # 8:22-23 with blood from the ram of ordination
S('S25', 24, (3.6, 9.95, .5), -48, 6, .5, (3.6, 9.95, .5), -40, 6, .42, dy=180)                                                 # 8:23 Aaron's right ear
S('S26', 25, (3.58, 10.15, .3), -30, 14, .4, (3.58, 10.15, .3), -22, 14, .34, dy=190)                                           # 8:23 the right thumb
S('S27', 26, (3.64, 10.04, .03), -18, 22, .42, (3.64, 10.04, .03), -10, 22, .36, dy=190)                                         # 8:23 and the right big toe
S('S28', 27, (3.0, 9.95, .4), -8, 13, 1.95, (3.0, 9.95, .4), 0, 13, 1.7, dy=140)                                                # 8:30 he sprinkled Aaron and his sons
S('S29', 28, (3.62, 9.95, .45), -12, 7, .65, (3.62, 9.95, .45), -4, 7, .55, dy=170)                                             # 8:30 and their garments
S('S30', 29, (3.5, 9.95, .45), 8, 10, .95, (3.5, 9.95, .46), 2, 10, .8, dy=170)                                                  # 8:30 with oil and blood (the bowl and the jar)
S('S31', 30, (2.9, 9.95, .42), -6, 7, 2.1, (2.9, 9.95, .42), -2, 8, 1.85, dy=150)                                               # 8:30 and consecrated them (the five in the golden light)
S('S32', 31, (3.2, 9.6, .28), -18, 10, 1.9, (3.1, 9.55, .28), -10, 9, 1.6, dy=150)                                              # 8:31-35 they were to stay at the entrance of the tent
S('S33', 32, (3.1, 9.8, .22), -6, 7, 2.1, (3.1, 9.8, .22), 0, 8, 1.8, dy=150)                                                   # 8:33-35 for seven days (the seven lights, the night)
S('S34', 33, (2.8, 9.55, .3), 6, 8, 1.6, (2.8, 9.55, .32), 12, 9, 1.4, dy=150)                                                  # 8:36 Aaron and his sons (at the first light)
M('S35', 34, [(B[34], (3.0, 9.55, .35), -12, 8, 1.5), (E(34), (3.3, 9.5, .4), -6, 10, 1.9)], dy=140)                           # 8:36 did all the LORD had commanded
M('S36', 35, [(B[35], (3.8, 9.0, .5), 0, 10, 2.2), (62.0, (3.9, 8.6, .7), 0, 14, 2.8), (E(35), (4.0, 8.2, 1.0), 0, 16, 3.2)], dy=100)   # the cloud over the tent
