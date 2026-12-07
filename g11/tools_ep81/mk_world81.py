#!/usr/bin/env python3
# Derives g11/src/world81.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 31 acts (verse numbers after the NRSV-CE; the film follows the chapter):
# the LORD tells Moses that he has singled out Bezalel son of Uri, son of Hur, of the tribe of Judah, and filled him with a divine spirit of skill, understanding and knowledge in every kind of craft (31:1-3): to design in gold, silver and bronze, to cut and set stones, to carve wood (31:4-5);
# Oholiab son of Ahisamach, of the tribe of Dan, is appointed with him and all the skilled workers are given skill (31:6); they make the tent of meeting, the ark, the table, the lampstand, the altars, the garments for the priests and the rest (31:7-11); the sabbath is a sign between the LORD and Israel for all generations (31:12-17): in six days he made heaven and earth, and on the seventh he rested (31:17);
# when he finished speaking with Moses on Mount Sinai he gave him the two tablets of the covenant, tablets of stone, written with the finger of God (31:18).
# Cinematic interpretation (Scripture names the craftsmen and the crafts, not the pictures): the workshop and the work on its table, the lights that gather on the chosen craftsmen, the lamps of the camp, the six sparks and the seventh, the tablets and the light that writes on them (no letters, no hand and no body of God are shown). The tent, the court and the altar of Exodus 26-27 and the garments of Exodus 28 are finished.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep81')
from data81 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep81/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world81.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:5]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-80)'] + L[k:])

# ---- no lightning and no horn in this episode
i = s.index("  const FLS = "); j = s.index('\n', i)
s = s[:i] + "  const FLS = [], BOLT = [], RINGS = [];                                   // (no lightning in this episode)" + s[j:]

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'FIRE': ['#242a48', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#10183a', '#3c4a80']}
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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => .8 * Math.max(smooth(43.5, 46.0, t) * (1 - smooth(50.9, 51.3, t)), smooth(58.3, 59.5, t));   // the stars: the dusk of the sabbath and the night at the end")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 31 (31:1-18)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 31\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- exoProps: the voice (it is the LORD who speaks the whole time), the lamps of the camp, the fill light, the limit, the cloud (it stays), and the objects of the sanctuary
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[0.3, 2.3], [51.5, 54.2]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl =", "LAN.forEach((o, q) => { const kl = smooth(40.5 + .2 * q, 40.9 + .2 * q, t), fl =")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'singled': (9.4, 1.5, 9.4, 1.4), 'filled': (9.35, 1.0, 8.6, 1.1), 'craft': (9.4, 1.3, 9.0, 1.5), 'metals': (9.3, 1.0, 8.7, 1.3), 'stones': (8.8, 1.0, 8.6, 1.3), 'wood': (10.0, 1.0, 8.6, 1.3), 'pair': (9.6, 1.1, 8.9, 1.4), 'others': (9.6, 1.4, 9.6, 1.5),
       'tent': (9.6, 1.4, 5.5, 1.5), 'inside': (8.6, .9, 4.9, .6), 'garments': (10.8, 1.2, 5.3, 1.6), 'sabbath': (9.6, 1.2, 9.4, 1.3), 'sign': (4.6, 1.3, 9.8, 1.2), 'six': (8.0, 2.0, 6.5, .6), 'seventh': (8.0, 2.0, 6.5, .6), 'sinai': (7.2, 3.0, 8.5, 1.0), 'tablets': (5.45, .9, 6.3, .6), 'night': (9.4, 1.3, 9.0, 1.1)}
assert list(LFP) == SHOT_IDS
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = 1, kd = 0, kfire = .72, fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const ks = .5, kw = .7;")
# the glory cloud is a warm grey-brown, lit from inside, not the dark storm of Exodus 19-20
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .2 * k2, [7.0, .3, 6.6]); dustR.update(t, 0, [6.0, .15, 6.6]); };\n")
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data81.py)\n" + "  const INTER = %s;   // the shots with the roof lifted away (cutaway: the inside of the tent)\n" % ('[' + ', '.join("'%s'" % n for n in INTER) + ']')
NEWOBJ = open(T + 'newobj81.js').read(); assert NEWOBJ.count('@@SH@@\n') == 1
NEWOBJ = NEWOBJ.replace('@@SH@@\n', SH)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo31(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject); the pool, the stones and the cloths on the ground stay
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the dust, spark and smoke motes are instanced meshes whose matrices are written only when their own update() runs: where an update is not called (the altar and the other old stage hooks are not part of this episode) they would stay visible as unit tetrahedra at the world origin (a big white triangle behind the tent). They start hidden; an update() that runs shows them again.
s = rep(s, "import { pk, makeMotes, roundTreeGeo", "import { pk, makeMotes as makeMotes0, roundTreeGeo")
i = s.index("import { pk, makeMotes as makeMotes0"); j = s.index('\n', i)
s = s[:j + 1] + "const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)\n" + s[j + 1:]

# ---- the two trees south-east of the workshop stand between the camera and the loom: they are left out of this episode's world
s = rep(s, "[2.4, 6.0, .8], [-4.2, 6.8, .9], [10.8, 8.8, .8]].forEach", "[2.4, 6.0, .8], [-4.2, 6.8, .9]].forEach")
s = rep(s, "[13.4, -1.6, 1.1], [9.4, 9.8, .9]].forEach", "[13.4, -1.6, 1.1]].forEach")

# ---- the terrace of pale stone is level: the stage's ground (gAt, for the people and the camera) is its floor
TER = """const TC0 = [8.0, 4.95], TPX = 1.5, TPZ = 1.25;   // the terrace of pale stone (Exodus 25): centre, half length, half width
const CX0 = 6.3, CX1 = 12.5, CZ0 = 3.2, CZ1 = 6.7;   // the court of the tent (Exodus 27): west, east, north and south posts
const TFY = (() => { let m = -9; for (let i = 0; i <= 16; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(CX0 - .04 + (CX1 + .9 - CX0 + .04) * i / 16, CZ0 + (CZ1 - CZ0) * j / 8)); return m; })() + .06;
const WKP = [9.4, 8.0];   // the workshop (Exodus 28:3): a floor of beaten earth south of the court
const WKY = (() => { let m = -9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8)); return m; })() + .05;
const gAt = (x, z) => (Math.abs(x - TC0[0]) < TPX && Math.abs(z - TC0[1]) < TPZ) ? TFY : (x > CX0 - .35 && x < CX1 + .9 && z > CZ0 - .35 && z < CZ1 + .35) ? TFY - .02 : (Math.abs(x - WKP[0]) < 1.3 && Math.abs(z - WKP[1]) < .95) ? WKY : hC(x, z);"""
s = rep(s, "const gAt = hC;", TER)

# ---- props held in the hands are placed after the actor loop (a pure function of t)
s = rep(s, "    // ---- the donkeys", "    post81(t);   // (after the hiding of the figures that block the camera, so that a hidden carrier shows no jar)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts81.js').read() + "\n" + s[j:]
open(S + 'world81.js', 'w').write(s)
print('world81.js', len(s))
