#!/usr/bin/env python3
# Derives g11/src/world107.js from world106.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-106) and replaces the objects and the acts of Leviticus 16 with those of Leviticus 17.
# Leviticus 17 (NRSV-CE 17:1-16): the LORD tells Moses to speak to Aaron, his sons and all Israel (17:1-2); anyone who slaughters an ox, a lamb or a goat must bring it to the entrance of the tent of meeting as an offering (17:3-5); the priest splashes the blood on the altar and burns the fat as a pleasing aroma (17:6);
# they must no longer sacrifice to the goat demons, a lasting law (17:7); anyone, Israelite or foreigner, who eats blood is cut off from his people (17:10); the life of the flesh is in the blood, given on the altar to make atonement for their lives (17:11); a hunter must pour out the blood of the animal or bird and cover it with earth (17:13); the life of every creature is its blood (17:14).
# Cinematic interpretation (Scripture gives none of the pictures): the givers and their animals, the post with the horned head, the lone man at his fire, the hunter, the child with the dove and the people are a picture; no killing is shown and the blood is a few dark drops.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep107')
import data107 as DD
from data107 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep107/'
s = open(S + 'world106.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world107.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-106)'] + L[k:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'LOCU': '#e4d6a0', 'SUNSET': '#f0b894', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a', 'NIGHT': '#26305a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'LOCU': '#7a6c44', 'SUNSET': '#6a4a3a', 'FIRE': '#3a2220', 'DUSK': '#2a2238', 'NIGHT': '#161c36'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'LOCU': ['#7a9cb0', '#f2e0a0'], 'SUNSET': ['#5a62a0', '#f6a878'], 'FIRE': ['#4a2c3c', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60'], 'NIGHT': ['#1a2248', '#6a5a80']}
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
assert "const nightF = t => ON(t, 200, 201, 202, 203);" in s and "const MOOND = {};" in s

# ---- the carried header (two comment lines)
h0 = s.index("  // ---- Leviticus 16 (NRSV-CE 16:1-34). The LORD says that Aaron may enter behind the veil only once a year"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 17 (NRSV-CE 17:1-16). The LORD speaks of the blood of the animals and of the places of the offerings; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the post of the goat demons, the small fire of the lone man, the hunter's bow, the gazelle, the partridge, the dark patch and the dove are new. (Cinematic interpretation: Scripture gives none of the pictures.)\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 16 (16:1-34)\n  const HIDEQ", "  // ---- Leviticus 17 (17:1-16)\n  const HIDEQ")
hq = json.load(open(T + 'hideq107.json')) if os.path.exists(T + 'hideq107.json') else ['none']
s = rep(s, "  const HIDEQ = ['none'];", "  const HIDEQ = %s;" % json.dumps(hq).replace('"', "'"))

# ---- the objects of Leviticus 16 are replaced by those of Leviticus 17 (newobj107.js)
i = s.index("  // ---------------- Leviticus 16 (NRSV-CE 16:1-34)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj107.js').read() + "\n" + s[j:]
assert 'const crit106' not in s
s = rep(s, "  const exo106 = t => {", "  const exo107 = t => {")
s = rep(s, "    // ---- the veil and the glow of the ark of Leviticus 16\n    JARP.visible = false; crit106(t);", "    // ---- the glow of the ark and the small fire of the lone man of Leviticus 17\n    JARP.visible = false; crit107(t);")
s = rep(s, "    // ---- Leviticus 16\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 17\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo106(t);", "    exo107(t);")
s = rep(s, "    post106(t);   // (after the hiding of the figures that block the camera)", "    post107(t);   // (after the hiding of the figures that block the camera)")
# the lamps of the camp are lit at dusk (56-59)
s = rep(s, "LAN.forEach((o, q) => { const kl = 1 - smooth(5.0, 7.5, t), fl", "LAN.forEach((o, q) => { const kl = smooth(56.0, 59.0, t), fl")
# the glow of the dwelling when the LORD speaks (0.3-3.0, 25.7-27.6, 55.4-58.2)
s = rep(s, "qSet(qDwGl, (.3 + .5 * ON(t, 2.3, 2.7, 3.6, 4.4)) * fl)", "qSet(qDwGl, (.3 + .5 * LS(t)) * fl)")
s = rep(s, "gk = Math.min(1, .3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.2)), gp = .6 * ON(t, 0.1, 0.5, 2.5, 3.1);", "gk = Math.min(1, .3 + .5 * LS(t)), gp = .6 * LS(t);")
# the altar flares after the fat is laid on it (18.3-23.5) and when the blood of the lamb is thrown (41.3-43.4)
s = rep(s, "const qK1 = t => ON(t, 30.9, 31.3, 31.9, 33.2), qK2 = t => 0, qK3 = t => 0;", "const qK1 = t => Math.max(ON(t, 18.3, 18.8, 21.5, 23.5), .5 * ON(t, 41.3, 41.6, 42.4, 43.4)), qK2 = t => 0, qK3 = t => 0;")
# the blood on the sides of the altar (the throwings at 15.25-16.0 and 41.35, 41.6) and the pieces of fat on the wood (17.95-18.45)
s = rep(s, "{ const SE = [[], [], [], []];   // (no blood is shown on the altar in this episode)", "{ const SE = [[15.6], [15.85, 41.7], [16.1, 41.95], [16.35]];   // (the blood that is splashed against the four sides of the altar)")
s = rep(s, "[9999, 9999, 9999].forEach((tp, k) =>", "[17.95, 18.2, 18.45].forEach((tp, k) =>")
# the animals: a walking speed and a fade
assert "wf: o.wf ?? 1, fo: o.fo || null" in s

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'camp': (4.0, 9.9), 'moses': (3.8, 10.9), 'sons': (5.5, 10.9), 'israel': (4.2, 11.0), 'ox': (1.5, 11.1), 'lamb': (2.6, 11.5), 'goat': (5.8, 11.6), 'bring': (3.0, 10.9), 'offer': (4.0, 10.8), 'priest': (4.0, 10.3), 'altar': (4.0, 10.3),
        'fat': (4.0, 10.2), 'aroma': (4.0, 10.0), 'nolonger': (-.4, 11.3), 'demons': (-1.4, 11.2), 'law': (4.0, 9.8), 'generations': (5.7, 11.7), 'israelite': (5.6, 11.8), 'foreigner': (6.1, 11.8), 'eats': (8.2, 10.5), 'cutoff': (7.2, 10.9),
        'life': (4.8, 10.45), 'blood': (4.4, 10.3), 'given': (4.4, 10.6), 'atone': (4.3, 10.3), 'peace': (5.2, 11.5), 'hunter': (-1.6, 10.8), 'bird': (-2.8, 10.6), 'pour': (-3.1, 10.5), 'cover': (-3.2, 10.5), 'child': (.7, 11.2),
        'release': (.7, 11.0), 'lord': (4.0, 8.7), 'noblood': (4.0, 11.4), 'end': (3.5, 10.3)}
LFI = {'camp': .7, 'law': .7, 'lord': .6, 'aroma': .9, 'end': .8}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp107.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp107.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# the leftover-hiding loop at the end of the world also hides the post (its bounding box lies west of x = -1): keep the post
s = rep(s, "par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c);", "par.children.forEach(c => { if (c === ca || c === postG) return; bb.setFromObject(c);")
# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 16)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts107.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo106|post106|crit106|hold106|Leviticus 16|\bAARm\b|\bgoatA\b|\bgoatL\b|\bbullO\b|\bcordG\b|\bcens\b|\bcCoal\b|\bcensGl\b|\bSMK16\b|\blotBag\b|\blotA\b|\blotB\b|\bwat16\b|\bAAW\b|\bMNW\b|\bFHA\b', l)]
bad = [b for b in bad if 'Episodes 60-106' not in b and not b.startswith('// Derives') and 'Leviticus 16 are replaced' not in b and 'Leviticus 16 with' not in b]
assert not bad, bad[:8]
open(S + 'world107.js', 'w').write(s)
print('world107.js', len(s))
