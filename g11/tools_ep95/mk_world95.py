#!/usr/bin/env python3
# Derives g11/src/world95.js from world94.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-94) and replaces the objects and acts of the previous chapter with those of Leviticus 5 (5:1-13).
# Leviticus 5: sins that burden the conscience: a person who hears a public charge, could testify to it and does not, bears the guilt (5:1); a person who touches something unclean, a carcass for example, without realizing it, and later learns of it (5:2-3);
# a person who swears a rash oath, to do good or to do harm, and forgets it, and later learns of it (5:4); in each case he must confess the sin he has committed (5:5); he brings a female lamb or goat as a sin offering and the priest makes atonement (5:6);
# if he cannot afford a lamb, two turtledoves or two pigeons (5:7); if even that is beyond him, a tenth of an ephah of fine flour, without oil and without frankincense (5:11); in every case the priest makes atonement and he is forgiven (5:10, 5:13).
# Cinematic interpretation (Scripture gives none of the pictures): the three men, the carcass, the gold motes of the confession, the basket, the bag, the yard and who stands where; the slaughter is not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep95')
import data95 as DD
from data95 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep95/'
s = open(S + 'world94.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world95.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-94)'] + L[k:])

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

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-94 (the carried lines of world94.js), the rest is new (newobj_tail95.js)
D95 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W94 = open(S + 'world94.js').read().split('\n')
a0 = [n for n, x in enumerate(W94) if x.startswith('  const D94 = ')][0]
a1 = [n for n, x in enumerate(W94) if x.startswith('  // ---------------- Leviticus 4 (4:1-35): the sin offering')][0]
CARRY = W94[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 5 (5:1-13). Sins that burden the conscience: a public charge heard and not witnessed to (5:1), something unclean touched without realizing it (5:2-3), a rash oath forgotten (5:4); in each case he must confess (5:5);',
        '  // he brings a female lamb or goat as a sin offering (5:6), or two turtledoves or two pigeons if he cannot afford a lamb (5:7), or a tenth of an ephah of fine flour without oil and frankincense if even that is beyond him (5:11); the priest makes atonement and he is forgiven (5:10, 5:13).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the three men, the carcass, the golden motes of the confession, the lamb, the basket, the bag, the yard, and who stands where; the slaughter is not shown.',
        '  const D95 = __D95__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail95.js').read()
NEWOBJ = NEWOBJ.replace('__D95__', D95).replace('D94.', 'D95.')
assert 'D94' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D94' in l]
i = s.index("  // ---- Leviticus 4 (4:1-35). The sin offering"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 4 (4:1-35)\n", "  // ---- Leviticus 5 (5:1-13)\n")
s = rep(s, "    // ---- Leviticus 4\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 5\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo94(t);", "    exo95(t);")
s = rep(s, "    post94(t);   // (after the hiding of the figures that block the camera)", "    post95(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (4.0, 1.0, 12.8, 1.2), 'told': (3.9, .8, 10.4, 1.3), 'sins': (3.9, .9, 12.3, 1.4), 'hears': (3.3, .9, 12.0, 1.4), 'witness': (3.8, .9, 12.2, 1.5), 'silent': (3.8, .9, 12.2, 1.5), 'guilt': (3.9, .9, 12.0, 1.4),
       'touches': (5.9, .8, 12.0, 1.5), 'carcass': (4.9, .8, 12.4, 1.5), 'without': (4.2, .8, 12.7, 1.5), 'later': (3.7, .8, 12.8, 1.5), 'rash': (5.4, .9, 12.0, 1.5), 'harm': (5.3, .9, 12.0, 1.5), 'forgets': (6.0, .9, 12.3, 1.4),
       'learns2': (6.1, .9, 12.4, 1.5), 'each': (4.0, .9, 12.0, 1.5), 'confess': (4.0, .9, 11.6, 1.5), 'sin': (4.0, .9, 11.6, 1.5), 'brings': (5.2, .9, 11.8, 1.5), 'lamb': (4.9, .8, 11.1, 1.5), 'sinoff': (4.7, .8, 11.0, 1.5),
       'priest': (4.7, .8, 10.9, 1.5), 'afford': (2.8, .9, 13.0, 1.5), 'bring': (3.0, .8, 12.1, 1.5), 'doves': (3.6, .8, 11.2, 1.4), 'pigeons': (3.9, .8, 11.0, 1.5), 'beyond': (4.4, .9, 13.2, 1.5), 'tenth': (4.3, .9, 12.2, 1.4),
       'flour': (4.2, .8, 11.4, 1.4), 'nooil': (4.3, .8, 11.3, 1.4), 'every': (4.2, .9, 11.4, 1.4), 'forgiven': (4.4, .9, 11.2, 1.5), 'reach': (4.0, 1.5, 12.0, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 4)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts95.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo94|post94|D94|Leviticus 4', l)]
assert not bad, bad[:6]
open(S + 'world95.js', 'w').write(s)
print('world95.js', len(s))
