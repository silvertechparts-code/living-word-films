#!/usr/bin/env python3
# Builds g11/src/main97.js from main96.js (shared page machinery copied) plus the Ep97 shots and titles: derived from tools_ep96/mk_main96.py by exact replacements.
import re
s = open('/home/claude/g11/tools_ep96/mk_main96.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main96.js from main95.js (shared page machinery copied) plus the Ep96 shots and titles. No camera shake: the restitution and the fire are told plainly.",
        "# Builds g11/src/main97.js from main96.js (shared page machinery copied) plus the Ep97 shots and titles. No camera shake: the law of the offerings is told plainly.")
s = s.replace('/home/claude/g11/tools_ep96', '/home/claude/g11/tools_ep97').replace('data96', 'data97').replace('cams96.py', 'cams97.py')
s = rep(s, "open(SRC + 'main95.js')", "open(SRC + 'main96.js')")
s = rep(s, "head = rep(head, 'Episode 95 - Leviticus 5.', 'Episode 96 - Leviticus 6.')", "head = rep(head, 'Episode 96 - Leviticus 6.', 'Episode 97 - Leviticus 7.')")
s = rep(s, """head = rep(head, "'./%s95.js'" % m, "'./%s96.js'" % m)""", """head = rep(head, "'./%s96.js'" % m, "'./%s97.js'" % m)""")
# the phases comment
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-2.6 the LORD gave Moses the law (7:1) | 2.6-8.7 the law of the guilt offering is most holy, the priests eat it in a holy place (7:1-6) | 8.7-22.9 the communion sacrifice for a thanksgiving: loaves and flat cakes mixed with oil, the meat eaten on the day it is offered, none left until morning (7:11-15) | '
      '22.9-34.3 a vow offering or a freewill offering may be eaten that day and the next (7:16) | 34.3-37.3 what is left on the third day is burned, not eaten (7:17-18) | 37.3-42.4 the LORD forbids the fat and the blood (7:22-27) | 42.4-50.9 the breast and the right thigh are the priests\' lasting due from the Israelites (7:28-36) | '
      '50.9-62.9 these are the laws the LORD gave Moses on Mount Sinai, on the day he commanded Israel to bring their offerings (7:37-38)\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep97, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD GAVE', 'MOSES THE LAW'], 0.55, 2.55), (['THE GUILT', 'OFFERING'], 2.6, 4.0), (['MOST HOLY'], 4.25, 5.3), (['THE PRIESTS', 'EAT IT'], 5.7, 6.9), (['IN A', 'HOLY PLACE'], 6.95, 8.2),
 (['COMMUNION', 'SACRIFICE'], 9.45, 10.9), (['A THANKSGIVING'], 11.55, 12.45), (['LOAVES'], 13.25, 14.0), (['FLAT CAKES'], 14.05, 15.2), (['MIXED WITH OIL'], 15.25, 16.6),
 (['THE MEAT'], 17.4, 17.95), (['THANKSGIVING', 'OFFERING'], 18.0, 19.2), (['MUST BE', 'EATEN'], 19.25, 20.3), (['ON THE DAY', 'IT IS OFFERED'], 20.35, 21.75), (['NONE LEFT', 'UNTIL MORNING'], 22.1, 24.1),
 (['A VOW', 'OFFERING'], 25.15, 26.3), (['A FREEWILL', 'OFFERING'], 26.45, 27.8), (['EATEN', 'THAT DAY'], 27.9, 28.85), (['WHAT IS', 'LEFT OVER'], 29.3, 30.5), (['THE NEXT DAY'], 30.7, 31.7),
 (['ON THE', 'THIRD DAY'], 33.5, 34.3), (['MUST BE', 'BURNED'], 34.35, 35.6), (['NOT EATEN'], 35.7, 36.9),
 (['THE LORD', 'FORBIDS'], 37.95, 38.85), (['THE FAT'], 38.9, 39.45), (['AND THE BLOOD'], 39.5, 40.35), (['YOU SHALL EAT', 'NEITHER'], 40.4, 41.8),
 (['THE PRIESTS', 'RECEIVE'], 42.65, 43.65), (['THE BREAST'], 43.7, 44.6), (['THE RIGHT THIGH'], 44.65, 45.45), (['OF THE COMMUNION', 'SACRIFICES'], 45.5, 47.1), (['A LASTING', 'DUE'], 47.7, 48.75), (['FROM THE', 'ISRAELITES'], 48.75, 50.2),
 (['THESE ARE', 'THE LAWS'], 51.0, 52.05), (['THE LORD GAVE', 'MOSES'], 52.1, 53.55), (['ON MOUNT', 'SINAI'], 53.6, 54.9), (['THE DAY HE', 'COMMANDED ISRAEL'], 55.35, 57.15), (['TO BRING THEIR', 'OFFERINGS'], 57.2, 58.7)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['A THANK-YOU', 'OFFERING'], 62.6, 64.0), (['EATEN THE', 'SAME DAY'], 64.4, 65.9), (['GRATITUDE'], 67.45, 68.65), (['SPOKEN TODAY'], 68.7, 69.6), (['NOT STORED'], 70.0, 71.2),
 (['SOMEONE', 'HELPED YOU'], 73.45, 74.85), (['YOU NEVER', 'TOLD THEM'], 75.3, 76.6), (['MAYBE', 'GOD DID'], 77.1, 78.4), (['YOU NEVER', 'THANKED HIM'], 78.75, 80.1), (['SAY IT', 'TODAY'], 82.0, 83.2), (['WHILE IT', 'IS FRESH'], 83.2, 84.6)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 6'", "REF = 'LEVITICUS 7'")
s = rep(s, "EPISODE 96'", "EPISODE 97'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 6', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 7', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main96.js', 'w')", "open(SRC + 'main97.js', 'w')")
s = rep(s, "print('main96.js'", "print('main97.js'")
s = s.replace("'Episode 95' in l or 'EPISODE 95' in l or 'LEVITICUS 5\\'' in l or '95.js' in l", "'Episode 96' in l or 'EPISODE 96' in l or 'LEVITICUS 6\\'' in l or '96.js' in l")
assert "main96.js', 'w'" not in s
open('/home/claude/g11/tools_ep97/mk_main97_run.py', 'w').write(s)
print('derived')
