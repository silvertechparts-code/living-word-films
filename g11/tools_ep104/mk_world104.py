#!/usr/bin/env python3
# Derives g11/src/world104.js from world103.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-103) and replaces the objects and the acts of Leviticus 13 with those of Leviticus 14.
# Leviticus 14 (NRSV-CE 14:1-32): the LORD gives the law for the day a person with a skin disease is healed: the priest goes out of the camp to the person (14:1-3); if he is healed the priest orders two live clean birds, cedar, scarlet yarn and hyssop (14:4); one bird is killed over fresh water, the living bird is dipped with the others in the blood
# and the priest sprinkles him seven times (14:5-7); he declares him clean and lets the living bird fly into the open country (14:7); the person washes his clothes, shaves off all his hair and bathes, then he may enter the camp but stays outside his tent seven days (14:8-9); on the eighth day he brings lambs, flour and oil, the priest puts blood and oil on his right ear, thumb and toe (14:10-18);
# if he is poor he brings one lamb and two turtledoves or pigeons (14:21-22); the priest makes atonement for him and he is clean (14:20, 14:31). Cinematic interpretation (Scripture gives none of the pictures): the rock, the flat stone, the cage, the pond, the tent, the seven shoots and the people are a picture; the killing of the bird is not shown and nothing is graphic.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep104')
import data104 as DD
from data104 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep104/'
s = open(S + 'world103.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world104.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-103)'] + L[k:])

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
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[90, '#4a3a5a']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[90, '#2a2238']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n"  + s[j:]
i = s.index("  const light = [Dk(0.0"); j = s.index("  // the leftovers of an earlier stage")
s = s[:i] + ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...DUSK)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#2e3a68', '#d88a60']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n") + s[j:]
assert "const nightF = t => ON(t, 200, 201, 202, 203);" in s and "const MOOND = {};" in s

# ---- the carried header (the dwelling and the furnishings of the chapters 91-103)
h0 = s.index("  // ---- Leviticus 13 (NRSV-CE 13:1-46). The LORD tells Moses and Aaron how the priest examines a skin disease"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 14 (NRSV-CE 14:1-32). The LORD gives the law for the day a person with a skin disease is healed; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the low rock, the flat stone with the cage, the basin and the bundle, the two birds, the seven shoots, the lambs, the flour and the oil are new. (Cinematic interpretation: Scripture gives none of the pictures; nothing is graphic.)\n" + s[h1:]

# ---- the objects of Leviticus 13 are replaced by those of Leviticus 14 (newobj104.js)
i = s.index("  // ---------------- Leviticus 13 (NRSV-CE 13:1-59)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEWOBJ = open(T + 'newobj104.js').read()
s = s[:i] + NEWOBJ + "\n" + s[j:]
assert 'const crit103' not in s
# exo104
s = rep(s, "  const exo103 = t => {", "  const exo104 = t => {")
s = rep(s, "    // ---- the shelters, the stones, the trough and the lamp of Leviticus 13\n    JARP.visible = false; crit103(t);", "    // ---- the rock, the flat stone with the cage, the basin and the bundle, the seven shoots of Leviticus 14\n    JARP.visible = false; crit104(t);")
s = rep(s, "  // ---- Leviticus 13 (13:1-46)\n", "  // ---- Leviticus 14 (14:1-32)\n")
s = rep(s, "    // ---- Leviticus 13\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 14\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo103(t);", "    exo104(t);")
s = rep(s, "    post103(t);   // (after the hiding of the figures that block the camera)", "    post104(t);   // (after the hiding of the figures that block the camera)")
# the lamps of the camp are lit in the evening of the welcome
s = rep(s, "LAN.forEach((o, q) => { const kl = smooth(57.3, 59.0, t), fl", "LAN.forEach((o, q) => { const kl = smooth(59.0, 60.6, t), fl")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'lord': (4.0, 9.4), 'law': (3.75, 11.05), 'healed': (7.95, 10.85), 'priest': (5.0, 11.3), 'outside': (7.2, 11.1), 'ifhealed': (7.5, 11.05), 'orders': (7.2, 11.1), 'birds': (7.0, 11.38), 'cedar': (7.26, 11.5), 'yarn': (7.4, 11.48), 'hyssop': (7.2, 11.5),
        'onebird': (7.1, 11.3), 'killed': (7.2, 11.36), 'dips': (7.2, 11.3), 'bundle': (7.2, 11.3), 'blood': (7.2, 11.34), 'sprinkles': (7.6, 11.05), 'seven': (7.5, 11.05), 'declares': (7.5, 11.05), 'lets': (7.4, 11.1), 'fly': (7.3, 11.0), 'open': (5.0, 9.5),
        'washes': (7.9, 8.8), 'shaves': (7.75, 8.9), 'bathes': (8.0, 8.7), 'enters': (7.3, 9.8), 'stay': (7.0, 10.3), 'sevendays': (7.0, 10.6), 'eighth': (5.4, 10.4), 'lambs': (6.2, 11.1), 'flour': (5.6, 11.3), 'oil': (5.2, 11.3),
        'puts': (3.95, 11.1), 'bloodoil': (3.95, 11.05), 'ear': (4.1, 11.12), 'thumb': (4.0, 11.15), 'toe': (4.07, 11.24), 'poor': (5.8, 11.8), 'lamb1': (5.3, 11.6), 'doves': (4.7, 11.35), 'instead': (4.3, 11.2), 'atone': (4.2, 11.2), 'clean': (4.5, 11.3), 'end': (4.6, 11.2)}
LFI = {'lord': .7, 'end': .6}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp104.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp104.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 13)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts104.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo103|post103|crit103|hold103|Leviticus 13|\bL13\b|\bSTN\b|\bstPop\b|\blvFlame\b|\bFLP\b|\bcloakL\b|\bcloakW\b|\bmkHome\b|\bSZT\b|\bSZ\b', l)]
bad = [b for b in bad if 'Episodes 60-103' not in b and not b.startswith('// Derives') and 'Leviticus 13 with' not in b]
assert not bad, bad[:8]
open(S + 'world104.js', 'w').write(s)
print('world104.js', len(s))
