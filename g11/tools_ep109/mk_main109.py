#!/usr/bin/env python3
# Derives tools_ep109/mk_main109_run.py from tools_ep108/mk_main108_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep108; the shots, titles and phases are those of Ep109).
s = open('/home/claude/g11/tools_ep108/mk_main108_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main108.js from main107.js (shared page machinery copied) plus the Ep108 shots and titles. No camera shake: the family at its lamp, the neighbours, the walled town and the father at the front of his home are told plainly.",
        "# Builds g11/src/main109.js from main108.js (shared page machinery copied) plus the Ep109 shots and titles. No camera shake: the field, the road, the gate and the wall between two neighbours are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep108')", "sys.path.insert(0, '/home/claude/g11/tools_ep109')")
s = rep(s, "from data108 import PLACE, B, SHOT_IDS", "from data109 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main107.js').read()", "t = open(SRC + 'main108.js').read()")
s = rep(s, "head = rep(head, 'Episode 107 - Leviticus 17.', 'Episode 108 - Leviticus 18.')", "head = rep(head, 'Episode 108 - Leviticus 18.', 'Episode 109 - Leviticus 19.')")
s = rep(s, """head = rep(head, "'./%s107.js'" % m, "'./%s108.js'" % m)""", """head = rep(head, "'./%s108.js'" % m, "'./%s109.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep108/cams108.py').read())", "exec(open('/home/claude/g11/tools_ep109/cams109.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-8.3 the LORD tells Moses to speak to all the people: be holy, for I, the LORD your God, am holy (19:1-2) | 8.3-13.2 revere your mother and father, keep my sabbaths, do not turn to idols (19:3-4) | '
      '13.2-21.4 when you harvest, do not reap to the edge of your field; leave the gleanings for the poor and the foreigner (19:9-10) | 21.4-28.1 do not steal, lie or deceive; do not withhold a worker\'s wages overnight (19:11-13) | '
      '28.1-33.2 do not curse the deaf or put a stumbling block before the blind (19:14) | 33.2-42.2 judge fairly, with no partiality to the poor or deference to the great; do not stand by when your neighbor\'s life is at stake (19:15-16) | '
      '42.2-51.3 do not hate your brother in your heart, take revenge or bear a grudge; love your neighbor as yourself (19:17-18) | 51.3-62.9 stand up before the aged; do not mistreat the foreigner; love him as yourself, for you were foreigners in Egypt (19:32-34)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.55, 1.8), (['SPEAK TO ALL', 'THE PEOPLE'], 1.95, 3.4), (['BE HOLY'], 3.7, 4.65), (['I, THE LORD,', 'YOUR GOD,', 'AM HOLY'], 4.85, 7.4),
 (['REVERE YOUR', 'MOTHER', 'AND FATHER'], 8.4, 10.0), (['KEEP MY', 'SABBATHS'], 10.15, 11.45), (['DO NOT TURN', 'TO IDOLS'], 11.6, 13.2),
 (['WHEN YOU', 'HARVEST'], 14.15, 15.2), (['DO NOT REAP', 'TO THE EDGE', 'OF YOUR FIELD'], 15.35, 17.6), (['LEAVE THE', 'GLEANINGS'], 17.85, 19.05), (['FOR THE', 'POOR'], 19.1, 19.8), (['AND THE', 'FOREIGNER'], 19.85, 21.3),
 (['DO NOT', 'STEAL'], 21.55, 22.7), (['LIE OR', 'DECEIVE'], 22.8, 24.3), (['DO NOT', 'WITHHOLD'], 24.45, 25.45), (["A WORKER'S", 'WAGES'], 25.5, 26.55), (['OVERNIGHT'], 26.6, 27.9),
 (['DO NOT CURSE', 'THE DEAF'], 28.25, 29.75), (['OR PUT A', 'STUMBLING BLOCK'], 29.85, 31.15), (['BEFORE', 'THE BLIND'], 31.2, 33.0),
 (['JUDGE', 'FAIRLY'], 33.35, 34.55), (['NO PARTIALITY', 'TO THE POOR'], 34.65, 36.6), (['OR DEFERENCE', 'TO THE GREAT'], 36.7, 38.4), (['DO NOT', 'STAND BY'], 38.7, 39.75), (['WHEN YOUR', "NEIGHBOR'S LIFE", 'IS AT STAKE'], 39.85, 42.1),
 (['DO NOT HATE', 'YOUR BROTHER', 'IN YOUR HEART'], 43.05, 45.15), (['DO NOT TAKE', 'REVENGE'], 45.45, 46.7), (['OR BEAR', 'A GRUDGE'], 46.75, 48.2), (['LOVE YOUR', 'NEIGHBOR', 'AS YOURSELF'], 48.5, 51.2),
 (['STAND UP', 'BEFORE', 'THE AGED'], 51.55, 53.3), (['DO NOT MISTREAT', 'THE FOREIGNER'], 53.6, 55.4), (['LOVE HIM', 'AS YOURSELF'], 56.4, 57.6), (['FOR YOU WERE', 'FOREIGNERS'], 57.75, 58.85), (['IN EGYPT'], 58.95, 60.6)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['HOLINESS HERE IS', "A FIELD'S EDGE", 'LEFT FOR THE POOR'], 62.1, 65.3), (['A WORKER', 'PAID ON TIME'], 65.75, 67.5), (['THE TRUTH', 'TOLD'], 67.7, 69.3),
 (['AND AT', 'THE CENTER'], 70.05, 71.35), (['LOVE YOUR NEIGHBOR', 'AS YOURSELF'], 71.45, 73.6),
 (['HOLY SOUNDS', 'FAR AWAY'], 74.75, 77.2), (['IT STARTS WITH', 'THE PERSON', 'BESIDE YOU'], 77.5, 80.5),
 (['BE FAIR,', 'BE HONEST,'], 81.25, 82.4), (['BE KIND'], 82.5, 84.4)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 18'", "REF = 'LEVITICUS 19'")
s = rep(s, "EPISODE 108'", "EPISODE 109'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 18', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 19', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main108.js', 'w')", "open(SRC + 'main109.js', 'w')")
s = rep(s, "print('main108.js'", "print('main109.js'")
s = rep(s, "'Episode 107' in l or 'EPISODE 107' in l or 'LEVITICUS 17\\'' in l or '107.js' in l", "'Episode 108' in l or 'EPISODE 108' in l or 'LEVITICUS 18\\'' in l or '108.js' in l")
open('/home/claude/g11/tools_ep109/mk_main109_run.py', 'w').write(s)
print('derived')
