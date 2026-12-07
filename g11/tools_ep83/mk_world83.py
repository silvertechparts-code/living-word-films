#!/usr/bin/env python3
# Derives g11/src/world83.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 33 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# the LORD tells Moses to go on to the land flowing with milk and honey, but he will not go with them, for they are a stiff-necked people (33:1-3); the people mourn and no one puts on ornaments (33:4-6); Moses pitches the tent of meeting outside the camp (33:7);
# the people stand at their tent doors and watch him until he enters the tent (33:8); the pillar of cloud comes down and stands at the entrance and the LORD speaks with Moses face to face, as one speaks to a friend (33:9-11); Moses prays: show me your ways; remember that this people is yours (33:12-13);
# the LORD: my presence will go with you, and I will give you rest (33:14); Moses: if your presence does not go with us, do not make us go up from here (33:15-16); show me your glory (33:18); you cannot see my face; you will see my back; I will cover you with my hand in the cleft of the rock (33:20-23).
# Cinematic interpretation (Scripture gives none of the pictures): the shape and cloth of the tent, the column of cloud and its light, the cloth with the laid-down ornaments, the cleft of the rock with the veil of light, the light that passes by (no figure, no face of God).
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep83')
from data83 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep83/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world83.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-82)'] + L[k:])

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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => 0;   // no stars: the day goes on in the glory of the cloud")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 33 (33:1-23)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 33\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'rest', 'goup'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the dark flat cloud-deck blobs get a warm colour; the FIRE sun comes from the south so the figures on the ledge are lit from the front
s = rep(s, "['#34384e', '#40445a', '#2c3046']", "['#5e463c', '#6a5044', '#54423a']")
s = rep(s, "const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];", "const FIRE = ['#6a5c70', '#3a2a28', .85, '#ffb878', 1.7, [3, 3.6, 9], .6, '#ff9040', FD, 14];")
s = rep(s, "fireL.intensity = 3.2 * kfire * fl;", "fireL.intensity = 3.2 * KFL(t) * fl;")
s = rep(s, "voiceG.material.opacity = .34 * k", "voiceG.material.opacity = .2 * k")

# ---- exoProps: the voice (the LORD speaks to Moses on the mountain at first, and at the end the glory passes), no lamps, the fill light, the limit, the cloud (it stays warm)
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[0.45, 7.7], [55.2, 59.2]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl =", "LAN.forEach((o, q) => { const kl = 0, fl =")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'land': (8.6, 2.0, 6.8, 1.2), 'stiff': (6.4, 3.1, 1.7, 2.0), 'mourn': (4.6, 1.5, 8.2, 1.4), 'weep': (4.4, 1.4, 8.4, 1.6), 'bare': (4.2, 1.2, 8.2, 1.8),
       'pitch': (9.0, 1.8, 8.2, 1.6), 'watch': (7.4, 1.4, 7.6, 1.4), 'pillar': (9.0, 1.5, 8.0, 1.4), 'face': (9.2, 1.4, 8.2, 1.6), 'friend': (9.6, 1.4, 8.2, 1.8), 'pray': (8.2, 1.4, 7.6, 1.8),
       'favor': (9.2, 1.3, 8.2, 1.6), 'yours': (9.8, 1.3, 7.9, 1.8), 'answer': (9.4, 1.5, 8.2, 1.4), 'rest': (8.2, 1.3, 7.7, 1.6), 'said': (9.3, 1.3, 8.2, 1.6), 'goup': (6.4, 1.4, 8.0, 1.6),
       'glory': (6.4, 3.1, 1.7, 2.0), 'cleft': (6.4, 3.2, 1.8, 2.0), 'back': (6.4, 3.1, 1.7, 1.7)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = 1, kd = KD(t), kfire = KF(t), fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const thn = 1 - .7 * ON(t, 5.4, 5.6, 9.0, 9.2) - .7 * ON(t, 52.3, 52.5, 62.9, 63.0); const ks = .5 * thn, kw = .7 * thn;")
# the glory cloud on the mountain is a warm grey-brown, lit from inside (24:17)
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .15 * k2, [7.7, .3, 5.4]); dustR.update(t, .5 * ON(t, 18.0, 19.0, 50.0, 52.0), [9.2, .12, 6.8]); };\n")
# the area round the tent of meeting is cleared of scenery
s = rep(s, "[WASH[0], WASH[1], 1.9], [0.2, 9.0, 1.5]]", "[WASH[0], WASH[1], 1.9], [0.2, 9.0, 1.5], [10.6, 6.4, 2.2]]")
NEWOBJ = open(T + 'newobj83.js').read()
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo83(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject)
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: they start hidden
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- props: none are held; the stage people that are not used are hidden after the actor loop
s = rep(s, "    // ---- the donkeys", "    post83(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts83.js').read() + "\n" + s[j:]
open(S + 'world83.js', 'w').write(s)
print('world83.js', len(s))
