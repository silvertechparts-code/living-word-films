#!/usr/bin/env python3
# Derives g11/src/world84.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 34 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# the LORD tells Moses to cut two tablets of stone like the first ones and to come up Mount Sinai alone in the morning (34:1-3); Moses cuts them and goes up (34:4); the LORD comes down in a cloud, stands with him and passes before him (34:5-6);
# he proclaims his name: merciful and gracious, slow to anger, abounding in love and fidelity; forgiving wickedness, rebellion and sin, yet not declaring the guilty guiltless (34:6-7); Moses bows to the ground and prays: go with us, though this is a stiff-necked people; pardon us and take us as your own (34:8-9);
# the LORD: I will make a covenant; I will perform wonders that have not been done in all the earth (34:10); forty days and forty nights, and the words of the covenant are written on the tablets (34:28); the face of Moses shines, he does not know it, and the people are afraid to come near (34:29-30).
# Cinematic interpretation (Scripture gives none of the pictures): the quarry and the chips of stone, the column of cloud that comes down and passes by, the light over the camp, the lines of light on the tablets, the radiance of the face (no figure and no face of God; no one is shown writing).
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep84')
from data84 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep84/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world84.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-83)'] + L[k:])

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
# the stars shine in the nights on the mountain (34:28)
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => ON(t, 47.55, 47.75, 52.8, 53.05);   // stars only in the nights on the mountain (34:28)")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 34 (34:1-35)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 34\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'none'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the dark flat cloud-deck blobs get a warm colour; the FIRE sun comes from the south so the figures on the ledge are lit from the front
s = rep(s, "['#34384e', '#40445a', '#2c3046']", "['#5e463c', '#6a5044', '#54423a']")
s = rep(s, "const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];", "const FIRE = ['#6a5c70', '#3a2a28', .85, '#ffb878', 1.7, [3, 3.6, 9], .6, '#ff9040', FD, 14];")
s = rep(s, "fireL.intensity = 3.2 * kfire * fl;", "fireL.intensity = 3.2 * KFL(t) * fl;")
s = rep(s, "voiceG.material.opacity = .34 * k", "voiceG.material.opacity = .2 * k")

# ---- exoProps: the voice (the LORD speaks: the summit glows), no lamps, the fill light, no limit, the cloud (it stays warm)
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = VW;")
s = rep(s, "const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl =", "LAN.forEach((o, q) => { const kl = 0, fl =")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'hew': (5.6, 1.4, 7.4, 1.5), 'climb': (6.6, 1.8, 5.6, 1.5), 'cloud': (6.4, 3.1, 1.7, 2.0), 'stood': (6.4, 3.1, 1.7, 2.0), 'proclaim': (6.4, 3.1, 1.7, 2.0),
       'gracious': (4.6, 1.5, 8.2, 1.4), 'love': (6.0, 2.5, 4.0, 1.5), 'forgive': (6.4, 3.1, 1.7, 2.0), 'justice': (7.0, 3.0, 4.0, 1.0), 'bowed': (6.4, 3.1, 1.7, 2.0), 'prayer': (6.4, 3.1, 1.7, 2.0),
       'takeus': (5.0, 3.0, 8.0, 1.6), 'said': (6.4, 3.1, 1.7, 2.0), 'wonders': (4.8, 2.2, 7.0, 1.6), 'stayed': (6.4, 3.1, 1.7, 2.0), 'days': (6.4, 3.1, 1.7, 2.0), 'nights': (6.4, 3.1, 1.7, 1.4),
       'words': (5.4, 1.5, 2.0, 1.0), 'down': (6.2, 2.4, 3.0, 1.8), 'radiant': (5.8, 2.0, 5.4, 1.4), 'afraid': (5.0, 2.4, 7.8, 1.6)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = 1, kd = KD(t), kfire = KF(t), fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const TK = [[0, .3], [7.8, .3], [8.6, .8], [13.6, .8], [14.4, .45], [25.7, .45], [26.1, 1.0], [29.4, 1.0], [29.9, .4], [45.2, .4], [45.6, .8], [52.4, .8], [53.1, .3], [90, .3]]; let thn = .3; for (let q = 0; q < TK.length - 1; q++) if (t >= TK[q][0] && t < TK[q + 1][0]) thn = lerp(TK[q][1], TK[q + 1][1], (t - TK[q][0]) / (TK[q + 1][0] - TK[q][0])); const ks = .5 * thn, kw = .7 * thn;")
# the glory cloud on the mountain is a warm grey-brown, lit from inside (24:17)
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .15 * k2 + .3 * ON(t, 40.8, 41.6, 45.2, 46.2), [5.0, .3, 5.5]); dustR.update(t, .5 * ON(t, 2.3, 2.8, 4.6, 5.0), [QTP[0], .12, QTP[1]]); };\n")
# the area round the quarry is cleared of scenery
s = rep(s, "[WASH[0], WASH[1], 1.9], [0.2, 9.0, 1.5]]", "[WASH[0], WASH[1], 1.9], [0.2, 9.0, 1.5], [4.9, 4.7, 1.4]]")
NEWOBJ = open(T + 'newobj84.js').read()
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo84(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject)
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: they start hidden
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- props: none are held except the mallet and the tablets; the stage people that are not used are hidden after the actor loop
s = rep(s, "    // ---- the donkeys", "    post84(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts84.js').read() + "\n" + s[j:]
open(S + 'world84.js', 'w').write(s)
print('world84.js', len(s))
