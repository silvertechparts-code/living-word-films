#!/usr/bin/env python3
# Derives tools_ep106/mk_main106_run.py from tools_ep105/mk_main105_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep105; the shots, titles and phases are those of Ep106).
s = open('/home/claude/g11/tools_ep105/mk_main105_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main105.js from main104.js (shared page machinery copied) plus the Ep105 shots and titles. No camera shake: the days, the washing and the offering are told plainly.",
        "# Builds g11/src/main106.js from main105.js (shared page machinery copied) plus the Ep106 shots and titles. No camera shake: the day of atonement, the lots, the offering and the goat that is led away are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep105')", "sys.path.insert(0, '/home/claude/g11/tools_ep106')")
s = rep(s, "from data105 import PLACE, B, SHOT_IDS", "from data106 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main104.js').read()", "t = open(SRC + 'main105.js').read()")
s = rep(s, "head = rep(head, 'Episode 104 - Leviticus 14.', 'Episode 105 - Leviticus 15.')", "head = rep(head, 'Episode 105 - Leviticus 15.', 'Episode 106 - Leviticus 16.')")
s = rep(s, """head = rep(head, "'./%s104.js'" % m, "'./%s105.js'" % m)""", """head = rep(head, "'./%s105.js'" % m, "'./%s106.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep105/cams105.py').read())", "exec(open('/home/claude/g11/tools_ep106/cams106.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-9.4 after the death of Aaron\'s sons the LORD says that Aaron must not enter behind the veil whenever he pleases or he will die (16:1-2) | 9.4-16.9 he may enter once a year, bathed, in sacred linen, with a bull as a sin offering for himself (16:3-6) | 16.9-23.9 he takes two goats from the community and casts lots, one for the LORD, one for Azazel (16:5-10) | '
      '23.9-30.2 incense and coals inside the veil, and the blood sprinkled before the cover (16:12-15) | 30.2-35.4 the LORD\'s goat is offered for the people and the sanctuary is purified (16:15-20) | 35.4-48.7 Aaron lays both hands on the live goat and confesses all Israel\'s sins over it; a man leads it into the wilderness where it carries their sins to an isolated place (16:21-22) | '
      '48.7-62.9 a lasting law: on the tenth day of the seventh month humble yourselves and do no work; on this day you are cleansed from all your sins before the LORD (16:29-30)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(["AFTER THE DEATH", "OF AARON'S SONS"], 1.0, 2.95), (['THE LORD', 'SAID'], 3.05, 3.95), (['MUST NOT', 'ENTER'], 4.2, 5.2), (['BEHIND', 'THE VEIL'], 5.25, 6.4), (['WHENEVER HE', 'PLEASES'], 6.45, 7.5), (['OR HE', 'WILL DIE'], 7.8, 9.0),
 (['ONCE', 'A YEAR'], 10.15, 11.0), (['BATHED'], 11.2, 12.0), (['SACRED', 'LINEN'], 12.05, 13.0), (['A BULL AS A', 'SIN OFFERING'], 13.55, 15.4), (['FOR HIMSELF'], 15.45, 16.2),
 (['TWO GOATS'], 17.4, 18.2), (['FROM THE', 'COMMUNITY'], 18.3, 19.05), (['CASTS LOTS'], 19.1, 20.05), (['ONE FOR', 'THE LORD'], 20.7, 21.75), (['ONE FOR', 'AZAZEL'], 22.05, 23.2),
 (['INCENSE', 'AND COALS'], 24.4, 26.05), (['INSIDE', 'THE VEIL'], 26.1, 27.1), (['BLOOD BEFORE', 'THE COVER'], 27.65, 29.5),
 (["THE LORD'S", 'GOAT'], 30.55, 31.9), (['FOR THE', 'PEOPLE'], 32.0, 32.8), (['PURIFIES THE', 'SANCTUARY'], 33.0, 34.75),
 (['BOTH HANDS', 'ON THE GOAT'], 35.85, 37.95), (['CONFESSES', "ISRAEL'S SINS"], 38.4, 40.75),
 (['A MAN LEADS', 'THE GOAT'], 41.9, 43.3), (['INTO THE', 'WILDERNESS'], 43.4, 44.65), (['IT CARRIES', 'THEIR SINS'], 44.8, 46.3), (['AN ISOLATED', 'PLACE'], 46.55, 47.95),
 (['A LASTING', 'LAW'], 48.9, 50.0), (['THE TENTH DAY', 'OF THE SEVENTH MONTH'], 50.5, 52.4), (['HUMBLE', 'YOURSELVES'], 52.55, 53.95), (['DO NO WORK'], 54.1, 55.0), (['ON THIS DAY', 'YOU ARE CLEANSED'], 55.2, 57.2), (['FROM ALL YOUR SINS', 'BEFORE THE LORD'], 57.35, 59.0)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['ONCE A YEAR,', 'THE WHOLE', 'PEOPLE STOPPED'], 62.05, 64.7), (['HUMBLED', 'THEMSELVES'], 64.8, 66.55), (['FACED THEIR', 'SINS TOGETHER'], 66.75, 68.9),
 (['THEIR SINS', 'WERE NAMED'], 69.3, 70.8), (['THEN CARRIED', 'FAR AWAY'], 70.95, 72.6),
 (['MAYBE YOU CARRY', 'OLD GUILT'], 73.65, 75.8), (['YOU KEEP DRAGGING', 'BACK WITH YOU'], 75.95, 78.2),
 (['BRING IT', 'TO GOD TODAY'], 78.45, 80.2), (['LET IT BE', 'CARRIED AWAY'], 80.4, 82.5)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 15'", "REF = 'LEVITICUS 16'")
s = rep(s, "EPISODE 105'", "EPISODE 106'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 15', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 16', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main105.js', 'w')", "open(SRC + 'main106.js', 'w')")
s = rep(s, "print('main105.js'", "print('main106.js'")
s = rep(s, "'Episode 104' in l or 'EPISODE 104' in l or 'LEVITICUS 14\\'' in l or '104.js' in l", "'Episode 105' in l or 'EPISODE 105' in l or 'LEVITICUS 15\\'' in l or '105.js' in l")
open('/home/claude/g11/tools_ep106/mk_main106_run.py', 'w').write(s)
print('derived')
