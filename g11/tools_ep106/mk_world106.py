#!/usr/bin/env python3
# Derives g11/src/world106.js from world105.js (the terrain, the camp, the sky, the people, the dwelling and the helpers are those of Episodes 60-105) and replaces the objects and the acts of Leviticus 15 with those of Leviticus 16.
# Leviticus 16 (NRSV-CE 16:1-34): after the death of Aaron's sons the LORD says that Aaron must not enter behind the veil whenever he pleases or he will die (16:1-2); he may enter once a year, bathed, in sacred linen, with a bull as a sin offering for himself (16:3-6); he takes two goats and casts lots, one for the LORD and one for Azazel (16:5-10);
# he takes incense and coals inside the veil and sprinkles blood before the cover (16:12-15); the LORD's goat is offered and the sanctuary is purified (16:15-20); Aaron lays both hands on the live goat and confesses all Israel's sins over it, and a man leads it into the wilderness where it carries them to an isolated place (16:21-22); a lasting law on the tenth day of the seventh month: humble yourselves; on this day you are cleansed (16:29-30).
# Cinematic interpretation (Scripture gives none of the pictures): the censer, the lots, the red cord on the goat, the people in the court and the plain are a picture; the ram, the burning of the bull and the washing of the man are not shown.
import os, re, sys, json
sys.path.insert(0, '/home/claude/g11/tools_ep106')
import data106 as DD
from data106 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep106/'
s = open(S + 'world105.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world106.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:4]] + ['// (the terrain, the sky, the people, the dwelling and the helpers are those of Episodes 60-105)'] + L[k:])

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
h0 = s.index("  // ---- Leviticus 15 (NRSV-CE 15:1-33). The LORD speaks of bodily discharges"); h1 = s.index("  const D100 = ")
s = s[:h0] + "  // ---- Leviticus 16 (NRSV-CE 16:1-34). The LORD says that Aaron may enter behind the veil only once a year; the finished dwelling with the cloud at rest on it, the altar and its fire are those of the earlier chapters;\n  // the censer, the bag with the lots, the red cord on the goat for Azazel, the bull, the two goats, the court with the people and the plain to the west are new. (Cinematic interpretation: Scripture gives none of the pictures.)\n" + s[h1:]
s = rep(s, "  // ---- Leviticus 15 (15:1-33)\n  const HIDEQ", "  // ---- Leviticus 16 (16:1-34)\n  const HIDEQ")

# ---- the objects of Leviticus 15 are replaced by those of Leviticus 16 (newobj106.js)
i = s.index("  // ---------------- Leviticus 15 (NRSV-CE 15:1-33)"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
s = s[:i] + open(T + 'newobj106.js').read() + "\n" + s[j:]
assert 'const crit105' not in s
s = rep(s, "  const exo105 = t => {", "  const exo106 = t => {")
s = rep(s, "    // ---- the stools, the bed mats, the basins, the line, the lamps and the paths of light of Leviticus 15\n    JARP.visible = false; crit105(t);", "    // ---- the veil and the glow of the ark of Leviticus 16\n    JARP.visible = false; crit106(t);")
s = rep(s, "    // ---- Leviticus 15\n    thr.visible = false; exoProps(t);", "    // ---- Leviticus 16\n    thr.visible = false; exoProps(t);")
s = rep(s, "    exo105(t);", "    exo106(t);")
s = rep(s, "    post105(t);   // (after the hiding of the figures that block the camera)", "    post106(t);   // (after the hiding of the figures that block the camera)")
# the lamps of the camp burn until the sun is up (5.0-7.5)
s = rep(s, "LAN.forEach((o, q) => { const kl = Math.max(1 - smooth(6.0, 7.0, t), smooth(29.8, 31.0, t) * (1 - smooth(42.0, 43.0, t)), smooth(50.9, 52.0, t)), fl", "LAN.forEach((o, q) => { const kl = 1 - smooth(5.0, 7.5, t), fl")
# the glow of the dwelling when the LORD speaks (2.4-3.6)
s = rep(s, "qSet(qDwGl, (.3 + .5 * ON(t, 0.0, 0.3, 2.6, 3.4)) * fl)", "qSet(qDwGl, (.3 + .5 * ON(t, 2.3, 2.7, 3.6, 4.4)) * fl)")
# the altar flares when the goat of the LORD is offered (30.9-33.2)
s = rep(s, "const qK1 = t => 0, qK2 = t => 0, qK3 = t => 0;", "const qK1 = t => ON(t, 30.9, 31.3, 31.9, 33.2), qK2 = t => 0, qK3 = t => 0;")
# the animals: a walking speed and a fade for the goat that goes far away
s = rep(s, "hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 });", "hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1, wf: o.wf ?? 1, fo: o.fo || null });")
s = rep(s, "k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + .8, t)) : 1, on =", "k = (o.ap ? Math.max(.001, smooth(o.ap, o.ap + .8, t)) : 1) * (o.fo ? 1 - smooth(o.fo[0], o.fo[1], t) : 1), on =")
s = rep(s, "walkLegs(o.s.legs, t + o.i * .7, 7, lie > .4", "walkLegs(o.s.legs, t + o.i * .7, 7 * o.wf, lie > .4")

# ---- the fill light per shot: (x, y, z, intensity) of the light that lifts the faces and the pieces on the side of the camera
SUBJ = {'dawn': (4.0, 9.6), 'lord': (4.0, 8.7), 'must': (5.0, 10.45), 'veil': (4.0, 8.5), 'die': (5.0, 10.45), 'once': (4.6, 10.1), 'bathed': (4.5, 9.8), 'bull': (3.3, 11.4), 'himself': (3.5, 11.35), 'goats': (5.3, 11.8), 'lots': (4.5, 11.4),
        'forlord': (4.3, 11.75), 'azazel': (5.0, 11.7), 'incense': (4.4, 10.65), 'inside': (4.0, 8.7), 'blood': (4.0, 8.2), 'cover': (4.0, 8.1), 'offers': (3.9, 10.9), 'people': (2.0, 11.3), 'purify': (4.5, 9.95), 'lays': (4.5, 11.5),
        'hands': (4.75, 11.5), 'confess': (4.5, 11.5), 'sins': (4.8, 11.5), 'man': (4.6, 11.75), 'wild': (3.4, 12.2), 'carries': (0.6, 11.8), 'isolated': (-3.5, 9.5), 'gone': (-5.5, 8.5), 'law': (4.0, 9.8), 'tenth': (4.0, 10.2),
        'humble': (6.4, 11.3), 'cleansed': (1.9, 11.4), 'before': (1.0, 11.8)}
LFI = {'dawn': .7, 'lord': .6, 'veil': .6, 'inside': .6, 'blood': .6, 'cover': .6, 'isolated': .9, 'gone': .9, 'law': .7, 'tenth': .7, 'before': .8}
LFP = {n: (round(SUBJ[n][0] - .1, 2), .9, round(SUBJ[n][1] + .8, 2), LFI.get(n, 1.2)) for n in SHOT_IDS}
if os.path.exists(T + 'lfp106.json'): LFP.update({k: tuple(v) for k, v in json.load(open(T + 'lfp106.json')).items()})
assert list(LFP) == SHOT_IDS, (list(LFP), SHOT_IDS)
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)

# ---- the acts
i = s.index("  // ================================ the acts (Leviticus 15)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts106.js').read() + "\n" + s[j:]
bad = [l[:90] for l in s.split('\n') if re.search(r'exo105|post105|crit105|hold105|Leviticus 15|\bL15\b|\bP15\b|\bTDOOR\b|\bRAYS\b|\bstl1\b|\bbed1\b|\bwbG\b|\blineG15\b|\bLMP15|\bbth15\b|\bbskM\b|\bbskW\b|\bclothP\b|\bTENTD15\b|__DBG105', l)]
bad = [b for b in bad if 'Episodes 60-105' not in b and not b.startswith('// Derives') and 'Leviticus 15 are replaced' not in b and 'Leviticus 15 with' not in b]
assert not bad, bad[:8]
open(S + 'world106.js', 'w').write(s)
print('world106.js', len(s))
