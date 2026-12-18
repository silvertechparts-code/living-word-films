#!/usr/bin/env python3
# Builds g11/src/main96.js from main95.js (shared page machinery copied) plus the Ep96 shots and titles. No camera shake: the restitution and the fire are told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep96')
from data96 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main95.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 95 - Leviticus 5.', 'Episode 96 - Leviticus 6.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s95.js'" % m, "'./%s96.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep96/cams96.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.5 the LORD spoke (6:1) | 2.5-14.2 a man cheats his neighbor: what was left in his care, theft, force, a lie under oath about something found (6:2-3) | 14.2-19.1 he gives back what he took and adds a fifth on the day he admits his guilt (6:4-5) | 19.1-28.2 a ram without blemish as a guilt offering, the priest makes atonement, he is forgiven (6:6-7) | 28.2-35.4 the burnt offering stays on the altar all night until the morning and the fire is kept burning (6:9) | 35.4-45.6 in linen garments the priest takes up the ashes, changes clothes and carries them to a clean place outside the camp (6:10-11) | 45.6-52.4 every morning he adds wood, the fire shall not go out (6:12-13) | 52.4-62.9 the grain offering is most holy, baked without leaven, and the priests eat it in a holy place (6:14-16)\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = SHOT_IDS
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
assert 'CURT = t;' in REST2
# (lines, from, to); windows follow the word times of out_ep96 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 6'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 12 else 92 if m <= 13 else 88 if m <= 15 else 84 if m <= 17 else 78
S_ = [(['THE LORD', 'SPOKE'], 0.5, 1.8), (['HE CHEATS', 'HIS NEIGHBOR'], 2.95, 4.35), (['WHAT WAS LEFT', 'IN HIS CARE'], 4.6, 6.0), (['BY THEFT'], 6.45, 7.2), (['OR BY FORCE'], 7.5, 8.9),
 (['LYING', 'UNDER OATH'], 9.55, 11.1), (['SOMETHING', 'HE FOUND'], 11.3, 12.4), (['HE IS', 'GUILTY'], 12.5, 14.0),
 (['HE MUST', 'GIVE BACK'], 14.6, 15.95), (['AND ADD', 'A FIFTH'], 16.3, 17.6), (['THE DAY HE', 'ADMITS HIS GUILT'], 18.05, 19.3),
 (['A RAM WITHOUT', 'BLEMISH'], 21.2, 22.7), (['A GUILT', 'OFFERING'], 22.8, 24.2), (['THE PRIEST MAKES', 'ATONEMENT'], 24.4, 26.1), (['HE IS', 'FORGIVEN'], 26.55, 28.0),
 (['THE BURNT', 'OFFERING'], 29.95, 31.4), (['ON THE ALTAR', 'ALL NIGHT'], 31.55, 33.0), (['UNTIL', 'THE MORNING'], 33.05, 34.2), (['THE FIRE IS', 'KEPT BURNING'], 34.3, 35.7),
 (['IN LINEN', 'GARMENTS'], 37.1, 38.2), (['THE PRIEST TAKES', 'UP THE ASHES'], 38.3, 40.4), (['THEN CHANGES', 'CLOTHES'], 40.5, 41.8), (['AND CARRIES THEM', 'TO A CLEAN PLACE'], 41.9, 43.8), (['OUTSIDE', 'THE CAMP'], 43.9, 45.0),
 (['EVERY MORNING'], 46.25, 47.2), (['HE ADDS', 'WOOD'], 47.25, 48.6), (['THE FIRE SHALL', 'BE KEPT BURNING'], 48.7, 50.6), (['IT SHALL', 'NOT GO OUT'], 51.0, 52.3),
 (['THE GRAIN', 'OFFERING'], 53.25, 54.6), (['MOST HOLY'], 54.7, 55.5), (['BAKED WITHOUT', 'LEAVEN'], 55.55, 57.3), (['THE PRIESTS', 'EAT IT'], 57.4, 58.8), (['IN A', 'HOLY PLACE'], 58.85, 60.3)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['TWO PARTS'], 63.35, 64.6), (['MAKE IT RIGHT', 'WITH YOUR NEIGHBOR'], 64.65, 66.35), (['KEEP THE FIRE', 'LIT BEFORE GOD'], 66.5, 68.7), (['A FIFTH', 'WAS ADDED'], 70.4, 71.9), (['AN HONEST REPAIR', 'NOT A MINIMUM'], 72.0, 74.3),
 (['A DEBT NEVER', 'REPAID'], 76.1, 77.9), (['A PRAYER', 'GONE COLD'], 78.3, 80.1), (['REPAY IT'], 82.05, 82.75), (['REKINDLE IT'], 82.85, 84.2)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
for yy in set(x[5].get('y', 330 if len(x[0]) < 3 else 270) for x in STORY):
    allw = sorted([(x[1], x[2]) for x in STORY if x[5].get('y', 330 if len(x[0]) < 3 else 270) == yy]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), (yy, allw)
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size, o={}):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    y = o.get('y', y)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980%s }," % (str(list(l)), a, b, y, size, (', stag: %s' % o['stag']) if 'stag' in o else '')
tl = [T(x[0], x[1], x[2], x[4], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY if x[5].get('ref', True))
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1930 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 96', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 6', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 69.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 95' in l or 'EPISODE 95' in l or 'LEVITICUS 5\'' in l or '95.js' in l]
assert not bad, bad
open(SRC + 'main96.js', 'w').write(out)
print('main96.js', len(out), 'shots', NS)
