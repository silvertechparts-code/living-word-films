#!/usr/bin/env python3
# Builds g11/src/main80.js from main79.js (shared page machinery copied) plus the Ep80 shots and titles. No camera shake: the instructions are described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep80')
from data80 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main79.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 79 - Exodus 29.', 'Episode 80 - Exodus 30.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s79.js'" % m, "'./%s80.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep80/cams80.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.3 the LORD speaks to Moses (30:1) | 2.3-5.5 a small altar of acacia wood overlaid with gold, for incense (30:1-3) | 5.5-9.1 Aaron burns fragrant incense on it every morning and every evening (30:7-8) | 9.1-12.0 a law for counting the people: each one twenty or older gives a half-shekel (30:11-14) | 12.0-17.3 the coins are laid in the bowl, a ransom for his life (30:12,15) | 17.3-20.3 the rich give no more and the poor no less (30:15) | 20.3-23.2 the money is for the service of the tent of meeting (30:16) | 23.2-31.2 a bronze basin filled with water; Aaron and his sons wash their hands and feet before they serve (30:18-21) | 31.2-37.8 holy anointing oil: myrrh, cinnamon, fragrant cane, cassia, with olive oil (30:23-25) | 37.8-44.9 with it the tent, the ark, the altars and the priests are anointed; whatever touches them becomes holy (30:26-30,29) | 44.9-55.7 the recipe for incense: storax, onycha, galbanum, frankincense in equal parts, ground fine (30:34-36) | 55.7-62.9 put before the covenant in the tent of meeting; the night over the tent (30:36)\n"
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
# (lines, from, to); windows follow the word times of out_ep80 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 30'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD TOLD', 'MOSES'], 0.5, 2.1), (['A SMALL ALTAR'], 2.6, 3.85), (['OF ACACIA', 'AND GOLD'], 3.9, 5.3), (['BURN INCENSE'], 5.95, 7.2), (['MORNING', 'AND EVENING'], 7.6, 8.75),
 (['COUNTING', 'THE PEOPLE'], 9.4, 11.9), (['TWENTY', 'OR OLDER'], 12.7, 13.95), (['A HALF-SHEKEL'], 14.05, 15.2), (['A RANSOM', 'FOR HIS LIFE'], 15.35, 16.9),
 (['THE RICH', 'NO MORE'], 17.45, 19.0), (['THE POOR', 'NO LESS'], 19.05, 20.4), (['SERVICE OF THE', 'TENT OF MEETING'], 20.6, 22.9),
 (['A BRONZE', 'BASIN'], 23.35, 24.6), (['FILLED', 'WITH WATER'], 24.85, 26.2), (['AARON AND', 'HIS SONS'], 26.7, 28.0), (['WASH THEIR HANDS'], 28.1, 29.1), (['AND FEET'], 29.15, 29.85), (['BEFORE THEY', 'SERVE'], 29.9, 30.7),
 (['HOLY', 'ANOINTING OIL'], 31.35, 32.8), (['MYRRH'], 32.95, 33.7), (['CINNAMON'], 33.8, 34.4), (['FRAGRANT', 'CANE'], 34.45, 35.4), (['CASSIA'], 35.55, 36.2), (['OLIVE OIL'], 36.4, 37.5),
 (['ANOINT THE', 'TENT'], 38.0, 39.45), (['THE ARK'], 39.6, 40.3), (['THE ALTARS'], 40.35, 41.15), (['THE PRIESTS'], 41.25, 42.0), (['WHATEVER TOUCHES', 'THEM IS HOLY'], 42.4, 44.45),
 (['THE LORD', 'ALSO GAVE'], 45.05, 46.2), (['THE RECIPE', 'FOR INCENSE'], 46.3, 47.95), (['STORAX'], 48.2, 49.1), (['ONYCHA'], 49.2, 49.85), (['GALBANUM'], 49.88, 50.55), (['FRANKINCENSE'], 50.65, 51.65), (['IN EQUAL', 'PARTS'], 51.9, 53.2),
 (['GROUND FINE'], 53.7, 55.5), (['BEFORE THE', 'COVENANT'], 56.2, 57.7), (['IN THE TENT', 'OF MEETING'], 57.75, 58.55)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(["IN GOD'S COUNT"], 62.45, 63.35), (['THE RICH:', 'NO MORE'], 63.4, 64.9), (['THE POOR:', 'NO LESS'], 64.95, 66.3),
 (['RICH AND POOR'], 67.65, 68.7), (['AT THE SAME', 'LINE'], 68.75, 69.8),
 (['LESS TO GIVE?'], 72.4, 73.8), (['LESS MONEY'], 73.9, 74.65), (['LESS TALENT'], 74.7, 75.4), (['LESS TIME'], 75.45, 76.3),
 (['NEVER WEIGHED', 'AGAINST ANYONE'], 78.05, 80.5), (['YOU COUNT'], 80.6, 81.5)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 80', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 30', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 79' in l or 'Exodus 29' in l or 'EPISODE 79' in l or 'EXODUS 29' in l or '79.js' in l]
assert not bad, bad
open(SRC + 'main80.js', 'w').write(out)
print('main80.js', len(out), 'shots', NS)
