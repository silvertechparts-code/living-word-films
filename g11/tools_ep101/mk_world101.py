#!/usr/bin/env python3
# Derives g11/src/world101.js from world100.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-100) and replaces the objects and the acts of Leviticus 10 with those of Leviticus 11.
# Leviticus 11 (NRSV-CE 11:1-47): the LORD tells Moses and Aaron which living creatures may be eaten: land animals with a divided hoof that chew the cud (11:1-3), the camel, the hare and the pig are unclean (11:4-7), water creatures with fins and scales may be eaten (11:9-12),
# some birds are unclean, among them the vulture, the kite, the crow and the owl (11:13-19), winged insects with jointed legs for hopping, like locusts and crickets, may be eaten (11:20-22), touching the carcass of an unclean animal makes a person unclean until evening (11:24-28),
# and the call: I am the LORD your God; make yourselves holy, for I am holy; I brought you up from Egypt (11:44-45). Cinematic interpretation (Scripture gives none of the pictures): the family at a table, the animals' places, the walking; no animal is hurt, no blood is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep101')
import data101 as DD
from data101 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep101/'
s = open(S + 'world100.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world101.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-100)'] + L[k:])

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

# ---- the carried header (the dwelling and the furnishings of the chapters 91-100)
h0 = s.index("  // ---- Leviticus 10 (NRSV-CE 10:1-20). Nadab and Abihu"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 11 (NRSV-CE 11:1-47). The LORD tells Moses and Aaron which living creatures the Israelites may eat; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the table, the animals, the fish, the birds, the insects and the carcass are new. (Cinematic interpretation: Scripture gives none of the pictures; no animal is hurt and no blood is shown.)\n" + s[h1:]

# ---- the objects: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and cloud are those of Episodes 91-100 (kept), the censers, the fire, the bodies and the jar of Leviticus 10 are dropped, the creatures and the table are new (newobj101.js)
i = s.index("  // ---------------- Leviticus 10 (NRSV-CE 10:1-20)"); j = s.index("  const exoProps = t => {\n")
tail = s[i:j]
a = tail.index("  const qAX = qALp[0]"); b = tail.index("  // the censers of Nadab and Abihu (10:1)"); c = tail.index("  // the glow (the altar) and the glory (the tent) share one light"); d = tail.index("  const exo100 = t => {")
old_objs = tail[a:b]; glow = tail[c:d]; exo = tail[d:]
assert 'const qCup' not in old_objs and 'qSmkP' in glow and 'const qCup' in tail[b:c]
glow = rex(glow, r"  const qK1 = [^\n]*\n", "  const qK1 = t => 0, qK2 = t => 0, qK3 = t => 0;   // (no fire from the LORD and no burning in this chapter: the altar fire is kept low)\n")
# exo101
exo = rep(exo, "  const exo100 = t => {", "  const exo101 = t => {")
exo = rex(exo, r"    qSet\(qBsGl, \(\.12 \+ \.3 \* ON\(t, 45\.6[^\n]*\n", "    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.4) + .5 * ON(t, 52.4, 52.9, 57.4, 58.2)) * fl);\n")
i1 = exo.index("    // ---- the censers (10:1)"); i2 = exo.index("    // ---- the smoke: a thin thread")
exo = exo[:i1] + "    // ---- the creatures, the table and the lamp of Leviticus 11\n    JARP.visible = false; crit101(t);\n" + exo[i2:]
exo = rex(exo, r"    \{ const rest = qB \+ qHT \+ \.05, gk = [^\n]*\n", "    { const rest = qB + qHT + .05, gk = Math.min(1, .3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.2) + .45 * ON(t, 52.4, 52.9, 57.2, 58.0)), gp = .6 * ON(t, 0.1, 0.5, 2.5, 3.1) + .6 * ON(t, 52.6, 53.1, 57.0, 57.9);\n")
exo = rex(exo, r"      const ks = ON\(t, 10\.5, 10\.8, 12\.6, 13\.6\), kf = qK1\(t\);\n", "      const ks = 0, kf = 0;\n")
NEWOBJ = open(T + 'newobj101.js').read()
HEAD = "  // ---- the objects of the earlier chapter that are not needed here are left out; the dwelling, the altar and the cloud are those of the earlier chapters\n"
s = s[:i] + HEAD + old_objs + NEWOBJ + "\n" + glow + exo + s[j:]
s = rep(s, "  // ---- Leviticus 10 (10:1-20)\n", "  // ---- Leviticus 11 (11:1-47)\n")
s = rep(s, "    // ---- Leviticus 10\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 11\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo100(t);", "    exo101(t);")
s = rep(s, "    post100(t);   // (after the hiding of the figures that block the camera)", "    post101(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'lord': (4.0, 9.4), 'moses': (3.2, 10.95), 'aaron': (3.75, 11.05), 'living': (2.0, 11.8), 'eat': (4.7, 11.5), 'land': (1.6, 11.8), 'hoof': (1.95, 11.55), 'cud': (2.2, 11.8), 'camel': (6.3, 11.25), 'hare': (5.5, 12.0), 'nohoof': (6.3, 11.25),
        'uncl1': (5.9, 11.6), 'pig': (3.25, 12.45), 'pighoof': (3.25, 12.45), 'nochew': (3.3, 12.4), 'uncl2': (4.4, 12.0), 'water': (8.2, 8.4), 'fins': (8.2, 8.5), 'without': (8.2, 8.4), 'birds': (3.2, 8.4), 'unclean': (3.2, 8.4), 'vulture': (0.25, 11.45),
        'kite': (0.25, 11.45), 'crow': (0.25, 11.45), 'owl': (0.25, 11.45), 'insects': (2.0, 10.5), 'legs': (2.1, 10.45), 'locusts': (2.0, 10.5), 'crickets': (2.0, 10.7), 'eaten': (4.7, 11.5), 'carcass': (0.75, 10.8), 'animal': (1.0, 11.0),
        'person': (1.2, 11.1), 'evening': (0.3, 11.9), 'iamlord': (4.0, 9.4), 'make': (3.2, 10.95), 'holy': (3.75, 11.05), 'egypt': (4.0, 10.2), 'god': (4.7, 11.5), 'dusk': (4.7, 11.5)}
LFI = {'carcass': .5, 'animal': .8, 'person': .9, 'lord': .7, 'birds': .6, 'unclean': .6, 'iamlord': .7, 'egypt': .8, 'dusk': .5, 'god': .8, 'evening': .9}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp101.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp101.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 10)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts101.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo100|post100|Leviticus 10|\bqCen\b|qCenG|qNP\b|qBD\b|qCP\b|qBun\b|qCup\b|qFSb|qSpk\b|qFlA\b|Nadab and Abihu', l)]
bad = [b for b in bad if 'Episodes 60-100' not in b and not b.startswith('// Derives')]
assert not bad, bad[:8]
open(S + 'world101.js', 'w').write(s)
print('world101.js', len(s))
