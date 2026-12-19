#!/usr/bin/env python3
# Derives tools_ep110/mk_main110_run.py from tools_ep109/mk_main109_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep109; the shots, titles and phases are those of Ep110).
s = open('/home/claude/g11/tools_ep109/mk_main109_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main109.js from main108.js (shared page machinery copied) plus the Ep109 shots and titles. No camera shake: the field, the road, the gate and the wall between two neighbours are told plainly.",
        "# Builds g11/src/main110.js from main109.js (shared page machinery copied) plus the Ep110 shots and titles. No camera shake: the idol, the man who stands apart, the people who look toward the town and the family at its lamp are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep109')", "sys.path.insert(0, '/home/claude/g11/tools_ep110')")
s = rep(s, "from data109 import PLACE, B, SHOT_IDS", "from data110 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main108.js').read()", "t = open(SRC + 'main109.js').read()")
s = rep(s, "head = rep(head, 'Episode 108 - Leviticus 18.', 'Episode 109 - Leviticus 19.')", "head = rep(head, 'Episode 109 - Leviticus 19.', 'Episode 110 - Leviticus 20.')")
s = rep(s, """head = rep(head, "'./%s108.js'" % m, "'./%s109.js'" % m)""", """head = rep(head, "'./%s109.js'" % m, "'./%s110.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep109/cams109.py').read())", "exec(open('/home/claude/g11/tools_ep110/cams110.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-7.9 the LORD tells Moses that no one is to give his children to Molech and that the community must not look away (20:1-5) | 7.9-19.9 he will turn against him and cut him off from his people, and against those who consult mediums and spirits (20:3-6) | '
      '19.9-31.7 consecrate yourselves and be holy; keep my statutes and follow them; I am the LORD who makes you holy (20:7-8) | 31.7-40.7 the laws on family and sexual wrongs are repeated, each with its penalty (20:9-21) | '
      '40.7-46.2 do not follow the customs of the nations that I am driving out (20:22-23) | 46.2-52.0 you shall possess their land, a land flowing with milk and honey (20:24) | 52.0-62.9 you shall be holy to me, for I am holy; I have set you apart from the other peoples to be my own (20:26)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 1.9), (['NO ONE MAY GIVE', 'HIS CHILDREN'], 2.55, 4.45), (['TO MOLECH'], 4.55, 5.55), (['THE COMMUNITY', 'MUST NOT', 'LOOK AWAY'], 5.75, 7.7),
 (['THE LORD WILL', 'TURN AGAINST', 'THOSE WHO DO IT'], 9.2, 12.6), (['CUT OFF', 'FROM HIS PEOPLE'], 12.85, 14.3),
 (['HE WOULD TURN', 'AGAINST'], 15.75, 17.4), (['ANYONE WHO', 'CONSULTS MEDIUMS', 'AND SPIRITS'], 17.5, 19.55),
 (['CONSECRATE', 'YOURSELVES'], 21.05, 22.45), (['BE HOLY'], 22.6, 23.55), (['I AM THE LORD', 'YOUR GOD'], 23.9, 25.1), (['KEEP MY', 'STATUTES'], 26.0, 27.3), (['AND FOLLOW', 'THEM'], 27.4, 28.5), (['I AM THE LORD', 'WHO MAKES', 'YOU HOLY'], 28.7, 30.7),
 (['THE CHAPTER', 'REPEATS', 'EARLIER LAWS'], 32.1, 34.35), (['ON FAMILY AND', 'SEXUAL WRONGS'], 34.45, 36.5), (['EACH CARRIES', 'A PENALTY'], 36.8, 38.6), (['SOME OF THEM', 'DEATH'], 38.8, 40.3),
 (['DO NOT FOLLOW', 'THE CUSTOMS'], 41.1, 42.85), (['OF THE NATIONS'], 42.9, 44.0), (['I AM DRIVING', 'OUT BEFORE YOU'], 44.1, 45.8),
 (['YOU SHALL', 'POSSESS', 'THEIR LAND'], 47.15, 48.8), (['A LAND', 'FLOWING WITH', 'MILK AND HONEY'], 48.9, 50.9),
 (['YOU SHALL BE', 'HOLY TO ME'], 52.3, 53.7), (['FOR I, THE LORD,', 'AM HOLY'], 53.8, 56.0), (['I HAVE SET', 'YOU APART'], 56.6, 58.2), (['TO BE', 'MY OWN'], 58.85, 60.6)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['SET APART', 'CAN SOUND COLD'], 62.1, 64.2), (['HERE IT MEANS', 'BELONGING'], 64.4, 65.8), (['YOU ARE', 'MY OWN'], 65.95, 68.0),
 (['GOD DOES NOT', 'CHOOSE PEOPLE'], 69.05, 70.9), (['TO LOOK DOWN', 'ON OTHERS'], 70.95, 72.5), (['BUT TO BELONG', 'TO HIM'], 72.65, 74.5),
 (['MAYBE YOU FEEL', 'OUT OF PLACE'], 75.55, 77.0), (['BECAUSE OF', 'YOUR FAITH'], 77.55, 79.3),
 (['YOU ARE', 'NOT ALONE'], 80.55, 81.9), (['YOU BELONG', 'TO HIM'], 81.95, 83.8)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 19'", "REF = 'LEVITICUS 20'")
s = rep(s, "EPISODE 109'", "EPISODE 110'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 19', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 20', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main109.js', 'w')", "open(SRC + 'main110.js', 'w')")
s = rep(s, "print('main109.js'", "print('main110.js'")
s = rep(s, "'Episode 108' in l or 'EPISODE 108' in l or 'LEVITICUS 18\\'' in l or '108.js' in l", "'Episode 109' in l or 'EPISODE 109' in l or 'LEVITICUS 19\\'' in l or '109.js' in l")
open('/home/claude/g11/tools_ep110/mk_main110_run.py', 'w').write(s)
print('derived')
