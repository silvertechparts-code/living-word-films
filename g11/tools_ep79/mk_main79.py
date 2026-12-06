#!/usr/bin/env python3
# Builds g11/src/main79.js from main78.js (shared page machinery copied) plus the Ep79 shots and titles. No camera shake: the rite is described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep79')
from data79 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main78.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 78 - Exodus 28.', 'Episode 79 - Exodus 29.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s78.js'" % m, "'./%s79.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the garments are described calmly: no camera shake", "const SHAKE = t => [0, 0];   // the rite is described calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep79/cams79.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.3 the LORD gave Moses the rite (29:1) | 2.3-5.0 Aaron and his sons come into the court (29:1) | 5.0-8.5 they are washed at the entrance of the tent (29:4) | 8.5-11.2 Aaron is dressed in the sacred garments (29:5-6) | 11.2-14.2 the anointing oil is poured on his head (29:7) | 14.2-19.3 his sons in tunics, sashes and caps (29:8-9) | 19.3-23.4 the priesthood is theirs by a perpetual statute (29:9) | 23.4-26.3 seven days of offerings (29:35-36) | 26.3-29.2 the priests are consecrated (29:35-37) | 29.2-38.0 two yearling lambs a day, one in the morning and one at twilight (29:38-41) | 38.0-44.9 fine flour mixed with crushed olive oil, a drink offering of wine (29:40) | 44.9-52.0 there the LORD will meet them and speak, and his glory will make the place holy (29:42-43) | 52.0-62.9 he will dwell among the Israelites and be their God; they will know that he brought them out of Egypt (29:45-46)\n"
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
# (lines, from, to); windows follow the word times of out_ep79 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 29'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD GAVE', 'MOSES'], 0.5, 1.75), (['THE RITE'], 1.85, 2.7), (['AARON AND', 'HIS SONS'], 2.75, 3.9), (['MADE', 'PRIESTS'], 3.95, 4.95),
 (['WASHED'], 5.1, 5.95), (['AT THE TENT', 'ENTRANCE'], 6.0, 7.1),
 (['AARON IS', 'DRESSED'], 8.6, 9.6), (['THE SACRED', 'GARMENTS'], 9.7, 10.95),
 (['THE ANOINTING', 'OIL'], 11.3, 12.65), (['POURED ON', 'HIS HEAD'], 12.75, 13.95),
 (['HIS SONS'], 15.45, 16.3), (['TUNICS'], 16.7, 17.45), (['SASHES'], 17.6, 18.2), (['AND CAPS'], 18.25, 18.95),
 (['THE PRIESTHOOD', 'WOULD BE THEIRS'], 19.5, 21.05), (['A PERPETUAL', 'STATUTE'], 21.15, 22.6),
 (['FOR SEVEN', 'DAYS'], 24.0, 24.98), (['OFFERINGS', 'WERE MADE'], 25.0, 26.3), (['THE PRIESTS', 'CONSECRATED'], 26.55, 28.3),
 (['EVERY DAY'], 29.8, 30.4), (['TWO YEARLING', 'LAMBS'], 30.45, 31.6), (['OFFERED AT', 'THE ENTRANCE'], 31.7, 33.8), (['ONE IN', 'THE MORNING'], 34.2, 35.45), (['ONE AT', 'TWILIGHT'], 35.75, 36.85),
 (['WITH EACH', 'LAMB'], 38.25, 39.05), (['FINE FLOUR'], 39.1, 40.0), (['CRUSHED', 'OLIVE OIL'], 40.4, 41.75), (['A DRINK OFFERING', 'OF WINE'], 42.2, 43.8),
 (['THERE THE', 'LORD SAID'], 45.2, 46.4), (['I WILL MEET', 'YOU AND SPEAK'], 46.85, 48.5), (['MY GLORY WILL', 'MAKE THE', 'PLACE HOLY'], 48.65, 50.9),
 (['I WILL DWELL', 'AMONG THE', 'ISRAELITES'], 52.35, 54.3), (['AND BE', 'THEIR GOD'], 54.35, 55.5), (['THEY SHALL', 'KNOW'], 55.9, 56.8), (['I BROUGHT THEM', 'OUT OF EGYPT'], 56.9, 58.5), (['TO DWELL', 'AMONG THEM'], 58.65, 59.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['TWICE A DAY'], 63.25, 64.1), (['EVERY DAY'], 64.15, 64.9), (['ISRAEL WAS', 'TOLD'], 65.2, 66.25), (['TO COME TO', 'THE ALTAR'], 66.3, 67.45),
 (['GOD PROMISED'], 68.95, 70.05), (['THERE I WILL', 'MEET YOU'], 70.25, 71.45),
 (['PRAYER FEELS', 'SMALL'], 73.2, 74.7), (['AND REPETITIVE'], 74.8, 75.65), (['A STEADY', 'RHYTHM'], 76.1, 77.15), (['HOW A HEART', 'LEARNS TO LISTEN'], 77.25, 78.95),
 (['START SMALL'], 80.55, 81.5), (['ONE MORNING'], 81.7, 82.5), (['ONE EVENING'], 82.55, 83.35)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 79', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 29', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 78' in l or 'Exodus 28' in l or 'EPISODE 78' in l or 'EXODUS 28' in l or '78.js' in l]
assert not bad, bad
open(SRC + 'main79.js', 'w').write(out)
print('main79.js', len(out), 'shots', NS)
