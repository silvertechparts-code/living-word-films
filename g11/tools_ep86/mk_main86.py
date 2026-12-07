#!/usr/bin/env python3
# Builds g11/src/main86.js from main85.js (shared page machinery copied) plus the Ep86 shots and titles. No camera shake: the scene is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep86')
from data86 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main85.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 85 - Exodus 35.', 'Episode 86 - Exodus 36.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s85.js'" % m, "'./%s86.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep86/cams86.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-5.8 Bezalel, Oholiab and every skilled worker whose heart moved him come to the work table (36:1-2) | 5.8-16.0 they begin; Moses gives them all the contributions and the people keep bringing more, morning after morning (36:1-3) | 16.0-22.7 the craftsmen come to Moses: the people are bringing much more than is needed (36:4-5) | 22.7-30.3 Moses has a message sent through the camp: no one is to bring any more (36:6) | 30.3-35.5 the people stop giving: what they had was more than enough (36:7) | 35.5-43.0 ten curtains of fine linen with cherubim, a tent of goat hair over them (36:8-19) | 43.0-52.5 frames of acacia wood on silver bases, bars, all overlaid with gold (36:20-34) | 52.5-62.9 the veil with cherubim and the screen for the entrance on gold-covered columns (36:35-38)\n"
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
# (lines, from, to); windows follow the word times of out_ep86 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 36'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['BEZALEL', 'AND OHOLIAB'], 0.55, 2.2), (['EVERY SKILLED', 'WORKER'], 2.6, 4.05), (['WHOSE HEART', 'MOVED HIM'], 4.35, 5.7), (['BEGAN THE WORK', 'THE LORD', 'COMMANDED'], 5.85, 8.2),
 (['MOSES GAVE THEM', 'EVERYTHING'], 8.55, 10.1), (['THE ISRAELITES', 'HAD BROUGHT'], 10.2, 12.0), (['THE PEOPLE KEPT', 'BRINGING MORE'], 12.25, 13.95), (['MORNING AFTER', 'MORNING'], 14.1, 15.7),
 (['THE CRAFTSMEN', 'CAME TO MOSES'], 16.65, 18.2), (['AND SAID'], 18.45, 19.2), (['THE PEOPLE ARE', 'BRINGING MUCH MORE'], 19.5, 21.1), (['THAN IS NEEDED'], 21.15, 22.15),
 (['A MESSAGE SENT', 'THROUGH THE CAMP'], 23.3, 25.1), (['LET NO ONE,', 'MAN OR WOMAN'], 25.5, 27.85), (['BRING ANY MORE', 'FOR THE', 'SANCTUARY'], 28.1, 29.9),
 (['THE PEOPLE', 'STOPPED GIVING'], 30.6, 32.3), (['MORE THAN', 'ENOUGH'], 33.4, 34.15), (['FOR ALL', 'THE WORK'], 34.2, 35.4),
 (['THE WORKERS', 'MADE TEN CURTAINS'], 36.05, 37.7), (['OF FINE LINEN'], 37.75, 38.55), (['CHERUBIM', 'WOVEN IN'], 38.75, 40.1), (['AND OVER THEM', 'A TENT OF', 'GOAT HAIR'], 40.5, 43.1),
 (['FRAMES OF', 'ACACIA WOOD'], 44.0, 45.95), (['SET ON', 'SILVER BASES'], 46.2, 47.85), (['BARS TO HOLD', 'THEM TOGETHER'], 48.1, 49.95), (['ALL OVERLAID', 'WITH GOLD'], 50.1, 52.2),
 (['THE VEIL', 'WITH CHERUBIM'], 52.95, 54.55), (['THE SCREEN FOR', 'THE ENTRANCE'], 54.9, 56.4), (['HUNG ON', 'GOLD-COVERED', 'COLUMNS'], 56.7, 59.3)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['MOSES HAD TO', 'TELL THEM TO STOP'], 62.45, 65.4), (['ALREADY MORE', 'THAN ENOUGH'], 65.75, 67.75),
 (["TODAY'S PRESSURE"], 68.7, 69.9), (['ADS. SCREENS.', 'COMPARISON.'], 69.95, 72.45), (['SAYS YOU NEVER', 'HAVE ENOUGH'], 72.55, 74.9),
 (["GOD'S PEOPLE", 'STOPPED'], 75.75, 77.2), (['BECAUSE THEY', 'HAD ENOUGH'], 77.25, 78.75),
 (['GIVE FREELY'], 79.5, 80.6), (['WHEN YOU HAVE', 'ENOUGH,'], 80.7, 81.6), (['THANK GOD'], 81.65, 83.4)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 86', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 36', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 68.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 85' in l or 'Exodus 35' in l or 'EPISODE 85' in l or 'EXODUS 35' in l or '85.js' in l]
assert not bad, bad
open(SRC + 'main86.js', 'w').write(out)
print('main86.js', len(out), 'shots', NS)
