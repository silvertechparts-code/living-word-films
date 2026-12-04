#!/usr/bin/env python3
# Derives g11/src/world65.js from world64.js (the same floating country, the sea basin, the sky) and replaces the Exodus 14 acts with the Exodus 15 acts (NRSV-CE 15; the same events are 15:1-27 in the NABRE):
# Moses and the Israelites sang to the LORD (15:1), the LORD is my strength and my refuge, who is like you among the gods (15:2, 15:11), the horses and the chariots are in the sea (15:1, 19), Miriam the prophet, Aaron's sister, took a tambourine in her hand and all the women went out after her with tambourines and dancing (15:20),
# Moses led Israel onward from the Red Sea into the wilderness of Shur; they went three days in the wilderness and found no water (15:22), they came to Marah but could not drink the water because it was bitter (15:23), the people complained against Moses: what shall we drink? (15:24),
# Moses cried out to the LORD, and the LORD showed him a piece of wood; he threw it into the water and the water became sweet (15:25), the LORD said: if you listen carefully and do what is right in his sight and keep all his statutes, I will not bring on you any of the diseases that I brought on the Egyptians; I am the LORD who heals you (15:26),
# they came to Elim, where there were twelve springs of water and seventy palm trees, and they camped there by the water (15:27).
# Cinematic interpretation (Scripture gives none of these): the shape of the sea and of the shore, the rock where Moses stands, the circle of the dance, the column that walks south, the shape of the pool of Marah and of the oasis of Elim, the shaft of light, the timbers of the broken chariots that float on the sea (no body is shown). Thirty palm trees stand for the seventy.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world64.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 65: Exodus 15 (NRSV-CE; the same events are 15:1-27 in the NABRE). Moses and the Israelites sang to the LORD (15:1); the LORD is my strength and my refuge, who is like you among the gods (15:2, 15:11); the horses and chariots are in the sea (15:1, 15:19); Miriam the prophet, Aaron's sister, took a tambourine and all the women went out after her dancing (15:20);",
 "// Moses led Israel from the sea into the wilderness of Shur; they went three days and found no water (15:22); at Marah the water was too bitter to drink (15:23); the people complained: what shall we drink? (15:24); Moses cried out to the LORD, the LORD showed him a piece of wood, he threw it into the water and the water became sweet (15:25);",
 "// the LORD said: if you listen and do what is right and keep my statutes, I will not bring on you the diseases I brought on the Egyptians; I am the LORD who heals you (15:26); at Elim there were twelve springs of water and seventy palm trees, and they camped there by the water (15:27).",
 "// Cinematic interpretation (Scripture gives none of these): the shape of the sea and its shore, the rock of Moses, the ring of the dance, the column that walks south, the pool of Marah and the oasis of Elim, the shaft of light, the floating timbers of the chariots. Nobody is shown dying. Thirty palm trees stand for the seventy.",
 "// (the terrain, the sky, the people and the helpers are those of Episodes 60-64)"]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 24.0, 'MORN'), (24.0, 36.8, 'HAZE'), (36.8, 54.4, 'GOLD'), (54.4, 60.6, 'SUNSET')]
CL = {'MORN': '#f0d0a8', 'HAZE': '#e6d8c0', 'GOLD': '#e8d0ac', 'SUNSET': '#e8a078'}
CE = {'MORN': '#6a5848', 'HAZE': '#7a6a58', 'GOLD': '#6a5a48', 'SUNSET': '#7a5648'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'GOLD': ['#6a90cc', '#fadca0'], 'SUNSET': ['#6a7ab8', '#f4b078']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#e8a078']", "[90, '#e8a078']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#7a5648']", "[90, '#7a5648']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 14 (14:1-31)", "  // ---- Exodus 15 (15:1-27)")
s = rep(s, "  const nightF = t => (.45 * smooth(20.4, 22.4, t) + .55 * smooth(27.0, 27.6, t)) * (1 - smooth(49.4, 51.2, t));   // sunset 0, dusk .45, night 1 (14:20-24), the dawn takes it away (14:27)", "  const nightF = t => 0;   // daylight throughout: the morning of the song, the haze of the wilderness, the gold of the healing, the sunset at Elim")
s = rep(s, "  const MOOND = { hand: 20, road: 12 };", "  const MOOND = {};")
s = rep(s, "    // ---- Exodus 14\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 15\n    thr.visible = false; exoProps(t);")

# ---- the terrain: the sea basin moves west by .7 so that the east shore is wide enough for the people; its north-south length is cut so that the south of the country is open land (Marah, Elim); the road across the sea is gone
s = rep(s, "const SBX = 8.3, SBHX = 3.4, SBHZ = 8.2, SBH = .07, ZC = .3, HWD = 1.15;", "const SBX = 7.6, SBHX = 3.4, SBHZ = 5.4, SBH = .07, ZC = .3, HWD = 1.15;\nconst MAR = [8.0, 8.2], MARR = .95, ELM = [4.0, 8.9];   // the pool of Marah; the oasis of Elim")
s = rep(s, "[12.6, 5.4, 1.1, 3.8]", "[12.9, 6.6, .55, 3.0]")
s = rep(s, "const sw = smooth(HWD + .3, HWD - .1, Math.abs(z - ZC)) * smooth(3.9, 4.4, x) * smooth(12.6, 12.1, x); h = lerp(h, seaCF(x), sw); }", "h = lerp(h, .08, smooth(MARR + .35, MARR - .08, Math.hypot(x - MAR[0], z - MAR[1]))); }")
s = rep(s, "  b.lerp(C3('#bfa982'), .92 * smooth(HWD + .2, HWD - .15, Math.abs(z - ZC)) * smooth(4.5, 5.2, x) * smooth(12.0, 11.3, x)); return b.getHex(); };",
         "  b.lerp(C3('#d6bd8a'), .8 * smooth(4.8, 6.4, z) * smooth(1.5, 3.5, x)); b.lerp(C3('#cdb07a'), .55 * smooth(2.0, 1.0, Math.hypot(x - MAR[0], z - MAR[1])));\n  b.lerp(C3('#6f9c46'), .85 * smooth(2.7, 1.2, Math.hypot((x - ELM[0]) * .85, z - ELM[1]))); return b.getHex(); };")

# ---- the green of Elim stays green (the locust recolour of the ground leaves a mask round the oasis); the palm trees of Elim appear only when the people arrive
s = rep(s, "a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1]", "a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1]")
s = rep(s, "const k = gWt[i] * eatW(gP.getX(i), -30);", "const k = gWt[i] * eatW(gP.getX(i), -30) * (1 - smooth(2.9, 1.3, Math.hypot((gP.getX(i) - ELM[0]) * .85, gP.getZ(i) - ELM[1])));")
s = rep(s, "o.m.visible = !hide && nk > .02; } }", "o.m.visible = !hide && nk > .02 && (!o.late || t > o.late); } }")

s = rep(s, "const HIDEQ = ['hand'];", "const HIDEQ = ['throw'];")
# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 14)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("\n  // ---- Exodus 14: the trees of the sea")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("\n  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD

PLACES = r"""  // ---- the places (Exodus 15)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
"""

NEWOBJ = open('/home/claude/g11/tools_ep65/newobj65.js').read()
EXOPROPS = open('/home/claude/g11/tools_ep65/exoprops65.js').read()
ACTS = open('/home/claude/g11/tools_ep65/acts65.js').read()

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...SUNSET)", "Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#6a7ab8', '#f4b078']]", "[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world65.js', 'w').write(s)
print('world65.js', len(s))
