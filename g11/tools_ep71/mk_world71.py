#!/usr/bin/env python3
# Derives g11/src/world71.js from world68.js (the floating country, the sky, the lane of Goshen, the camp, the walled town, the seat of Moses, the people and the helpers) and replaces the Exodus 18 acts with the Exodus 21 acts
# (verse numbers after the NRSV-CE; the film follows the chapter and leaves some laws out): the LORD gave Moses laws to set before the people (21:1); a Hebrew slave serves six years and goes out free in the seventh, owing nothing (21:2);
# a daughter sold as a slave does not go free as the men do (21:7); if her master withholds food, clothing or marriage rights she may leave without payment (21:10-11); whoever strikes a man so that he dies shall be put to death; whoever did not lie in wait, but God let it happen, may flee to a place the LORD will appoint (21:12-14);
# a quarrel in which a man is hurt: the attacker pays for his loss of time and has him thoroughly healed (21:18-19); a slave who dies under the rod: the act is avenged; if he lives a day or two, the master is not punished, the slave is his property (21:20-21);
# men who fight and strike a pregnant woman so that she miscarries, but no further harm follows: the offender pays what her husband demands; if harm follows, life for life, eye for eye (21:22-25); a master who strikes out the eye or the tooth of his slave lets him go free (21:26-27).
# (21:3-6, 21:8-9, 21:10 as a condition, 21:15-17, 21:28-36 and 21:37 are not in the film in words.)
# Cinematic interpretation (Scripture gives none of these): the mud-brick lane of houses (the settled life the laws look ahead to), the walled town with its gate (the place of refuge), the mats, the coins, the balance, the bowl, the rod and the bandage, the seat of Moses and the people in an arc before him, how the people look and what they do.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep71/'
s = open(S + 'world68.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
HDR = [x for x in open(T + 'mk_world71.py').read().split('\n') if x.startswith('# ')]
hdr = ['// ' + x[2:] for x in HDR[:6]] + ["// (the terrain, the sky, the people and the helpers are those of Episodes 60-70)"]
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
s = rep(s, "  // ---- Exodus 18 (18:1-27)", "  // ---- Exodus 21 (21:1-27)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning on the hill, the gold of the meeting and the meal, the morning of the second day, the sunset of the long day of judging", "  const nightF = t => 0;   // daylight throughout: the morning of the laws, the gold of the lane and of the meeting ground, the cold light of the rod, the sunset of the slave who goes free")
s = rep(s, "    // ---- Exodus 18\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 21\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'kill', 'scale'")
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
SEATC = blk[blk.index("  // ---- the seat of Moses (18:13)"):blk.index("\n  const exoProps = t => {")].replace("(18:13): a flat stone at the east end of the line", "(Exodus 21): a flat stone")
assert 'const seatM' in SEATC and 'const CTE' in TENTS and 'const CMT' in TENTS
EHEAD = blk[blk.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):blk.index("    // the light of the LORD on Jethro while he says")]

PLACES = r"""  // ---- the places (Exodus 21)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = ['refuge'];                                                      // the walled town is the place of refuge (21:13)
"""
NEWOBJ = open(T + 'newobj71.js').read()
NEWOBJ = NEWOBJ.replace('@@OCC@@\n', OCC[0] + '\n').replace('@@CRACKS@@\n', CRACKS).replace('@@TENTS@@\n', TENTS).replace('@@SEAT@@\n', SEATC + '\n')
assert '@@' not in NEWOBJ, NEWOBJ[NEWOBJ.index('@@'):][:40]
LFP = {'hall': (7.2, 1.4, 6.9, 1.7), 'work': (-3.2, 1.3, 5.4, 1.6), 'free': (-3.6, 1.3, 5.4, 1.6), 'daughter': (-4.0, 1.1, 4.9, 1.6), 'denied': (-4.0, 1.1, 4.9, 1.6), 'leave': (-3.2, 1.3, 5.2, 1.6),
       'kill': (7.3, 1.3, 6.8, 1.7), 'refuge': (4.5, 1.4, 1.4, 1.6), 'hurt': (3.6, 1.3, 9.6, 1.7), 'pay': (4.0, 1.2, 9.6, 1.7), 'rod': (-3.6, 1.1, 4.8, 1.5), 'avenge': (7.3, 1.3, 6.8, 1.7),
       'day': (-4.2, 1.2, 5.0, 1.6), 'property': (-4.2, 1.2, 4.9, 1.6), 'miscarry': (2.4, 1.2, 8.8, 1.7), 'husband': (3.4, 1.2, 8.6, 1.7), 'scale': (7.3, 1.2, 6.9, 1.7), 'eye': (-4.2, 1.2, 5.0, 1.6), 'out': (-2.8, 1.3, 5.2, 1.7)}
assert list(LFP) == SHOT_IDS
LF = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
EXOPROPS = open(T + 'exoprops71.js').read(); assert EXOPROPS.count('@@HEAD@@') == 1 and EXOPROPS.count('@@LF@@') == 1
EXOPROPS = EXOPROPS.replace('@@HEAD@@\n', EHEAD).replace('@@LF@@', LF)
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data71.py)"
ACTS = open(T + 'acts71.js').read(); assert ACTS.count('@@SH@@') == 1
ACTS = ACTS.replace('@@SH@@', SH)

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world71.js', 'w').write(s)
print('world71.js', len(s))
