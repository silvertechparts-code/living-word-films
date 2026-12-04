#!/usr/bin/env python3
# Derives g11/src/world69.js from world68.js (the same floating country, the sky, the people and the helpers) and replaces the Exodus 18 acts with the Exodus 19 acts (NRSV-CE 19; the same events are 19:1-25 in the NABRE):
# in the third month after leaving Egypt Israel camped in the wilderness of Sinai, before the mountain (19:1-2); Moses went up to God, and the LORD called to him from the mountain: you saw what I did to Egypt and how I carried you on eagles' wings and brought you to myself (19:3-4);
# if you obey my voice and keep my covenant you shall be my treasured possession, a kingdom of priests and a holy nation (19:5-6); Moses called the elders and told them, and all the people answered together: everything the LORD has said we will do (19:7-8);
# the LORD told Moses to consecrate the people: wash their clothes and be ready on the third day (19:10-11); set limits around the mountain: no one may touch it (19:12); only when the ram's horn sounds may they go up (19:13);
# on the morning of the third day there was thunder and lightning, a thick cloud on the mountain and a very loud trumpet blast, and all the people in the camp trembled (19:16); Mount Sinai was wrapped in smoke because the LORD had come down upon it in fire, and the whole mountain shook (19:18); the trumpet grew louder and louder; Moses spoke and God answered him in thunder (19:19).
# (19:9, 19:14-15, 19:17, 19:20-25 are not in the film in words.)
# Cinematic interpretation (Scripture gives none of these): the shape of the mountain, the climb, the ledge and the shaft of light, the camp and its places, the pool where they wash, the stakes and rope of the limit, the horn, the colour and shape of the cloud, the smoke and the fire, the bolts, the shock of the horn, the stones that fall.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep69')
from data69 import PLACE, B, FLS, BOLT, RINGS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep69/'
s = open(S + 'world68.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = [x[2:] if False else x for x in open(T + 'mk_world69.py').read().split('\n')[1:8]]
hdr = ['// ' + x[2:] if x.startswith('# ') else x for x in hdr]
hdr = [h for h in hdr if h.startswith('//')]
hdr[0] = "// Episode 69: Exodus 19 (NRSV-CE; the same events are 19:1-25 in the NABRE). " + hdr[0][len('// Derives g11/src/world69.js from world68.js (the same floating country, the sky, the people and the helpers) and replaces the Exodus 18 acts with the Exodus 19 acts (NRSV-CE 19; the same events are 19:1-25 in the NABRE):'):].strip()
hdr = hdr[:6] + ["// (the sky, the people and the helpers are those of Episodes 60-68)"]
s = '\n'.join(hdr + L[5:])

# ---- Mount Sinai rises in the terrain: a cone with a ragged skirt, two shoulders, a flat ledge high on the south-west flank and the zig-zag climb that leads to it
s = rep(s, "const HILLS = [[-10.5, -5, 1.1, 6], [-11.5, 8, .8, 5], [11.8, -5.4, 1.5, 3.8], [3.5, -10.5, 1.1, 5], [12.9, 6.6, .55, 3.0], [-2, -10.8, 1.2, 4], [.2, 10.8, 1.0, 4], [-8.5, 9.4, .8, 3.6]];",
 "const HILLS = [[-10.5, -5, 1.1, 6], [-11.5, 8, .8, 5], [11.8, -5.4, 1.5, 3.8], [3.5, -10.5, 1.1, 5], [12.9, 6.6, .55, 3.0], [-2, -10.8, 1.2, 4], [.2, 10.8, 1.0, 4], [-8.5, 9.4, .8, 3.6], [10.4, 1.0, 2.5, 3.4], [4.2, -1.4, 2.1, 3.0]];\n"
 "const SINP = [7.2, -.6], SIR = 5.0, SIH = 4.6;                                           // Mount Sinai: its summit, the radius of its foot (x is stretched by 1/.9) and its height\n"
 "const sinH = (x, z) => { const dx = (x - SINP[0]) * .9, dz = z - SINP[1], d = Math.hypot(dx, dz) / SIR; if (d >= 1) return 0; const u = 1 - d, a = Math.atan2(dz, dx);\n"
 "  return SIH * Math.pow(u, 1.3) * (1 + (.12 * Math.sin(a * 5 + d * 5) + .07 * Math.sin(a * 9 - d * 8 + 1)) * smooth(.05, .35, d)) * (.94 + .1 * Math.sin(x * 2.7 + z * 2.1)); };\n"
 "const LEDP = [5.5, .5], LEDH = sinH(LEDP[0], LEDP[1]), WASH = [8.2, 8.4];                // the ledge where Moses stands before God; the washing place\n"
 "const CLIMB = [[5.7, 4.7], [4.6, 3.9], [5.5, 3.2], [4.5, 2.5], [5.4, 1.9], [4.6, 1.3], LEDP];   // the zig-zag climb")
s = rep(s, "const FLATS = [[CAMPC[0], CAMPC[1], .31, 4.8], [CITY[0], CITY[1], .33, 4.9], [EAST[0] + .6, EAST[1] - .6, .32, 3.2], [SEIR[0], SEIR[1], .98, 3.2], [HOR[0], HOR[1], .36, 2.4], [JC[0], JC[1], .31, 2.4], [CAN[0], CAN[1], .31, 2.9], [-4.6, 4.3, .31, 6.4]];",
 "const FLATS = [[CAMPC[0], CAMPC[1], .31, 4.8], [HOR[0], HOR[1], .36, 2.4], [JC[0], JC[1], .31, 2.4], [-4.6, 4.3, .31, 6.4], [LEDP[0], LEDP[1], LEDH, .9], [WASH[0], WASH[1], .3, 1.7]];")
s = rep(s, "  for (const [fx, fz, fh, fr] of FLATS)", "  h = Math.max(h, sinH(x, z));\n  for (const [fx, fz, fh, fr] of FLATS)")
s = rep(s, "  { const bm = smooth(1.13, .87, basinD(x, z)); h = lerp(h, SBH + .02 * Math.sin(x * 1.7 + z * 1.3), bm); }\n", "")
s = rep(s, "export const PATH = [[-6.0, .8], [-3.2, 1.2], [-1.0, 1.15], [.45, 1.2], [2.2, 1.0], [4.0, .6], [5.4, .25]];", "export const PATH = CLIMB;")
s = rep(s, "  b.lerp(C3('#a8583a'), .72 * smooth(6.8, 10.6, x) * smooth(.2, .5, y + .25)); b.lerp(C3('#b0683e')", "  b.lerp(C3('#b0683e')")
s = rep(s, "  b.lerp(C3('#c8a670'), .8 * smooth(3.4, 1.1, Math.hypot(x - CAN[0], z - CAN[1])));\n", "")
s = rep(s, "  const bd = basinD(x, z); b.lerp(C3('#d9c9a0'), .75 * smooth(1.3, 1.1, bd));\n",
 "  { const dm = Math.hypot((x - SINP[0]) * .9, z - SINP[1]); b.lerp(C3('#8e7258'), .7 * smooth(5.2, 3.0, dm)); b.lerp(C3('#6e5a4a'), .5 * smooth(2.6, 4.2, y)); }\n")
s = rep(s, "mkIslet(rng(9871), RIC, hC, gcC, 38, 118)", "mkIslet(rng(9871), RIC, hC, gcC, 46, 150)")

# ---- the light of the sky: one preset per run, a gradual darkening on the third morning, the flashes of the lightning (a flash is a short key of FLASH between two keys of the base light)
BASE = [(0.0, 'MORN'), (6.1, 'MORN'), (6.2, 'GOLD'), (28.7, 'GOLD'), (28.8, 'MORN'), (33.5, 'MORN'), (33.6, 'SUNSET'), (41.7, 'SUNSET'), (41.8, 'PRE'), (42.9, 'STORM'), (50.5, 'STORM'), (50.6, 'FIRE'), (60.5, 'FIRE'), (60.6, 'FIRE'), (90.0, 'FIRE')]
CL = {'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'SUNSET': '#e8a078', 'PRE': '#b8aeb0', 'STORM': '#6a7088', 'FIRE': '#8a5a48'}
CE = {'MORN': '#6a5848', 'GOLD': '#6a5a48', 'SUNSET': '#7a5648', 'PRE': '#4a4a58', 'STORM': '#2a2e40', 'FIRE': '#5a3028'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'SUNSET': ['#6a7ab8', '#f4b078'], 'PRE': ['#6a7898', '#c8b8a8'], 'STORM': ['#34406a', '#7a86a0'], 'FIRE': ['#242a48', '#b0603a'], 'FLASH': ['#c0cce8', '#e0e4f4']}
light_k = [(a, 'Dk(%s, ...%s)' % (a, p)) for a, p in BASE]; bg_k = [(a, "[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1])) for a, p in BASE]
cloud_k = [(a, "[%s, '%s']" % (a, CL[p])) for a, p in BASE]; cem_k = [(a, "[%s, '%s']" % (a, CE[p])) for a, p in BASE]
for tf in FLS:
    base = 'STORM' if tf < 50.55 else 'FIRE'
    for (tt, p) in ((round(tf - .06, 2), base), (tf, 'FLASH'), (round(tf + .16, 2), base)):
        light_k.append((tt, 'Dk(%s, ...%s)' % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning on the hill, the gold of the meeting and the meal, the morning of the second day, the sunset of the long day of judging", "  const nightF = t => 0;   // daylight throughout: the morning of the arrival, the gold of the climb, the morning of the washing, the sunset of the limit, the storm and the fire of the third day")
s = rep(s, "  // ---- Exodus 18 (18:1-27)", "  // ---- Exodus 19 (19:1-25)")
s = rep(s, "    // ---- Exodus 18\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 19\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'elders', 'horn', 'answerth'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the block of the acts
a0 = s.index("  // ---- the places (Exodus 18)"); b0 = s.index("  // ---- the cave of Machpelah")
i_head = s.index("  // ---- the land is still the land the locusts left bare"); i_new = s.index("  // ---- Exodus 18: the camp of Israel at the mountain of God")
i_exo = s.index("  const exoProps = t => {\n"); i_mid = s.index("  // ---- the people of the court"); i_acts = s.index("  // ================================ the acts (Exodus 18)")
assert a0 < i_head < i_new < i_exo < i_mid < i_acts < b0
HEAD = s[i_head:i_new].rstrip('\n') + '\n'
EHEAD = s[i_exo + len("  const exoProps = t => {\n"):s.index("    // the light of the LORD on Jethro while he says")]
assert 'water.visible = false' in EHEAD and 'hold(MO, 1, stMo' in EHEAD
MID = s[i_mid:i_acts].rstrip('\n') + '\n'
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD
PLACES = "  // ---- the places (Exodus 19)\n  const GOSID = [];                                                                // (no tents of Goshen)\n  const TOWNSID = [];                                                              // (the walled town is not in this episode)\n"
NEWOBJ = open(T + 'newobj69.js').read()
for k, v in (('@@FLS@@', FLS), ('@@BOLT@@', BOLT), ('@@RINGS@@', RINGS)):
    assert NEWOBJ.count(k) == 1, k; NEWOBJ = NEWOBJ.replace(k, repr(v))
EXOPROPS = open(T + 'exoprops69.js').read(); assert EXOPROPS.count('@@HEAD@@') == 1 and EXOPROPS.count('@@LF@@') == 1
LF = [(0.0, 6.0, 2.6, 8.0, 1.6), (4.1, 4.6, 1.6, 8.0, 1.7), (6.2, 4.4, 2.0, 4.6, 1.7), (9.5, 4.6, 'LEDY + 1.1', 2.0, 1.9), (13.8, 4.6, 'LEDY + 1.0', 1.8, 2.0), (17.5, 6.9, 1.5, 7.0, 1.8), (22.0, 6.4, 1.5, 6.6, 1.9), (24.8, 7.0, 1.6, 7.3, 1.9),
      (28.8, 8.2, 1.3, 9.9, 1.9), (33.6, 7.2, 1.6, 6.6, 1.9), (37.3, 6.3, 1.5, 6.6, 1.9), (41.8, 6.5, 2.0, 8.0, 1.2), (44.9, 7.0, 1.5, 7.5, 1.3), (47.1, 7.0, 1.5, 7.3, 1.5), (50.6, 7.2, 1.5, 5.6, 1.4), (54.6, 7.2, 1.2, 5.8, 1.6), (58.2, 7.2, 1.5, 7.5, 1.3)]
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % r for r in LF) + ']'
EXOPROPS = EXOPROPS.replace('@@HEAD@@\n', EHEAD).replace('@@LF@@', LFS)
ACTS = open(T + 'acts69.js').read()
new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]

# ---- update(): the light of the sky; the fire's light joins the lights of the stage
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
FIRE = "  const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];   // the third morning: the fire on the mountain, the sun a dull orange from the north\n"
NEWLIGHT = FIRE + ("  const light = [" + ', '.join([x[1] for x in light_k]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
s = rep(s, "pl: [...torchL, gateL, homeL, laneL, ...hallL], state }", "pl: [...torchL, gateL, homeL, laneL, ...hallL, fireL], state }")
HIDE = ("  // the leftovers of an earlier stage (a house with a courtyard, palms, the great oak, trees) lie in the far west of the island: not in this episode\n"
        "  for (let k = occ.length - 1; k >= 0; k--) { if (occ[k].m.position.x < -1.0) { ca.remove(occ[k].m); occ.splice(k, 1); } }\n"
        "  { const bb = new THREE.Box3(); g.updateMatrixWorld(true);\n"
        "    [ca, g].forEach(par => par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c); if (isFinite(bb.max.x) && bb.max.x < -1.0 && bb.max.x - bb.min.x < 6) c.visible = false; })); }\n")
s = rep(s, "  return { group: g, update, light, bg", HIDE + "  return { group: g, update, light, bg")
s = rep(s, "pWalls.S.visible = sid !== 'cell'; pWalls.E.visible = sid !== 'cell'; pBeam.visible = sid !== 'cell';", "pWalls.S.visible = pWalls.E.visible = pBeam.visible = false;   // (no prison yard in this episode)")
open(S + 'world69.js', 'w').write(s)
print('world69.js', len(s))
