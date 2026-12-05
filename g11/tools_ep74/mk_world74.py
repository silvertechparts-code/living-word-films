#!/usr/bin/env python3
# Derives g11/src/world74.js from world70.js (Mount Sinai in the terrain, the cloud, the smoke, the fire, the ledge and the zig-zag climb, the camp, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 24 acts
# (verse numbers after the NRSV-CE; the film follows the chapter): the LORD told Moses: come up with Aaron, Nadab, Abihu and seventy of the elders of Israel, and worship at a distance; Moses alone shall come near (24:1-2);
# Moses told the people all the words of the LORD, and they answered with one voice: all the words that the LORD has spoken we will do (24:3); Moses wrote down all the words of the LORD, and early in the morning he built an altar at the foot of the mountain with twelve pillars for the twelve tribes (24:4);
# he took the book of the covenant and read it in the hearing of the people; they said: all that the LORD has spoken we will do, and we will be obedient (24:7); Moses took the blood and sprinkled it on the people: this is the blood of the covenant that the LORD has made with you (24:8);
# Moses, Aaron, Nadab, Abihu and seventy of the elders went up and saw the God of Israel: under his feet something like a pavement of sapphire, clear as the sky itself; they ate and drank (24:9-11);
# the LORD called Moses up to the mountain for the tablets of stone; Moses set out with his assistant Joshua, and told the elders: wait here for us, Aaron and Hur are with you (24:12-14); the cloud covered the mountain, the glory of the LORD looked like a devouring fire; Moses stayed on the mountain forty days and forty nights (24:15-18).
# (24:5-6, 24:9 and 24:11 are in the film only as far as the narration goes: the burnt offerings of the young men and the peace offerings are not shown.)
# Cinematic interpretation (Scripture gives none of these): the altar of rough stones, the twelve pillars, the scroll, the lamp, the bowl of blood and the drops, the shape of the vision (a pavement of sapphire and a light without a face: God is never drawn), the group on the ledge, how the people look and what they do.
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import PLACE, B, SHOT_IDS, RUNS
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep74/'
s = open(S + 'world70.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = [x for x in open(T + 'mk_world74.py').read().split('\n') if x.startswith('# ')]
s = '\n'.join(['// ' + x[2:] for x in HDR[:9]] + ['// (the terrain, the sky, the people and the helpers are those of Episodes 60-72)'] + L[k:])

# ---- no lightning and no horn in this episode
i = s.index("  const FLS = "); j = s.index('\n', i)
s = s[:i] + "  const FLS = [], BOLT = [], RINGS = [];                                   // (no lightning in this episode)" + s[j:]

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
CL = {'DAWN': '#d0b4b8', 'MORN': '#f0d0a8', 'GOLD': '#e8d0ac', 'GOLDS': '#e8c8a4', 'HAZE': '#e6d8c0', 'FIRE': '#6a4038', 'DUSK': '#4a3a5a'}
CE = {'DAWN': '#5a4a5c', 'MORN': '#6a5848', 'GOLD': '#6a5a48', 'GOLDS': '#6a5648', 'HAZE': '#7a6a58', 'FIRE': '#3a2220', 'DUSK': '#2a2238'}
BGG = {'DAWN': ['#5a68a8', '#f2b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'GOLD': ['#6a90cc', '#fadca0'], 'GOLDS': ['#6a82bc', '#f6c088'], 'HAZE': ['#8aa4c8', '#f2dcb4'], 'FIRE': ['#242a48', '#b0603a'], 'DUSK': ['#2e3a68', '#d88a60']}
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
s = rep(s, "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode", "  const nightF = t => .55 * smooth(59.2, 62.4, t);   // the dusk of the forty days: the first stars at the end")
s = rep(s, "  // ---- Exodus 20 (20:1-21)", "  // ---- Exodus 24 (24:1-18)")
s = rep(s, "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 24\n    thr.visible = false; exoProps(t);")
HIDEQ = os.environ.get('HIDEQ', "'write', 'altar', 'book', 'blood', 'covenant'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", lambda _: "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- exoProps: the voice, the lamps, the fill light, the limit, the cloud (it comes in at the end), and the objects of the covenant
s = rex(s, r"const VOX = \[\[[^;]*\]\];", "const VOX = [[0.3, 2.7], [45.7, 48.9]];")
s = rep(s, "const kl = smooth(16.2, 17.2, t);", "const kl = Math.max(ON(t, 16.3, 16.7, 18.2, 18.8), smooth(58.3, 60.2, t));")
LFP = {'mount': (7.2, 3.0, 8.5, 1.0), 'summons': (6.6, 1.8, 6.6, 1.8), 'distance': (6.4, 1.6, 6.4, 1.7), 'alone': (4.6, 1.8, 5.6, 1.8), 'tell': (7.9, 1.6, 7.0, 1.8), 'answer': (7.2, 1.8, 9.0, 1.6),
       'write': (8.0, 1.0, 6.2, 1.5), 'altar': (7.6, 1.8, 7.0, 1.7), 'book': (7.8, 1.4, 6.8, 1.9), 'hear': (7.2, 1.8, 9.0, 1.6), 'blood': (8.0, 1.5, 7.0, 1.9), 'covenant': (7.4, 1.2, 7.6, 1.9),
       'ascend': (4.8, 2.0, 5.4, 1.6), 'sapphire': (4.4, 2.4, 2.8, 1.4), 'meal': (6.8, 2.8, 2.8, 1.8), 'called': (6.6, 2.6, 2.6, 1.9), 'climb': (5.2, 2.0, 1.6, 1.8), 'left': (5.6, 2.0, 1.6, 1.6),
       'cloud': (7.2, 3.0, 8.5, .8), 'forty': (4.0, 2.0, 6.5, 1.0)}
assert list(LFP) == SHOT_IDS
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % ((B[i],) + LFP[n]) for i, n in enumerate(SHOT_IDS)) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = false; });\n")
s = rep(s, "    { const kc = 1, kd = 1, kfire = 1, fl =", "    { const kc = smooth(53.6, 55.6, t), kd = 0, kfire = smooth(55.0, 56.8, t), fl =")
s = rep(s, "      const ks = 1, kw = 1;", "      const ks = smooth(55.0, 57.0, t) * (1 - .55 * smooth(58.5, 61.5, t)), kw = smooth(53.8, 56.2, t);")
# the glory cloud is a warm grey-brown, lit from inside, not the dark storm of Exodus 19-20
s = rep(s, "['#5a5c70', '#4a4c60', '#6a6a7c', '#3e4054']", "['#8a7466', '#7a6458', '#9a8272', '#6c5a4e']")
s = rep(s, "['#3a3640', '#2e2c34', '#4a444a', '#38343c']", "['#6a5448', '#5a4a42', '#7a6458', '#645048']")
s = rep(s, "['#4a4650', '#3c3a44', '#54505a']", "['#7a6a60', '#6a5a52', '#8a7a6e']")
s = rex(s, r"  const exoDust = t => \{[^\n]*\n[^\n]*\n", "  const exoDust = t => { const k = ON(t, 18.4, 19.2, 23.0, 24.2), k2 = ON(t, 0.0, 1.0, 62.0, 64.0);\n    dust.update(t, .4 * k2, [7.2, .3, 6.4]); dustR.update(t, 1.0 * k, [7.2, .2, 4.9]); };\n")
SH = "  const SHW = {" + ', '.join("%s: [%s, %s]" % (n, B[i], B[i + 1]) for i, n in enumerate(SHOT_IDS)) + "};   // the shot windows (data74.py)\n"
NEWOBJ = open(T + 'newobj74.js').read(); assert NEWOBJ.count('@@SH@@\n') == 1
NEWOBJ = NEWOBJ.replace('@@SH@@\n', SH)
i = s.index("  const exoProps = t => {\n")
s = s[:i] + NEWOBJ + "\n" + s[i:]
i = s.index("    FALL.forEach(o => {"); j = s.index('\n', i)
s = s[:j] + "\n    exo24(t);" + s[j:]

# ---- no washing line (its posts, rope and hanging cloths stand between the camera and the altar); the pool, the stones and the cloths on the ground stay
s = rex(s, r"    for \(const p of \[L0, L1\]\) b\.box\('#6b4a2c'[^\n]*\n", "")
s = rex(s, r"    b\.box\('#d8c9a0', \[\(L0\[0\] \+ L1\[0\]\) / 2[^\n]*\n", "")
s = rex(s, r"    \['#efe6d0', '#a8564a', '#e8dcc0', '#4a7a8a'[^\n]*\n", "")

# ---- the acts
i = s.index("  const T_BACK = 45.4"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + open(T + 'acts74.js').read() + "\n" + s[j:]
open(S + 'world74.js', 'w').write(s)
print('world74.js', len(s))
