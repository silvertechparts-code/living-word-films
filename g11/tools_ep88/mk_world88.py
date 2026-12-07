#!/usr/bin/env python3
# Derives g11/src/world88.js from world70.js (the terrain, the camp, the sky, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 38 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# Bezalel and the makers of the camp make the altar for burnt offerings of acacia wood, overlaid with bronze, with a horn at each of its four corners (38:1-7); the bronze basin and its stand are made from the mirrors of the women who served at the entrance of the tent of meeting (38:8);
# the court of fine linen hangings on columns with bronze bases and silver hooks and fillets (38:9-20); the accounts of the tent, made at the command of Moses under Ithamar son of Aaron the priest (38:21); Bezalel of Judah made all that the Lord had commanded Moses, with Oholiab of Dan, engraver and embroiderer (38:22-23);
# the gold of the offering (38:24), the silver of the census, a half-shekel for each man of twenty or older (38:25-28), and the bronze of the offering, used for the altar, the pegs and the bases of the court (38:29-31).
# Cinematic interpretation (Scripture gives none of the pictures): the anvil and the sheet of bronze, the pieces rising where they are made, the makers' hands, the line of men at the table of the accounts, the pool of light at the end; the women are shown with hand mirrors; no face is given to God.
# The people shown are unnamed except Moses, Aaron, Ithamar, Bezalel and Oholiab, who are named by the chapter; the other figures are unnamed givers of the camp.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep88')
import data88 as DD
from data88 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep88/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world88.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-87)'] + L[k:])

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
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 38 (38:1-31)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 38\n    thr.visible = false; exoProps(t);")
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
LFP = {'beat': (5.1, 1.2, 9.4, 1.5), 'altar': (4.0, 1.3, 9.9, 1.5), 'wood': (4.0, 1.3, 9.9, 1.5), 'bronze': (4.0, 1.3, 9.8, 1.5), 'horns': (4.0, 1.4, 9.8, 1.5), 'basin': (3.2, 1.3, 10.6, 1.5),
       'mirrors': (2.4, 1.3, 11.0, 1.5), 'women': (2.4, 1.3, 11.0, 1.5), 'meeting': (2.4, 1.6, 10.8, 1.5), 'court': (5.0, 1.5, 10.8, 1.4), 'linen': (5.0, 1.5, 10.8, 1.4), 'columns': (5.0, 1.5, 10.8, 1.4),
       'hooks': (5.0, 1.6, 10.8, 1.4), 'accounts': (4.4, 1.4, 11.2, 1.5), 'command': (4.5, 1.4, 11.2, 1.5), 'ithamar': (4.3, 1.4, 11.2, 1.5), 'bezalel': (3.4, 1.3, 10.0, 1.5), 'commanded': (3.5, 1.3, 10.0, 1.5),
       'oholiab': (4.7, 1.3, 10.3, 1.5), 'engraver': (4.7, 1.3, 10.3, 1.5), 'embroiderer': (4.8, 1.3, 10.3, 1.5), 'gold': (3.1, 1.4, 11.5, 1.4), 'silver': (4.6, 1.4, 11.2, 1.5), 'shekel': (4.6, 1.4, 11.2, 1.5),
       'twenty': (4.8, 1.4, 11.3, 1.5), 'bronzegift': (3.1, 1.4, 11.5, 1.4), 'altar2': (4.0, 1.5, 10.0, 1.5), 'pegs': (5.1, 1.4, 10.8, 1.5), 'finale': (3.9, 2.0, 10.9, 1.6)}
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
D88 = json.dumps({k: getattr(DD, k) for k in ['ST', 'AW', 'AHT', 'CHX', 'CHZ', 'CCH', 'CHH', 'T']})
NEWOBJ = open(T + 'newobj88.js').read().replace('__D88__', D88)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo88(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject)
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: they start hidden
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- the figures that are not used are hidden after the actor loop
s = rep(s, "    // ---- the donkeys", "    post88(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts88.js').read() + "\n" + s[j:]
open(S + 'world88.js', 'w').write(s)
print('world88.js', len(s))
