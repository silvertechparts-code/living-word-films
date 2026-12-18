#!/usr/bin/env python3
# Derives g11/src/world94.js from world93.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-93) and replaces the objects and acts of the previous chapter with those of Leviticus 4 (4:1-35).
# Leviticus 4, the sin offering for a sin committed unintentionally: the anointed priest brings a young bull without blemish, lays his hand on its head, and its blood is brought before the LORD (4:3-7); all its fat is burned on the altar (4:8-10); the whole community, the elders lay their hands on a young bull and the same rite is done (4:13-21);
# a ruler brings a male goat without blemish (4:22-23); an ordinary person brings a female goat or a lamb without blemish and lays a hand on its head (4:27-28, 4:32-33); for the community, the ruler and the ordinary person the priest makes atonement and they are forgiven (4:20, 4:26, 4:31, 4:35).
# Cinematic interpretation (Scripture gives none of the pictures): the young bulls, the goat and the lamb, the ropes, the bowl, the platter, the yard and who stands where; the slaughter itself is not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep94')
import data94 as DD
from data94 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep94/'
s = open(S + 'world93.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world94.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-93)'] + L[k:])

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

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-93 (the carried lines of world93.js), the rest is new (newobj_tail94.js)
D94 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W93 = open(S + 'world93.js').read().split('\n')
a0 = [n for n, x in enumerate(W93) if x.startswith('  const D93 = ')][0]
a1 = [n for n, x in enumerate(W93) if x.startswith('  // ---------------- Leviticus 3 (3:1-17): the communion sacrifice')][0]
CARRY = W93[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 4 (4:1-35). The sin offering for a sin committed unintentionally (4:2): the anointed priest, a young bull without blemish, the hand on its head, the blood before the LORD, the fat burned (4:3-12); the whole community, the elders and a young bull (4:13-21);',
        '  // a ruler, a male goat (4:22-26); an ordinary person, a female goat or a lamb (4:27-35); the priest makes atonement and they are forgiven (4:20, 4:26, 4:31, 4:35).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the animals, the ropes, the bowl, the platter, the yard, and who stands where; the slaughter is not shown.',
        '  const D94 = __D94__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail94.js').read()
NEWOBJ = NEWOBJ.replace('__D94__', D94).replace('D93.', 'D94.')
assert 'D93' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D93' in l]
i = s.index("  // ---- Leviticus 3 (3:1-17). The communion sacrifice"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 3 (3:1-17)\n", "  // ---- Leviticus 4 (4:1-35)\n")
s = rep(s, "    // ---- Leviticus 3\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 4\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo93(t);", "    exo94(t);")
s = rep(s, "    post93(t);   // (after the hiding of the figures that block the camera)", "    post94(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (4.0, 1.0, 12.0, 1.2), 'told': (3.9, .8, 10.4, 1.3), 'anyone': (4.0, .9, 12.2, 1.4), 'forbids': (4.0, 1.0, 10.9, 1.2), 'right': (4.0, 1.0, 10.9, 1.0), 'anointed': (4.0, .9, 10.4, 1.4), 'brings': (2.9, .8, 11.7, 1.5),
       'sinoff': (3.2, .8, 11.2, 1.5), 'hand': (3.6, .8, 11.1, 1.5), 'blood': (3.8, .8, 10.4, 1.4), 'before': (4.0, .9, 10.3, 1.4), 'fat': (3.4, .8, 10.9, 1.5), 'burn': (4.0, .8, 10.9, 1.2), 'comm': (4.0, .9, 12.6, 1.5),
       'unk': (3.8, .9, 12.6, 1.5), 'elders': (3.0, .8, 11.6, 1.5), 'lay': (3.3, .8, 11.3, 1.5), 'rite': (4.0, .8, 10.9, 1.2), 'ruler': (5.9, .8, 12.0, 1.5), 'goat': (5.3, .8, 11.4, 1.5), 'ord': (4.0, .9, 12.2, 1.5),
       'brings2': (4.5, .8, 11.5, 1.5), 'lamb': (4.7, .8, 11.1, 1.5), 'chand': (4.7, .8, 11.0, 1.5), 'comm2': (4.2, .9, 12.5, 1.4), 'alike': (4.6, .8, 11.3, 1.4), 'priest': (4.5, .8, 11.0, 1.5), 'forgiven': (4.7, .8, 11.0, 1.5),
       'anp': (4.0, .9, 10.2, 1.3), 'hum': (4.7, .8, 11.0, 1.4), 'none': (4.0, 1.2, 12.0, 1.3), 'reach': (4.0, 1.5, 12.0, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 3)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts94.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo93|post93|D93|Leviticus 3', l)]
assert not bad, bad[:6]
open(S + 'world94.js', 'w').write(s)
print('world94.js', len(s))
