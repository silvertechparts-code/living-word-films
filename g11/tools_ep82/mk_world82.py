#!/usr/bin/env python3
# Derives g11/src/world82.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 32 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# Moses is long on the mountain and the people ask Aaron for a god to lead them (32:1); Aaron takes their gold earrings and makes a calf (32:2-4); "these are your gods, O Israel" (32:4); they rise early to revel (32:6); the LORD tells Moses that the people have acted corruptly and that his anger may burn against them (32:7-10);
# Moses pleads: remember Abraham, Isaac and Israel (32:11-13); the LORD changes his mind (32:14); Moses comes down with the two tablets (32:15), sees the calf and the dancing, throws the tablets down and breaks them (32:19); he burns the calf and grinds it to powder (32:20);
# whoever is for the LORD, come to me; the Levites gather to him (32:26); about three thousand of the people fall that day (32:28); Moses goes back up: forgive them, or blot me out of your book (32:30-32); the LORD: my angel shall go before you (32:34).
# Cinematic interpretation (Scripture gives none of the pictures): the shape of the calf and its stone base, the bowl and the glow of the melting gold, the ring dance, the fire on the calf, the fragments of the tablets and the lines of light that rise from them, the three lights of the names, the light that goes ahead of the people (no figure, no face of God); no killing is shown.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep82')
from data82 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep82/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world82.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-81)'] + L[k:])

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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => .8 * smooth(46.55, 47.7, t) * (1 - smooth(51.6, 52.9, t));   // the stars: the dusk after the dance and the night until the next morning (32:30)")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 32 (32:1-34)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 32\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'sees', 'throw', 'call'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the dark flat cloud-deck blobs get a warm storm colour and appear only while the LORD speaks of his anger; the FIRE sun comes from the south so the figures on the ledge are lit from the front
s = rep(s, "['#34384e', '#40445a', '#2c3046']", "['#5e463c', '#6a5044', '#54423a']")
s = rep(s, "const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];", "const FIRE = ['#6a5c70', '#3a2a28', .85, '#ffb878', 1.7, [3, 3.6, 9], .6, '#ff9040', FD, 14];")

s = rep(s, "fireL.intensity = 3.2 * kfire * fl;", "fireL.intensity = 3.2 * KFL(t) * fl;")

# ---- exoProps: the voice (it is the LORD who speaks to Moses on the mountain), the lamps of the camp, the fill light, the limit, the cloud (it stays and darkens), and the objects of the calf
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[15.35, 21.3], [26.85, 29.95], [55.65, 58.8]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl =", "LAN.forEach((o, q) => { const kl = smooth(46.5 + .2 * q, 47.0 + .2 * q, t) * (1 - smooth(51.0 + .1 * q, 51.6 + .1 * q, t)), fl =")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'people': (8.6, 1.5, 6.8, 1.8), 'gold': (8.6, 1.2, 6.8, 1.4), 'calf': (8.6, 1.4, 6.8, 1.2), 'cry': (8.6, 1.8, 7.0, 1.8), 'revel': (8.6, 2.5, 7.4, 1.4),
       'lord': (6.5, 3.2, 2.0, 3.2), 'anger': (6.5, 3.2, 2.0, 2.8), 'plead': (6.4, 3.1, 1.7, 3.4), 'mind': (6.4, 3.1, 1.8, 3.0),
       'descend': (6.3, 2.6, 3.0, 2.8), 'sees': (7.6, 1.2, 6.4, 1.6), 'throw': (7.6, 1.2, 6.2, 1.6), 'burn': (6.6, 1.0, 7.0, 1.0), 'powder': (7.0, 1.0, 7.0, 1.0),
       'call': (7.0, 1.2, 7.4, 1.5), 'levites': (7.2, 1.2, 7.4, 1.4), 'dusk': (7.6, 1.5, 7.4, 1.0), 'up': (6.4, 1.6, 5.8, 2.4), 'pleads': (6.4, 3.1, 1.7, 3.4), 'angel': (6.4, 3.1, 1.7, 2.2), 'ahead': (8.0, 1.5, 6.8, 1.0)}
assert list(LFP) == SHOT_IDS
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = 1, kd = KD(t), kfire = KF(t), fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const ks = .5, kw = .7;")
# the glory cloud is a warm grey-brown, lit from inside (24:17); it darkens (KD) and burns hotter (KF) when the LORD speaks of his anger (32:10)
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .15 * k2 + .5 * ON(t, 36.45, 36.7, 37.6, 38.6), [7.7, .3, 5.4]); dustR.update(t, .7 * ON(t, 13.4, 14.4, 35.4, 36.2), [8.6, .12, 5.6]); };\n")
NEWOBJ = open(T + 'newobj82.js').read()
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo82(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject); the pool, the stones and the cloths on the ground stay
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: where an update is not called they would stay visible as unit tetrahedra at the world origin. They start hidden; an update() that runs shows them again.
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- props held in the hands are placed after the actor loop (a pure function of t)
s = rep(s, "    // ---- the donkeys", "    post82(t);   // (after the hiding of the figures that block the camera)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts82.js').read() + "\n" + s[j:]
open(S + 'world82.js', 'w').write(s)
print('world82.js', len(s))
