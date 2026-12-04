#!/usr/bin/env python3
# Builds g11/src/main69.js from main68.js (shared page machinery copied) plus the Ep69 shots, titles, Scripture lines and the camera shake of the third day.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep69')
from data69 import PLACE, B, FLS, RINGS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main68.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 68 - Exodus 18.', 'Episode 69 - Exodus 19.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s68.js'" % m, "'./%s69.js'" % m)
# the camera shake of the third day (19:16-19): a rumble while the mountain shakes, a jolt at each blast of the horn and at each flash
head = rep(head, "function setCamera(keys, lt, smoothCam, nearO) {", """let CURT = 0;
const SHK_R = %s, SHK_F = %s;
const SHAKE = t => {   // the third day: the camera shakes with the camp (in pixels of the 1080 x 1920 frame)
  if (t < 44.9 || t > 60.5) return [0, 0];
  const env = Math.min(1, (t - 44.9) / 1.2) * (1 - smooth(59.2, 60.5, t));
  let a = env * (1.3 + 1.1 * smooth(50.5, 52, t));
  for (const tr of SHK_R) if (t > tr) a += 9 * Math.exp(-(t - tr) * 5.5);
  for (const tf of SHK_F) if (t > tf) a += 3.2 * Math.exp(-(t - tf) * 10);
  return [a * (Math.sin(t * 47) + .6 * Math.sin(t * 83 + 1)), a * (Math.sin(t * 53 + 2) + .6 * Math.sin(t * 71))];
};
function setCamera(keys, lt, smoothCam, nearO) {""" % (json.dumps(RINGS), json.dumps(FLS)))
head = rep(head, "camera.setViewOffset(W, H, c.dx, -c.dy, W, H);", "{ const sk = SHAKE(CURT); camera.setViewOffset(W, H, c.dx + sk[0], -c.dy + sk[1], W, H); }")
exec(open('/home/claude/g11/tools_ep69/cams69.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-6.2 the camp of Israel before the mountain; Moses leaves it | 6.2-13.8 Moses climbs to the ledge; the LORD calls to him: you saw what I did to Egypt | 13.8-22.0 the covenant offered: a treasured possession, a kingdom of priests, a holy nation; Moses comes down | 22.0-28.8 he tells the elders; all the people answer: we will do | 28.8-33.6 they wash their clothes | 33.6-41.8 Moses sets the limit around the mountain; the horn | 41.8-50.6 the third morning: thunder, lightning, a thick cloud, a very loud horn; the camp trembles | 50.6-60.6 smoke and fire on Sinai, the mountain shakes; Moses speaks and God answers in thunder\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [6.1, .45], [6.5, .55], [41.7, .55], [43.0, .62], [50.5, .62], [51.5, .7], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [6.1, .5], [6.5, .58], [41.7, .58], [43.0, .66], [60, .66]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['peak', 'camp', 'climb', 'ledge', 'hear', 'nation', 'elders', 'answer', 'wash', 'limits', 'horn', 'dawn', 'blast', 'tremble', 'smoke', 'answerth', 'end']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
REST2 = rep(REST2, "function renderShot(sh, t, cx) {\n", "function renderShot(sh, t, cx) {\n  CURT = t;\n")
# (lines, from, to); windows follow the word times of out_ep69 (forced alignment, vo/align/align_ep.py; c2 aligned with "rams") + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 19'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['ISRAEL CAMPED', 'BEFORE SINAI'], 2.95, 5.9),
 (['MOSES WENT UP', 'TO GOD'], 6.25, 8.0), (['YOU SAW WHAT', 'I DID TO EGYPT'], 9.3, 11.0), (['I CARRIED YOU', 'TO MYSELF'], 11.1, 13.2),
 (['OBEY ME', 'KEEP MY COVENANT'], 13.85, 16.0), (['MY TREASURED', 'POSSESSION'], 16.25, 18.1), (['A KINGDOM', 'OF PRIESTS'], 18.3, 19.7), (['A HOLY', 'NATION'], 19.85, 21.3),
 (['MOSES TOLD', 'THE ELDERS'], 22.05, 23.5), (['THE PEOPLE', 'ANSWERED'], 23.9, 25.2), (['EVERYTHING', 'THE LORD SAID'], 25.35, 27.0), (['WE WILL', 'DO IT'], 27.1, 28.6),
 (['WASH YOUR', 'CLOTHES'], 29.95, 31.15), (['BE READY FOR', 'THE THIRD DAY'], 31.2, 33.3),
 (['LIMITS AROUND', 'THE MOUNTAIN'], 33.9, 35.95), (['NO ONE', 'MAY TOUCH IT'], 36.15, 37.7), (['ONLY WHEN THE', "RAM'S HORN SOUNDS"], 37.8, 39.75), (['MAY THEY', 'GO UP'], 39.8, 41.5),
 (['THE THIRD', 'MORNING'], 41.85, 42.85), (['THUNDER'], 42.95, 43.7), (['LIGHTNING'], 43.8, 44.45), (['A THICK', 'CLOUD'], 44.5, 45.4), (['A VERY LOUD', 'HORN'], 45.5, 46.95), (['THE WHOLE CAMP', 'TREMBLED'], 47.1, 48.9),
 (['SMOKE COVERED', 'SINAI'], 50.65, 52.0), (['THE LORD CAME', 'DOWN IN FIRE'], 52.1, 54.0), (['THE MOUNTAIN', 'SHOOK'], 54.1, 55.45), (['MOSES', 'SPOKE'], 55.6, 56.75), (['GOD ANSWERED', 'IN THUNDER'], 56.9, 58.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['BEFORE ANY', 'COMMAND'], 61.85, 63.0), (['GOD REMINDED', 'ISRAEL'], 63.1, 64.65), (['WHAT HE', 'HAD DONE'], 64.75, 65.75), (['HE CARRIED THEM', 'TO HIMSELF'], 65.85, 67.7),
 (['THEIR YES', 'CAME AFTER', 'THE RESCUE'], 68.25, 70.3), (['OUR YES TO GOD', 'IS AN ANSWER'], 72.45, 74.5), (['TO WHAT HE HAS', 'ALREADY DONE'], 74.55, 76.2),
 (['REMEMBER WHAT', 'HE CARRIED YOU', 'THROUGH'], 78.45, 80.3), (['LET YOUR YES', 'BEGIN THERE'], 80.4, 82.5)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
for X in ([(x[0], x[1], x[2]) for x in STORY] + [(r[0], r[1], r[2]) for r in REFL]): pass
allw = sorted([(x[1], x[2]) for x in STORY]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), allw
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 69', .6, 2.8, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 19', 61.9, 73.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
open(SRC + 'main69.js', 'w').write(out)
print('main69.js', len(out), 'shots', NS)
