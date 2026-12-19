#!/usr/bin/env python3
# Derives tools_ep105/mk_main105_run.py from tools_ep104/mk_main104_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep104; the shots, titles and phases are those of Ep105).
s = open('/home/claude/g11/tools_ep104/mk_main104_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main104.js from main103.js (shared page machinery copied) plus the Ep104 shots and titles. No camera shake: the rite, the flight and the offering are told plainly.",
        "# Builds g11/src/main105.js from main104.js (shared page machinery copied) plus the Ep105 shots and titles. No camera shake: the days, the washing and the offering are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep104')", "sys.path.insert(0, '/home/claude/g11/tools_ep105')")
s = rep(s, "from data104 import PLACE, B, SHOT_IDS", "from data105 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main103.js').read()", "t = open(SRC + 'main104.js').read()")
s = rep(s, "head = rep(head, 'Episode 103 - Leviticus 13.', 'Episode 104 - Leviticus 14.')", "head = rep(head, 'Episode 104 - Leviticus 14.', 'Episode 105 - Leviticus 15.')")
s = rep(s, """head = rep(head, "'./%s103.js'" % m, "'./%s104.js'" % m)""", """head = rep(head, "'./%s104.js'" % m, "'./%s105.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep104/cams104.py').read())", "exec(open('/home/claude/g11/tools_ep105/cams105.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-6.7 the LORD speaks of bodily discharges that made a person unclean for worship (15:1-2) | 6.7-17.7 a man with a discharge is unclean, and so is whatever he sits or lies on; whoever touches it must wash and is unclean until evening (15:2-12) | 17.7-23.4 when he is cleansed he waits seven days, washes and bathes in fresh water (15:13) | '
      '23.4-29.8 on the eighth day he brings two turtledoves or pigeons to the priest, who offers them for him (15:14-15) | 29.8-42.6 a woman\'s monthly period makes her unclean for seven days with the same rules for bed and seat; a flow outside her period makes her unclean for as long as it lasts (15:19-27) | '
      '42.6-50.9 when it stops she waits seven days, then brings two turtledoves or pigeons and the priest makes atonement for her (15:28-30) | 50.9-62.9 the LORD said to keep the Israelites apart from uncleanness so that they do not die through it by defiling his dwelling in their midst (15:31)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['BODILY', 'DISCHARGES'], 1.65, 3.4), (['UNCLEAN', 'FOR WORSHIP'], 4.5, 6.3),
 (['A MAN WITH', 'A DISCHARGE'], 6.8, 8.4), (['UNCLEAN'], 8.5, 9.5), (['WHATEVER', 'HE SITS'], 10.2, 11.3), (['OR LIES ON'], 11.4, 12.7), (['WHOEVER', 'TOUCHES IT'], 12.9, 14.0), (['MUST WASH'], 14.15, 14.9), (['UNCLEAN', 'UNTIL EVENING'], 15.3, 17.4),
 (['WHEN HE IS', 'CLEANSED'], 17.8, 18.95), (['SEVEN DAYS'], 19.45, 20.3), (['HE WASHES'], 20.4, 20.95), (['BATHES IN', 'FRESH WATER'], 21.15, 23.0),
 (['THE EIGHTH', 'DAY'], 23.45, 24.3), (['TWO TURTLEDOVES', 'OR PIGEONS'], 24.9, 26.5), (['THE PRIEST'], 26.65, 27.5), (['OFFERS THEM', 'FOR HIM'], 27.95, 29.5),
 (['A WOMAN\\'S', 'PERIOD'], 29.95, 31.3), (['UNCLEAN', 'SEVEN DAYS'], 31.85, 33.5), (['THE SAME', 'RULES'], 34.05, 35.0), (['BED', 'AND SEAT'], 35.3, 36.9),
 (['A FLOW OUTSIDE', 'HER PERIOD'], 37.3, 39.05), (['AS LONG AS', 'IT LASTS'], 40.5, 42.4),
 (['WHEN IT STOPS'], 42.65, 43.5), (['SHE WAITS', 'SEVEN DAYS'], 43.65, 45.3), (['TWO TURTLEDOVES', 'OR PIGEONS'], 45.6, 48.0), (['ATONEMENT'], 49.05, 50.6),
 (['THE LORD', 'SAID'], 50.95, 52.2), (['KEEP THE', 'ISRAELITES APART'], 52.4, 54.2), (['UNCLEANNESS'], 54.3, 55.4), (['SO THEY', 'DO NOT DIE'], 55.5, 57.4), (['DEFILING', 'MY DWELLING'], 57.55, 58.95), (['IN THEIR', 'MIDST'], 59.0, 60.0)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['NOTHING HERE', 'SAYS ANYONE', 'DID WRONG'], 62.05, 64.8), (['NATURAL', 'CONDITIONS', 'OF THE BODY'], 65.5, 68.9),
 (['THE REASON', 'GIVEN'], 69.55, 70.9), (['GOD LIVED IN', 'THE MIDST OF', 'HIS PEOPLE'], 71.0, 73.95),
 (['MAYBE YOU ARE', 'EMBARRASSED'], 74.35, 75.95), (['BY YOUR BODY', 'OR ILLNESS'], 76.0, 78.2),
 (['GOD DID NOT', 'TURN FROM', 'HIS PEOPLE'], 78.65, 80.7), (['BRING HIM', 'YOUR WHOLE LIFE'], 80.9, 83.6)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 14'", "REF = 'LEVITICUS 15'")
s = rep(s, "EPISODE 104'", "EPISODE 105'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 14', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 15', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main104.js', 'w')", "open(SRC + 'main105.js', 'w')")
s = rep(s, "print('main104.js'", "print('main105.js'")
s = rep(s, "'Episode 103' in l or 'EPISODE 103' in l or 'LEVITICUS 13\\'' in l or '103.js' in l", "'Episode 104' in l or 'EPISODE 104' in l or 'LEVITICUS 14\\'' in l or '104.js' in l")
open('/home/claude/g11/tools_ep105/mk_main105_run.py', 'w').write(s)
print('derived')
