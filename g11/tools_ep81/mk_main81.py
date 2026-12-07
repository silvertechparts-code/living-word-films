#!/usr/bin/env python3
# Builds g11/src/main81.js from main80.js (shared page machinery copied) plus the Ep81 shots and titles. No camera shake: the instructions are described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep81')
from data81 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main80.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 80 - Exodus 30.', 'Episode 81 - Exodus 31.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s80.js'" % m, "'./%s81.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep81/cams81.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.3 the LORD speaks to Moses (31:1) | 2.3-8.2 Bezalel is singled out: son of Uri, grandson of Hur, tribe of Judah (31:2) | 8.2-11.3 filled with a divine spirit of skill, understanding and knowledge (31:3) | 11.3-15.4 every kind of craft (31:3-5) | 15.4-18.4 gold, silver, bronze (31:4) | 18.4-19.9 cutting and setting stones (31:5) | 19.9-21.9 carving wood (31:5) | 21.9-25.5 Oholiab of the tribe of Dan is appointed with him (31:6) | 25.5-29.4 skill is given to all the other craftsmen (31:6) | 29.4-34.0 the tent of meeting, the ark, the table, the lampstand (31:7-8) | 34.0-37.7 the altars and the garments of the priests (31:8-10) | 37.7-44.9 the sabbath, a sign between the LORD and Israel for all generations (31:13-17) | 44.9-51.3 in six days the LORD made heaven and earth, and on the seventh he rested (31:17) | 51.3-58.7 on Sinai the LORD gives Moses the two tablets, written with the finger of God (31:18) | 58.7-62.9 the night over the workshop\n"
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
# (lines, from, to); windows follow the word times of out_ep81 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 31'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD TOLD', 'MOSES'], 0.5, 2.1), (['BEZALEL'], 3.45, 4.5), (['GRANDSON OF HUR'], 4.55, 5.95), (['TRIBE OF JUDAH'], 6.05, 7.9),
 (['FILLED WITH', "GOD'S SPIRIT"], 8.45, 10.4), (['SKILL'], 10.45, 11.4), (['UNDERSTANDING'], 11.45, 12.5), (['KNOWLEDGE'], 12.55, 13.7), (['EVERY CRAFT'], 13.85, 15.2),
 (['GOLD'], 16.4, 17.15), (['SILVER'], 17.2, 17.75), (['BRONZE'], 17.78, 18.4), (['CUT AND SET', 'STONES'], 18.5, 19.85), (['CARVE WOOD'], 19.92, 21.0),
 (['OHOLIAB'], 22.0, 23.5), (['TRIBE OF DAN'], 23.8, 25.0), (['ALL THE OTHER', 'CRAFTSMEN'], 26.6, 28.9),
 (['THE TENT'], 30.15, 31.3), (['THE ARK'], 31.55, 32.2), (['THE TABLE'], 32.4, 33.0), (['THE LAMPSTAND'], 33.1, 33.95), (['THE ALTARS'], 34.0, 34.75), (['GARMENTS'], 35.05, 35.7), (['FOR THE PRIESTS'], 35.8, 37.0),
 (['THE SABBATH'], 38.5, 39.45), (['KEEP IT'], 39.5, 40.3), (['A SIGN'], 40.85, 41.9), (['FOR ALL', 'GENERATIONS'], 42.9, 44.6),
 (['SIX DAYS'], 45.25, 46.4), (['HEAVEN', 'AND EARTH'], 46.8, 48.1), (['THE SEVENTH', 'DAY'], 48.7, 49.3), (['HE RESTED'], 49.35, 50.4),
 (['ON SINAI'], 53.3, 54.3), (['TWO STONE', 'TABLETS'], 55.7, 57.0), (['THE FINGER', 'OF GOD'], 57.4, 58.6)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['GOD CALLED'], 62.45, 63.1), (['A CRAFTSMAN'], 63.15, 63.9), (['BY NAME'], 63.95, 64.75), (['FILLED WITH', 'SKILL'], 64.85, 66.3),
 (['NOT A PROPHET'], 67.05, 68.0), (['OR A PRIEST'], 68.05, 69.0), (['A MAKER', 'OF THINGS'], 69.15, 70.9),
 (['YOUR GIFT MAY', 'LOOK ORDINARY'], 71.55, 73.4), (['COOKING'], 73.45, 74.1), (['FIXING'], 74.1, 74.8), (['TEACHING'], 74.8, 75.55), (['DRAWING'], 75.55, 76.2), (['CODING'], 76.2, 76.8), (['CARING FOR', 'SOMEONE'], 76.8, 78.2),
 (['USE IT WELL'], 79.0, 80.0), (['AND REST TOO'], 80.1, 81.1), (['THE SAME GOD', 'GAVE BOTH'], 81.15, 83.2)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
allw = sorted([(x[1], x[2]) for x in STORY]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), allw
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 81', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 31', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 80' in l or 'Exodus 30' in l or 'EPISODE 80' in l or 'EXODUS 30' in l or '80.js' in l]
assert not bad, bad
open(SRC + 'main81.js', 'w').write(out)
print('main81.js', len(out), 'shots', NS)
