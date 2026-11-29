#!/usr/bin/env python3
# Builds g11/src/main51.js from main50.js (shared page machinery copied) plus the Ep51 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main50.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 50 - Genesis 50.', 'Episode 51 - Exodus 1.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s50.js'" % m, "'./%s51.js'" % m)
exec(open('/home/claude/g11/tools_ep51/cams51.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 9.0, b1 16.0, b2 22.6, c1 29.7, c2 37.0, d1 43.5, d2 50.2, h1 61.8\n"
 "// phases of the world: 0-8.6 the coffin, the camp that fills | 8.6-15.8 the new king | 15.8-29.5 the brick yard and the camp that grows | 29.5-43.4 the midwives: ordered, feared God, the lamp-lit room | 43.4-50.5 the king asks why | 50.5-60.4 the families, the decree, the empty Nile\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['chest', 'camp', 'king', 'more', 'bricks', 'cities', 'many', 'bitter', 'ordered', 'kill', 'feared', 'live', 'why', 'strong', 'families', 'decree', 'nile']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2, from, to, Scripture reference, size); windows follow the real clip phrases
STORY = [
 ('THAT GENERATION', 'DIED', 1.0, 3.4, 'EXODUS 1:6', 84), ('THE ISRAELITES', 'MULTIPLIED', 4.2, 6.6, 'EXODUS 1:7', 96), ('THE LAND WAS', 'FILLED', 6.8, 8.5, 'EXODUS 1:7', 108),
 ('A NEW KING', 'AROSE', 9.2, 11.0, 'EXODUS 1:8', 112), ('KNEW NOTHING', 'OF JOSEPH', 11.1, 12.7, 'EXODUS 1:8', 100), ('MORE NUMEROUS', 'THAN WE ARE', 12.9, 15.5, 'EXODUS 1:9', 96),
 ('FORCED INTO', 'HARD LABOR', 16.2, 18.8, 'EXODUS 1:11', 104), ('PITHOM AND', 'RAAMSES', 19.3, 22.2, 'EXODUS 1:11', 108),
 ('THE MORE', 'OPPRESSED', 22.9, 24.5, 'EXODUS 1:12', 108), ('THE MORE', 'THEY GREW', 24.6, 26.4, 'EXODUS 1:12', 108), ('THEIR LIVES', 'MADE BITTER', 26.8, 29.3, 'EXODUS 1:14', 104),
 ('SHIPHRAH', 'AND PUAH', 30.3, 33.2, 'EXODUS 1:15', 112), ('KILL THE BOYS', 'AT BIRTH', 33.8, 35.3, 'EXODUS 1:16', 100), ('LET THE GIRLS', 'LIVE', 35.4, 36.7, 'EXODUS 1:16', 100),
 ('THE MIDWIVES', 'FEARED GOD', 37.2, 39.3, 'EXODUS 1:17', 100), ('THEY DID NOT', 'OBEY THE KING', 39.5, 41.4, 'EXODUS 1:17', 96), ('THEY LET THE', 'BOYS LIVE', 41.5, 43.3, 'EXODUS 1:17', 104),
 ('THE KING', 'ASKED WHY', 43.7, 45.3, 'EXODUS 1:18', 108), ('HEBREW WOMEN', 'ARE STRONG', 45.6, 47.9, 'EXODUS 1:19', 100), ('BORN BEFORE', 'THE MIDWIFE', 48.0, 50.2, 'EXODUS 1:19', 100),
 ('GOD TREATED', 'THEM WELL', 50.7, 52.5, 'EXODUS 1:20', 104), ('GOD GAVE THEM', 'FAMILIES', 52.6, 54.1, 'EXODUS 1:21', 100),
 ('PHARAOH', 'ORDERED', 54.5, 56.1, 'EXODUS 1:22', 112), ('EVERY BOY', 'INTO THE NILE', 56.2, 60.0, 'EXODUS 1:22', 100)]
REFL = [(['TWO WOMEN', 'SAID NO'], 61.9, 64.3, 108), (['THEY DID NOT', 'FIGHT'], 66.9, 68.7, 104), (['THEY REFUSED', 'TO DO WRONG'], 68.8, 71.2, 100),
 (['PRESSED TO GO', 'ALONG WITH WRONG'], 72.8, 75.4, 84), (['AT WORK, AT SCHOOL', 'OR ONLINE'], 75.5, 78.4, 80), (['QUIETLY CHOOSE', 'WHAT IS RIGHT'], 79.1, 84.4, 100)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 51', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 1:17', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main51.js', 'w').write(out)
print('main51.js', len(out))
