#!/usr/bin/env python3
# Derives g11/src/world105.js from world104.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-104) and replaces the objects and the acts of Leviticus 14 with those of Leviticus 15.
# Leviticus 15 (NRSV-CE 15:1-33): the LORD speaks of bodily discharges that made a person unclean for worship (15:1-2); a man with a discharge is unclean, and so is whatever he sits or lies on; whoever touches it must wash and is unclean until evening (15:2-12); when he is cleansed he waits seven days, washes and bathes in fresh water (15:13);
# on the eighth day he brings two turtledoves or pigeons to the priest, who offers them for him (15:14-15); a woman's monthly period makes her unclean for seven days with the same rules for bed and seat (15:19-23); a flow outside her period makes her unclean for as long as it lasts (15:25-27); when it stops she waits seven days, then brings two turtledoves or pigeons and the priest makes atonement for her (15:28-30);
# the LORD said to keep the Israelites apart from uncleanness so that they do not die through it by defiling his dwelling in their midst (15:31). Cinematic interpretation (Scripture gives none of the pictures): the stools, the bed mats, the basins, the lamps, the paths of light and the people are a picture; nothing of the body is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep105')
import data105 as DD
from data105 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep105/'
s = open(S + 'world104.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world105.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-104)'] + L[k:])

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

# ---- the carried header (the dwelling and the furnishings of the chapters 91-104)
h0 = s.index("  // ---- Leviticus 14 (NRSV-CE 14:1-32). The LORD gives the law for the day a person with a skin disease is healed;"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 15 (NRSV-CE 15:1-33). The LORD speaks of bodily discharges that made a person unclean for worship; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the stools, the bed mats, the washing basins, the line with a cloth, the baskets with the doves, the seven lamps and the paths of light are new. (Cinematic interpretation: Scripture gives none of the pictures; nothing of the body is shown.)\n" + s[h1:]

# ---- the objects of Leviticus 14 are replaced by those of Leviticus 15 (newobj105.js)
i = s.index("  // ---------------- Leviticus 14 (NRSV-CE 14:1-32)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEWOBJ = open(T + 'newobj105.js').read()
s = s[:i] + NEWOBJ + "\n" + s[j:]
assert 'const crit104' not in s
# exo105
s = rep(s, "  const exo104 = t => {", "  const exo105 = t => {")
s = rep(s, "    // ---- the rock, the flat stone with the cage, the basin and the bundle, the seven shoots of Leviticus 14\n    JARP.visible = false; crit104(t);", "    // ---- the stools, the bed mats, the basins, the line, the lamps and the paths of light of Leviticus 15\n    JARP.visible = false; crit105(t);")
s = rep(s, "  // ---- Leviticus 14 (14:1-32)\n", "  // ---- Leviticus 15 (15:1-33)\n")
s = rep(s, "    // ---- Leviticus 14\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 15\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo104(t);", "    exo105(t);")
s = rep(s, "    post104(t);   // (after the hiding of the figures that block the camera)", "    post105(t);   // (after the hiding of the figures that block the camera)")
# the lamps of the camp are lit at dusk (the beginning and the end) and at sunset (the days of the woman)
s = rep(s, "LAN.forEach((o, q) => { const kl = smooth(59.0, 60.6, t), fl", "LAN.forEach((o, q) => { const kl = Math.max(1 - smooth(6.0, 7.0, t), smooth(29.8, 31.0, t) * (1 - smooth(42.0, 43.0, t)), smooth(50.9, 52.0, t)), fl")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'lord': (4.0, 9.4), 'spoke': (4.0, 9.2), 'unclean1': (7.0, 10.3), 'worship': (6.3, 10.0), 'man': (7.0, 10.3), 'stool': (7.0, 10.32), 'bed': (7.45, 10.62), 'touches': (7.4, 10.9), 'wash': (6.7, 11.25), 'evening': (7.0, 10.3),
        'cleansed': (7.0, 10.3), 'waits': (6.35, 10.95), 'washes': (7.8, 8.85), 'bathes': (8.0, 8.7), 'eighth': (5.4, 10.4), 'brings': (6.4, 10.9), 'doves': (5.5, 11.2), 'priest': (3.95, 11.1), 'offers': (3.95, 11.05),
        'woman': (1.85, 10.2), 'unclean2': (1.5, 9.85), 'same': (1.0, 10.35), 'bedseat': (1.25, 10.1), 'flow': (1.5, 9.85), 'lasts': (1.5, 9.85), 'stops': (1.5, 9.85), 'waitsw': (0.65, 10.0), 'brings2': (3.0, 10.9), 'pigeons': (3.6, 11.1),
        'atone': (4.05, 11.13), 'lordsaid': (4.0, 9.6), 'keep': (4.0, 9.2), 'sothat': (5.8, 10.0), 'defiling': (4.0, 8.7), 'midst': (4.0, 9.1)}
LFI = {'lord': .7, 'spoke': .6, 'lordsaid': .7, 'keep': .6, 'midst': .6, 'eighth': .8}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp105.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp105.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 14)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts105.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo104|post104|crit104|hold104|Leviticus 14|\bL14\b|\bP14\b|\bHMT\b|\bHWB\b|\bcageG\b|\bbundleH\b|\bdrops14\b|\bflyB\b|\brazorM\b|\bclipM\b|\bcloakP\b|\bbathD\b|\btrayG\b|\bbowlG\b|\bmark14\b|\bbsnG\b|__DBG104', l)]
bad = [b for b in bad if 'Episodes 60-104' not in b and not b.startswith('// Derives') and 'Leviticus 14 with' not in b]
assert not bad, bad[:8]
open(S + 'world105.js', 'w').write(s)
print('world105.js', len(s))
