#!/usr/bin/env python3
# Builds g11/src/main98.js from main97.js (shared page machinery copied) plus the Ep98 shots and titles: derived from tools_ep97/mk_main97_run.py by exact replacements. No camera shake: the consecration is told plainly.
import re
s = open('/home/claude/g11/tools_ep97/mk_main97_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main97.js from main96.js (shared page machinery copied) plus the Ep97 shots and titles. No camera shake: the law of the offerings is told plainly.",
        "# Builds g11/src/main98.js from main97.js (shared page machinery copied) plus the Ep98 shots and titles. No camera shake: the consecration is told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep97')", "sys.path.insert(0, '/home/claude/g11/tools_ep98')")
s = rep(s, "from data97 import PLACE, B, SHOT_IDS", "from data98 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main96.js').read()", "t = open(SRC + 'main97.js').read()")
s = rep(s, "head = rep(head, 'Episode 96 - Leviticus 6.', 'Episode 97 - Leviticus 7.')", "head = rep(head, 'Episode 97 - Leviticus 7.', 'Episode 98 - Leviticus 8.')")
s = rep(s, """head = rep(head, "'./%s96.js'" % m, "'./%s97.js'" % m)""", """head = rep(head, "'./%s97.js'" % m, "'./%s98.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep97/cams97.py').read())", "exec(open('/home/claude/g11/tools_ep98/cams98.py').read())")
# the phases comment
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-2.5 the LORD tells Moses to gather the community (8:1-3) | 2.5-11.4 the community, Aaron and his sons, the garments, the oil, the bull, the two rams and the bread (8:2-3) | 11.4-24.7 Moses washes Aaron and his sons and dresses Aaron: tunic, sash, robe, ephod, breastpiece, turban, gold plate (8:6-9) | '
      '24.7-33.2 the tabernacle and all in it are anointed, oil on Aaron\'s head (8:10-12) | 33.2-37.5 Aaron\'s sons are clothed (8:13) | 37.5-47.2 the offerings, the blood of the ram of ordination on Aaron\'s right ear, right thumb and right big toe (8:14-24) | 47.2-54.5 the sprinkling with oil and blood, the consecration (8:30) | '
      '54.5-62.9 seven days at the entrance of the tent of meeting; Aaron and his sons did all the LORD had commanded (8:31-36)\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep98, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.55, 2.3), (['GATHER THE', 'COMMUNITY'], 2.4, 3.6), (['AT THE TENT', 'OF MEETING'], 3.65, 4.65), (['AARON AND', 'HIS SONS'], 4.8, 6.25), (['THEIR GARMENTS'], 6.45, 7.5), (['THE OIL', 'A BULL'], 7.75, 8.85), (['TWO RAMS', 'AND BREAD'], 9.2, 10.8),
 (['MOSES', 'WASHED THEM'], 11.8, 13.4), (['DRESSED', 'AARON'], 13.75, 14.75), (['THE TUNIC', 'THE SASH'], 14.8, 16.35), (['THE ROBE'], 16.55, 17.3), (['THE EPHOD', 'THE BREASTPIECE'], 17.4, 18.95),
 (['THE TURBAN'], 20.35, 21.4), (['THE GOLD PLATE'], 22.45, 23.35), (['IN FRONT'], 23.4, 24.6), (['THE TABERNACLE', 'ANOINTED'], 25.55, 27.3), (['AND ALL', 'IN IT'], 27.35, 28.65), (['OIL POURED', 'ON HIS HEAD'], 29.15, 31.25), (['TO CONSECRATE', 'HIM'], 31.35, 33.1),
 (['AARON\\'S SONS', 'CLOTHED'], 33.35, 34.7), (['TUNICS'], 34.75, 35.6), (['SASHES'], 35.65, 36.3), (['HEADBANDS'], 36.35, 37.4), (['OFFERINGS', 'WERE MADE'], 37.95, 39.4), (['BLOOD OF THE', 'ORDINATION RAM'], 39.8, 41.85),
 (['RIGHT EAR'], 43.45, 44.3), (['RIGHT THUMB'], 44.45, 45.35), (['RIGHT BIG TOE'], 45.5, 47.1), (['SPRINKLED'], 47.6, 48.95), (['THEIR GARMENTS'], 50.1, 51.1), (['OIL AND BLOOD'], 51.2, 52.55), (['CONSECRATED'], 52.65, 54.3),
 (['AT THE', 'ENTRANCE'], 55.1, 56.6), (['SEVEN DAYS'], 56.8, 58.2), (['AARON AND', 'HIS SONS'], 58.35, 59.7), (['DID ALL THE', 'LORD COMMANDED'], 59.8, 61.6)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['BEFORE', 'HE SERVED'], 62.55, 63.9), (['WASHED'], 64.2, 64.95), (['CLOTHED'], 65.0, 65.6), (['ANOINTED'], 65.75, 66.7), (['GOD DOES NOT', 'ONLY CALL'], 67.45, 69.4), (['HE', 'PREPARES THEM'], 69.85, 71.1),
 (['UNREADY'], 72.95, 74.2), (['A ROLE'], 75.35, 76.1), (['A CHILD'], 76.4, 77.3), (['A JOB'], 77.35, 78.0), (['ASK HIM TO', 'PREPARE YOU'], 80.55, 81.9), (['TAKE THE', 'NEXT STEP'], 82.4, 83.7)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 7'", "REF = 'LEVITICUS 8'")
s = rep(s, "EPISODE 97'", "EPISODE 98'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 7', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 8', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main97.js', 'w')", "open(SRC + 'main98.js', 'w')")
s = rep(s, "print('main97.js'", "print('main98.js'")
s = rep(s, "'Episode 96' in l or 'EPISODE 96' in l or 'LEVITICUS 6\\'' in l or '96.js' in l", "'Episode 97' in l or 'EPISODE 97' in l or 'LEVITICUS 7\\'' in l or '97.js' in l")
open('/home/claude/g11/tools_ep98/mk_main98_run.py', 'w').write(s)
print('derived')
