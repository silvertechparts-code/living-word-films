#!/usr/bin/env python3
# Builds g11/src/main54.js from main53.js (shared page machinery copied) plus the Ep54 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main53.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 53 - Exodus 3.', 'Episode 54 - Exodus 4.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s53.js'" % m, "'./%s54.js'" % m)
exec(open('/home/claude/g11/tools_ep54/cams54.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 7.9, b1 14.5, b2 20.0, c1 28.2, c2 36.0, d1 43.4, d2 49.8, h1 61.8\n"
 "// phases of the world: 0-7.9 the staff and the snake | 7.9-14.5 the tail, the white hand | 14.5-20 the Nile water and the blood | 20-31.1 slow of speech, the LORD answers, send someone else | 31.1-36 the LORD's anger, Aaron is coming | 36-43.4 Moses sets out, Pharaoh's hard heart | 43.4-49.5 Israel my firstborn | 49.5-60.6 Aaron meets Moses, the signs, the people believe\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['believe', 'staff', 'snake', 'tail', 'hand', 'water', 'blood', 'slow', 'whogives', 'someone', 'anger', 'aaron', 'setout', 'harden', 'firstborn', 'child', 'kiss', 'signs', 'believed']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2 or None, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep53 + PLACE53)
STORY = [
 ('WHAT IF THEY', 'DO NOT BELIEVE?', 1.7, 3.3, 'EXODUS 4:1', 96),
 ('THROW DOWN', 'YOUR STAFF', 4.5, 5.65, 'EXODUS 4:3', 108), ('IT BECAME', 'A SNAKE', 5.8, 7.7, 'EXODUS 4:3', 112),
 ('TAKE IT BY', 'THE TAIL', 8.1, 10.2, 'EXODUS 4:4', 112), ('HIS HAND', 'WHITE AS SNOW', 10.9, 13.0, 'EXODUS 4:6', 104), ('HEALED', None, 13.2, 14.3, 'EXODUS 4:7', 128),
 ('A THIRD SIGN', None, 14.6, 15.8, 'EXODUS 4:9', 112), ('NILE WATER', 'ON DRY GROUND', 15.95, 17.8, 'EXODUS 4:9', 100), ('TURN TO', 'BLOOD', 18.0, 19.8, 'EXODUS 4:9', 120),
 ('SLOW OF', 'SPEECH', 20.7, 22.2, 'EXODUS 4:10', 118), ('WHO GIVES', 'SPEECH?', 22.45, 24.2, 'EXODUS 4:11', 112), ('IS IT NOT I?', None, 24.4, 25.4, 'EXODUS 4:11', 112), ('I WILL', 'TEACH YOU', 25.5, 27.2, 'EXODUS 4:12', 112),
 ('SEND SOMEONE', 'ELSE', 29.3, 30.9, 'EXODUS 4:13', 108), ('THE LORD', 'GREW ANGRY', 31.2, 32.55, 'EXODUS 4:14', 112), ('YOUR BROTHER', 'AARON', 32.7, 34.8, 'EXODUS 4:14', 108),
 ('MOSES SET OUT', 'FOR EGYPT', 36.2, 38.9, 'EXODUS 4:20', 104), ('I WILL HARDEN', "PHARAOH'S HEART", 40.5, 42.2, 'EXODUS 4:21', 92),
 ('ISRAEL IS MY', 'FIRSTBORN SON', 44.2, 46.2, 'EXODUS 4:22', 96), ('LET HIM GO', None, 46.5, 48.3, 'EXODUS 4:23', 124),
 ('AARON MET', 'MOSES', 49.9, 51.7, 'EXODUS 4:27', 112), ('AND KISSED HIM', None, 51.8, 53.2, 'EXODUS 4:27', 100), ('AARON REPEATED', "THE LORD'S WORDS", 53.4, 55.4, 'EXODUS 4:30', 92),
 ('THE SIGNS', None, 55.6, 56.6, 'EXODUS 4:30', 124), ('THE PEOPLE', 'BELIEVED', 56.9, 59.8, 'EXODUS 4:31', 120)]
REFL = [(['MOSES GAVE GOD', 'EVERY REASON'], 61.9, 63.1, 96), (['TO CHOOSE', 'SOMEONE ELSE'], 63.3, 65.3, 104),
 (['GOD KEPT', 'THE CALL'], 66.0, 67.3, 112), (['AND GAVE MOSES', 'HIS BROTHER'], 67.5, 69.6, 96),
 (['WE SAY: SEND', 'SOMEONE ELSE'], 71.3, 73.9, 100), (['SPEAKING UP', 'APOLOGIZING', 'BEGINNING'], 74.2, 76.4, 88),
 (['SAY YES TO', 'ONE SMALL STEP'], 79.1, 81.3, 100), (['LET SOMEONE', 'WALK BESIDE YOU'], 81.8, 84.4, 96)]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T([x[0], x[1]] if x[1] else [x[0]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 54', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 4:10–16', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main54.js', 'w').write(out)
print('main54.js', len(out))
