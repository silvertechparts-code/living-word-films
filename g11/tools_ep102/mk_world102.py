#!/usr/bin/env python3
# Derives g11/src/world102.js from world101.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-101) and replaces the objects and the acts of Leviticus 11 with those of Leviticus 12.
# Leviticus 12 (NRSV-CE 12:1-8): the LORD tells Moses to speak to the Israelites about a woman who gives birth: after a son she is unclean seven days, as in her monthly period; on the eighth day the boy is circumcised (12:1-3);
# she waits thirty-three more days for her purification and touches nothing holy and does not enter the sanctuary until the days are complete (12:4); for a daughter the times are doubled (12:5); she brings a yearling lamb and a pigeon or a turtledove to the priest at the entrance of the tent of meeting (12:6-7);
# a poorer woman brings two turtledoves or two pigeons (12:8). Cinematic interpretation (Scripture gives none of the pictures): the two homes, the stones that count the days, the walking; no animal is hurt, no blood and no wound is shown, and the circumcision itself is not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep102')
import data102 as DD
from data102 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep102/'
s = open(S + 'world101.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world102.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-101)'] + L[k:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'LOCU': '#e4d6a0', 'SUNSET': '#f0b894', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'LOCU': '#7a6c44', 'SUNSET': '#6a4a3a', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'LOCU': ['#7a9cb0', '#f2e0a0'], 'SUNSET': ['#5a62a0', '#f6a878'], 'FIRE': ['#4a2c3c', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#10183a', '#3c4a80']}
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

# ---- the carried header (the dwelling and the furnishings of the chapters 91-101)
h0 = s.index("  // ---- Leviticus 11 (NRSV-CE 11:1-47). The LORD tells Moses and Aaron which living creatures the Israelites may eat"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 12 (NRSV-CE 12:1-8). The LORD tells Moses to speak to the Israelites about a woman who gives birth; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the two homes, the stones that count the days, the babies, the lamb and the birds are new. (Cinematic interpretation: Scripture gives none of the pictures; no animal is hurt, no blood and no wound is shown, and the circumcision itself is not shown.)\n" + s[h1:]

# ---- the objects of Leviticus 11 are replaced by those of Leviticus 12 (newobj102.js)
i = s.index("  // ---------------- Leviticus 11 (NRSV-CE 11:1-47)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEWOBJ = open(T + 'newobj102.js').read()
s = s[:i] + NEWOBJ + "\n" + s[j:]
assert 'const crit101' not in s and 'const lvTable' not in s
# exo102
s = rep(s, "  const exo101 = t => {", "  const exo102 = t => {")
s = rex(s, r"    qSet\(qBsGl, \.12 \* fl\); qSet\(qDwGl, [^\n]*\n", "    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.4) + .5 * ON(t, 44.9, 45.4, 50.4, 51.2)) * fl);\n")
s = rep(s, "    // ---- the creatures, the table and the lamp of Leviticus 11\n    JARP.visible = false; crit101(t);", "    // ---- the homes, the stones, the babies and the birds of Leviticus 12\n    JARP.visible = false; crit102(t);")
s = rex(s, r"    \{ const rest = qB \+ qHT \+ \.05, gk = [^\n]*\n", "    { const rest = qB + qHT + .05, gk = Math.min(1, .3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.2) + .45 * ON(t, 44.9, 45.4, 50.2, 51.0)), gp = .6 * ON(t, 0.1, 0.5, 2.5, 3.1) + .6 * ON(t, 45.1, 45.6, 50.0, 50.8);\n")
s = rep(s, "  // ---- Leviticus 11 (11:1-47)\n", "  // ---- Leviticus 12 (12:1-8)\n")
s = rep(s, "    // ---- Leviticus 11\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 12\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo101(t);", "    exo102(t);")
s = rep(s, "    post101(t);   // (after the hiding of the figures that block the camera)", "    post102(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'lord': (4.0, 9.4), 'moses': (3.2, 10.95), 'israel': (3.2, 11.4), 'woman': (5.25, 11.6), 'son': (5.2, 11.78), 'unclean': (4.5, 10.9), 'seven': (4.0, 12.05), 'period': (5.55, 11.7), 'eighth': (4.7, 12.05), 'baby': (4.72, 11.72), 'circ': (4.72, 11.72),
        'waits': (5.2, 11.6), 'thirty3': (3.3, 12.22), 'purif': (5.2, 11.6), 'touch': (4.0, 10.2), 'holy': (4.0, 9.3), 'sanct': (4.8, 10.9), 'complete': (2.0, 12.22), 'daughter': (1.2, 10.75), 'doubled': (1.2, 11.48), 'weeks': (1.2, 11.48), 'sixty6': (0.1, 11.97),
        'whenc': (5.2, 11.6), 'lamb': (5.62, 11.98), 'burnt': (4.0, 10.15), 'pigeon': (5.0, 11.5), 'dove': (4.85, 11.45), 'purifoff': (4.7, 11.35), 'priest': (3.75, 10.8), 'entrance': (4.1, 10.9), 'tent': (4.0, 9.4), 'atone': (4.05, 11.05), 'clean': (4.4, 11.3),
        'again': (4.2, 11.1), 'afford': (4.9, 11.4), 'twodoves': (4.6, 11.3), 'twopig': (4.55, 11.3), 'priest2': (4.1, 11.0), 'too': (4.4, 11.3), 'home': (5.0, 11.7)}
LFI = {'lord': .7, 'tent': .7, 'holy': .8, 'touch': .8, 'burnt': .8, 'sixty6': 1.0, 'thirty3': 1.0, 'home': .6}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp102.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp102.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 11)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts102.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo101|post101|crit101|Leviticus 11|\blvTable\b|\bFTB\b|\bCAMLP\b|\bPIGP\b|\bCARP\b|\bHAREP\b|\bmkPig\b|\blvFly\b', l)]
bad = [b for b in bad if 'Episodes 60-101' not in b and not b.startswith('// Derives')]
assert not bad, bad[:8]
open(S + 'world102.js', 'w').write(s)
print('world102.js', len(s))
