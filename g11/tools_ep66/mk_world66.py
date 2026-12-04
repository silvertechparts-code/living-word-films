#!/usr/bin/env python3
# Derives g11/src/world66.js from world65.js (the same floating country, the sea basin, the sky) and replaces the Exodus 15 acts with the Exodus 16 acts (NRSV-CE 16; the same events are 16:1-36 in the NABRE):
# the whole congregation of the Israelites came into the wilderness of Sin and the whole congregation complained against Moses and Aaron (16:1-2); if only we had died in Egypt, where we sat by the fleshpots and ate our fill of bread (16:3);
# the LORD said to Moses: I am going to rain bread from heaven for you, and each day the people shall gather their daily portion, that I may test them (16:4); in the evening quails came up and covered the camp (16:13); in the morning there was a layer of dew around the camp (16:13);
# when the layer of dew lifted, there on the surface of the wilderness was a fine flaky substance, fine as frost on the ground (16:14); they said to one another: what is it? Moses said: it is the bread that the LORD has given you to eat (16:15);
# gather as much of it as each of you needs (16:16); some left part of it until morning, and it bred worms and became foul (16:20); on the sixth day they gathered twice as much (16:22); on the seventh day some went out to gather, and they found none (16:27);
# the house of Israel called it manna (16:31); Moses said to Aaron: take a jar and put an omer of manna in it, and place it before the LORD, to be kept throughout your generations (16:33-34); the Israelites ate manna for forty years (16:35).
# Cinematic interpretation (Scripture gives none of these): the shape of the camp and of the field, the place where Moses and Aaron stand, the arrival along the shore, the flat stone for the jar, the shaft of light, the clay pots, the baskets, the way the people walk on at the end.
import os
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep66/'
s = open(S + 'world65.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 66: Exodus 16 (NRSV-CE; the same events are 16:1-36 in the NABRE). The community of Israel in the wilderness of Sin complained against Moses and Aaron (16:1-3); the LORD promised bread from heaven, a daily portion, as a test (16:4); quails covered the camp in the evening (16:13); dew lay round the camp in the morning (16:13); a fine flaky substance, fine as frost (16:14);",
 "// what is it? it is the bread the LORD has given you (16:15); gather as much as each needs (16:16); what was left till morning bred worms and stank (16:20); on the sixth day they gathered twice as much (16:22); on the seventh some went out and found none (16:27); the house of Israel called it manna (16:31);",
 "// a jar of manna was set before the LORD, to be kept throughout their generations (16:33-34); the Israelites ate manna for forty years (16:35).",
 "// Cinematic interpretation (Scripture gives none of these): the shape of the camp and of its field, the place where Moses and Aaron stand, the arrival along the shore, the flat stone for the jar, the shaft of light, the pots, the baskets, the way the people walk on at the end. Nobody is shown dying.",
 "// (the terrain, the sky, the people and the helpers are those of Episodes 60-65)"]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 12.2, 'HAZE'), (12.2, 19.8, 'GOLD'), (19.8, 22.6, 'SUNSET'), (22.6, 24.3, 'DUSK'), (24.3, 41.0, 'MORN'), (41.0, 48.0, 'HAZE'), (48.0, 55.0, 'GOLD'), (55.0, 60.6, 'SUNSET')]
CL = {'MORN': '#f0d0a8', 'HAZE': '#e6d8c0', 'GOLD': '#e8d0ac', 'SUNSET': '#e8a078', 'DUSK': '#8a6a90'}
CE = {'MORN': '#6a5848', 'HAZE': '#7a6a58', 'GOLD': '#6a5a48', 'SUNSET': '#7a5648', 'DUSK': '#4a3c58'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'GOLD': ['#6a90cc', '#fadca0'], 'SUNSET': ['#6a7ab8', '#f4b078'], 'DUSK': ['#2a3a78', '#c47c80']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#e8a078']", "[90, '#e8a078']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#7a5648']", "[90, '#7a5648']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 15 (15:1-27)", "  // ---- Exodus 16 (16:1-36)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning of the song, the haze of the wilderness, the gold of the healing, the sunset at Elim", "  const nightF = t => 0;   // daylight throughout: the haze of the wilderness, the gold of the promise, the sunset and the dusk of the quails, the morning of the manna")
s = rep(s, "    // ---- Exodus 15\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 16\n    thr.visible = false; exoProps(t);")

# ---- the terrain: the pool of Marah is gone, the sand of Marah and the green of Elim are gone (the camp lies on open ground in the wilderness of Sin)
s = rep(s, "const MAR = [8.0, 8.2], MARR = .95, ELM = [4.0, 8.9];   // the pool of Marah; the oasis of Elim", "const ELM = [4.0, 8.9];   // (kept: the centre of the camp, Episode 66)")
s = rep(s, " h = lerp(h, .08, smooth(MARR + .35, MARR - .08, Math.hypot(x - MAR[0], z - MAR[1]))); }", " }")
s = rep(s, "b.lerp(C3('#cdb07a'), .55 * smooth(2.0, 1.0, Math.hypot(x - MAR[0], z - MAR[1])));\n  b.lerp(C3('#6f9c46'), .85 * smooth(2.7, 1.2, Math.hypot((x - ELM[0]) * .85, z - ELM[1]))); return b.getHex(); };", "return b.getHex(); };")
s = rep(s, "const k = gWt[i] * eatW(gP.getX(i), -30) * (1 - smooth(2.9, 1.3, Math.hypot((gP.getX(i) - ELM[0]) * .85, gP.getZ(i) - ELM[1])));", "const k = gWt[i] * eatW(gP.getX(i), -30);")

HIDEQ = os.environ.get('HIDEQ', "'spoil', 'manna', 'jar'")
s = rep(s, "const HIDEQ = ['throw'];", "const HIDEQ = [%s];" % HIDEQ)
# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 15)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("\n  // ---- Exodus 15: the trees of the sea")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("\n  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD

PLACES = r"""  // ---- the places (Exodus 16)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
"""
N65 = open('/home/claude/g11/tools_ep65/newobj65.js').read()
E65 = open('/home/claude/g11/tools_ep65/exoprops65.js').read()
SEA = N65[N65.index("  // ---- the sea (15:1, 15:4, 15:10)"):N65.index("  // the timbers and the wheels of the chariots")]
SEAUPD = E65[E65.index("    // the sea: calm"):E65.index("    // the timbers and the wheels float")]
EHEAD = E65[E65.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):E65.index("    // the light of the LORD:")]
NEWOBJ = open(T + 'newobj66.js').read(); assert NEWOBJ.count('@@SEA@@') == 1
NEWOBJ = NEWOBJ.replace('@@SEA@@', SEA.rstrip('\n'))
EXOPROPS = open(T + 'exoprops66.js').read(); assert EXOPROPS.count('@@HEAD@@') == 1 and EXOPROPS.count('@@SEAUPD@@') == 1
EXOPROPS = EXOPROPS.replace('@@HEAD@@\n', EHEAD).replace('@@SEAUPD@@\n', SEAUPD)
ACTS = open(T + 'acts66.js').read()

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...SUNSET)", "Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#6a7ab8', '#f4b078']]", "[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world66.js', 'w').write(s)
print('world66.js', len(s))
