#!/usr/bin/env python3
# Derives g11/src/world98.js from world97.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-97) and replaces the objects and acts of the previous chapter with those of Leviticus 8.
# Leviticus 8 (NRSV-CE 8:1-36): the LORD tells Moses to gather the community at the tent of meeting and to bring Aaron and his sons, their garments, the anointing oil, a bull, two rams and a basket of bread (8:1-3); Moses washes Aaron and his sons (8:6) and dresses Aaron in the tunic, the sash, the robe, the ephod and the breastpiece (8:7-8),
# sets the turban on his head with the gold plate in front (8:9), anoints the tabernacle and all in it (8:10-11), pours oil on Aaron's head to consecrate him (8:12) and clothes Aaron's sons in tunics, sashes and headbands (8:13); the offerings are made and Moses touches Aaron's right ear, right thumb and right big toe with blood from the ram of ordination (8:14-24);
# he sprinkles Aaron, his sons and their garments with oil and blood and consecrates them (8:30); they stay at the entrance of the tent of meeting for seven days and Aaron and his sons do all the LORD commanded (8:31-36). Cinematic interpretation (Scripture gives none of the pictures): the stage, the row, the cloth with the garments, the jars, the glow, the marks, the drops, the seven lights, the walking; no animal is killed and no blood is poured.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep98')
import data98 as DD
from data98 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep98/'
s = open(S + 'world97.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world98.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-97)'] + L[k:])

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

# ---- the seven nights: stars and the moon (the moon height per shot is in MOOND)
s = rep(s, "  const nightF = t => ON(t, 22.6, 22.95, 24.5, 24.9);", "  const nightF = t => ON(t, 56.4, 56.8, 58.2, 58.7);")
s = rep(s, "  const MOOND = { morning: 14 };", "  const MOOND = { seven: 14 };")

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-97 (the carried lines of world97.js), the rest is new (newobj_tail98.js)
D98 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W97 = open(S + 'world97.js').read().split('\n')
a0 = [n for n, x in enumerate(W97) if x.startswith('  const D97 = ')][0]
a1 = [n for n, x in enumerate(W97) if x.startswith('  // ---------------- Leviticus 7 (NRSV-CE 7:1-38)')][0]
CARRY = W97[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 8 (NRSV-CE 8:1-36). The LORD tells Moses to gather the community at the tent of meeting and to bring Aaron and his sons, their garments, the anointing oil, a bull, two rams and a basket of bread (8:1-3); Moses washes Aaron and his sons (8:6), dresses Aaron (8:7-9), anoints the tabernacle and all in it (8:10-11) and pours oil on Aaron\'s head (8:12), clothes his sons (8:13);',
        '  // the offerings are made and with blood from the ram of ordination Moses touches Aaron\'s right ear, right thumb and right big toe (8:14-24); he sprinkles Aaron, his sons and their garments with oil and blood (8:30); they stay at the entrance of the tent of meeting for seven days and do all the LORD commanded (8:31-36).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the stage, the row, the cloth with the garments, the jars, the glow of the oil, the marks, the drops, the seven lights, and who stands where; no animal is killed and no blood is poured.',
        '  const D98 = __D98__;']
NEWOBJ = '\n'.join(HEAD + [x.replace('D97', 'D98') for x in CARRY]) + '\n' + open(T + 'newobj_tail98.js').read()
NEWOBJ = NEWOBJ.replace('__D98__', D98).replace('D97.', 'D98.')
assert 'D97' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D97' in l]
i = s.index("  // ---- Leviticus 7 (NRSV-CE 7:1-38). The law of the guilt offering"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 7 (7:1-38)\n", "  // ---- Leviticus 8 (8:1-36)\n")
s = rep(s, "    // ---- Leviticus 7\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 8\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo97(t);", "    exo98(t);")
s = rep(s, "    post97(t);   // (after the hiding of the figures that block the camera)", "    post98(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (3.1, .7, 11.3, 1.2), 'told': (3.8, .8, 10.2, 1.3), 'gather': (3.6, 1.0, 11.5, 1.2), 'aaron': (3.3, .9, 10.9, 1.3), 'garments': (3.1, .7, 11.2, 1.3), 'oilbull': (2.7, .8, 11.4, 1.3), 'ramsbread': (2.3, .8, 11.6, 1.3),
       'washed': (3.4, .8, 10.8, 1.1), 'dressed': (3.5, .8, 10.7, .9), 'tunicsash': (3.6, .8, 10.7, .75), 'robe': (3.6, .8, 10.7, .75), 'ephodbreast': (3.6, .8, 10.6, .6), 'turban': (3.6, .8, 10.6, .55), 'plate': (3.6, .8, 10.6, .55),
       'front': (3.6, .8, 10.9, .8), 'anoint': (3.5, .9, 10.8, 1.0), 'allinit': (3.8, .9, 10.8, 1.0), 'poured': (3.5, .8, 10.6, .65), 'onhead': (3.6, .8, 10.6, .55), 'consecrate': (3.5, 1.0, 11.0, 1.0),
       'sons': (2.5, .8, 10.7, 1.1), 'sashheads': (2.5, .8, 10.7, 1.1), 'offerings': (3.6, .9, 11.0, 1.0), 'ram': (3.2, .8, 11.0, 1.0), 'ear': (3.3, .7, 10.5, .5), 'thumb': (3.4, .7, 10.6, .5), 'toe': (3.4, .6, 10.6, .3),
       'sprinkled': (3.0, .9, 10.9, 1.0), 'garments2': (3.5, .8, 10.6, .6), 'oilblood': (3.4, .8, 10.6, .65), 'consecrated': (3.0, .9, 10.8, 1.1), 'stay': (3.1, .9, 10.2, 1.3), 'seven': (3.0, .7, 10.4, 1.0),
       'aaronsons': (2.9, .9, 10.2, 1.3), 'didall': (3.1, .9, 10.2, 1.3), 'reach': (4.0, 1.5, 12.0, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 7)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts98.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo97|post97|D97|Leviticus 7|z7[A-Z]|qHL|qHK', l)]
assert not bad, bad[:6]
open(S + 'world98.js', 'w').write(s)
print('world98.js', len(s))
