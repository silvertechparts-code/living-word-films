#!/usr/bin/env python3
# Derives g11/src/world91.js from world90.js (the terrain, the camp, the sky, the people, the animals and the helpers are those of Episodes 60-90) and replaces the objects and acts of the previous chapter with those of Leviticus 1 (verse numbers after the NRSV-CE; the film follows the chapter):
# the LORD called Moses and spoke to him from the tent of meeting (1:1) and told him to speak to the Israelites (1:2); the burnt offering from the herd: a male without blemish, brought to the entrance of the tent of meeting, accepted (1:3), the hand laid on its head (1:4), the animal slain and the priests, Aaron's sons, present the blood and put fire and wood on the altar (1:5-9);
# from the flock: a male without blemish (1:10-13); from the birds: a turtledove or a young pigeon (1:14-17); the priest turns all of it into smoke on the altar, a pleasing aroma to the LORD (1:9, 1:13, 1:17).
# Cinematic interpretation (Scripture gives none of the pictures): the dwelling finished with the cloud at rest on it (Exodus 40), the altar and its fire, the bringers, the rope, the bowl, the torch, the animals; the killing and the flaying are not shown; the helpers and the bringers are unnamed; only Moses and the priests, Aaron's sons, are named by the chapter. No face is given to God.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep91')
import data91 as DD
from data91 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep91/'
T0 = '/home/claude/g11/tools_ep90/'
s = open(S + 'world90.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world91.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-90)'] + L[k:])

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

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episode 90 (lines 7-23, 31-53, 54-65, 66-85, 86-95, 114-121 of newobj90.js); the new objects of the altar fire, the smoke, the birds and the finished dwelling follow
D91 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
no = open(T0 + 'newobj90.js').read().split('\n')
def LN(a, b): return no[a - 1:b]
HEAD = ['  // ---- Leviticus 1 (1:1-17). The LORD called Moses and spoke to him from the tent of meeting (1:1) and told him to speak to the Israelites (1:2): the burnt offering from the herd, a male without blemish brought to the entrance of the tent of meeting (1:3), the hand on its head, accepted as atonement (1:4),',
        "  // the priests, Aaron's sons, present the blood, put fire on the altar and lay the wood (1:5-9); from the flock (1:10-13); from the birds, a turtledove or a young pigeon (1:14-17); the priest burns all of it on the altar, a pleasing aroma to the LORD (1:9, 1:13, 1:17).",
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the smoke, the bringers and the animals, the rope, the bowl and the torch; the killing is not shown.',
        '  const D91 = __D91__;']
NEWOBJ = '\n'.join(HEAD + LN(7, 23) + LN(31, 53) + LN(54, 65) + LN(66, 85) + LN(86, 95) + LN(114, 121)) + '\n' + open(T + 'newobj_tail91.js').read()
NEWOBJ = NEWOBJ.replace('__D91__', D91).replace('D90.', 'D91.')
assert 'D90' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D90' in l]
i = s.index("  // ---- Exodus 40 (40:1-38). On the first day of the first month"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Exodus 40 (40:1-38)\n", "  // ---- Leviticus 1 (1:1-17)\n")
s = rep(s, "    // ---- Exodus 40\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 1\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo90(t);", "    exo91(t);")
s = rep(s, "    post90(t);   // (after the hiding of the figures that block the camera)", "    post91(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (4.0, 1.0, 10.6, 1.2), 'called': (3.9, .8, 10.4, 1.3), 'tent': (4.0, 1.2, 10.6, 1.4), 'tell': (4.0, 1.0, 12.0, 1.5), 'brings': (2.6, .9, 12.3, 1.5), 'herd': (2.2, .8, 12.0, 1.3), 'flock': (6.7, .8, 12.0, 1.3),
       'led': (3.0, .9, 11.6, 1.5), 'male': (3.2, .8, 11.4, 1.4), 'entrance': (3.6, .9, 11.0, 1.5), 'accepted': (3.78, .8, 10.9, 1.5), 'lays': (3.7, .8, 10.9, 1.5), 'acc': (3.78, .8, 10.9, 1.5), 'atone': (3.65, .9, 11.0, 1.5),
       'slain': (3.9, .9, 11.2, 1.4), 'sons': (4.0, 1.0, 11.0, 1.5), 'rites': (3.55, .8, 10.9, 1.5), 'bloodwood': (4.0, .9, 10.9, 1.2), 'fire': (4.0, .8, 10.8, .8), 'ram': (5.3, .9, 11.4, 1.5), 'blemish': (4.8, .8, 11.0, 1.4),
       'doves': (5.3, .8, 11.4, 1.5), 'pigeon': (3.3, .8, 11.5, 1.5), 'burned': (4.0, 1.0, 11.0, .9), 'aroma': (4.0, 1.3, 11.6, 1.2), 'gifts': (3.9, 1.0, 12.6, 1.5), 'people': (3.9, .9, 12.8, 1.5), 'every': (3.6, .8, 12.8, 1.5),
       'lord': (4.0, 1.3, 11.8, 1.2)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Exodus 40)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts91.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'\be9[A-Za-z]|exo90|post90|qDress|qHd\b|qPriShow|\bAAR\b|qJar|qStr\b|qFk\b|qOil|qFr[A-Z]?\b|qMk\b|qOut\b|qOilPath', l)]
assert not bad, bad[:6]
open(S + 'world91.js', 'w').write(s)
print('world91.js', len(s))
