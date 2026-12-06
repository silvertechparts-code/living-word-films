#!/usr/bin/env python3
# Derives g11/src/world76.js from world70.js (Mount Sinai in the terrain, the cloud, the smoke, the fire, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 26 acts
# (verse numbers after the NRSV-CE; the film follows the chapter): the tent itself: ten sheets of fine twisted linen, with blue, purple and crimson yarns and cherubim woven in (26:1-6); eleven sheets of goat hair over it (26:7-13); a covering of tanned rams' skins (26:14);
# upright frames of acacia wood, overlaid with gold, on silver bases, joined by bars (26:15-29); set up the tent according to the pattern shown you on the mountain (26:30); the veil of blue, purple and crimson with cherubim woven in, on four gold-covered columns, which divides the holy place from the most holy place (26:31-33);
# the ark of the covenant in the most holy place with its cover (26:34); the table on the north side and the lampstand on the south (26:35); the screen for the entrance on five gold-covered columns (26:36-37). (the cubits, the loops and clasps, the tenons and the 48 bases are not in the film: the narration shortens them.)
# Cinematic interpretation (Scripture gives measures, not pictures): the proportions, the colors and the weaving of the sheets, the pixel-woven cherubim, the lifting of the roof so that the inside can be seen, the terrace of pale stone (Exodus 25), the six craftsmen who watch, the light, the loaves on the table (Exodus 25) and the cherubim on the cover (Exodus 25),
# the glow that shows the two rooms, the dusk at the end, how Moses and the men look and what they do.
# The cloud and the glow over Sinai stay from Exodus 24:15-18, where Moses is on the mountain.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import PLACE, B, SHOT_IDS, RUNS, INTER
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep76/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world76.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:7]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-75)'] + L[k:])

# ---- no lightning and no horn in this episode
i = s.index("  const FLS = "); j = s.index('\n', i)
s = s[:i] + "  const FLS = [], BOLT = [], RINGS = [];                                   // (no lightning in this episode)" + s[j:]

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'FIRE': '#3a2220', 'DUSK': '#2a2238'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'FIRE': ['#242a48', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60']}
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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => .55 * smooth(58.6, 62.4, t);   // the dusk at the end: the first stars")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 26 (26:1-37)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 26\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'linen', 'yarn', 'woven', 'goat', 'skins', 'frames', 'gold', 'bases', 'bars', 'veil', 'columns', 'divide', 'ark', 'table', 'lampstand', 'screen'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- exoProps: the voice (it is the LORD who speaks the whole time), the lamps of the camp, the fill light, the limit, the cloud (it stays), and the objects of the sanctuary
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[0.3, 2.9], [26.0, 31.3]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t);", "const kl = smooth(58.6, 60.2, t);")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'linen': (8.0, 1.7, 6.9, 1.7), 'yarn': (8.0, 1.5, 6.6, 1.7), 'woven': (7.8, 1.2, 6.4, 1.8), 'goat': (8.0, 1.7, 6.9, 1.6), 'skins': (8.0, 1.7, 6.9, 1.6),
       'frames': (8.0, 1.9, 7.2, 1.5), 'gold': (8.0, 1.6, 6.9, 1.6), 'bases': (8.0, 1.2, 6.7, 1.7), 'bars': (8.0, 1.6, 7.0, 1.6), 'setup': (8.0, 2.4, 7.8, 1.4), 'mountain': (7.0, 3.0, 8.5, 1.0),
       'veil': (10.0, 1.5, 5.0, 1.8), 'columns': (10.0, 1.3, 5.0, 1.8), 'divide': (9.9, 2.2, 5.0, 1.8), 'ark': (8.6, 1.2, 5.0, 1.9), 'table': (9.4, 1.3, 4.6, 1.8), 'lampstand': (9.4, 1.3, 5.3, 1.8),
       'screen': (10.4, 1.4, 5.0, 1.5), 'entrance': (10.2, 1.6, 5.8, 1.1)}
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
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data76.py)\n" + "  const INTER = %s;   // the shots with the roof lifted away (cutaway: the inside of the tent)\n" % ('[' + ', '.join("'%s'" % n for n in INTER) + ']')
NEWOBJ = open(T + 'newobj76.js').read(); assert NEWOBJ.count('@@SH@@\n') == 1
NEWOBJ = NEWOBJ.replace('@@SH@@\n', SH)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo26(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the subject); the pool, the stones and the cloths on the ground stay
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the terrace of pale stone is level: the stage's ground (gAt, for the people and the camera) is its floor
TER = """const TC0 = [8.0, 4.95], TPX = 1.5, TPZ = 1.25;   // the terrace of pale stone (Exodus 25): centre, half length, half width
const TFY = (() => { let m = -9; for (let i = 0; i <= 10; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(TC0[0] - TPX + 2 * TPX * i / 10, TC0[1] - TPZ + 2 * TPZ * j / 8)); return m; })() + .05;
const gAt = (x, z) => (Math.abs(x - TC0[0]) < TPX && Math.abs(z - TC0[1]) < TPZ) ? TFY : hC(x, z);"""
s = rep(s, "const gAt = hC;", TER)

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts76.js').read() + "\n" + s[j:]
open(S + 'world76.js', 'w').write(s)
print('world76.js', len(s))
