#!/usr/bin/env python3
# Builds newobj_tail94.js (the objects of Leviticus 4: the sin offering) from the Ep93 tail (altar fire, wood, smoke, dwelling logic, bowls, platter, fat on the altar, ropes) with the times of this episode.
T = '/home/claude/g11/tools_ep94/'
s = open('/home/claude/g11/tools_ep93/newobj_tail93.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
L = s.split('\n')
assert L[0].startswith('  // ---------------- Leviticus 3'), L[0][:50]
head = ["  // ---------------- Leviticus 4 (4:1-35): the sin offering for a sin committed unintentionally: the anointed priest brings a young bull without blemish, lays his hand on its head, and its blood is brought before the LORD (4:3-7); all its fat is burned on the altar (4:8-10, 4:19);",
        "  // the whole community, the elders lay their hands on a young bull and the same rite is done (4:13-21); a ruler brings a male goat without blemish (4:22-23); an ordinary person brings a female goat or a lamb without blemish and lays a hand on its head (4:27-28, 4:32-33); for the community, the ruler and the ordinary person the priest makes atonement and they are forgiven (4:20, 4:26, 4:31, 4:35).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): the dwelling with the cloud at rest, the bowl, the platter, the ropes, the yard and who stands where; the slaughter itself is not shown: the animal is led away and the giver bows."]
s = '\n'.join(head + L[3:])
s = s.replace('exo93', 'exo94')
s = rep(s, "const qK1 = t => ON(t, 28.9, 29.6, 31.8, 34.5), qK2 = t => ON(t, 40.3, 40.9, 42.4, 44.5), qK3 = t => ON(t, 45.9, 46.6, 49.0, 52.0);   // the fat of the calf (3:3-5), of the lamb (3:9-11) and of the goat (3:14-16) is burned",
         "const qK1 = t => ON(t, 20.6, 21.3, 23.0, 25.5), qK2 = t => ON(t, 29.2, 29.8, 31.5, 33.0), qK3 = t => ON(t, 50.9, 51.6, 54.5, 58.0);   // the fat of the bull of the priest (4:8-10) and of the bull of the community (4:19) is burned; the third glow is the forgiveness (4:35)")
s = rep(s, "gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 28.9, 29.8, 31.5, 33.5) + .3 * ON(t, 40.3, 41.0, 42.0, 44.0) + .55 * ON(t, 45.9, 46.7, 49.0, 51.0) + .4 * ON(t, 48.5, 49.3, 51.5, 53.0) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);",
         "gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 17.9, 18.5, 19.4, 20.4) + .3 * ON(t, 29.2, 29.8, 31.0, 32.5) + .6 * ON(t, 50.6, 51.3, 54.0, 56.0) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);")
s = rep(s, "const SE = [[21.2], [21.5, 39.1, 45.4], [21.8, 39.4], [23.4]];", "const SE = [[], [], [], []];   // (no blood is shown on the altar in this episode)")
s = rep(s, "[29.1, 40.5, 46.1].forEach((tp, k) => {", "[20.5, 29.3, 9999].forEach((tp, k) => {")
s = rep(s, "// ---- the blood against the altar on its four sides (3:2, 3:8, 3:13): the stains grow with each throwing; the fat and the kidneys laid on the wood (3:5, 3:11, 3:16) burn and sink",
         "// ---- the fat laid on the wood of the altar (4:8-10, 4:19) burns and sinks; no blood is shown on the altar")
s = rep(s, "the glory shows at \"the LORD told Moses\" (3:1), at the burning of the fat (3:5, 3:16) and in the last picture (3:17)", "the glory shows at \"the LORD told Moses\" (4:1), when the blood is brought before the LORD (4:6-7), at the forgiveness (4:35) and in the last picture")
assert 'Leviticus 3' not in s and 'exo93' not in s, [l[:80] for l in s.split('\n') if 'exo93' in l or 'Leviticus 3' in l]
open(T + 'newobj_tail94.js', 'w').write(s if s.endswith('\n') else s + '\n')
print('newobj_tail94.js', len(s))
