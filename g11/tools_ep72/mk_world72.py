#!/usr/bin/env python3
# Derives g11/src/world72.js from world68.js (the floating country, the sky, the lane of Goshen, the camp, the seat of Moses, the people and the helpers) and replaces the Exodus 18 acts with the Exodus 22 acts
# (verse numbers after the NRSV-CE; the film follows the chapter and leaves some laws out): the LORD gave Moses more laws for his people; a thief must pay back what he took (22:1-4); animals that graze in a neighbor's field, or a fire that spreads and burns his grain: the one who caused it makes it good (22:5-6);
# goods left in someone's care that go missing: he swears before God that he did not take them (22:7-11); you shall not oppress a foreigner, for you were foreigners in Egypt (22:21); you shall not abuse any widow or orphan, if they cry out to me I will surely listen (22:22-23);
# when you lend money to a poor neighbor, do not charge interest (22:25); if you take a neighbor's cloak as a pledge, return it before sunset, for it is his only covering for sleeping; if he cries out to me, I will listen, for I am compassionate (22:26-27).
# (22:11-20, 22:24 and 22:28-31 are not in the film in words.)
# Cinematic interpretation (Scripture gives none of these): the mud-brick lane of houses (the settled life the laws look ahead to), the field of grain with its small fire, the sheep, the sheaves, the jar, the mat with the coins, the cloak, the shaft of light, the seat of Moses and the people in an arc before him, how the people look and what they do.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep72/'
s = open(S + 'world68.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
HDR = [x for x in open(T + 'mk_world72.py').read().split('\n') if x.startswith('# ')]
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
s = rep(s, "  // ---- Exodus 18 (18:1-27)", "  // ---- Exodus 22 (22:1-27)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning on the hill, the gold of the meeting and the meal, the morning of the second day, the sunset of the long day of judging", "  const nightF = t => 0;   // daylight throughout: the morning of the laws, the gold of the lane and the field, the warm light of the camp, the sunset of the cloak")
s = rep(s, "    // ---- Exodus 18\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 22\n    thr.visible = false; exoProps(t);")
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
SEATC = blk[blk.index("  // ---- the seat of Moses (18:13)"):blk.index("\n  const exoProps = t => {")].replace("(18:13): a flat stone at the east end of the line", "(Exodus 22): a flat stone")
assert 'const seatM' in SEATC and 'const CTE' in TENTS and 'const CMT' in TENTS
EHEAD = blk[blk.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):blk.index("    // the light of the LORD on Jethro while he says")]

PLACES = r"""  // ---- the places (Exodus 22)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (no walled town)
"""
NEWOBJ = open(T + 'newobj72.js').read()
NEWOBJ = NEWOBJ.replace('@@OCC@@\n', OCC[0] + '\n').replace('@@CRACKS@@\n', CRACKS).replace('@@TENTS@@\n', TENTS).replace('@@SEAT@@\n', SEATC + '\n')
LFP = {'hall': (7.2, 1.4, 6.9, 1.7), 'thief': (-3.2, 1.3, 5.4, 1.6), 'graze': (-5.4, 1.3, 10.8, 1.6), 'fire': (-4.6, 1.3, 10.6, 1.2), 'good': (-3.6, 1.2, 9.9, 1.6), 'care': (-4.0, 1.1, 4.9, 1.6),
       'swear': (-4.0, 1.1, 4.9, 1.6), 'turn': (5.5, 1.8, 9.8, 1.5), 'stranger': (8.6, 1.3, 10.7, 1.6), 'egypt': (8.4, 1.3, 10.6, 1.6), 'widow': (4.6, 1.2, 9.8, 1.7), 'cry': (4.6, 1.1, 9.9, 1.5),
       'listen': (4.6, 1.2, 9.9, 1.6), 'lend': (-3.4, 1.2, 5.3, 1.7), 'pledge': (-3.5, 1.2, 5.1, 1.7), 'sunset': (-3.4, 1.3, 4.9, 1.7), 'sleep': (-4.3, 1.1, 4.9, 1.5), 'cry2': (-4.3, 1.1, 4.8, 1.5), 'equal': (5.8, 1.5, 10.5, 1.7)}
assert list(LFP) == SHOT_IDS
LF = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
assert NEWOBJ.count('@@HEAD@@') == 1 and NEWOBJ.count('@@LF@@') == 1
NEWOBJ = NEWOBJ.replace('@@HEAD@@\n', EHEAD).replace('@@LF@@', LF)
assert '@@' not in NEWOBJ, NEWOBJ[NEWOBJ.index('@@'):][:40]
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data72.py)"
ACTS = open(T + 'acts72.js').read(); assert ACTS.count('@@SH@@') == 1
ACTS = ACTS.replace('@@SH@@', SH)

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world72.js', 'w').write(s)
print('world72.js', len(s))
