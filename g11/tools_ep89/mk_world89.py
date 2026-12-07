#!/usr/bin/env python3
# Derives g11/src/world89.js from world88.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-88) and replaces the Exodus 38 objects and acts with the Exodus 39 ones (verse numbers after the NRSV-CE; the film follows the chapter):
# the skilled workers make the sacred garments for Aaron as the LORD had commanded Moses (39:1): the ephod of gold, blue, purple and scarlet yarn and fine linen, with two onyx stones engraved with the names of the sons of Israel (39:2-7);
# the breastpiece with twelve stones in four rows, each engraved with a name (39:8-21); the robe of violet with pomegranates and golden bells at its hem (39:22-26); the tunics, the turbans and the sashes (39:27-29); the plate of pure gold engraved Sacred to the LORD (39:30-31);
# the work on the tent of meeting is finished, the Israelites did it as the LORD had commanded Moses (39:32); they bring the tent, the ark, the table, the lampstand, the altars, the basin and the garments to Moses (39:33-41); Moses inspects the work and blesses them (39:42-43).
# Cinematic interpretation (Scripture gives none of the pictures): the loom, the stand and the bench, the workers' hands, the row of the finished work, the light at the blessing; the workers are unnamed; only Moses and Aaron are named by the chapter. No face is given to God.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep89')
import data89 as DD
from data89 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep89/'
s = open(S + 'world88.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world89.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-88)'] + L[k:])

# ---- the water jars of the camp: the four on the south side (z > 10) are left out, they stand in front of the lens in the close shots of the work and the display (the two in the north stay)
s = rep(s, "[[1.4, 8.1, 1], [1.7, 10.1, .9], [6.5, 10.2, 1], [6.9, 8.2, .9], [2.7, 10.6, 1], [5.4, 10.8, .9]]", "[[1.4, 8.1, 1], [6.9, 8.2, .9]]")

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'FIRE': ['#4a2c3c', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#10183a', '#3c4a80']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for kk in (cloud_k, cem_k, light_k, bg_k): kk.sort(key=lambda x: x[0]); assert all(kk[q][0] < kk[q + 1][0] for q in range(len(kk) - 1)), [x[0] for x in kk]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[90, '#4a3a5a']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[90, '#2a2238']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]
i = s.index("  const light = [Dk(0.0"); j = s.index("  // the leftovers of an earlier stage")
s = s[:i] + ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...DUSK)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#2e3a68', '#d88a60']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n") + s[j:]
s = rep(s, "  // ---- Exodus 38 (38:1-31)", "  // ---- Exodus 39 (39:1-43)")
s = rep(s, "    // ---- Exodus 38\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 39\n    thr.visible = false; exoProps(t);")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera (south of the workplace)
LOOM, STD, BCH, TNT, ROW = (3.4, 1.2, 10.4, 1.5), (4.2, 1.3, 10.4, 1.5), (4.6, 1.3, 10.4, 1.5), (2.9, 1.5, 10.8, 1.4), (4.15, 1.4, 11.2, 1.5)
LFP = {'beat': LOOM, 'aaron': (4.6, 1.3, 10.9, 1.5), 'moses': (5.2, 1.3, 10.8, 1.5), 'ephod': STD, 'gold': STD, 'yarns': STD, 'linen': STD, 'shoulders': STD, 'engraved': STD, 'breast': BCH, 'rows': BCH, 'name': BCH,
       'robe': STD, 'hemwork': STD, 'hem': STD, 'tunics': STD, 'turbans': BCH, 'sashes': BCH, 'plate': BCH, 'sacred': BCH, 'finished': TNT, 'people': (4.0, 1.6, 11.0, 1.4), 'brought': ROW, 'tent': ROW, 'ark': ROW, 'table': ROW,
       'lamp': ROW, 'altars': ROW, 'basin': ROW, 'garments': ROW, 'inspect': (4.15, 1.6, 11.3, 1.5), 'done': (4.15, 1.6, 11.3, 1.5), 'blessed': (4.15, 1.8, 11.3, 1.6)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the objects of the episode (instead of those of Ep88)
D89 = json.dumps({k: getattr(DD, k) for k in ['ST', 'ROWX', 'ROWZ', 'T']})
NEWOBJ = open(T + 'newobj89.js').read().replace('__D89__', D89)
i = s.index("  const D88 = "); j = s.index("  const exoProps = t => {\n")
# (the Ep88 objects end with exo88's closing line; the comment lines that open the block are above D88)
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "    exo88(t);", "    exo89(t);")
s = rep(s, "    post88(t);   // (after the hiding of the figures that block the camera)", "    post89(t);   // (after the hiding of the figures that block the camera)")

# ---- the acts
i = s.index("  // ================================ the acts (Exodus 38)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts89.js').read() + "\n" + s[j:]
open(S + 'world89.js', 'w').write(s)
print('world89.js', len(s))
