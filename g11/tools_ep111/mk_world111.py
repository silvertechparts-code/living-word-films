#!/usr/bin/env python3
# Derives g11/src/world111.js from world110.js (the terrain, the camp, the sky, the people, the dwelling, the laver, the altar, the homes and the helpers are those of Episodes 60-110) and replaces the objects and the acts of Leviticus 20 with those of Leviticus 21.
# Leviticus 21 (NRSV-CE 21:1-24): the LORD tells Moses to speak to the priests, the sons of Aaron (21:1); a priest must not make himself unclean for the dead except for his closest family: mother, father, son, daughter, brother and an unmarried sister (21:1-3);
# they shall not shave their heads, trim the edges of their beards or cut their bodies (21:5); they shall be holy to their God and not profane his name, for they offer the LORD's offerings, the food of their God (21:6); the high priest, who has been anointed with oil and consecrated, shall not go near any dead body, not even for his father or his mother (21:10-11);
# he shall not leave the sanctuary, for the consecration of the anointing oil of his God is upon him (21:12); I am the LORD who sanctifies them (21:15, 21:23); Moses told this to Aaron, his sons and all the Israelites (21:24).
# Cinematic interpretation (Scripture gives none of the pictures): the priest with his family, the whole head, beard and arms, the washing at the laver, the basket of loaves, the gleam of the oil on the brow and the families behind a low rope are pictures; no dead person and no grief are shown. Left out: the rules on marriage (21:7-9, 21:13-15) and on a priest with a blemish (21:16-23).
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep111')
import data111 as DD
from data111 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep111/'
s = open(S + 'world110.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world111.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people, the dwelling, the laver, the altar, the homes and the helpers are those of Episodes 60-110)'] + L[k:])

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
h0 = s.index("  // ---- Leviticus 20 (NRSV-CE 20:1-27). The LORD speaks"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 21 (NRSV-CE 21:1-24). The LORD speaks to the priests, the sons of Aaron: the dead and the closest family, the head, the beard and the body left whole, the priests who are holy and bring the LORD's offerings, the high priest anointed with oil who does not leave the sanctuary, and Moses who tells it to Aaron, his sons and all Israel; the finished dwelling with the cloud at rest on it is that of the earlier chapters;\n  // the home of the priest's family, the basket of loaves, the low rope and the oil on the brow are pictures. Cinematic interpretation: Scripture gives none of these pictures; no dead person and no grief are shown.\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 20 (20:1-27)\n  const HIDEQ", "  // ---- Leviticus 21 (21:1-24)\n  const HIDEQ")
hq = json.load(open(T + 'hideq111.json')) if os.path.exists(T + 'hideq111.json') else ['none']
s = rex(s, r"  const HIDEQ = \[[^\]]*\];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))
# no walled town
s = rep(s, "  const TOWNSID = ['nations'];                                                     // (the walled town in the haze: the customs of the nations)", "  const TOWNSID = ['none'];                                                        // (no walled town in this chapter)")

# ---- the objects of Leviticus 20 are replaced by those of Leviticus 21 (newobj111.js)
i = s.index("  // ---------------- Leviticus 20 (NRSV-CE 20:1-27)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj111.js').read() + "\n" + s[j:]
s = rep(s, "  const exo110 = t => {", "  const exo111 = t => {")
s = rep(s, "    // ---- the glow of the ark, the lamp of the family and the bowls of Leviticus 20\n    JARP.visible = false; crit110(t);", "    // ---- the glow of the ark, the loaves and the rope of Leviticus 21\n    JARP.visible = false; crit111(t);")
s = rep(s, "    // ---- Leviticus 20\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 21\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo110(t);", "    exo111(t);")
s = rep(s, "    post110(t);   // (after the hiding of the figures that block the camera)", "    post111(t);   // (after the hiding of the figures that block the camera)")
# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (3.9, 10.2), 'moses': (3.3, 10.9), 'sons': (3.75, 10.75), 'keep': (3.75, 10.75), 'priest': (3.75, 10.7), 'dead': (3.75, 10.7), 'walk': (4.5, 11.3), 'family': (5.3, 11.4), 'siblings': (5.3, 11.4),
        'hair': (3.75, 10.7), 'hands': (3.75, 10.7), 'holy': (4.3, 9.9), 'name': (3.75, 9.8), 'bring': (4.2, 10.7), 'food': (4.0, 10.2), 'high': (4.0, 9.4), 'anointed': (4.0, 9.35), 'stricter': (4.0, 9.35),
        'near': (4.0, 9.4), 'parents': (4.0, 9.35), 'leave': (4.0, 9.4), 'oil': (4.0, 9.35), 'onhim': (4.0, 9.4), 'amholy': (3.9, 9.6), 'told': (3.3, 10.9), 'sons2': (3.9, 10.6), 'israel': (4.0, 12.7), 'end': (4.0, 10.6)}
LFI = {'camp': .7, 'hair': 1.1, 'hands': 1.0, 'anointed': 1.1, 'oil': 1.1, 'onhim': 1.0, 'parents': 1.0, 'end': .7, 'food': .8}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, .9)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp111.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp111.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
# ---- the smoke thread of the altar rises a little to the east while Aaron stands in the doorway (33.9-53.4), so it does not cover his face
s = rep(s, "o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e));", "o.m.position.set(qAX + sw + (t >= 33.9 && t < 53.4 ? .3 : 0), lerp(y0, y1, e), lerp(z0, z1, e));")
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 20)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts111.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo110|post110|crit110|hold110|Leviticus 20|\bFLD10\b|\bIDP\b|\bSTAFF2\b|idolM|feastM|stkM', l)]
bad = [b for b in bad if 'Episodes 60-110' not in b and not b.startswith('// Derives') and 'Leviticus 20 with' not in b and 'Leviticus 20 are replaced' not in b and 'Leviticus 20 (20:1-27)' not in b]
assert not bad, bad[:8]
open(S + 'world111.js', 'w').write(s)
print('world111.js', len(s))
