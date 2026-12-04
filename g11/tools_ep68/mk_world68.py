#!/usr/bin/env python3
# Derives g11/src/world68.js from world66.js (the same floating country, the sky, the people and the helpers) and replaces the Exodus 16 acts with the Exodus 18 acts (NRSV-CE 18; the same events are 18:1-27 in the NABRE):
# Jethro, the priest of Midian, Moses' father-in-law, heard of all that God had done for Moses and for Israel (18:1); he came with Moses' wife and her two sons to Moses in the wilderness at the mountain of God (18:2-5); Moses went out to meet him, bowed down and kissed him, they greeted each other (18:7);
# Moses told Jethro all the LORD had done to Pharaoh and to Egypt (18:8); Jethro rejoiced and said: now I know that the LORD is greater than all gods (18:9-11); Jethro offered a burnt offering and sacrifices to God, and Aaron and all the elders of Israel ate with him before God (18:12);
# the next day Moses sat as judge for the people from morning until evening (18:13); Jethro asked: why do you sit alone? (18:14); Moses said: the people come to me to seek God's will and I decide their disputes (18:15-16); Jethro said: this is not good, you will wear yourself out, the task is too heavy for you alone (18:17-18);
# teach them the statutes and laws; choose able, God-fearing men who are trustworthy and hate dishonest gain, as leaders of thousands, of hundreds, of fifties and of tens (18:20-21); let them judge the people at all times, bring every great matter to you and decide every small matter themselves (18:22); Moses listened to Jethro and did all that he had said (18:24).
# (18:2-4, 18:10, 18:19, 18:23 and 18:27 are not in the film in words.)
# Cinematic interpretation (Scripture gives none of these): the hill where Jethro first stands, the camp, the meeting ground, the awning and the table of the meal, the altar and its fire, the seat of Moses, the line of the people, the clusters of the leaders, how Jethro, Zipporah and her sons look.
import os
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep68/'
s = open(S + 'world66.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 68: Exodus 18 (NRSV-CE; the same events are 18:1-27 in the NABRE). Jethro, the priest of Midian, Moses' father-in-law, heard what God had done for Israel and came with Moses' wife and sons to the mountain of God (18:1-5); Moses bowed and kissed him and told him all the LORD had done (18:7-8);",
 "// Jethro rejoiced: now I know the LORD is greater than all gods (18:9-11); he offered sacrifice and Aaron and the elders ate with him before God (18:12); the next day Moses judged the people from morning until evening (18:13); Jethro asked: why do you sit alone? (18:14); Moses: they come to seek God's will, I decide their disputes (18:15-16);",
 "// Jethro: this is not good, the task is too heavy for you alone (18:17-18); teach them God's laws, choose able, God-fearing, trustworthy men as leaders of thousands, hundreds, fifties and tens (18:20-21); they judge the small cases and bring the hard ones to Moses (18:22); Moses listened and did all that Jethro said (18:24).",
 "// Cinematic interpretation (Scripture gives none of these): the hill, the meeting ground, the awning and table, the altar and its fire, the seat of Moses, the line of the people and the clusters of the leaders, how Jethro, Zipporah and the sons look. 18:2-4, 18:10, 18:19, 18:23 and 18:27 are not in the film in words.",
 "// (the terrain, the sky, the people and the helpers are those of Episodes 60-67)"]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 6.85, 'MORN'), (6.85, 27.35, 'GOLD'), (27.35, 29.6, 'MORN'), (29.6, 60.6, 'SUNSET')]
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

s = rep(s, "  // ---- Exodus 16 (16:1-36)", "  // ---- Exodus 18 (18:1-27)")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the haze of the wilderness, the gold of the promise, the sunset and the dusk of the quails, the morning of the manna", "  const nightF = t => 0;   // daylight throughout: the morning on the hill, the gold of the meeting and the meal, the morning of the second day, the sunset of the long day of judging")
s = rep(s, "    // ---- Exodus 16\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 18\n    thr.visible = false; exoProps(t);")

HIDEQ = os.environ.get('HIDEQ', "'heard', 'meet', 'tell', 'rejoice', 'ask', 'reply', 'wise'")
s = rep(s, "const HIDEQ = ['spoil', 'manna', 'jar', 'breadis'];", "const HIDEQ = [%s];" % HIDEQ)
# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 16)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("\n  // ---- Exodus 16: the trees of the sea basin")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("\n  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID and 'const hold' in HEAD and 'const moonM' in HEAD

PLACES = r"""  // ---- the places (Exodus 18)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
"""
EHEAD = s[s.index("  const exoProps = t => {\n") + len("  const exoProps = t => {\n"):s.index("    // the light of the LORD on Moses while the promise is given")]
NEWOBJ = open(T + 'newobj68.js').read()
EXOPROPS = open(T + 'exoprops68.js').read(); assert EXOPROPS.count('@@HEAD@@') == 1
EXOPROPS = EXOPROPS.replace('@@HEAD@@\n', EHEAD)
ACTS = open(T + 'acts68.js').read()

new = PLACES + "\n" + HEAD + "\n" + NEWOBJ + "\n" + EXOPROPS + MID + "\n" + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...SUNSET)", "Dk(90, ...SUNSET)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#6a7ab8', '#f4b078']]", "[90, ['#6a7ab8', '#f4b078']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world68.js', 'w').write(s)
print('world68.js', len(s))
