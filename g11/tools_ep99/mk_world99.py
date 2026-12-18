#!/usr/bin/env python3
# Derives g11/src/world99.js from world98.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-98) and replaces the objects and acts of the previous chapter with those of Leviticus 9.
# Leviticus 9 (NRSV-CE 9:1-24): on the eighth day Moses calls Aaron, his sons and the elders of Israel (9:1); he tells Aaron to take a bull calf for a sin offering and a ram for a burnt offering, both without blemish (9:2), and the Israelites to bring their offerings, for today the LORD will appear to them (9:3-4);
# the community stands before the LORD, Moses: do as he commanded and his glory will appear to you (9:5-6); Aaron makes the offerings, first for himself, then for the people (9:7-21), raises his hands and blesses the people (9:22); Moses and Aaron go into the tent of meeting, come out and bless the people (9:23);
# the glory of the LORD appears to all the people, fire comes out from before the LORD and consumes the offering and the fat on the altar, the people shout for joy and fall on their faces (9:23-24). Cinematic interpretation (Scripture gives none of the pictures): the stage, the animals, the parts on the altar, the line of light, the sparks, the walking; no animal is killed and no blood is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep99')
import data99 as DD
from data99 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep99/'
s = open(S + 'world98.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world99.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-98)'] + L[k:])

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

# ---- no night in this episode (no stars, no moon)
s = rep(s, "  const nightF = t => ON(t, 56.4, 56.8, 58.2, 58.7);", "  const nightF = t => ON(t, 200, 201, 202, 203);")
s = rep(s, "  const MOOND = { seven: 14 };", "  const MOOND = {};")

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-98 (the carried lines of world98.js), the rest is new (newobj_tail99.js)
D99 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W98 = open(S + 'world98.js').read().split('\n')
a0 = [n for n, x in enumerate(W98) if x.startswith('  const D98 = ')][0]
a1 = [n for n, x in enumerate(W98) if x.startswith('  // ---------------- Leviticus 8 (NRSV-CE 8:1-36): the LORD tells Moses')][0]
CARRY = W98[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 9 (NRSV-CE 9:1-24). On the eighth day Moses calls Aaron, his sons and the elders of Israel (9:1); the bull calf for a sin offering and the ram for a burnt offering, both without blemish (9:2); the Israelites bring their offerings, for today the LORD will appear (9:3-4);',
        '  // the community stands before the LORD (9:5-6); Aaron makes the offerings, first for himself, then for the people (9:7-21), raises his hands and blesses the people (9:22); Moses and Aaron go into the tent of meeting, come out and bless the people (9:23);',
        '  // the glory of the LORD appears to all the people; fire comes out from before the LORD and consumes the offering and the fat on the altar; the people shout for joy and fall on their faces (9:23-24). Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the stage, the animals, the parts on the altar, the line of light, the sparks, and who stands where; no animal is killed and no blood is shown.',
        '  const D99 = __D99__;']
NEWOBJ = '\n'.join(HEAD + [x.replace('D98', 'D99') for x in CARRY]) + '\n' + open(T + 'newobj_tail99.js').read()
NEWOBJ = NEWOBJ.replace('__D99__', D99).replace('D98.', 'D99.')
assert 'D98' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D98' in l]
i = s.index("  // ---- Leviticus 8 (NRSV-CE 8:1-36). The LORD tells Moses"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 8 (8:1-36)\n", "  // ---- Leviticus 9 (9:1-24)\n")
s = rep(s, "    // ---- Leviticus 8\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 9\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo98(t);", "    exo99(t);")
s = rep(s, "    post98(t);   // (after the hiding of the figures that block the camera)", "    post99(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'hook': (4.0, 10.15), 'called': (3.5, 9.7), 'sons': (3.0, 10.5), 'elders': (5.1, 10.6), 'assemble': (3.6, 11.5), 'told': (3.4, 10.0), 'calf': (2.6, 10.2), 'ram': (2.4, 10.5), 'burnt': (3.9, 10.2), 'without': (2.3, 10.4), 'turns': (3.4, 10.1), 'tell': (3.6, 10.6),
        'bring': (2.6, 11.3), 'today': (3.6, 10.8), 'stood': (3.8, 11.6), 'moses': (3.4, 10.0), 'doas': (3.5, 10.0), 'gloryfore': (3.9, 10.4), 'wait': (3.8, 11.5), 'made': (3.6, 10.1), 'first': (3.6, 10.1), 'then': (3.5, 10.5), 'commanded': (3.8, 10.5),
        'raised': (3.6, 10.1), 'blessed': (3.7, 11.0), 'moses2': (3.4, 10.0), 'went': (3.6, 9.6), 'inside': (4.0, 8.9), 'came': (4.0, 9.3), 'blessed2': (3.9, 10.5), 'glory': (4.0, 10.3), 'allpeople': (3.9, 12.0), 'fire': (4.0, 9.9), 'consumed': (4.0, 10.2),
        'fat': (4.0, 10.2), 'altar': (4.0, 10.2), 'saw': (3.9, 12.0), 'shouted': (3.9, 12.2), 'fell': (3.9, 12.3), 'reach': (3.9, 11.5)}
LFI = {'hook': .8, 'glory': .8, 'allpeople': .8, 'fire': .5, 'consumed': .4, 'fat': .4, 'altar': .5, 'saw': .8, 'shouted': .9, 'fell': .9, 'reach': .9, 'inside': 1.0}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp99.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp99.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 8)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts99.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo98|post98|D98|Leviticus 8|z8[A-Z]|qDr8|qClo\b|qWJ\b|qOilGl\b', l)]
bad = [b for b in bad if 'Episodes 60-98' not in b and 'put on in Leviticus 8' not in b]
assert not bad, bad[:6]
open(S + 'world99.js', 'w').write(s)
print('world99.js', len(s))
