#!/usr/bin/env python3
# Derives tools_ep107/mk_main107_run.py from tools_ep106/mk_main106_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep106; the shots, titles and phases are those of Ep107).
s = open('/home/claude/g11/tools_ep106/mk_main106_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main106.js from main105.js (shared page machinery copied) plus the Ep106 shots and titles. No camera shake: the day of atonement, the lots, the offering and the goat that is led away are told plainly.",
        "# Builds g11/src/main107.js from main106.js (shared page machinery copied) plus the Ep107 shots and titles. No camera shake: the givers, the blood on the altar, the hunter and the child with the dove are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep106')", "sys.path.insert(0, '/home/claude/g11/tools_ep107')")
s = rep(s, "from data106 import PLACE, B, SHOT_IDS", "from data107 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main105.js').read()", "t = open(SRC + 'main106.js').read()")
s = rep(s, "head = rep(head, 'Episode 105 - Leviticus 15.', 'Episode 106 - Leviticus 16.')", "head = rep(head, 'Episode 106 - Leviticus 16.', 'Episode 107 - Leviticus 17.')")
s = rep(s, """head = rep(head, "'./%s105.js'" % m, "'./%s106.js'" % m)""", """head = rep(head, "'./%s106.js'" % m, "'./%s107.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep106/cams106.py').read())", "exec(open('/home/claude/g11/tools_ep107/cams107.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-4.9 the LORD tells Moses to speak to Aaron, his sons and all Israel (17:1-2) | 4.9-14.5 anyone who slaughters an ox, a lamb or a goat must first bring it to the entrance of the tent of meeting as an offering (17:3-5) | 14.5-22.2 the priest splashes the blood on the altar and burns the fat as a pleasing aroma to the LORD (17:6) | '
      '22.2-30.0 they must no longer sacrifice to the goat demons: a lasting law for all generations (17:7) | 30.0-36.6 anyone, Israelite or foreigner, who eats blood is cut off from his people (17:10) | 36.6-44.4 the life of the flesh is in the blood, given on the altar to make atonement for your lives (17:11) | '
      '44.4-62.9 a hunter must pour out the blood of what he catches and cover it with earth; the life of every creature is its blood (17:13-14)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 1.75), (['SPEAK TO', 'AARON'], 1.8, 2.95), (['HIS SONS,', 'ALL ISRAEL'], 3.1, 4.95),
 (['ANYONE WHO', 'SLAUGHTERS'], 6.45, 7.65), (['AN OX'], 7.7, 8.5), (['A LAMB'], 8.75, 9.4), (['OR A GOAT'], 9.45, 10.15), (['MUST FIRST', 'BRING IT'], 10.2, 11.1), (['TO THE TENT', 'OF MEETING'], 11.15, 12.4), (['AS AN', 'OFFERING'], 12.45, 13.3),
 (['THE PRIEST', 'SPLASHES'], 14.65, 15.8), (['THE BLOOD', 'ON THE ALTAR'], 15.85, 17.1), (['AND BURNS', 'THE FAT'], 17.4, 18.6), (['A PLEASING', 'AROMA'], 18.65, 19.85), (['TO THE LORD'], 19.9, 20.8),
 (['THEY MUST', 'NO LONGER'], 22.1, 23.2), (['SACRIFICE TO', 'GOAT DEMONS'], 23.25, 25.0), (['A LASTING', 'LAW'], 25.6, 27.05), (['FOR ALL', 'GENERATIONS'], 27.1, 28.6),
 (['ANYONE,', 'ISRAELITE'], 30.15, 31.65), (['OR FOREIGNER'], 31.7, 32.5), (['WHO EATS', 'BLOOD'], 32.85, 33.85), (['CUT OFF FROM', 'HIS PEOPLE'], 33.9, 35.3),
 (['THE LIFE', 'OF THE FLESH'], 36.75, 38.3), (['IS IN', 'THE BLOOD'], 38.35, 39.5), (['I HAVE GIVEN', 'IT TO YOU'], 39.8, 41.0), (['TO MAKE', 'ATONEMENT'], 41.05, 41.8), (['FOR YOUR', 'LIVES'], 41.85, 42.8),
 (['A HUNTER', 'WHO CATCHES'], 44.25, 45.5), (['AN ANIMAL', 'OR BIRD'], 45.55, 47.1), (['FIT TO EAT'], 47.15, 48.1), (['MUST POUR OUT', 'ITS BLOOD'], 48.15, 49.5), (['AND COVER IT', 'WITH EARTH'], 49.7, 51.2),
 (['THE LIFE OF', 'EVERY CREATURE'], 52.75, 54.3), (['IS ITS BLOOD'], 54.35, 55.1), (['SO THE', 'LORD SAID'], 55.5, 56.7), (['YOU SHALL NOT', 'EAT THE BLOOD'], 57.0, 58.4), (['OF ANY', 'CREATURE'], 58.45, 59.3)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['GOD TEACHES', 'LIFE IS HIS GIFT'], 62.05, 64.6), (['AND BLOOD', 'IS ITS SIGN'], 64.75, 66.4),
 (['A PEOPLE WHO', 'HANDLED BLOOD', 'WITH REVERENCE'], 67.45, 70.3), (['LEARNED TO RESPECT', 'LIFE ITSELF'], 70.45, 72.55),
 (['MAYBE WE TREAT', 'LIFE CHEAPLY'], 73.65, 75.6), (['OUR HEALTH'], 76.05, 76.95), (["A STRANGER'S", 'PAIN'], 77.05, 78.5), (['THE CREATURES', 'WE DEPEND ON'], 78.55, 80.2),
 (['TREAT EVERY LIFE', "AS GOD'S GIFT", 'TODAY'], 81.3, 83.9)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 16'", "REF = 'LEVITICUS 17'")
s = rep(s, "EPISODE 106'", "EPISODE 107'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 16', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 17', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main106.js', 'w')", "open(SRC + 'main107.js', 'w')")
s = rep(s, "print('main106.js'", "print('main107.js'")
s = rep(s, "'Episode 105' in l or 'EPISODE 105' in l or 'LEVITICUS 15\\'' in l or '105.js' in l", "'Episode 106' in l or 'EPISODE 106' in l or 'LEVITICUS 16\\'' in l or '106.js' in l")
open('/home/claude/g11/tools_ep107/mk_main107_run.py', 'w').write(s)
print('derived')
