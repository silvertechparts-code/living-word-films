#!/usr/bin/env python3
# Derives g11/src/world110.js from world109.js (the terrain, the camp, the sky, the people, the dwelling, the walled town, the homes and the helpers are those of Episodes 60-109) and replaces the objects and the acts of Leviticus 19 with those of Leviticus 20.
# Leviticus 20 (NRSV-CE 20:1-27): the LORD tells Moses that no one is to give his children to Molech and that the community must not look away (20:1-5); he will turn against those who consult mediums and spirits and cut them off from their people (20:5-6);
# consecrate yourselves and be holy, for I am the LORD your God; keep my statutes and follow them; I am the LORD who sanctifies you (20:7-8); the laws on family and sexual wrongs are repeated with their penalties, some of them death (20:9-21); do not follow the customs of the nations the LORD is driving out (20:22-23);
# you shall possess their land, a land flowing with milk and honey (20:24); you shall be holy to me, for I, the LORD, am holy, and I have set you apart from the other peoples to be my own (20:26).
# Cinematic interpretation (Scripture gives none of the pictures): the family that keeps its children close, the idol with nobody near it, the man who stands apart, the people who look toward the town in the haze, the elder who points west and the bowls of milk and honey are a picture; nothing of the wrongs or of the penalties is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep110')
import data110 as DD
from data110 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep110/'
s = open(S + 'world109.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world110.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling, the walled town, the homes and the helpers are those of Episodes 60-109)'] + L[k:])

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
i = s.index("  const light = [Dk("); j = s.index("  // the leftovers of an earlier stage")
s = s[:i] + ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...DUSK)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#2e3a68', '#d88a60']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n") + s[j:]
assert "const nightF = t => ON(t, 200, 201, 202, 203);" in s and "const MOOND = {};" in s

# ---- the carried header (two comment lines)
h0 = s.index("  // ---- Leviticus 19 (NRSV-CE 19:1-37). The LORD speaks"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 20 (NRSV-CE 20:1-27). The LORD speaks of the people he has set apart: the children, the idol, the one who stands apart, the mediums and spirits, the call to be holy, the laws repeated with their penalties, the customs of the nations, the land of milk and honey and 'you shall be my own'; the finished dwelling with the cloud at rest on it is that of the earlier chapters;\n  // the idol, the home, the lamp, the barley field and the bowls of milk and honey are pictures. Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs or of the penalties is shown.\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 19 (19:1-37)\n  const HIDEQ", "  // ---- Leviticus 20 (20:1-27)\n  const HIDEQ")
hq = json.load(open(T + 'hideq110.json')) if os.path.exists(T + 'hideq110.json') else ['none']
s = rep(s, "  const HIDEQ = ['none'];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))
# the walled town is seen at the gate where the judge sits
s = rep(s, "  const TOWNSID = ['judge', 'poor', 'great'];                                       // (the walled town: the gate where the judge sits)", "  const TOWNSID = ['nations'];                                                     // (the walled town in the haze: the customs of the nations)")

# ---- the objects of Leviticus 19 are replaced by those of Leviticus 20 (newobj110.js)
i = s.index("  // ---------------- Leviticus 19 (NRSV-CE 19:1-37)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj110.js').read() + "\n" + s[j:]
s = rep(s, "  const exo109 = t => {", "  const exo110 = t => {")
s = rep(s, "    // ---- the glow of the ark, the lamp of the family and the town of Leviticus 19\n    JARP.visible = false; crit109(t);", "    // ---- the glow of the ark, the lamp of the family and the bowls of Leviticus 20\n    JARP.visible = false; crit110(t);")
s = rep(s, "    // ---- Leviticus 19\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 20\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo109(t);", "    exo110(t);")
s = rep(s, "    post109(t);   // (after the hiding of the figures that block the camera)", "    post110(t);   // (after the hiding of the figures that block the camera)")
# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (3.9, 10.2), 'family': (5.3, 11.4), 'idol': (7.0, 10.1), 'look': (3.2, 11.8), 'moses': (3.25, 10.1), 'turn': (3.9, 9.6), 'cutoff': (8.7, 10.7), 'walk': (8.0, 10.4), 'medium': (6.35, 10.1), 'speak': (3.3, 10.6),
        'lordholy': (3.9, 9.6), 'statutes': (-1.2, 12.3), 'makes': (3.6, 10.3), 'listen': (3.2, 11.8), 'moses2': (3.25, 10.1), 'elder': (3.45, 11.8), 'dusk': (3.8, 10.6), 'nations': (-2.2, 12.25), 'turnaway': (1.0, 12.4), 'point': (.9, 12.55),
        'land': (-6.0, 7.8), 'milk': (1.45, 12.75), 'holyme': (3.5, 10.8), 'amholy': (3.9, 9.6), 'apart': (3.9, 10.0), 'own': (5.3, 11.3), 'end': (5.3, 11.0)}
LFI = {'camp': .7, 'family': .6, 'dusk': .8, 'milk': 1.3, 'land': .25, 'own': .5, 'end': .7}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, .9)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp110.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp110.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 19)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts110.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo109|post109|crit109|hold109|Leviticus 19|\bFLD9\b|\bBLN\b|\bJDG\b|\bEMP\b', l)]
bad = [b for b in bad if 'Episodes 60-109' not in b and not b.startswith('// Derives') and 'Leviticus 19 are replaced' not in b and 'Leviticus 19 with' not in b]
assert not bad, bad[:8]
open(S + 'world110.js', 'w').write(s)
print('world110.js', len(s))
