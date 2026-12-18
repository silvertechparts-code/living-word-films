#!/usr/bin/env python3
# Derives g11/src/world92.js from world91.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-91) and replaces the objects and acts of the previous chapter with those of Leviticus 2 (2:1-16).
# Leviticus 2, the grain offering: when anyone brings a grain offering to the LORD, the offering is of fine flour; the giver pours oil on it and puts frankincense on it (2:1) and brings it to Aaron's sons the priests; one takes a handful of the flour and oil with all the frankincense and burns it on the altar as its token portion (2:2);
# what is left belongs to Aaron and his sons, a most holy part of the LORD's offerings by fire (2:3); the grain offering baked in an oven (2:4), on a griddle (2:5) or in a pan (2:7), always of fine flour without leaven, mixed with oil, broken in pieces and oil poured on it (2:6); no leaven and no honey (2:11); the salt of the covenant of your God (2:13);
# the grain offering of firstfruits: new grain, roasted, crushed, with oil and frankincense, and the priest burns the token portion (2:14-16). Cinematic interpretation (Scripture gives none of the pictures): the offering board, the bowl, the jug, the oven, the griddle, the pan, the loaves, the mortar, the salt and the sheaf; who does what and where they stand.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep92')
import data92 as DD
from data92 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep92/'
s = open(S + 'world91.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world92.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-91)'] + L[k:])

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

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episode 91 (lines 676-765 of world91.js), the rest is new (newobj_tail92.js)
D92 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T', 'BP', 'OVEN', 'GRID', 'PAN', 'SHEAF']})
W91 = open(S + 'world91.js').read().split('\n')
a0 = [n for n, x in enumerate(W91) if x.startswith('  const D91 = ')][0]
a1 = [n for n, x in enumerate(W91) if x.startswith('  // ---------------- Leviticus 1 (1:1-17): the altar of burnt offering')][0]
CARRY = W91[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 2 (2:1-16). The grain offering: the offering of fine flour with oil and frankincense (2:1), the token portion that the priest burns on the altar (2:2), what is left for Aaron and his sons (2:3), the baking in an oven, on a griddle and in a pan (2:4-7),',
        '  // no leaven and no honey (2:11), the salt of the covenant (2:13) and the grain offering of the firstfruits, roasted, crushed, with oil and frankincense (2:14-16).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the offering board, the bowl, the jug, the oven, the griddle, the pan, the loaves, the mortar, the salt, the sheaf, and who stands where.',
        '  const D92 = __D92__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail92.js').read()
NEWOBJ = NEWOBJ.replace('__D92__', D92).replace('D91.', 'D92.')
assert 'D91' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D91' in l]
i = s.index("  // ---- Leviticus 1 (1:1-17). The LORD called Moses"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 1 (1:1-17)\n", "  // ---- Leviticus 2 (2:1-16)\n")
s = rep(s, "    // ---- Leviticus 1\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 2\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo91(t);", "    exo92(t);")
s = rep(s, "    post91(t);   // (after the hiding of the figures that block the camera)", "    post92(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (4.0, 1.0, 10.6, 1.2), 'told': (3.9, .8, 10.4, 1.3), 'grain': (4.7, .9, 11.5, 1.4), 'flour': (2.6, .7, 11.3, 1.5), 'oil': (2.6, .7, 11.3, 1.5), 'frank': (2.6, .7, 11.3, 1.5),
       'brings': (2.9, .9, 11.4, 1.5), 'sons': (4.0, 1.0, 11.0, 1.5), 'handful': (3.55, .8, 10.9, 1.5), 'frank2': (3.55, .8, 10.9, 1.5), 'altar': (4.0, .9, 10.9, 1.2), 'rest': (3.8, .9, 11.0, 1.4),
       'holy': (4.4, .9, 11.0, 1.5), 'fire': (4.0, .8, 10.8, .8), 'oven': (5.15, .6, 11.5, 1.5), 'griddle': (5.8, .6, 11.5, 1.5), 'pan': (6.4, .6, 11.5, 1.5), 'unleav': (2.6, .7, 11.3, 1.5),
       'noleav': (2.6, .7, 11.3, 1.5), 'leaven': (2.6, .7, 11.3, 1.5), 'salt': (2.6, .7, 11.3, 1.5), 'covenant': (3.3, .8, 11.2, 1.4), 'first': (5.5, .9, 12.2, 1.5), 'roasted': (5.8, .6, 11.6, 1.5),
       'crushed': (6.4, .6, 11.6, 1.5), 'priest': (3.7, .8, 10.9, 1.5), 'frank3': (4.0, .9, 10.9, 1.2), 'lord': (4.0, 1.3, 11.8, 1.2)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 1)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts92.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo91|post91|\bqBowl\b|\bqTorch\b|\bqTG\b|\bqRope|\bqDrp\b|\bqPcs\b|\bqBD\b|\bBULL\b|\bAN_H\b|\bAN_F\b|\bBU2\b|\bRM2\b|\bLB2\b|\bGT2\b|\bRAM\b|\bmkRam\b|D91', l)]
assert not bad, bad[:6]
open(S + 'world92.js', 'w').write(s)
print('world92.js', len(s))
