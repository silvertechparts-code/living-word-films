#!/usr/bin/env python3
# Derives g11/src/world70.js from world69.js (Mount Sinai in the terrain, the cloud, the smoke, the fire, the lightning, the camp, the people and the helpers) and replaces the Exodus 19 acts with the Exodus 20 acts
# (verse numbers after the NRSV-CE; the film follows the chapter): God spoke all these words (20:1); I am the LORD your God, who brought you out of Egypt, out of the house of slavery (20:2); no other gods, no idols, no bowing to them (20:3-5);
# do not take the LORD's name in vain (20:7); the sabbath: six days for work, the seventh for the LORD (20:8-11); honor your father and your mother, that you may live long in the land the LORD gives you (20:12);
# you shall not kill, commit adultery, steal, bear false witness against your neighbor (20:13-16); you shall not covet your neighbor's house or wife, or anything that is his (20:17);
# all the people saw the thunder and lightning and the mountain smoking; they were afraid and stood at a distance (20:18); they told Moses: you speak to us, not God, or we will die (20:19); Moses said: do not be afraid, God has come to test you, so that you will not sin (20:20).
# (20:6, 20:21-26 and the trumpet of 20:18 are not in the film.)
import os, re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import PLACE, B, FLS, BOLT, T_BACK, T_SAB, T_TENT
S = '/home/claude/g11/src/'
T = '/home/claude/g11/tools_ep70/'
s = open(S + 'world69.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def rex(s, pat, b):
    m = re.findall(pat, s, flags=re.S); assert len(m) == 1, (len(m), pat[:60]); return re.sub(pat, lambda _: b, s, count=1, flags=re.S)

# ---- header
L = s.split('\n'); k = [i for i, x in enumerate(L) if x.startswith('import')][0]
HDR = ["// Episode 70: Exodus 20 (verse numbers after the NRSV-CE; the film follows the chapter). The people stand at the foot of Mount Sinai, where Episode 69 ended.",
"// God spoke all these words (20:1): I am the LORD your God, who brought you out of Egypt, out of the house of slavery (20:2); no other gods besides me, no idols, no bowing to them (20:3-5); do not take the LORD's name in vain (20:7); the sabbath: six days for work, the seventh for the LORD (20:8-11);",
"// honor your father and your mother, that you may live long in the land the LORD gives you (20:12); you shall not kill, commit adultery, steal or bear false witness against your neighbor (20:13-16); you shall not covet your neighbor's house or wife, or anything that is his (20:17);",
"// all the people saw the thunder and lightning and the mountain smoking; they were afraid and stood at a distance (20:18); they said to Moses: you speak to us, not God, or we will die (20:19); Moses said: do not be afraid, God has come to test you, so that you will not sin (20:20).",
"// (20:6, 20:21-26 and the trumpet of 20:18 are not in the film in words.) Cinematic interpretation (Scripture gives none of these): the mountain, the cloud, the smoke and the fire, the lightning and the thunder as the voice of God (never a figure), the groups of the people, the lamps of the camp, how they step back, the gestures of Moses.",
"// No tablets are shown: the chapter does not mention them. The sky, the people and the helpers are those of Episodes 60-69."]
s = '\n'.join(HDR + L[k:])

# ---- the flashes of the lightning, where they strike
i = s.index("  const FLS = "); j = s.index('\n', i)
s = s[:i] + "  const FLS = %r, BOLT = %r, RINGS = [];                                   // the flashes of the voice of God, where they strike (no horn in this episode)" % (FLS, BOLT) + s[j:]
s = rep(s, "const FALL = Array.from({ length: 16 }", "const FALL = Array.from({ length: 0 }")

# ---- the voice of God as light over the summit, and the lamps of the camp (the sabbath)
s = rep(s, "  const lordG = spriteGlow(0, 0, 0, 2.2, 0xffd890, 0); lordG.visible = false; g.add(lordG);\n",
 "  const lordG = spriteGlow(0, 0, 0, 2.2, 0xffd890, 0); lordG.visible = false; g.add(lordG);\n"
 "  const voiceG = spriteGlow(SINP[0], sumY + 1.5, SINP[1] + .25, 6.0, 0xffe2a8, 0); voiceG.visible = false; g.add(voiceG);   // the voice of God is only light over the mountain (20:1)\n"
 "  const LAN = CTE_L();\n")
# CTE is defined later than lordG: the lamps are made right after the tents
s = rep(s, "  const LAN = CTE_L();\n", "")
s = rep(s, "  { const b = new GB(rng(6740));", "  const LAN = CTE.map(([x, z]) => { const ex = x + (CAMP[0] - x) * .16, ez = z + (CAMP[1] - z) * .16, y = hC(ex, ez), sp = spriteGlow(ex, y + .2, ez, .55, 0xffc070, 0); sp.visible = false; g.add(sp);\n"
 "    const b = new THREE.Mesh(new THREE.BoxGeometry(.05, .08, .05), new THREE.MeshLambertMaterial({ color: 0x5a4430, emissive: 0x6a3c10 })); b.position.set(ex, y + .05, ez); g.add(b); return { sp, b }; });   // a small lamp at each tent\n"
 "  { const b = new GB(rng(6740));")

# ---- exoProps: the voice, the lamps, the fill light, the stakes, the cloud
i = s.index("    // the light of the LORD on Moses on the ledge (19:3-6)"); j = s.index("    // the warm fill on the faces")
s = s[:i] + ("    // the voice of God (20:1-17): only light and thunder over the mountain; a soft golden glow over the summit swells with each command\n"
 "    { const VOX = [[0.4, 5.45], [6.9, 11.8], [13.4, 20.4], [22.0, 26.6], [28.2, 34.6], [36.2, 40.4]]; let k = 0; for (const [a, b] of VOX) k = Math.max(k, ON(t, a - .15, a + .3, b - .25, b + .5));\n"
 "      voiceG.position.set(SINP[0], sumY + 1.5, SINP[1] + .25); voiceG.material.opacity = .34 * k * (.92 + .08 * Math.sin(t * 8.3)); voiceG.visible = k > .01; }\n"
 "    // the lamps of the camp are lit for the sabbath and burn on\n"
 "    { const kl = smooth(16.2, 17.2, t); LAN.forEach((o, q) => { const fl = .9 + .08 * Math.sin(t * 11 + q) + .04 * Math.sin(t * 19 + q * 2); o.sp.visible = kl > .01; o.sp.material.opacity = .85 * kl * fl; }); }\n") + s[j:]
LF = [(0.0, 7.2, 3.0, 8.5, 1.2), (3.1, 6.2, 2.2, 7.5, 1.8), (6.9, 7.0, 3.5, 8.0, 1.8), (9.4, 3.9, 1.6, 4.2, 2.0), (12.7, 6.2, 1.5, 3.6, 1.9), (16.0, 4.4, 2.0, 8.0, 1.4), (20.8, 3.9, 1.5, 4.3, 2.0), (23.8, 8.5, 2.0, 5.0, 1.7),
      (27.7, 5.5, 1.8, 4.2, 1.9), (30.7, 7.2, 1.0, 9.0, 1.0), (35.4, 4.8, 1.8, 7.0, 1.6), (38.7, 3.9, 1.5, 4.3, 1.9), (41.8, 7.2, 3.0, 8.5, 1.0), (45.4, 7.0, 3.5, 8.0, 1.5), (48.8, 8.6, 1.6, 5.8, 1.6), (52.9, 7.0, 1.5, 7.2, 2.0), (55.8, 7.2, 2.5, 8.5, 1.5)]
LFS = '[' + ', '.join('[%s, %s, %s, %s, %s]' % r for r in LF) + ']'
s = rex(s, r"const LF = \[\[[^;]*\]\];", "const LF = %s;" % LFS)
s = rex(s, r"    STK\.forEach\(\(gr, i\) => \{[^\n]*\n", "    STK.forEach((gr, i) => { gr.visible = true; gr.scale.set(1, 1, 1); });   // the limit stays\n")
s = rex(s, r"    ROP\.forEach\(\(m, i\) => \{[^\n]*\n", "    ROP.forEach((m, i) => { m.visible = true; m.scale.y = m.scale.z = .012; });\n")
s = rep(s, "    hold(CROWD[ELD[0]], 1, hornM, [.1, 1, .25], t >= TE - .2 && t < TF);", "    hold(CROWD[0], 1, hornM, [.1, 1, .25], false);   // (no horn in this episode)")
s = rep(s, "    { const kc = smooth(41.9, 46.5, t), kd = smooth(42.4, 46.0, t), kfire = smooth(50.4, 52.2, t), fl =", "    { const kc = 1, kd = 1, kfire = 1, fl =")
s = rep(s, "      const ks = smooth(50.2, 52.0, t), kw = smooth(50.3, 53.0, t);", "      const ks = 1, kw = 1;")
s = rep(s, "  const exoDust = t => { const k = ON(t, 44.9, 46.0, 59.0, 60.5), k2 = ON(t, 0.0, 1.0, 59.0, 60.5);", "  const exoDust = t => { const k = ON(t, 45.3, 45.9, 48.2, 49.2), k2 = ON(t, 0.0, 1.0, 59.0, 60.5);")
s = rep(s, "    dust.update(t, .5 * k2 + .5 * k, [5.5, .3, 6.2]); dustR.update(t, 1.2 * k, [6.6, .2, 5.0]); };", "    dust.update(t, .4 * k2 + 1.0 * k, [7.2, .3, 6.4]); dustR.update(t, 1.2 * k, [7.0, .2, 6.2]); };")
s = rep(s, "  const nightF = t => 0;   // daylight throughout: the morning of the arrival, the gold of the climb, the morning of the washing, the sunset of the limit, the storm and the fire of the third day",
           "  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode")
s = s.replace("    // ---- Exodus 19\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 20\n    thr.visible = false; exoProps(t);")
s = s.replace("  // ---- Exodus 19 (19:1-25)", "  // ---- Exodus 20 (20:1-21)")

# ---- the light of the sky: the storm, then the fire on the mountain, the flashes of the lightning
BASE = [(0.0, 'STORM'), (2.2, 'STORM'), (3.3, 'FIRE'), (60.5, 'FIRE'), (60.6, 'FIRE'), (90.0, 'FIRE')]
CL = {'STORM': '#6a7088', 'FIRE': '#8a5a48'}
CE = {'STORM': '#2a2e40', 'FIRE': '#5a3028'}
BGG = {'STORM': ['#34406a', '#7a86a0'], 'FIRE': ['#242a48', '#b0603a'], 'FLASH': ['#c0cce8', '#e0e4f4']}
light_k = [(a, 'Dk(%s, ...%s)' % (a, p)) for a, p in BASE]; bg_k = [(a, "[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1])) for a, p in BASE]
cloud_k = [(a, "[%s, '%s']" % (a, CL[p])) for a, p in BASE]; cem_k = [(a, "[%s, '%s']" % (a, CE[p])) for a, p in BASE]
for tf in FLS:
    base = 'STORM' if tf < 3.0 else 'FIRE'
    for (tt, p) in ((round(tf - .06, 2), base), (tf, 'FLASH'), (round(tf + .16, 2), base)):
        light_k.append((tt, 'Dk(%s, ...%s)' % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for kk in (cloud_k, cem_k, light_k, bg_k): kk.sort(key=lambda x: x[0]); assert all(kk[q][0] < kk[q + 1][0] for q in range(len(kk) - 1)), [x[0] for x in kk]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]
i = s.index("  const light = [Dk(0.0"); j = s.index("  // the leftovers of an earlier stage")
s = s[:i] + ("  const light = [" + ', '.join([x[1] for x in light_k]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n") + s[j:]

HIDEQ = os.environ.get('HIDEQ', "'moses', 'name', 'told', 'said'")
s = re.sub(r"const HIDEQ = \[[^\]]*\];", "const HIDEQ = [%s];" % HIDEQ, s, count=1)
assert "const HIDEQ = [%s];" % HIDEQ in s

# ---- the acts
i = s.index("  // ================================ the acts (Exodus 19)"); j = s.index("  // ---- the cave of Machpelah")
s = s[:i] + "  const T_BACK = %r, T_SAB = %r, T_TENT = %r;   // the cuts at which the people go to their tents and are set far off (data70.py)\n" % (T_BACK, list(T_SAB), list(T_TENT)) + open(T + 'acts70.js').read() + "\n" + s[j:]
open(S + 'world70.js', 'w').write(s)
print('world70.js', len(s))
