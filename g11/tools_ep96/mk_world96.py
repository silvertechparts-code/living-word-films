#!/usr/bin/env python3
# Derives g11/src/world96.js from world95.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-95) and replaces the objects and acts of the previous chapter with those of Leviticus 6.
# Leviticus 6 (NRSV-CE 6:1-7 and 6:8-23; the page numbers them 5:20-26 and 6:1-23): a man who cheats his neighbor by keeping what was left in his care, by theft, by force, or by lying under oath about something he found is guilty (6:2-3); he gives back what he took and adds a fifth on the day he admits his guilt (6:4-5);
# he brings a ram without blemish as a guilt offering and the priest makes atonement (6:6-7); the burnt offering stays on the altar all night until the morning and the fire is kept burning (6:9); in linen garments the priest takes up the ashes, then changes clothes and carries them to a clean place outside the camp (6:10-11); every morning he adds wood, the fire shall not go out (6:12-13); the grain offering is most holy, baked without leaven, and the priests eat it in a holy place (6:14-16).
# Cinematic interpretation (Scripture gives none of the pictures): the two men, the purse, the bundle, the sack, the coins, the stone, the pan, the mound, the logs, the loaves and who stands where; the slaughter is not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep96')
import data96 as DD
from data96 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep96/'
s = open(S + 'world95.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world96.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-95)'] + L[k:])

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

# ---- the night of the burnt offering: stars and the moon (the moon height per shot is in MOOND)
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => ON(t, 28.4, 29.9, 35.4, 36.4);   // the stars come out at dusk and fade with the first light (6:9: all night until the morning)")
s = rep(s, "  const MOOND = {};", "  const MOOND = { dusk: 17, night: 13, burnt: 24, fire: 22 };")

# ---- the objects of the episode: the dwelling, ark, table, lampstand, incense altar, altar of burnt offering, basin and the cloud are those of Episodes 91-95 (the carried lines of world95.js), the rest is new (newobj_tail96.js)
D96 = json.dumps({k: getattr(DD, k) for k in ['ST', 'DW', 'T']})
W95 = open(S + 'world95.js').read().split('\n')
a0 = [n for n, x in enumerate(W95) if x.startswith('  const D95 = ')][0]
a1 = [n for n, x in enumerate(W95) if x.startswith('  // ---------------- Leviticus 5 (5:1-13): sins')][0]
CARRY = W95[a0 + 1:a1]
assert CARRY[0].startswith('  const qn = '), CARRY[0][:60]
assert CARRY[-1].startswith('  const qGl = ['), CARRY[-1][:60]
assert 70 < len(CARRY) < 100, len(CARRY)
HEAD = ['  // ---- Leviticus 6 (NRSV-CE 6:1-7, 6:8-23). A man who cheats his neighbor by keeping what was left in his care, by theft, by force, or by lying under oath about something found is guilty (6:2-3); he gives back what he took and adds a fifth on the day he admits his guilt (6:4-5);',
        '  // he brings a ram without blemish as a guilt offering and the priest makes atonement (6:6-7); the burnt offering stays on the altar all night until the morning and the fire is kept burning (6:9); in linen garments the priest takes up the ashes, then changes clothes and carries them to a clean place outside the camp (6:10-11); every morning he adds wood (6:12), the fire shall not go out (6:13); the grain offering is most holy, baked without leaven, eaten by the priests in a holy place (6:14-16).',
        '  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the two men, the purse, the bundle, the sack, the coins, the ram, the stone, the pan, the mound, the logs, the loaves, the yard, and who stands where; the slaughter is not shown.',
        '  const D96 = __D96__;']
NEWOBJ = '\n'.join(HEAD + CARRY) + '\n' + open(T + 'newobj_tail96.js').read()
NEWOBJ = NEWOBJ.replace('__D96__', D96).replace('D95.', 'D96.')
assert 'D95' not in NEWOBJ and '__D9' not in NEWOBJ, [l[:80] for l in NEWOBJ.split('\n') if 'D95' in l]
i = s.index("  // ---- Leviticus 5 (5:1-13). Sins that burden"); j = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[j:]
s = rep(s, "  // ---- Leviticus 5 (5:1-13)\n", "  // ---- Leviticus 6 (6:1-23)\n")
s = rep(s, "    // ---- Leviticus 5\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 6\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo95(t);", "    exo96(t);")
s = rep(s, "    post95(t);   // (after the hiding of the figures that block the camera)", "    post96(t);   // (after the hiding of the figures that block the camera)")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
LFP = {'hook': (6.0, .9, 12.9, 1.3), 'told': (3.9, .8, 10.4, 1.3), 'cheats': (3.9, .9, 12.6, 1.5), 'keeping': (3.9, .9, 12.4, 1.5), 'theft': (4.4, .8, 13.0, 1.5), 'force': (3.9, .9, 13.0, 1.5), 'lying': (4.7, .9, 12.4, 1.5), 'found': (3.2, .8, 13.0, 1.5),
       'guilty': (2.8, .9, 13.0, 1.5), 'give': (3.8, .9, 12.4, 1.5), 'fifth': (3.9, .8, 12.4, 1.5), 'admits': (4.3, .9, 12.4, 1.5), 'brings': (5.9, .9, 12.6, 1.5), 'ram': (5.1, .8, 12.1, 1.5), 'offering': (4.7, .9, 11.5, 1.5), 'atone': (4.2, .8, 11.4, 1.5),
       'forgiven': (4.6, .9, 11.7, 1.5), 'dusk': (4.0, 1.0, 11.6, 1.0), 'burnt': (4.0, .8, 10.8, 1.2), 'night': (4.0, 1.0, 11.2, .8), 'fire': (3.6, .8, 10.7, 1.0), 'first': (4.0, 1.2, 11.6, 1.0), 'linen': (4.9, .8, 11.1, 1.5), 'ashes': (4.6, .8, 11.0, 1.4),
       'changes': (5.1, .8, 11.0, 1.3), 'carries': (3.4, .9, 12.0, 1.5), 'outside': (-2.4, .9, 11.5, 1.5), 'morning': (4.2, 1.0, 11.3, 1.2), 'wood': (4.5, .8, 11.0, 1.4), 'altarfire': (4.1, .8, 11.0, 1.4), 'notout': (4.0, .8, 10.7, 1.2),
       'grain': (5.0, .7, 10.9, 1.2), 'baked': (5.0, .7, 10.9, 1.2), 'eat': (4.0, .9, 10.8, 1.5), 'place': (4.0, 1.0, 10.7, 1.3), 'reach': (4.0, 1.5, 12.0, 1.0)}
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 5)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts96.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo95|post95|D95|Leviticus 5', l)]
assert not bad, bad[:6]
open(S + 'world96.js', 'w').write(s)
print('world96.js', len(s))
