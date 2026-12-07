#!/usr/bin/env python3
# Derives g11/src/world87.js from world70.js (the terrain, the camp, the sky, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 37 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# Bezalel makes the ark of acacia wood and overlays it with pure gold inside and out, with a molding of gold around it, casts four gold rings for it and makes poles of acacia overlaid with gold to carry it (37:1-5); he makes the mercy seat (the cover) of pure gold
# and the two cherubim of hammered gold at its ends, of one piece with it, their wings spread out above, covering the mercy seat, their faces toward each other and toward it (37:6-9); he makes the table of acacia overlaid with pure gold with its vessels (37:10-16);
# the lampstand of pure hammered gold, of one piece, with six branches, almond blossoms and seven lamps (37:17-24); the altar of incense of acacia overlaid with gold, with its horns, rings and poles (37:25-28); and the holy anointing oil and the pure fragrant incense, the work of a perfumer (37:29).
# Cinematic interpretation (Scripture gives none of the pictures): the anvil, forge and bench, the pieces rising where they are made, the makers' hands, the pool of light on the ark at the end; "perfumer" is the word of the page; no figure and no face of God.
# The ark, the table, the lampstand and the altar are shown one after another in the workplace of the camp; only Bezalel is named by the chapter, the other makers are shown as unnamed workers.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep87')
import data87 as DD
from data87 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep87/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world87.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-86)'] + L[k:])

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
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 37 (37:1-29)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 37\n    thr.visible = false; exoProps(t);")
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
# fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera (south of the workplace)
LFP = {'beat': (5.0, 1.2, 9.7, 1.4), 'ark': (4.0, 1.3, 9.6, 1.5), 'gold': (4.0, 1.3, 9.6, 1.5), 'inside': (4.0, 1.9, 9.5, 1.5), 'molding': (4.0, 1.4, 9.6, 1.5), 'rings': (3.0, 1.3, 9.6, 1.5),
       'poles': (4.0, 1.3, 9.6, 1.5), 'carry': (4.0, 1.6, 10.2, 1.5), 'cover': (4.0, 1.5, 9.7, 1.5), 'cherubim': (4.0, 1.4, 9.6, 1.6), 'samepiece': (4.0, 1.4, 9.5, 1.5), 'face': (4.0, 1.2, 9.4, 1.6),
       'wings': (4.0, 1.5, 9.6, 1.6), 'shield': (4.0, 1.6, 9.6, 1.6), 'faces': (4.0, 1.2, 9.4, 1.6), 'table': (3.0, 1.5, 10.3, 1.4), 'vessels': (3.0, 1.4, 10.2, 1.4), 'bowls': (3.0, 1.4, 10.2, 1.4),
       'lampstand': (4.0, 1.6, 10.4, 1.4), 'branches': (4.0, 1.8, 10.5, 1.4), 'blossoms': (4.0, 1.8, 10.4, 1.4), 'lamps': (4.0, 1.9, 10.5, 1.5), 'altar': (5.05, 1.5, 10.4, 1.4), 'altargold': (5.05, 1.5, 10.4, 1.4),
       'horns': (5.05, 1.6, 10.3, 1.4), 'perfumer': (4.1, 1.5, 11.0, 1.4), 'incense': (4.1, 1.7, 10.9, 1.5), 'finale': (4.0, 2.4, 10.6, 1.6)}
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
D87 = json.dumps({k: getattr(DD, k) for k in ['ST', 'AL', 'AW', 'AH', 'BH', 'T']})
NEWOBJ = open(T + 'newobj87.js').read().replace('__D87__', D87)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo87(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject)
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: they start hidden
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- the figures that are not used are hidden after the actor loop
s = rep(s, "    // ---- the donkeys", "    post87(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts87.js').read() + "\n" + s[j:]
open(S + 'world87.js', 'w').write(s)
print('world87.js', len(s))
