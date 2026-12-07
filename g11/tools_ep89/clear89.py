#!/usr/bin/env python3
# Which camera azimuths see the target without a tent in front (tent = cone R .85, height 1.2; the camp ring of ten tents, ring tents 2, 3 and 4 hidden in Ep89, plus the tent of meeting at (2.4, 9.0) R .95)? usage: clear89.py shot|x,z,hy,el,w [az0 az1]
import sys, math
sys.path.insert(0, '/home/claude/g11/tools_ep89')
TENTD = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352]; CAMP = (4.0, 8.9)
HIDDEN = {2, 3, 4}   # ring tents hidden in post89 (the south side of the camp is where the work and the display stand)
TENTS = [(CAMP[0] + (2.85 + .18 * (k % 2)) * math.cos(math.radians(d)), CAMP[1] + (2.2 + .1 * (k % 3)) * math.sin(math.radians(d)), .85) for k, d in enumerate(TENTD) if k not in HIDDEN] + [(2.4, 9.0, .95)]
HH = 1.2
def blocked(x, z, hy, az, el, w):
    dist = 3.85 * w; ca, ce = math.radians(az), math.radians(el)
    n = int(dist / .04)
    for i in range(6, n):   # from the target to the camera
        u = i * .04; px = x + u * math.cos(ce) * math.sin(ca); pz = z + u * math.cos(ce) * math.cos(ca); py = hy + u * math.sin(ce)
        for (tx, tz, R) in TENTS:
            if py < HH and math.hypot(px - tx, pz - tz) < R * (1 - py / HH): return True
    return False
def scan(x, z, hy, el, w, a0=-180, a1=180, st=5):
    return [a for a in range(a0, a1 + 1, st) if not blocked(x, z, hy, a, el, w)]
if __name__ == '__main__':
    x, z, hy, el, w = [float(v) for v in sys.argv[1].split(',')]
    ok = scan(x, z, hy, el, w)
    print('clear az:', ok)
