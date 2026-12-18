#!/usr/bin/env python3
# Derives g11/src/world97.js from world96.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-96) and replaces the objects and acts of the previous chapter with those of Leviticus 7.
# Leviticus 7 (NRSV-CE 7:1-38): the law of the guilt offering is most holy and the priests eat it in a holy place (7:1-6); the communion sacrifice, for a thanksgiving the giver brings loaves and flat cakes mixed with oil (7:11-12); the meat of the thanksgiving offering is eaten on the day it is offered, none left until morning (7:15);
# a vow offering or a freewill offering may be eaten that day and what is left over the next day (7:16), but what is left on the third day must be burned (7:17-18); the fat and the blood are forbidden (7:22-27); the breast and the right thigh of the communion sacrifices are the priests' lasting due from the Israelites (7:28-36); these are the laws the LORD gave Moses on Mount Sinai (7:37-38).
# Cinematic interpretation (Scripture gives none of the pictures): the two families, the cloths, the loaves, the flat cakes, the oil, the platters and the pieces of meat, the covered platter, the fire at the clean place, the people who bring their offerings and who stands where; the slaughter and the blood are not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep97')
import data97 as DD
from data97 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep97/'
s = open(S + 'world96.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world97.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-96)'] + L[k:])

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

# ---- the night walk home: stars and the moon (the moon height per shot is in MOOND)
s = rep(s, "  const nightF = t => ON(t, 28.4, 29.9, 35.4, 36.4);", "  const nightF = t => ON(t, 22.6, 22.95, 24.5, 24.9);")
s = rep(s, "  const MOOND = { dusk: 17, night: 13, burnt: 24, fire: 22 };", "  const MOOND = { morning: 14 };")

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-96 (the carried lines of world96.js), the rest is new (newobj_tail97.js)
D97 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W96 = open(S + 'world96.js').read().split('\n')
a0 = [n for n, x in enumerate(W96) if x.startswith('  const D96 = ')][0]
a1 = [n for n, x in enumerate(W96) if x.startswith('  // ---------------- Leviticus 6 (6:1-16')][0]
CARRY = W96[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 7 (NRSV-CE 7:1-38). The law of the guilt offering is most holy and the priests eat it in a holy place (7:1-6); the communion sacrifice, for a thanksgiving the giver brings loaves and flat cakes mixed with oil (7:11-12); the meat of the thanksgiving offering is eaten on the day it is offered, none left until morning (7:15);',
        '  // a vow offering or a freewill offering may be eaten that day and what is left over the next day (7:16), but what is left on the third day must be burned (7:17-18); the fat and the blood are forbidden (7:22-27); the breast and the right thigh of the communion sacrifices are the priests\' lasting due from the Israelites (7:28-36); these are the laws the LORD gave Moses on Mount Sinai (7:37-38).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the two families, the cloths, the loaves, the flat cakes, the oil, the platters, the pieces of meat, the fire at the clean place, the yard, and who stands where; the slaughter and the blood are not shown.',
        '  const D97 = __D97__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail97.js').read()
NEWOBJ = NEWOBJ.replace('__D97__', D97).replace('D96.', 'D97.')
assert 'D96' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D96' in l]
i = s.index("  // ---- Leviticus 6 (NRSV-CE 6:1-7, 6:8-23)"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 6 (6:1-23)\n", "  // ---- Leviticus 7 (7:1-38)\n")
s = rep(s, "    // ---- Leviticus 6\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 7\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo96(t);", "    exo97(t);")
s = rep(s, "    post96(t);   // (after the hiding of the figures that block the camera)", "    post97(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (3.8, .8, 12.4, 1.3), 'told': (3.85, .8, 10.3, 1.3), 'law': (4.0, .9, 11.4, 1.4), 'holy': (4.0, 1.2, 11.0, 1.0), 'priests': (4.0, .8, 11.0, 1.4), 'place': (4.0, 1.0, 10.7, 1.2),
       'communion': (3.6, .9, 13.0, 1.4), 'thanks': (3.2, .8, 12.6, 1.5), 'loaves': (3.2, .8, 12.6, 1.5), 'cakes': (3.45, .8, 12.4, 1.2), 'oil': (3.5, .8, 12.4, 1.2), 'meat': (3.35, .8, 12.6, 1.5),
       'eaten': (3.35, .8, 12.6, 1.5), 'day': (3.6, 1.0, 12.3, 1.2), 'none': (3.35, .8, 12.4, 1.1), 'morning': (2.0, .9, 12.9, .9), 'vow': (4.3, .8, 11.8, 1.5), 'freewill': (1.0, .8, 12.6, 1.5),
       'thatday': (1.2, .8, 12.7, 1.4), 'leftover': (1.2, .8, 12.5, 1.1), 'nextday': (1.2, .8, 12.6, 1.2), 'third': (1.2, .8, 12.5, 1.2), 'burned': (.1, .8, 11.9, 1.3), 'noteaten': (-.7, .8, 11.7, 1.2),
       'forbids': (4.1, .8, 11.5, 1.4), 'fat': (4.0, .8, 11.4, 1.2), 'neither': (3.35, .8, 12.4, 1.5), 'receive': (3.95, .8, 11.8, 1.5), 'breastthigh': (4.0, .8, 11.6, 1.4), 'sacrifices': (4.0, .9, 11.4, 1.4),
       'due': (3.6, .9, 12.0, 1.4), 'israelites': (3.6, 1.2, 12.6, 1.3), 'laws': (3.85, .8, 10.5, 1.3), 'gave': (3.85, .8, 10.4, 1.3), 'sinai': (5.0, 1.5, 10.5, 1.0), 'commanded': (3.8, 1.0, 12.5, 1.3),
       'offerings': (4.0, .9, 11.9, 1.5), 'reach': (4.0, 1.5, 12.0, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 6)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts97.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo96|post96|D96|Leviticus 6|z6[A-Z]', l)]
assert not bad, bad[:6]
open(S + 'world97.js', 'w').write(s)
print('world97.js', len(s))
