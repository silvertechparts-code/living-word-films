#!/usr/bin/env python3
# Derives g11/src/world93.js from world92.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-92) and replaces the objects and acts of the previous chapter with those of Leviticus 3 (3:1-17).
# Leviticus 3, the communion sacrifice: an animal from the herd, male or female, without blemish (3:1); the giver lays his hand on its head and slaughters it at the entrance of the tent of meeting; Aaron's sons the priests splash the blood against the altar on every side (3:2);
# the fat around the inner parts, the two kidneys with the fat on them and the long lobe of the liver are burned on the altar as an offering by fire to the LORD (3:3-5); the same law for a sheep or a lamb (3:6-11) and for a goat (3:12-16); all fat belongs to the LORD, a lasting law for every generation, wherever they live: no fat and no blood is eaten (3:16-17).
# Cinematic interpretation (Scripture gives none of the pictures): the calf, the lamb and the goat, the ropes, the bowls, the platter, the stains, the families and who stands where; the slaughter itself is not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep93')
import data93 as DD
from data93 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep93/'
s = open(S + 'world92.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world93.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-92)'] + L[k:])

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

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91 and 92 (the carried lines of world92.js), the rest is new (newobj_tail93.js)
D93 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W92 = open(S + 'world92.js').read().split('\n')
a0 = [n for n, x in enumerate(W92) if x.startswith('  const D92 = ')][0]
a1 = [n for n, x in enumerate(W92) if x.startswith('  // ---------------- Leviticus 2 (2:1-16): the grain offering')][0]
CARRY = W92[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 3 (3:1-17). The communion sacrifice: an animal from the herd, male or female, without blemish (3:1); the hand on its head; the blood splashed against the altar on every side (3:2); the fat and the kidneys burned on the altar as an offering by fire (3:3-5);',
        '  // the same law for a sheep or a lamb (3:6-11) and for a goat (3:12-16); all fat belongs to the LORD, a lasting law for every generation, wherever they live: no fat and no blood is eaten (3:16-17).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the animals, the ropes, the bowls, the platter, the stains, the families, and who stands where; the slaughter is not shown.',
        '  const D93 = __D93__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail93.js').read()
NEWOBJ = NEWOBJ.replace('__D93__', D93).replace('D92.', 'D93.')
assert 'D92' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D92' in l]
i = s.index("  // ---- Leviticus 2 (2:1-16). The grain offering"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 2 (2:1-16)\n", "  // ---- Leviticus 3 (3:1-17)\n")
s = rep(s, "    // ---- Leviticus 2\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 3\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo92(t);", "    exo93(t);")
s = rep(s, "    post92(t);   // (after the hiding of the figures that block the camera)", "    post93(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (4.0, 1.0, 10.6, 1.2), 'told': (3.9, .8, 10.4, 1.3), 'comm': (4.0, .9, 10.9, 1.2), 'herd': (2.2, .8, 12.0, 1.5), 'mf': (2.45, .8, 12.0, 1.5), 'blem': (2.9, .8, 11.7, 1.5), 'giver': (3.5, .8, 11.2, 1.5),
       'hand': (3.7, .8, 11.1, 1.5), 'slay': (3.9, .8, 11.2, 1.4), 'entr': (4.0, 1.0, 10.9, 1.3), 'sons': (4.0, 1.0, 11.0, 1.5), 'splash': (3.6, .8, 10.9, 1.5), 'every': (4.0, .9, 11.3, 1.4), 'fat': (3.4, .8, 10.9, 1.5),
       'kid': (3.4, .8, 10.9, 1.5), 'burn': (4.0, .8, 10.9, 1.2), 'byfire': (4.0, 1.0, 10.9, 1.0), 'law': (5.3, .8, 11.4, 1.5), 'lamb': (5.3, .8, 11.4, 1.5), 'lhand': (4.7, .8, 11.1, 1.5), 'lblood': (4.4, .8, 10.9, 1.5),
       'lfat': (4.0, .9, 10.9, 1.2), 'goat': (4.6, .8, 11.3, 1.5), 'rites': (4.6, .8, 11.2, 1.5), 'gfat': (4.0, 1.0, 10.9, 1.2), 'allfat': (4.0, 1.2, 11.3, 1.2), 'lasting': (3.1, .9, 12.3, 1.5), 'wherever': (4.0, 1.5, 12.0, 1.0),
       'nofat': (4.0, .9, 10.9, 1.3), 'noblood': (4.0, 1.1, 11.3, 1.2)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 2)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts93.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo92|post92|\bqBPp\b|\bqBdM\b|\bqBw\b|\bqMound\b|\bqOilF\b|\bqFrk\b|\bqFrD\b|\bqJug\b|\bqSv\b|\bqTk\b|\bqOvM\b|\bqGrM\b|\bqPnM\b|\bqMoM\b|\bqLf\b|\bqLev\b|\bqHny\b|\bqSa\b|\bqSheaf\b|\bqEaF\b|\bqEaR\b|\bqGS\b|\bqHoly\b|D92|\bGV\b|\bBK\b|\bMAN\b', l)]
assert not bad, bad[:6]
open(S + 'world93.js', 'w').write(s)
print('world93.js', len(s))
