#!/usr/bin/env python3
# Builds g11/src/main70.js from main69.js (shared page machinery copied) plus the Ep70 shots, titles, Scripture lines and the camera shake of the voice on Sinai.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import PLACE, B, FLS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main69.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 69 - Exodus 19.', 'Episode 70 - Exodus 20.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s69.js'" % m, "'./%s70.js'" % m)
# the camera shake of the voice on Sinai: a faint constant rumble, stronger while the people tremble (42.5-56), a jolt at each flash (no horn in this episode)
a = head.index('let CURT = 0;'); b = head.index('function setCamera(keys, lt, smoothCam, nearO) {')
head = head[:a] + """let CURT = 0;
const SHK_F = %s;
const SHAKE = t => {   // the mountain speaks: the camera shakes with the camp (in pixels of the 1080 x 1920 frame)
  if (t > 60.5) return [0, 0];
  let a = (.5 + 1.3 * smooth(42.2, 43.4, t) * (1 - smooth(55.4, 57.4, t))) * (1 - smooth(59.2, 60.5, t));
  for (const tf of SHK_F) if (t > tf) a += 3.0 * Math.exp(-(t - tf) * 10);
  return [a * (Math.sin(t * 47) + .6 * Math.sin(t * 83 + 1)), a * (Math.sin(t * 53 + 2) + .6 * Math.sin(t * 71))];
};
""" % json.dumps(FLS) + head[b:]
exec(open('/home/claude/g11/tools_ep70/cams70.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-6.9 God speaks from the thunder and fire of Sinai: I am the LORD your God, who brought you out of Egypt, out of slavery | 6.9-13.4 no other gods, no idols | 13.4-20.8 the LORD's name; the sabbath (the camp's lamps) | 20.8-27.7 father and mother; the land | 27.7-35.4 do not kill, commit adultery, steal, bear false witness | 35.4-41.8 do not covet | 41.8-48.8 the people see thunder, lightning, the smoking mountain and stand far off, afraid | 48.8-60.6 they tell Moses; Moses says: do not be afraid, God has come to test you\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['peak', 'moses', 'gods', 'idols', 'name', 'sabbath', 'honor', 'land', 'kill', 'steal', 'covet', 'his', 'thunder', 'faroff', 'told', 'said', 'end']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
assert 'CURT = t;' in REST2
# (lines, from, to); windows follow the word times of out_ep70 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 20'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['I AM THE LORD', 'YOUR GOD'], 1.65, 3.1), (['WHO BROUGHT YOU', 'OUT OF EGYPT'], 3.15, 4.6), (['OUT OF', 'SLAVERY'], 4.65, 5.9),
 (['NO OTHER', 'GODS BESIDES ME'], 6.95, 9.1), (['NO IDOLS'], 9.5, 10.6), (['DO NOT', 'BOW TO THEM'], 10.7, 12.3),
 (['DO NOT INVOKE', "THE LORD'S NAME"], 13.45, 15.2), (['IN VAIN'], 15.25, 16.0), (['KEEP THE', 'SABBATH HOLY'], 16.3, 17.8), (['SIX DAYS', 'FOR WORK'], 17.9, 19.2), (['THE SEVENTH', 'FOR THE LORD'], 19.25, 20.7),
 (['HONOR YOUR', 'FATHER AND MOTHER'], 22.05, 23.8), (['THAT YOU MAY', 'LIVE LONG'], 24.0, 25.2), (['IN THE LAND', 'GOD GIVES YOU'], 25.25, 26.9),
 (['DO NOT KILL'], 28.25, 29.15), (['DO NOT COMMIT', 'ADULTERY'], 29.25, 30.8), (['DO NOT', 'STEAL'], 30.9, 32.1), (['DO NOT BEAR', 'FALSE WITNESS'], 32.2, 34.7),
 (['DO NOT COVET', "YOUR NEIGHBOR'S", 'HOUSE OR WIFE'], 36.25, 38.6), (['OR ANYTHING', 'THAT IS HIS'], 38.95, 40.5),
 (['THUNDER'], 42.5, 43.5), (['LIGHTNING'], 43.55, 44.15), (['A SMOKING', 'MOUNTAIN'], 44.2, 45.45), (['THEY STOOD', 'FAR OFF'], 45.5, 46.9), (['AFRAID'], 46.95, 48.2),
 (['THEY TOLD', 'MOSES'], 49.05, 50.1), (['YOU SPEAK', 'TO US'], 50.15, 51.05), (['NOT GOD'], 51.1, 51.8), (['OR WE', 'WILL DIE'], 51.85, 52.8),
 (['MOSES', 'SAID'], 53.25, 54.2), (['DO NOT', 'BE AFRAID'], 54.45, 55.7), (['GOD HAS COME', 'TO TEST YOU'], 56.05, 57.5), (['SO YOU WILL', 'NOT SIN'], 57.55, 58.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['BEFORE THE', 'FIRST COMMAND'], 61.85, 63.0), (['GOD SAID', 'WHO HE IS'], 63.05, 64.7), (['THE ONE WHO', 'SET ISRAEL FREE'], 64.85, 66.5),
 (['HE GAVE HIS', 'COMMANDS'], 67.65, 68.65), (['TO PEOPLE HE HAD', 'ALREADY SET FREE'], 68.7, 70.5),
 (['THEY SHAPE', 'A FREE LIFE'], 72.45, 73.7), (['GOD FIRST,', 'THEN EACH OTHER'], 73.85, 75.5),
 (['CHOOSE ONE THAT', 'FEELS HARD TODAY'], 78.45, 80.4), (['AND ASK', 'HIS HELP'], 80.55, 81.8)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 70', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 20', 61.9, 73.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if '69' in l and 'Episode 69' in l]
assert not bad, bad
open(SRC + 'main70.js', 'w').write(out)
print('main70.js', len(out), 'shots', NS)
