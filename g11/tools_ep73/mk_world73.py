#!/usr/bin/env python3
# Derives g11/src/world73.js from world68.js (the floating country, the sky, the lane of Goshen, the camp, the seat of Moses, the people and the helpers) and replaces the Exodus 18 acts with the Exodus 23 acts
# (verse numbers after the NRSV-CE; the film follows the chapter and leaves some laws out): the laws go on at Sinai; do not repeat a false report, do not follow the crowd in doing wrong (23:1-2); do not twist justice against the poor in court, never take a bribe (23:2-3, 23:6-8);
# if you find your enemy's ox or donkey wandering, bring it back; if it has collapsed under its load, help lift it (23:4-5); you shall not oppress a foreigner, you were foreigners in Egypt (23:9); six years sow and harvest, in the seventh let the land lie fallow, that the poor may eat from it (23:10-11);
# work six days and rest on the seventh, that animals, servants and foreigners may be refreshed (23:12); three times a year keep a pilgrim feast: Unleavened Bread, the harvest, the Ingathering (23:14-17); the LORD sends an angel before them to guard them on the way: listen to him (23:20-21).
# (23:13, 23:18-19 and 23:22-33 are not in the film in words.)
# Cinematic interpretation (Scripture gives none of these): the mud-brick lane of houses (the court, the neighbors, the rest of the seventh day), the field of grain with its sheaves and its wild growth, the bench and the pouch, the sacks on the donkey, the three offerings, the pillar of light for the angel, the cool light of the report that passes from head to head, the seat of Moses and the people in an arc before him, how the people look and what they do.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep73/'
s = open(S + 'world68.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
HDR = [x for x in open(T + 'mk_world73.py').read().split('\n') if x.startswith('# ')]
hdr = ['// ' + x[2:] for x in HDR[:6]] + ["// (the terrain, the sky, the people and the helpers are those of Episodes 60-71)"]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'MORN': '#f0d0a8', 'HAZE': '#e6d8c0', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'COLD': '#dcd0c0', 'SUNSET': '#e8a078'}
CE = {'MORN': '#6a5848', 'HAZE': '#7a6a58', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'COLD': '#6a5c52', 'SUNSET': '#7a5648'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'COLD': ['#5a6a98', '#d8b898'], 'SUNSET': ['#6a7ab8', '#f4b078']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[90, '#e8a078']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[90, '#7a5648']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]
s = rep(s, "  // ---- Exodus 18 (18:1-27)", "  // ---- Exodus 23 (23:1-21)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning on the hill, the gold of the meeting and the meal, the morning of the second day, the sunset of the long day of judging", "  const nightF = t => 0;   // daylight throughout: the morning of the laws, the gold of the lane and the field, the warm light of the camp, the glow of the pillar of light at the end")
s = rep(s, "    // ---- Exodus 18\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 23\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'none'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 18)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("  // ---- Exodus 18: the camp of Israel at the mountain of God")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("\n  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD and 'const mkBundle' in HEAD and 'const HOUSES' in HEAD
OCC = [x for x in blk.split('\n') if x.startswith("  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(")]; assert len(OCC) == 1
CRACKS = blk[blk.index("  // ---- the dry floor of the basin"):blk.index("  // ---- the tents of the camp")]
TENTS = blk[blk.index("  // ---- the tents of the camp"):blk.index("  // ---- Jethro (priest of Midian")]
SEATC = blk[blk.index("  // ---- the seat of Moses (18:13)"):blk.index("\n  const exoProps = t => {")].replace("(18:13): a flat stone at the east end of the line", "(Exodus 23): a flat stone")
assert 'const seatM' in SEATC and 'const CTE' in TENTS and 'const CMT' in TENTS
EHEAD = blk[blk.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):blk.index("    // the light of the LORD on Jethro while he says")]

PLACES = r"""  // ---- the places (Exodus 23)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (no walled town)
"""
NEWOBJ = open(T + 'newobj73.js').read()
NEWOBJ = NEWOBJ.replace('@@OCC@@\n', OCC[0] + '\n').replace('@@CRACKS@@\n', CRACKS).replace('@@TENTS@@\n', TENTS).replace('@@SEAT@@\n', SEATC + '\n')
LFP = {'hall': (7.2, 1.4, 6.9, 1.7), 'report': (6.0, 1.2, 8.3, 1.6), 'crowd': (5.8, 1.3, 8.6, 1.5), 'court': (-3.9, 1.2, 5.6, 1.6), 'bribe': (-3.9, 1.1, 5.3, 1.6), 'stray': (-3.2, 1.3, 5.7, 1.5), 'return': (-3.0, 1.2, 5.5, 1.6),
       'fallen': (-3.4, 1.2, 5.5, 1.7), 'stranger': (8.6, 1.3, 10.7, 1.6), 'egypt': (8.4, 1.3, 10.6, 1.6), 'harvest': (-5.6, 1.3, 11.4, 1.6), 'fallow': (-5.6, 1.4, 11.6, 1.5), 'gleaning': (-5.4, 1.3, 11.4, 1.6),
       'work': (-4.0, 1.3, 5.7, 1.6), 'rest': (-4.0, 1.2, 5.5, 1.6), 'pilgrims': (6.2, 1.3, 8.6, 1.5), 'feasts': (6.9, 1.2, 8.4, 1.7), 'angel': (6.0, 1.4, 8.3, 1.2), 'follow': (6.4, 1.6, 8.6, 1.3)}
assert list(LFP) == SHOT_IDS
LF = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
assert NEWOBJ.count('@@HEAD@@') == 1 and NEWOBJ.count('@@LF@@') == 1
NEWOBJ = NEWOBJ.replace('@@HEAD@@\n', EHEAD).replace('@@LF@@', LF)
assert '@@' not in NEWOBJ, NEWOBJ[NEWOBJ.index('@@'):][:40]
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data73.py)"
ACTS = open(T + 'acts73.js').read(); assert ACTS.count('@@SH@@') == 1
ACTS = ACTS.replace('@@SH@@', SH)

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world73.js', 'w').write(s)
print('world73.js', len(s))
