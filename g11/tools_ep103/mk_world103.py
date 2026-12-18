#!/usr/bin/env python3
# Derives g11/src/world103.js from world102.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-102) and replaces the objects and the acts of Leviticus 12 with those of Leviticus 13.
# Leviticus 13 (NRSV-CE 13:1-46): the LORD speaks to Moses and Aaron about skin diseases: a person with a swelling, a rash or a spot that may be serious is brought to the priest (13:1-2); the priest examines the mark and, if it looks like the disease, declares him unclean (13:3);
# if it is not clear he keeps the person apart seven days and examines him again (13:4-5); if the mark has faded and not spread he declares him clean, it was only a scab, and he washes his clothes (13:6); if it has spread he declares him unclean (13:7-8); the same careful examination for boils, burns and sores on the head or beard (13:18-44);
# a person with the disease wears torn clothes, lets his hair hang loose, covers his upper lip and cries out unclean, unclean (13:45); as long as he has the disease he is unclean and lives alone, outside the camp (13:46). Cinematic interpretation (Scripture gives none of the pictures): the three men, the yard, the shelters, the stones, the walking; nothing is graphic.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep103')
import data103 as DD
from data103 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep103/'
s = open(S + 'world102.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world103.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-102)'] + L[k:])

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

# ---- the carried header (the dwelling and the furnishings of the chapters 91-102)
h0 = s.index("  // ---- Leviticus 12 (NRSV-CE 12:1-8). The LORD tells Moses to speak to the Israelites about a woman who gives birth"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 13 (NRSV-CE 13:1-46). The LORD tells Moses and Aaron how the priest examines a skin disease; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the shelter apart, the seven stones, the trough, the lone shelter and the people of the yard are new. (Cinematic interpretation: Scripture gives none of the pictures; nothing is graphic.)\n" + s[h1:]

# ---- the objects of Leviticus 12 are replaced by those of Leviticus 13 (newobj103.js)
i = s.index("  // ---------------- Leviticus 12 (NRSV-CE 12:1-8)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEWOBJ = open(T + 'newobj103.js').read()
s = s[:i] + NEWOBJ + "\n" + s[j:]
assert 'const crit102' not in s and 'const hold102' not in s
# exo103
s = rep(s, "  const exo102 = t => {", "  const exo103 = t => {")
s = rex(s, r"    qSet\(qBsGl, \.12 \* fl\); qSet\(qDwGl, [^\n]*\n", "    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.4)) * fl);\n")
s = rep(s, "    // ---- the homes, the stones, the babies and the birds of Leviticus 12\n    JARP.visible = false; crit102(t);", "    // ---- the shelters, the stones, the trough and the lamp of Leviticus 13\n    JARP.visible = false; crit103(t);")
s = rex(s, r"    \{ const rest = qB \+ qHT \+ \.05, gk = [^\n]*\n", "    { const rest = qB + qHT + .05, gk = Math.min(1, .3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.2)), gp = .6 * ON(t, 0.1, 0.5, 2.5, 3.1);\n")
s = rep(s, "  // ---- Leviticus 12 (12:1-8)\n", "  // ---- Leviticus 13 (13:1-46)\n")
s = rep(s, "    // ---- Leviticus 12\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 13\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo102(t);", "    exo103(t);")
s = rep(s, "    post102(t);   // (after the hiding of the figures that block the camera)", "    post103(t);   // (after the hiding of the figures that block the camera)")

s = rep(s, "LAN.forEach((o, q) => { const kl = 0, fl", "LAN.forEach((o, q) => { const kl = smooth(57.3, 59.0, t), fl")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'lord': (4.0, 9.4), 'moses': (3.2, 10.95), 'aaron': (3.75, 11.05), 'skin': (5.3, 11.7), 'anyone': (3.4, 11.8), 'swelling': (5.3, 11.7), 'rash': (3.2, 12.0), 'spot': (2.3, 11.8), 'serious': (2.3, 11.8), 'brought': (4.8, 11.5), 'examines': (4.0, 11.1),
        'mark': (4.0, 11.1), 'looks': (3.9, 11.05), 'declares': (4.0, 11.1), 'unclean': (4.16, 11.12), 'unclear': (4.0, 11.1), 'keeps': (3.0, 11.5), 'apart': (1.3, 11.2), 'seven': (1.35, 12.05), 'again': (4.0, 11.1), 'mark2': (4.0, 11.1), 'faded': (4.0, 11.1),
        'clean': (4.0, 11.1), 'scab': (4.16, 11.12), 'washes': (6.3, 11.7), 'spread': (4.0, 11.1), 'declares2': (4.0, 11.1), 'unclean2': (4.16, 11.12), 'same': (4.0, 11.1), 'boils': (4.0, 11.1), 'burns': (4.0, 11.1), 'sores': (4.16, 11.12), 'beard': (4.16, 11.12),
        'person': (4.2, 11.6), 'torn': (5.1, 11.6), 'hair': (5.1, 11.6), 'lip': (5.1, 11.6), 'cry': (5.1, 11.6), 'unc2': (5.1, 11.6), 'aslong': (5.9, 11.3), 'isunc': (6.8, 11.0), 'alone': (7.7, 10.6), 'outside': (7.7, 10.6), 'end': (7.7, 10.6)}
LFI = {'lord': .7, 'seven': 1.0, 'outside': .7, 'end': .6}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp103.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp103.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 12)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts103.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo102|post102|crit102|hold102|Leviticus 12|\blvChew\b|\blvFoot\b|\bH1\b|\bH2\b|\bSEAT1\b|\bbskA\b|\bbabyHold\b|\bbaby1\b', l)]
bad = [b for b in bad if 'Episodes 60-102' not in b and not b.startswith('// Derives') and 'Leviticus 12 with' not in b]
assert not bad, bad[:8]
open(S + 'world103.js', 'w').write(s)
print('world103.js', len(s))
