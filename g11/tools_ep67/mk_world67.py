#!/usr/bin/env python3
# Derives g11/src/world67.js from world66.js (the same floating country, the sky, the people and the helpers) and replaces the Exodus 16 acts with the Exodus 17 acts (NRSV-CE 17; the same events are 17:1-16 in the NABRE):
# the whole congregation of the Israelites moved on by stages, and camped at Rephidim, but there was no water for the people to drink (17:1); they quarreled with Moses (17:2-3); Moses cried out to the LORD: they are almost ready to stone me (17:4);
# the LORD said: take some of the elders with you and the staff, and strike the rock at Horeb, and water will come out of it (17:5-6); the place was called Massah and Meribah, because the Israelites quarreled and tested the LORD, saying: is the LORD among us or not? (17:7);
# Amalek came and fought with Israel at Rephidim (17:8); Moses said to Joshua: choose some men and go out, fight with Amalek; tomorrow I will stand on the top of the hill with the staff of God in my hand (17:9); Joshua did as Moses told him; Moses, Aaron and Hur went up to the top of the hill (17:10);
# whenever Moses held up his hand, Israel prevailed; whenever he lowered his hand, Amalek prevailed (17:11); when Moses' hands grew weary, they took a stone and put it under him, and he sat on it; Aaron and Hur held up his hands, one on one side and one on the other, so his hands were steady until the sun set (17:12);
# Joshua defeated Amalek with the sword (17:13); Moses built an altar and called it The LORD is my banner (17:15). (The words of 17:14 and 17:16 about Amalek are left out of the film.)
# Cinematic interpretation (Scripture gives none of these): the shape of the dry basin and of the rock, the shape and the course of the water, the camp, the hill, the plain of the battle, the raiders, the stone seat, the altar and the banner. Nobody is shown dying; the raiders break and flee.
import os
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep67/'
s = open(S + 'world66.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 67: Exodus 17 (NRSV-CE; the same events are 17:1-16 in the NABRE). At Rephidim there was no water for the people to drink; they quarreled with Moses (17:1-3); Moses cried out to the LORD: they are almost ready to stone me (17:4); the LORD told him to take the staff and some elders and strike the rock at Horeb (17:5-6);",
 "// the place was called Massah and Meribah: is the LORD among us or not? (17:7); Amalek came and fought with Israel (17:8); Moses told Joshua to choose men and fight, and said he would stand on the hill with the staff of God (17:9-10); while Moses held up his hand Israel prevailed, when he lowered it Amalek prevailed (17:11);",
 "// his hands grew weary, they put a stone under him and Aaron and Hur held up his hands, one on each side, until the sun set (17:12); Joshua defeated Amalek with the sword (17:13); Moses built an altar and called it The LORD is my banner (17:15).",
 "// Cinematic interpretation (Scripture gives none of these): the shape of the dry basin and of the rock, the water and the pool, the camp, the hill, the plain of the battle, the raiders, the stone seat, the altar and the banner. Nobody is shown dying. 17:14 and 17:16 are not in the film.",
 "// (the terrain, the sky, the people and the helpers are those of Episodes 60-66)"]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 12.3, 'HAZE'), (12.3, 26.1, 'GOLD'), (26.1, 44.2, 'HAZE'), (44.2, 48.0, 'GOLD'), (48.0, 60.6, 'SUNSET')]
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

s = rep(s, "  // ---- Exodus 16 (16:1-36)", "  // ---- Exodus 17 (17:1-16)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the haze of the wilderness, the gold of the promise, the sunset and the dusk of the quails, the morning of the manna", "  const nightF = t => 0;   // daylight throughout: the haze of Rephidim, the gold of the rock and the water, the haze of the battle, the gold and the sunset of the hands held up")
s = rep(s, "    // ---- Exodus 16\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 17\n    thr.visible = false; exoProps(t);")

HIDEQ = os.environ.get('HIDEQ', "'cry', 'strike', 'water', 'joshua', 'hands', 'tired', 'held', 'altar'")
s = rep(s, "const HIDEQ = ['spoil', 'manna', 'jar', 'breadis'];", "const HIDEQ = [%s];" % HIDEQ)
# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 16)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("\n  // ---- Exodus 16: the trees of the sea basin")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("\n  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD

PLACES = r"""  // ---- the places (Exodus 17)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
"""
EHEAD = s[s.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):s.index("    // the light of the LORD on Moses while the promise is given")]
NEWOBJ = open(T + 'newobj67.js').read()
EXOPROPS = open(T + 'exoprops67.js').read(); assert EXOPROPS.count('@@HEAD@@') == 1
EXOPROPS = EXOPROPS.replace('@@HEAD@@\n', EHEAD)
ACTS = open(T + 'acts67.js').read()

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...SUNSET)", "Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#6a7ab8', '#f4b078']]", "[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world67.js', 'w').write(s)
print('world67.js', len(s))
