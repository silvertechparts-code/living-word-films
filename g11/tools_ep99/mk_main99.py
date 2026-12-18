#!/usr/bin/env python3
# Builds g11/src/main99.js from main98.js (shared page machinery copied) plus the Ep99 shots and titles: derived from tools_ep98/mk_main98_run.py by exact replacements. No camera shake: the glory is told plainly.
import re
s = open('/home/claude/g11/tools_ep98/mk_main98_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main98.js from main97.js (shared page machinery copied) plus the Ep98 shots and titles. No camera shake: the consecration is told plainly.",
        "# Builds g11/src/main99.js from main98.js (shared page machinery copied) plus the Ep99 shots and titles. No camera shake: the glory is told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep98')", "sys.path.insert(0, '/home/claude/g11/tools_ep99')")
s = rep(s, "from data98 import PLACE, B, SHOT_IDS", "from data99 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main97.js').read()", "t = open(SRC + 'main98.js').read()")
s = rep(s, "head = rep(head, 'Episode 97 - Leviticus 7.', 'Episode 98 - Leviticus 8.')", "head = rep(head, 'Episode 98 - Leviticus 8.', 'Episode 99 - Leviticus 9.')")
s = rep(s, """head = rep(head, "'./%s97.js'" % m, "'./%s98.js'" % m)""", """head = rep(head, "'./%s98.js'" % m, "'./%s99.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep98/cams98.py').read())", "exec(open('/home/claude/g11/tools_ep99/cams99.py').read())")
# the phases comment
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-5.3 the eighth day, dawn: Moses calls Aaron, his sons and the elders of Israel (9:1) | 5.3-13.6 Aaron is to take a bull calf for a sin offering and a ram for a burnt offering, both without blemish (9:2) | 13.6-21.3 the Israelites are to bring their offerings, for today the LORD will appear (9:3-4) | '
      '21.3-30.0 the community stands before the LORD; Moses: do as he commanded and his glory will appear (9:5-6) | 30.0-36.4 Aaron makes the offerings, first for himself, then for the people (9:7-21) | 36.4-46.5 Aaron raises his hands and blesses the people; Moses and Aaron go into the tent of meeting, come out and bless the people (9:22-23) | '
      '46.5-56.2 the glory of the LORD appears to all the people, fire comes out from before the LORD and consumes the offering and the fat on the altar (9:23-24) | 56.2-62.9 the people shout for joy and fall on their faces (9:24)\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep99, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['ON THE', 'EIGHTH DAY'], 0.55, 1.8), (['MOSES CALLED', 'AARON'], 1.85, 3.1), (['HIS SONS'], 3.2, 4.1), (['THE ELDERS', 'OF ISRAEL'], 4.15, 5.5),
 (['HE TOLD', 'AARON'], 6.6, 7.8), (['A BULL CALF'], 7.9, 9.1), (['A SIN', 'OFFERING'], 9.15, 10.15), (['A RAM'], 10.2, 10.85), (['A BURNT', 'OFFERING'], 10.9, 12.15), (['WITHOUT', 'BLEMISH'], 12.25, 13.5),
 (['TELL THE', 'ISRAELITES'], 15.05, 16.2), (['BRING YOUR', 'OFFERINGS'], 16.3, 17.8), (['TODAY THE LORD', 'WILL APPEAR'], 18.05, 20.0),
 (['THE COMMUNITY', 'BEFORE THE LORD'], 21.4, 23.5), (['MOSES SAID'], 23.7, 24.9), (['DO AS HE', 'COMMANDED'], 25.05, 26.3), (['HIS GLORY', 'WILL APPEAR'], 26.45, 28.3),
 (['AARON MADE', 'THE OFFERINGS'], 30.05, 31.4), (['FIRST FOR', 'HIMSELF'], 31.5, 32.9), (['THEN FOR', 'THE PEOPLE'], 33.0, 34.0), (['AS COMMANDED'], 34.1, 34.85),
 (['AARON RAISED', 'HIS HANDS'], 36.45, 37.9), (['AND BLESSED', 'THE PEOPLE'], 38.0, 39.4), (['MOSES AND', 'AARON'], 39.6, 40.6), (['INTO THE TENT', 'OF MEETING'], 40.8, 42.4), (['THEY CAME OUT'], 42.7, 43.5), (['AND BLESSED', 'THE PEOPLE'], 43.55, 44.6),
 (['THE GLORY', 'OF THE LORD'], 46.55, 47.8), (['APPEARED TO', 'ALL THE PEOPLE'], 47.85, 49.7), (['FIRE CAME OUT', 'FROM THE LORD'], 49.85, 52.0), (['AND CONSUMED'], 52.1, 53.0), (['THE OFFERING', 'AND THE FAT'], 53.1, 54.65), (['ON THE ALTAR'], 54.7, 56.0),
 (['ALL THE PEOPLE', 'SAW IT'], 56.65, 58.2), (['THEY SHOUTED', 'FOR JOY'], 58.45, 59.7), (['AND FELL ON', 'THEIR FACES'], 59.8, 61.4)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['GOD DID NOT', 'STAY FAR AWAY'], 62.55, 64.9), (['ON THAT DAY'], 65.1, 66.0), (['HIS GLORY', 'APPEARED'], 66.05, 68.2), (['AS HE', 'COMMANDED'], 70.0, 71.3), (['AND HE CAME'], 71.4, 72.5),
 (['SMALL STEPS', 'OF FAITH'], 76.0, 77.6), (['QUIET', 'PRAYERS'], 77.8, 79.3), (['KEEP', 'SHOWING UP'], 81.45, 82.6), (['HE STILL', 'COMES NEAR'], 82.65, 84.6)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 8'", "REF = 'LEVITICUS 9'")
s = rep(s, "EPISODE 98'", "EPISODE 99'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 8', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 9', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main98.js', 'w')", "open(SRC + 'main99.js', 'w')")
s = rep(s, "print('main98.js'", "print('main99.js'")
s = rep(s, "'Episode 97' in l or 'EPISODE 97' in l or 'LEVITICUS 7\\'' in l or '97.js' in l", "'Episode 98' in l or 'EPISODE 98' in l or 'LEVITICUS 8\\'' in l or '98.js' in l")
open('/home/claude/g11/tools_ep99/mk_main99_run.py', 'w').write(s)
print('derived')
