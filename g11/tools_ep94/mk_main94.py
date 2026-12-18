#!/usr/bin/env python3
# Builds g11/src/main94.js from main93.js (shared page machinery copied) plus the Ep94 shots and titles. No camera shake: the sin offering is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep94')
from data94 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main93.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 93 - Leviticus 3.', 'Episode 94 - Leviticus 4.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s93.js'" % m, "'./%s94.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep94/cams94.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-9 the LORD tells Moses about a sin committed unintentionally (4:1-2) | 9-22.6 the anointed priest: a young bull without blemish, the hand on its head, the blood before the LORD, the fat burned (4:3-12) | 22.6-30.6 the whole community: the elders and a young bull (4:13-21) | 30.6-35.6 a ruler: a male goat (4:22-26) | 35.6-43.9 an ordinary person: a lamb (4:27-35) | 43.9-52.4 the priest makes atonement and they are forgiven (4:20, 4:26, 4:31, 4:35) | 52.4-62.9 no one beyond the need for forgiveness, or beyond its reach\n"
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
# (lines, from, to); windows follow the word times of out_ep94 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 4'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.6, 1.95), (['SINNING WITHOUT', 'MEANING TO'], 2.75, 4.4), (['WHAT THE LORD', 'FORBIDS'], 4.65, 6.3), (['IT MUST BE', 'PUT RIGHT'], 6.45, 8.0),
 (['THE ANOINTED', 'PRIEST'], 9.7, 11.05), (['HE BRINGS', 'A YOUNG BULL'], 11.3, 12.7), (['WITHOUT', 'BLEMISH'], 12.9, 13.75), (['A SIN', 'OFFERING'], 13.8, 14.95), (['A HAND ON', 'ITS HEAD'], 15.2, 16.4),
 (['ITS BLOOD BEFORE', 'THE LORD'], 17.55, 19.0), (['ALL THE FAT'], 19.85, 20.6), (['BURNED ON', 'THE ALTAR'], 20.7, 22.2),
 (['THE WHOLE', 'COMMUNITY'], 23.25, 24.15), (['SINS', 'UNKNOWINGLY'], 24.2, 25.7), (['THE ELDERS', 'LAY HANDS'], 26.1, 27.4), (['ON A', 'YOUNG BULL'], 27.45, 28.7), (['THE SAME', 'RITE'], 28.85, 30.3),
 (['IF A RULER', 'SINS'], 31.3, 32.6), (['A MALE GOAT'], 33.1, 34.4), (['WITHOUT', 'BLEMISH'], 34.55, 35.5),
 (['AN ORDINARY', 'PERSON'], 36.6, 37.9), (['A FEMALE GOAT', 'OR A LAMB'], 39.1, 40.9), (['WITHOUT', 'BLEMISH'], 41.2, 42.25), (['A HAND ON', 'ITS HEAD'], 42.45, 43.65),
 (['THE COMMUNITY'], 44.85, 45.7), (['THE RULER'], 45.75, 46.55), (['THE ORDINARY', 'PERSON'], 46.65, 48.05), (['THE PRIEST MAKES', 'ATONEMENT'], 48.65, 50.2), (['THEY ARE', 'FORGIVEN'], 50.9, 52.2),
 (['FROM THE', 'ANOINTED PRIEST'], 52.85, 54.1), (['TO THE HUMBLEST', 'NEIGHBOR'], 54.2, 55.55), (['NO ONE', 'BEYOND NEED'], 55.7, 57.3), (['FOR', 'FORGIVENESS'], 57.4, 58.7), (['BEYOND ITS', 'REACH'], 59.0, 60.3)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['EVEN MISTAKES'], 62.55, 63.8), (['YOU NEVER', 'MEANT TO MAKE'], 63.9, 65.3), (['CAN WEIGH', 'FOR YEARS'], 65.4, 66.95), (['GOD KNEW'], 69.05, 70.05), (['HE GAVE A WAY', 'TO BE FORGIVEN'], 70.5, 72.1),
 (['YOU STILL', 'REPLAY IT'], 74.3, 75.95), (['SOMETHING SAID', 'WITHOUT THINKING'], 76.0, 77.7), (['LONG AGO'], 78.7, 79.45), (['BRING IT', 'TO HIM'], 81.35, 82.4), (['LET IT GO', 'TODAY'], 82.55, 83.85)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 94', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 4', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 67.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 93' in l or 'EPISODE 93' in l or 'LEVITICUS 3\'' in l or '93.js' in l]
assert not bad, bad
open(SRC + 'main94.js', 'w').write(out)
print('main94.js', len(out), 'shots', NS)
