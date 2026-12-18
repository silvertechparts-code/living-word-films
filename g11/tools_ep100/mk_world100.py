#!/usr/bin/env python3
# Derives g11/src/world100.js from world99.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-99) and replaces the objects and acts of the previous chapter with those of Leviticus 10.
# Leviticus 10 (NRSV-CE 10:1-20): Nadab and Abihu, the sons of Aaron, each take a censer, put fire and incense on it and offer unholy fire before the LORD, which he had not commanded (10:1); fire comes out from the LORD and consumes them, and they die before the LORD (10:2); Moses tells Aaron what the LORD meant: among those who are near me I will be shown holy (10:3); Aaron is silent (10:3);
# the cousins of Aaron carry the bodies out of the camp (10:4-5); Aaron and his sons may not show mourning, but all the house of Israel may mourn (10:6); the LORD speaks to Aaron: no wine or strong drink when you enter the tent of meeting, so you can tell the holy from the common and the clean from the unclean and teach the Israelites the laws given through Moses (10:8-11);
# Moses questions how the sin offering was handled; Aaron answers and Moses accepts it (10:16-20). Cinematic interpretation (Scripture gives none of the pictures): the censers, the two lines of light from the tent, the cloth over the two, the walking; no body, no wound and no face of the LORD is shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep100')
import data100 as DD
from data100 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep100/'
s = open(S + 'world99.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world100.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-99)'] + L[k:])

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

# ---- no night in this episode (no stars, no moon): the Ep99 lines already stand (nightF in the far future, MOOND empty)
assert "const nightF = t => ON(t, 200, 201, 202, 203);" in s and "const MOOND = {};" in s

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-99 (the carried lines of world99.js), the rest is new (newobj_tail100.js)
D100 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW']})
W99 = open(S + 'world99.js').read().split('\n')
a0 = [n for n, x in enumerate(W99) if x.startswith('  const D99 = ')][0]
a1 = [n for n, x in enumerate(W99) if x.startswith('  // ---------------- Leviticus 9 (NRSV-CE 9:1-24)')][0]
CARRY = W99[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
# the old D99 carried the word times T of Ep99 (qT): keep the table readable by the carried lines (qT), with an empty one
D100 = json.dumps({'ST': DD.ST, 'DW': DD.DW, 'T': {}})
HEAD = ['  // ---- Leviticus 10 (NRSV-CE 10:1-20). Nadab and Abihu, the sons of Aaron, each take a censer with fire and incense and offer unholy fire before the LORD (10:1); fire comes out from the LORD and consumes them, and they die before the LORD (10:2); Moses tells Aaron what the LORD meant (10:3); Aaron is silent (10:3);',
        '  // the cousins of Aaron carry the bodies out of the camp (10:4-5); Aaron and his sons may not show mourning, but all Israel may mourn (10:6); the LORD speaks to Aaron (10:8-11); Moses questions how the sin offering was handled and accepts Aaron\'s answer (10:16-20).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the censers, the two lines of light from the tent, the cloth over the two, the walking; no body, no wound and no face of the LORD is shown.',
        '  const D100 = __D100__;']
NEWOBJ = '\n'.join(HEAD + [x.replace('D99', 'D100') for x in CARRY]) + '\n' + open(T + 'newobj_tail100.js').read()
NEWOBJ = NEWOBJ.replace('__D100__', D100).replace('D99.', 'D100.')
assert 'D99' not in NEWOBJ and '__D1' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D99' in l]
i = s.index("  // ---- Leviticus 9 (NRSV-CE 9:1-24). On the eighth day Moses calls Aaron"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 9 (9:1-24)\n", "  // ---- Leviticus 10 (10:1-20)\n")
s = rep(s, "    // ---- Leviticus 9\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 10\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo99(t);", "    exo100(t);")
s = rep(s, "    post99(t);   // (after the hiding of the figures that block the camera)", "    post100(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'hook': (3.3, 10.8), 'abihu': (2.6, 11.0), 'sons': (3.4, 11.05), 'took': (2.85, 10.95), 'fire': (3.05, 10.95), 'incense': (2.9, 10.95), 'offered': (3.35, 10.0), 'lord': (3.4, 9.6), 'strange': (3.4, 9.6), 'pause': (3.5, 9.9), 'fireL': (3.45, 9.6),
        'consumed': (3.4, 9.6), 'died': (3.3, 10.0), 'moses': (3.2, 10.95), 'aaron': (3.75, 11.05), 'meant': (3.5, 11.0), 'near': (3.6, 10.4), 'holy': (4.0, 9.0), 'silent': (3.75, 11.05), 'still': (3.6, 10.8), 'cousins': (3.4, 10.0), 'carried': (3.2, 10.2),
        'camp': (1.8, 10.7), 'aaron3': (4.0, 11.1), 'mourning': (3.9, 11.1), 'israel': (3.7, 12.5), 'spoke': (3.8, 9.8), 'aaron4': (3.62, 10.1), 'wine': (3.4, 10.2), 'tent': (3.8, 9.7), 'holy2': (4.0, 9.0), 'common': (3.0, 10.0), 'clean': (4.0, 9.7),
        'unclean': (-1.5, 10.8), 'teach': (3.6, 11.6), 'laws': (3.78, 9.5), 'moses3': (3.78, 9.5), 'later': (3.6, 10.8), 'questioned': (3.2, 10.95), 'sin': (4.0, 10.2), 'aaron5': (3.75, 11.05), 'moses4': (3.2, 10.95), 'accepted': (3.5, 11.0)}
LFI = {'hook': .9, 'fire': 1.0, 'incense': 1.0, 'fireL': .5, 'consumed': .4, 'died': .9, 'near': .9, 'holy': .8, 'holy2': .8, 'israel': .9, 'spoke': 1.0, 'common': 1.0, 'unclean': .9, 'later': 1.0, 'sin': .6, 'clean': .9}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp100.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp100.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 9)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts100.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo99|post99|D99|Leviticus 9|qParts|qPPos|qPG\b|qHoldJ', l)]
bad = [b for b in bad if 'Episodes 60-99' not in b and 'put on in Leviticus 8' not in b]
assert not bad, bad[:6]
open(S + 'world100.js', 'w').write(s)
print('world100.js', len(s))
