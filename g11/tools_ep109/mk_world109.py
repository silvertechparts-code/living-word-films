#!/usr/bin/env python3
# Derives g11/src/world109.js from world108.js (the terrain, the camp, the sky, the people, the dwelling, the walled town, the homes and the helpers are those of Episodes 60-108) and replaces the objects and the acts of Leviticus 18 with those of Leviticus 19.
# Leviticus 19 (NRSV-CE 19:1-37): the LORD tells Moses to speak to the whole congregation: be holy, for I, the LORD your God, am holy; revere your mother and father, keep my sabbaths, do not turn to idols (19:1-4);
# leave the edges of the field and the gleanings for the poor and the alien (19:9-10); do not steal, lie or deceive; do not keep the wages of a laborer until morning (19:11-13); do not curse the deaf or put a stumbling block before the blind (19:14);
# judge fairly (19:15); do not hate in your heart, take vengeance or bear a grudge; love your neighbor as yourself (19:17-18); rise before the aged (19:32); do not oppress the alien but love him as yourself, for you were aliens in Egypt (19:33-34).
# Cinematic interpretation (Scripture gives none of the pictures): the reapers and the gleaners in the barley field, the wages at evening, the old man and the blind man on the road, the judge at the gate, the wall between two neighbours and the loaf over it are a picture; nothing of the wrongs is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep109')
import data109 as DD
from data109 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep109/'
s = open(S + 'world108.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world109.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling, the walled town, the homes and the helpers are those of Episodes 60-108)'] + L[k:])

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
h0 = s.index("  // ---- Leviticus 18 (NRSV-CE 18:1-30)"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 19 (NRSV-CE 19:1-37). The LORD speaks of holiness in the life of every day: the family and the idols, the edge of the field and the gleanings, the wages, the deaf and the blind, the judge, the neighbor and the foreigner; the finished dwelling with the cloud at rest on it is that of the earlier chapters;\n  // the barley field, the reapers, the gleaners, the road, the judge's seat, the wall and the loaf are new. Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs is shown.\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 18 (18:1-30)\n  const HIDEQ", "  // ---- Leviticus 19 (19:1-37)\n  const HIDEQ")
hq = json.load(open(T + 'hideq109.json')) if os.path.exists(T + 'hideq109.json') else ['none']
s = rep(s, "  const HIDEQ = ['none'];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))
# the walled town is seen at the gate where the judge sits
s = rep(s, "  const TOWNSID = ['canaan', 'nations', 'defiled', 'castout', 'inhab'];                 // (the walled town: Canaan, where the nations lived before them)", "  const TOWNSID = ['judge', 'poor', 'great'];                                       // (the walled town: the gate where the judge sits)")

# ---- the objects of Leviticus 18 are replaced by those of Leviticus 19 (newobj109.js)
i = s.index("  // ---------------- Leviticus 18 (NRSV-CE 18:1-30)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj109.js').read() + "\n" + s[j:]
s = rep(s, "  const exo108 = t => {", "  const exo109 = t => {")
s = rep(s, "    // ---- the glow of the ark, the lamps of the homes and the lights of the walled town of Leviticus 18\n    JARP.visible = false; crit108(t);", "    // ---- the glow of the ark, the lamp of the family and the town of Leviticus 19\n    JARP.visible = false; crit109(t);")
s = rep(s, "    // ---- Leviticus 18\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 19\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo108(t);", "    exo109(t);")
s = rep(s, "    post108(t);   // (after the hiding of the figures that block the camera)", "    post109(t);   // (after the hiding of the figures that block the camera)")
# the lamps of the camp are not lit in the daylight of this episode
s = rep(s, "LAN.forEach((o, q) => { const kl = smooth(27.0, 31.0, t), fl", "LAN.forEach((o, q) => { const kl = smooth(500.0, 501.0, t), fl")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (3.9, 10.2), 'moses': (3.25, 10.1), 'holy': (3.3, 10.6), 'lordholy': (3.9, 9.6), 'parents': (5.3, 11.5), 'sabbath': (5.3, 11.3), 'idols': (7.0, 10.1), 'harvest': (-6.4, 7.4), 'reap': (-5.0, 8.4), 'gleanings': (-5.3, 9.3), 'foreigner': (-4.1, 9.3),
        'steal': (-4.5, 8.3), 'lie': (-3.05, 7.4), 'withhold': (.25, 12.3), 'wages': (.3, 12.3), 'deaf': (-2.3, 11.6), 'stumble': (-1.6, 11.9), 'blind': (-1.8, 11.75), 'judge': (-11.9, -.2), 'poor': (-12.9, -1.35), 'great': (-12.9, .95),
        'standby': (-2.2, 11.8), 'stake': (-3.4, 11.6), 'hate': (3.4, 11.5), 'revenge': (3.4, 11.5), 'love': (3.4, 11.5), 'neighbor': (3.4, 11.5), 'aged': (5.6, 12.5), 'foreigner2': (2.3, 12.7), 'lovehim': (1.5, 12.4), 'were': (4.0, 12.8), 'egypt': (-3.6, 4.5), 'end': (-4.5, 9.3)}
LFI = {'camp': .7, 'parents': .6, 'sabbath': .5, 'egypt': .8, 'end': .7}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, .9)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp109.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp109.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
# the scattered boulders are not placed in the barley field, on the road of the south-west yard or at the gate of the town (the sequence of random numbers is kept)
s = rep(s, "b.add(G.ico0, pk(R, ['#9a8e7c', '#a99c86', '#85796a']), [x, hC(x, z), z], [.16 + R() * .3, .11 + R() * .16, .16 + R() * .3], [R() * 3, R() * 3, 0], .06); }",
        "{ const aa = [G.ico0, pk(R, ['#9a8e7c', '#a99c86', '#85796a']), [x, hC(x, z), z], [.16 + R() * .3, .11 + R() * .16, .16 + R() * .3], [R() * 3, R() * 3, 0], .06]; if (!((x > -9.4 && x < -2.4 && z > 5.2 && z < 10.6) || (x > -4.6 && x < 1.0 && z > 10.8 && z < 13.4) || (x < -10.6 && x > -14.6 && Math.abs(z) < 3.2))) b.add(...aa); } }")
# the leftover-hiding loop at the end of the world keeps the field, the sheaves and the stones of this episode
s = rep(s, "par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c);", "par.children.forEach(c => { if (c === ca || c.userData.keep) return; bb.setFromObject(c);")
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 18)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts109.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo108|post108|crit108|hold108|Leviticus 18|\bbaby\b|\bmkBaby\b|\bhdr\b|\bptch\b|\bmound\b|\bsnd\b', l)]
bad = [b for b in bad if 'Episodes 60-108' not in b and not b.startswith('// Derives') and 'Leviticus 18 are replaced' not in b and 'Leviticus 18 with' not in b]
assert not bad, bad[:8]
open(S + 'world109.js', 'w').write(s)
print('world109.js', len(s))
