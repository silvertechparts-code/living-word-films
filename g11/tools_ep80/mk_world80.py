#!/usr/bin/env python3
# Derives g11/src/world80.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 30 acts
# (verse numbers after the NRSV-CE; the film follows the chapter): the altar of incense, acacia wood overlaid with gold, in front of the veil; Aaron burns incense on it every morning and every evening (30:1-10); the census: every one numbered, twenty years old or more, gives a half-shekel as a ransom for his life, the rich no more and the poor no less, for the service of the tent of meeting (30:11-16);
# the bronze basin of water between the tent and the altar, in which Aaron and his sons wash their hands and their feet before they serve (30:17-21); the holy anointing oil of myrrh, cinnamon, fragrant cane and cassia with olive oil (30:22-25), with which the tent, the ark, the altars and the priests are anointed, and whatever touches them becomes holy (30:26-33);
# the incense of storax, onycha, galbanum and frankincense in equal parts, some of it ground fine and put before the covenant in the tent of meeting (30:34-38).
# Cinematic interpretation (Scripture gives the rules and the recipes, not the pictures): how the altar, the table of the census, the basin, the bowls of the spices and the smoke look, the queue of the men, the coins, the water, the oil, the warm light of what is made holy, the heaps that become equal, the night at the end. The tent, the court and the altar of Exodus 26-27 and the garments of Exodus 28 are finished.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep80')
from data80 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep80/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world80.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:6]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-76)'] + L[k:])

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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => .8 * smooth(56.5, 59.5, t);   // the night at the end: the stars")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 30 (30:1-38)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 30\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- exoProps: the voice (it is the LORD who speaks the whole time), the lamps of the camp, the fill light, the limit, the cloud (it stays), and the objects of the sanctuary
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[0.3, 2.3]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t);", "const kl = smooth(56.0, 59.0, t);")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'altar': (8.6, .9, 5.1, .6), 'incense': (8.7, .9, 5.3, .6), 'count': (5.2, 1.6, 7.6, 1.5), 'coin': (5.2, 1.4, 7.4, 1.5), 'ransom': (5.0, 1.3, 7.4, 1.5), 'rich': (5.2, 1.3, 7.2, 1.6), 'service': (4.4, 1.4, 6.8, 1.5),
       'basin': (9.9, 1.2, 5.7, 1.5), 'wash': (9.9, 1.2, 5.6, 1.6), 'oil': (10.4, 1.5, 5.8, 1.3), 'spices': (10.6, 1.5, 5.8, 1.3), 'tent': (9.6, 1.4, 5.5, 1.5), 'ark': (8.6, .9, 4.9, .6),
       'priests': (9.7, 1.0, 5.4, 1.7), 'recipe': (10.4, 1.5, 5.8, 1.3), 'four': (10.6, 1.5, 5.8, 1.3), 'grind': (10.6, 1.5, 5.8, 1.3), 'covenant': (8.7, .9, 5.3, .6), 'night': (10.2, 1.6, 5.8, 1.1)}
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
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data80.py)\n" + "  const INTER = %s;   // the shots with the roof lifted away (cutaway: the inside of the tent)\n" % ('[' + ', '.join("'%s'" % n for n in INTER) + ']')
NEWOBJ = open(T + 'newobj80.js').read(); assert NEWOBJ.count('@@SH@@\n') == 1
NEWOBJ = NEWOBJ.replace('@@SH@@\n', SH)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo30(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject); the pool, the stones and the cloths on the ground stay
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the terrace of pale stone is level: the stage's ground (gAt, for the people and the camera) is its floor
TER = """const TC0 = [8.0, 4.95], TPX = 1.5, TPZ = 1.25;   // the terrace of pale stone (Exodus 25): centre, half length, half width
const CX0 = 6.3, CX1 = 12.5, CZ0 = 3.2, CZ1 = 6.7;   // the court of the tent (Exodus 27): west, east, north and south posts
const TFY = (() => { let m = -9; for (let i = 0; i <= 16; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(CX0 - .04 + (CX1 + .9 - CX0 + .04) * i / 16, CZ0 + (CZ1 - CZ0) * j / 8)); return m; })() + .06;
const WKP = [9.4, 8.0];   // the workshop (Exodus 28:3): a floor of beaten earth south of the court
const WKY = (() => { let m = -9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8)); return m; })() + .05;
const gAt = (x, z) => (Math.abs(x - TC0[0]) < TPX && Math.abs(z - TC0[1]) < TPZ) ? TFY : (x > CX0 - .35 && x < CX1 + .9 && z > CZ0 - .35 && z < CZ1 + .35) ? TFY - .02 : (Math.abs(x - WKP[0]) < 1.3 && Math.abs(z - WKP[1]) < .95) ? WKY : hC(x, z);"""
s = rep(s, "const gAt = hC;", TER)

# ---- props held in the hands are placed after the actor loop (a pure function of t)
s = rep(s, "    // ---- the donkeys", "    post80(t);   // (after the hiding of the figures that block the camera, so that a hidden carrier shows no jar)\n    // ---- the donkeys")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts80.js').read() + "\n" + s[j:]
open(S + 'world80.js', 'w').write(s)
print('world80.js', len(s))
