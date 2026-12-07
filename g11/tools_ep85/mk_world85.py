#!/usr/bin/env python3
# Derives g11/src/world85.js from world70.js (the terrain, the camp, the sky, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 35 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# Moses gathers the whole Israelite community and tells them what the LORD has commanded (35:1): six days work may be done, but the seventh is a holy day, a sabbath of complete rest (35:2-3); take up a contribution for the LORD from everyone whose heart prompts them (35:4-5): gold, silver and bronze, yarns, linen, goat hair, skins, acacia wood, oil, spices and gems (35:5-9);
# let every skilled person come and make what the LORD has commanded (35:10-19); the community leaves Moses (35:20); everyone whose heart and spirit moved them comes and brings a contribution (35:21-22): brooches, earrings, rings and necklaces of gold; the skilled women spin yarn, linen and goat hair (35:25-26);
# Moses tells them that the LORD has singled out Bezalel and Oholiab, filled them with skill and given them the gift to teach (35:30-35).
# Cinematic interpretation (Scripture gives none of the pictures): the ring of the people round the spread cloth, the seven stones of the sabbath, the heaps on the cloth, the light on Bezalel and Oholiab; no figure and no face of God.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep85')
from data85 import PLACE, B, SHOT_IDS, RUNS, INTER, OC, MC, SLOT, SKILLED, SPN, RANK, ITEMS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep85/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world85.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-84)'] + L[k:])

# ---- no lightning and no horn in this episode
i = s.index("  const FLS = "); j = s.index('\n', i)
s = s[:i] + "  const FLS = [], BOLT = [], RINGS = [];                                   // (no lightning in this episode)" + s[j:]

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'FIRE': ['#4a2c3c', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#10183a', '#3c4a80']}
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
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 35 (35:1-35)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 35\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'none'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the dark flat cloud-deck blobs of the mountain get a warm colour (the mountain is only the backdrop of the camp); the sun for the FIRE preset (unused here) as in Ep84
s = rep(s, "['#34384e', '#40445a', '#2c3046']", "['#5e463c', '#6a5044', '#54423a']")
s = rep(s, "const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];", "const FIRE = ['#6a5c70', '#3a2a28', .85, '#ffb878', 1.7, [3, 3.6, 9], .6, '#ff9040', FD, 14];")
s = rep(s, "fireL.intensity = 3.2 * kfire * fl;", "fireL.intensity = 3.2 * KFL(t) * fl;")
s = rep(s, "voiceG.material.opacity = .34 * k", "voiceG.material.opacity = .2 * k")

# ---- exoProps: no voice, no lamps, the fill light per shot, no limit, the mountain cloud calm and thin
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = VW;")
s = rep(s, "const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl =", "LAN.forEach((o, q) => { const kl = 0, fl =")
# fill light per shot: (x, y, z, intensity) of the light that lifts the faces on the side of the camera
s19 = SLOT[19]
LFP = {'gather': (4.0, 2.0, 10.5, 1.2), 'whole': (4.0, 1.8, 10.0, 1.4), 'commanded': (4.3, 1.3, 9.4, 1.5), 'six': (3.7, 1.3, 10.2, 1.3), 'seventh': (3.0, 1.3, 9.2, 1.3), 'rest': (4.0, 2.2, 10.8, 1.6),
       'contrib': (4.8, 1.5, 10.0, 1.4), 'heart': (s19[0] + .8, 1.0, s19[1] - 1.5, 1.4), 'metals': (3.4, 1.1, 10.0, 1.2), 'fabrics': (3.4, 1.1, 10.0, 1.2), 'wood': (4.2, 1.1, 10.0, 1.2), 'spices': (4.6, 1.1, 10.0, 1.2),
       'skilled': (4.6, 1.4, 7.0, 1.5), 'make': (4.3, 1.3, 9.4, 1.5), 'left': (4.0, 2.4, 9.0, 1.8), 'moved': (4.0, 1.8, 10.6, 1.5), 'brought': (4.5, 1.6, 10.0, 1.5), 'brooches': (3.6, 1.3, 7.4, 1.3), 'gold': (4.4, 1.3, 7.4, 1.3),
       'spin': (4.2, 1.2, 8.6, 1.3), 'goathair': (4.6, 1.2, 8.8, 1.2), 'singled': (4.0, 1.4, 9.6, 1.5), 'skill': (4.0, 1.4, 9.4, 1.5), 'teach': (3.8, 1.4, 9.4, 1.5), 'finale': (4.0, 2.2, 10.8, 1.6)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = 1, kd = KD(t), kfire = KF(t), fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const ks = .15, kw = .2;")
# the cloud on the mountain is a warm grey-brown
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .2 * k2, [4.0, .3, 8.8]); dustR.update(t, 0, [4.9, .12, 4.7]); };\n")
D85 = json.dumps({'OC': OC, 'MC': MC, 'SLOT': SLOT, 'SKILLED': SKILLED, 'SPN': SPN, 'RANK': RANK, 'ITEMS': ITEMS})
NEWOBJ = open(T + 'newobj85.js').read().replace('__D85__', D85)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo85(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject)
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: they start hidden
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- the figures that are not used are hidden after the actor loop
s = rep(s, "    // ---- the donkeys", "    post85(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts85.js').read() + "\n" + s[j:]
open(S + 'world85.js', 'w').write(s)
print('world85.js', len(s))
