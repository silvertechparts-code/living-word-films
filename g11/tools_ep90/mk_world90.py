#!/usr/bin/env python3
# Derives g11/src/world90.js from world89.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-89) and replaces the objects and acts of the previous chapter with those of Exodus 40 (verse numbers after the NRSV-CE; the film follows the chapter):
# on the first day of the first month the dwelling is set up as the LORD commanded (40:1-2): the ark with the veil before it (40:3), the table, the lampstand (40:4), the altar of incense (40:5), the altar of burnt offering and the basin with water (40:6-7);
# the anointing (40:9-11) and the washing, dressing and anointing of Aaron and his sons (40:12-15); Moses did just as the LORD had commanded (40:16): the tablets in the ark (40:20), the veil hung (40:21), the bread, the lamps, the incense (40:22-27);
# the cloud covers the tent and the glory of the LORD fills the dwelling (40:34), Moses cannot enter (40:35), the cloud lifts and Israel sets out (40:36-37), cloud by day and fire by night in the sight of all Israel (40:38).
# Cinematic interpretation (Scripture gives none of the pictures): the open-front dwelling of gold boards with a roof of dark cloth, the oil, the garments, the form of the cloud, of the glory and of the pillar of fire; the helpers are unnamed; only Moses, Aaron and his sons are named by the chapter. No face is given to God.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep90')
import data90 as DD
from data90 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep90/'
s = open(S + 'world89.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world90.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-89)'] + L[k:])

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

# ---- the objects of the episode (instead of those of Ep89): cut the old block first (it starts with the comment line of Ep89), then rename the section comment
D90 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
NEWOBJ = open(T + 'newobj90.js').read().replace('__D90__', D90)
i = s.index("  // ---- Exodus 39 (39:1-43). The skilled workers made"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Exodus 39 (39:1-43)\n", "  // ---- Exodus 40 (40:1-38)\n")
s = rep(s, "    // ---- Exodus 39\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 40\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo89(t);", "    exo90(t);")
s = rep(s, "    post89(t);   // (after the hiding of the figures that block the camera)", "    post90(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera (inside the dwelling for the close-ups of its furnishings)
IN = lambda x, z, k=.8: (x, .5, z, k)
YD = lambda x, z, k=1.5: (x, .9, z, k)
LFP = {'hook': (4.0, 1.0, 10.6, 1.2), 'day1': (4.1, 1.0, 10.5, 1.4), 'setup': (4.0, 1.2, 10.6, 1.5), 'ark': IN(4.0, 8.8), 'veil': IN(4.0, 8.9), 'table': IN(3.9, 9.3), 'lamp': IN(4.1, 9.3), 'altar': YD(4.0, 10.8), 'basin': YD(4.0, 10.4), 'anoint': YD(4.1, 10.6),
       'wash': YD(4.0, 10.4), 'dress': YD(3.7, 10.3), 'priests': (4.3, 1.0, 11.2, 1.5), 'obey': (4.0, 1.0, 10.9, 1.5), 'tablets': IN(3.9, 9.0), 'hung': IN(4.0, 9.0), 'bread': IN(3.8, 9.4), 'lamps': IN(4.2, 9.4, .7), 'incense': IN(4.0, 9.2, .7),
       'finished': (4.0, 1.3, 10.8, 1.5), 'covers': (4.0, 1.4, 11.0, 1.4), 'glory': (4.0, 1.3, 10.6, 1.0), 'filled': (4.0, .9, 10.0, .8), 'cannot': (4.3, .9, 10.4, 1.2), 'rested': (4.0, 1.3, 11.0, 1.2), 'lifts': (4.0, 1.3, 11.0, 1.3),
       'setsout': (5.5, 1.2, 12.0, 1.5), 'daycloud': (4.5, 1.4, 11.3, 1.4), 'nightfire': (4.0, 1.0, 11.2, .9), 'sight': (4.0, 1.2, 11.4, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Exodus 39)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts90.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'\be9[A-Za-z]|exo89|post89|Exodus 39', l)]
assert not bad, bad[:5]
open(S + 'world90.js', 'w').write(s)
print('world90.js', len(s))
