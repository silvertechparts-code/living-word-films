#!/usr/bin/env python3
# Derives g11/src/world108.js from world107.js (the terrain, the camp, the sky, the people, the dwelling, the walled town and the helpers are those of Episodes 60-107) and replaces the objects and the acts of Leviticus 17 with those of Leviticus 18.
# Leviticus 18 (NRSV-CE 18:1-30): the LORD tells Moses to speak to the Israelites: I am the LORD your God; do not live as they do in Egypt or in Canaan (18:1-3); keep my statutes: the one who keeps them shall live by them (18:4-5); no one is to have sexual relations with a close relative (18:6-18); nor with a neighbour's wife (18:20);
# no child is to be given to Molech (18:21); the other sexual wrongs (18:22-23) are told in one line only; such practices defile a person and the land, the nations before them defiled themselves and the land cast out its inhabitants (18:24-28); keep my laws (18:26-30).
# Cinematic interpretation (Scripture gives none of the pictures): the family at its lamp under an awning, the neighbours and the father at the front of his home are a picture; nothing of the wrongs themselves is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep108')
import data108 as DD
from data108 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep108/'
s = open(S + 'world107.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world108.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling, the walled town and the helpers are those of Episodes 60-107)'] + L[k:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'LOCU': '#e4d6a0', 'SUNSET': '#f0b894', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'LOCU': '#7a6c44', 'SUNSET': '#6a4a3a', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'LOCU': ['#7a9cb0', '#f2e0a0'], 'SUNSET': ['#5a62a0', '#f6a878'], 'FIRE': ['#4a2c3c', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#1a2248', '#6a5a80']}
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
assert "const nightF = t => ON(t, 200, 201, 202, 203);" in s and "const MOOND = {};" in s

# ---- the carried header (two comment lines)
h0 = s.index("  // ---- Leviticus 17 (NRSV-CE 17:1-16). The LORD speaks of the blood"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 18 (NRSV-CE 18:1-30). The LORD speaks of the ways of Egypt and of Canaan and of the boundaries around the family; the finished dwelling with the cloud at rest on it and the altar are those of the earlier chapters;\n  // the awning homes of the family and of the neighbours, the lamps, the baby and the lights of the walled town are new. Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs is shown.\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 17 (17:1-16)\n  const HIDEQ", "  // ---- Leviticus 18 (18:1-30)\n  const HIDEQ")
hq = json.load(open(T + 'hideq108.json')) if os.path.exists(T + 'hideq108.json') else ['none']
s = rep(s, "  const HIDEQ = ['goat', 'ox', 'lamb', 'eats'];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))
# the walled town is seen when the LORD speaks of Canaan and of the nations who lived there
s = rep(s, "  const TOWNSID = [];                                                              // (the walled town is not in this episode)", "  const TOWNSID = ['canaan', 'nations', 'defiled', 'castout', 'inhab'];                 // (the walled town: Canaan, where the nations lived before them)")

# ---- the objects of Leviticus 17 are replaced by those of Leviticus 18 (newobj108.js)
i = s.index("  // ---------------- Leviticus 17 (NRSV-CE 17:1-16)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj108.js').read() + "\n" + s[j:]
# the walled town stood on Mount Sinai itself in this terrain (the old Ex 11 place was on a river bank): it is moved to the flat plain north-west of the camp, away from the mountain and its cloud
s = rep(s, "export const CITY = [8.3, .2], CHD = 2.6, CHW = 3.0,", "export const CITY = [-8.2, -.2], CHD = 2.6, CHW = 3.0,")
s = rep(s, "  const exo107 = t => {", "  const exo108 = t => {")
s = rep(s, "    // ---- the glow of the ark and the small fire of the lone man of Leviticus 17\n    JARP.visible = false; crit107(t);", "    // ---- the glow of the ark, the lamps of the homes and the lights of the walled town of Leviticus 18\n    JARP.visible = false; crit108(t);")
s = rep(s, "    // ---- Leviticus 17\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 18\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo107(t);", "    exo108(t);")
s = rep(s, "    post107(t);   // (after the hiding of the figures that block the camera)", "    post108(t);   // (after the hiding of the figures that block the camera)")
# the houses of Goshen (Egypt, where they lived) are seen in one shot; the markers of the door posts are not shown
s = rep(s, "    HOUSES.forEach(h => { h.grp.visible = false; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = false; });",
        "    HOUSES.forEach((h, k) => { const eg = sid === 'egypt' && k < 5; h.grp.visible = eg; h.front.visible = h.roof.visible = h.door.visible = true; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = eg && k < 4; h.dgl.material.opacity = .5 * (.9 + .1 * Math.sin(t * 9 + k)); });")
# the lamps of the camp are lit at dusk (27-31)
s = rep(s, "LAN.forEach((o, q) => { const kl = smooth(56.0, 59.0, t), fl", "LAN.forEach((o, q) => { const kl = smooth(27.0, 31.0, t), fl")
# no fire from the LORD, no burning, no blood in this chapter: the altar fire is kept low
s = rep(s, "const qK1 = t => Math.max(ON(t, 18.3, 18.8, 21.5, 23.5), .5 * ON(t, 41.3, 41.6, 42.4, 43.4)), qK2 = t => 0, qK3 = t => 0;", "const qK1 = t => 0, qK2 = t => 0, qK3 = t => 0;")
s = rep(s, "{ const SE = [[15.6], [15.85, 41.7], [16.1, 41.95], [16.35]];   // (the blood that is splashed against the four sides of the altar)", "{ const SE = [[], [], [], []];   // (no blood is shown in this episode)")
s = rep(s, "[17.95, 18.2, 18.45].forEach((tp, k) =>", "[9999, 9999, 9999].forEach((tp, k) =>")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (3.9, 10.2), 'moses': (3.25, 10.1), 'live': (3.2, 11.5), 'egypt': (-3.6, 4.5), 'canaan': (6.6, 1.5), 'keep': (3.3, 11.5), 'statutes': (3.3, 10.0), 'person': (4.4, 12.0), 'life': (5.3, 11.4), 'protects': (5.3, 11.2),
        'noone': (5.2, 11.0), 'relations': (5.3, 11.2), 'mother': (5.7, 11.4), 'sister': (4.9, 11.5), 'grand': (4.9, 11.2), 'aunt': (5.9, 11.0), 'neighbor': (3.4, 11.8), 'adultery': (1.55, 12.2), 'give': (5.0, 11.3), 'sacrificed': (5.0, 11.3),
        'molech': (5.3, 11.0), 'profane': (5.3, 11.1), 'chapter': (3.3, 10.1), 'wrongs': (3.5, 10.5), 'defile': (3.5, 11.5), 'land': (3.5, 11.5), 'nations': (6.5, 1.2), 'defiled': (6.5, 1.2), 'castout': (6.0, .5), 'inhab': (5.5, 1.5),
        'keep2': (5.3, 11.0), 'soland': (5.3, 11.8), 'asit': (5.3, 11.9), 'end': (5.3, 11.3)}
LFI = {'camp': .7, 'life': .5, 'protects': .5, 'noone': .5, 'relations': .5, 'mother': .5, 'sister': .5, 'grand': .5, 'aunt': .5, 'give': .5, 'sacrificed': .5, 'molech': .5, 'profane': .4, 'keep2': .5, 'end': .6, 'egypt': .8, 'canaan': .6, 'nations': .5, 'defiled': .5, 'castout': .4, 'inhab': .4}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp108.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp108.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
# the leftover-hiding loop at the end of the world (nothing is kept apart from the camp)
s = rep(s, "par.children.forEach(c => { if (c === ca || c === postG) return; bb.setFromObject(c);", "par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c);")
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 17)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts108.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo107|post107|crit107|hold107|Leviticus 17|\bpostG\b|\bsfG\b|\bsfGl\b|\bdove\b|\bbowM\b|\bbrdP\b|\bhdr\b|\bptch\b|\bmound\b|\bsnd\b', l)]
bad = [b for b in bad if 'Episodes 60-107' not in b and not b.startswith('// Derives') and 'Leviticus 17 are replaced' not in b and 'Leviticus 17 with' not in b]
assert not bad, bad[:8]
open(S + 'world108.js', 'w').write(s)
print('world108.js', len(s))
