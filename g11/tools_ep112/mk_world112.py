#!/usr/bin/env python3
# Derives g11/src/world112.js from world111.js (terrain, camp, sky, people, dwelling, laver, altar, homes and helpers carried over) with the objects and acts of Leviticus 22.
# Cinematic interpretation: Scripture gives none of the pictures.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep112')
import data112 as DD
from data112 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep112/'
s = open(S + 'world111.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = ['// Episode 112, Leviticus 22: derived from world111.js. Cinematic interpretation: Scripture gives none of the pictures.']
s = '\n'.join(HDR + L[k:])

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

s = rep(s, "  // ---- Leviticus 21 (21:1-24)\n  const HIDEQ", "  // ---- Leviticus 22 (22:1-33)\n  const HIDEQ")
hq = json.load(open(T + 'hideq112.json')) if os.path.exists(T + 'hideq112.json') else ['none']
s = rex(s, r"  const HIDEQ = \[[^\]]*\];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))
# ---- the objects of Leviticus 20 are replaced by those of Leviticus 21 (newobj111.js)
i = s.index("  // ---------------- Leviticus 21 (NRSV-CE 21:1-24)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj112.js').read() + "\n" + s[j:]
for a_, b_ in [("  const exo111 = t => {", "  const exo112 = t => {"), ("crit111(t);", "crit112(t);"), ("    exo111(t);", "    exo112(t);"), ("    post111(t);", "    post112(t);")]: s = rep(s, a_, b_)
# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (3.9, 10.2), 'moses': (3.3, 10.9), 'offer': (4.0, 10.5), 'name': (3.75, 10.7), 'unclean': (2.9, 10.7), 'food': (3.4, 10.6), 'bathe': (4.4, 9.9), 'sunset': (4.3, 9.9), 'eat': (5.3, 11.4), 'outsider': (3.6, 12.3),
        'daughter': (6.0, 12.0), 'welcome': (5.3, 11.4), 'again': (5.3, 11.4), 'lamb': (5.0, 11.4), 'blemish': (4.7, 11.3), 'newborn': (1.8, 11.3), 'seven': (1.7, 11.2), 'eighth': (4.3, 10.6), 'ox': (1.7, 11.2), 'sheep': (1.9, 11.4), 'keep': (3.0, 10.9), 'holy': (3.9, 9.6), 'makes': (3.9, 10.6), 'end': (4.0, 10.6)}
LFI = {'camp': .7, 'end': .7, 'newborn': .6, 'seven': .6, 'ox': .6, 'sheep': .6}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, .9)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp112.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp112.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 21)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts112.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo111|post111|crit111|hold111', l)]
assert not bad, bad[:8]
open(S + 'world112.js', 'w').write(s)
print('world112.js', len(s))
