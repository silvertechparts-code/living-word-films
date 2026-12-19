#!/usr/bin/env python3
# Derives tools_ep111/mk_main111_run.py from tools_ep110/mk_main110_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep110; the shots, titles and phases are those of Ep111).
s = open('/home/claude/g11/tools_ep110/mk_main110_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main110.js from main109.js (shared page machinery copied) plus the Ep110 shots and titles. No camera shake: the idol, the man who stands apart, the people who look toward the town and the family at its lamp are told plainly.",
        "# Builds g11/src/main111.js from main110.js (shared page machinery copied) plus the Ep111 shots and titles. No camera shake: the priests, the family, the high priest at the door and the families behind the rope are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep110')", "sys.path.insert(0, '/home/claude/g11/tools_ep111')")
s = rep(s, "from data110 import PLACE, B, SHOT_IDS", "from data111 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main109.js').read()", "t = open(SRC + 'main110.js').read()")
s = rep(s, "head = rep(head, 'Episode 109 - Leviticus 19.', 'Episode 110 - Leviticus 20.')", "head = rep(head, 'Episode 110 - Leviticus 20.', 'Episode 111 - Leviticus 21.')")
s = rep(s, """head = rep(head, "'./%s109.js'" % m, "'./%s110.js'" % m)""", """head = rep(head, "'./%s110.js'" % m, "'./%s111.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep110/cams110.py').read())", "exec(open('/home/claude/g11/tools_ep111/cams111.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-7.2 the LORD tells Moses to speak to the priests, the sons of Aaron, and tell them what they must keep (21:1) | 7.2-18.6 a priest must not make himself unclean for the dead, except for his closest family: mother, father, son, daughter, brother and unmarried sister (21:1-3) | '
      '18.6-25.0 they must not shave their heads, trim the edges of their beards or cut their bodies (21:5) | 25.0-33.9 they shall be holy to their God and not profane his name; they bring the LORD\'s offerings, the food of their God (21:6) | '
      '33.9-41.0 the high priest, anointed with oil and consecrated, has stricter rules still (21:10) | 41.0-46.8 he must not go near any dead body, not even for his father or his mother (21:11) | '
      '46.8-53.4 he must not leave the sanctuary, because the oil of his God\'s anointing is on him (21:12) | 53.4-62.9 I am the LORD who makes them holy; Moses told this to Aaron, his sons and all Israel (21:15, 21:24)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 1.95), (['SPEAK TO', 'THE PRIESTS'], 2.1, 3.4), (['THE SONS', 'OF AARON'], 3.55, 4.75), (['TELL THEM WHAT', 'THEY MUST KEEP'], 4.85, 6.7),
 (['A PRIEST MUST', 'NOT MAKE HIMSELF', 'UNCLEAN'], 7.6, 9.95), (['FOR THE DEAD'], 10.0, 10.8), (['EXCEPT FOR HIS', 'CLOSEST FAMILY'], 10.9, 13.0), (['MOTHER', 'FATHER'], 13.2, 14.4), (['SON', 'DAUGHTER'], 14.45, 15.65), (['BROTHER OR', 'UNMARRIED SISTER'], 15.7, 17.95),
 (['THEY MUST NOT', 'SHAVE THEIR', 'HEADS'], 18.85, 20.8), (['TRIM THE EDGES', 'OF THEIR BEARDS'], 20.9, 22.7), (['OR CUT', 'THEIR BODIES'], 22.85, 24.4),
 (['THEY SHALL BE', 'HOLY TO', 'THEIR GOD'], 25.45, 27.15), (['AND MUST NOT', 'PROFANE', 'HIS NAME'], 27.25, 29.3), (['THEY BRING', "THE LORD'S", 'OFFERINGS'], 29.6, 31.7), (['THE FOOD OF', 'THEIR GOD'], 31.95, 33.6),
 (['THE HIGH PRIEST'], 34.55, 35.8), (['ANOINTED', 'WITH OIL AND', 'CONSECRATED'], 36.3, 38.7), (['STRICTER RULES', 'STILL'], 39.05, 40.6),
 (['HE MUST NOT', 'GO NEAR ANY', 'DEAD BODY'], 41.45, 43.85), (['NOT EVEN FOR', 'HIS FATHER', 'OR HIS MOTHER'], 44.1, 46.5),
 (['HE MUST NOT', 'LEAVE THE', 'SANCTUARY'], 47.25, 49.3), (['THE OIL OF', "HIS GOD'S", 'ANOINTING'], 49.5, 51.75), (['IS ON HIM'], 51.9, 53.3),
 (['I AM THE LORD', 'WHO MAKES', 'THEM HOLY'], 53.65, 55.75), (['MOSES TOLD', 'THIS TO AARON'], 56.05, 57.85), (['HIS SONS', 'AND ALL ISRAEL'], 58.0, 60.3)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['THOSE WHO', 'SERVED AT', "GOD'S ALTAR"], 62.1, 64.3), (['WERE HELD TO', 'A HIGHER', 'STANDARD'], 64.5, 66.4),
 (['NEVER', 'FOR SHOW'], 68.05, 69.7), (['THEY CARRIED', "THE PEOPLE'S", 'GIFTS TO GOD'], 69.85, 72.15),
 (['MAYBE YOU', 'SERVE OTHERS'], 74.05, 75.55), (['A PARENT,', 'A TEACHER,', 'A VOLUNTEER'], 75.65, 78.5),
 (['SERVE', 'WITH CARE'], 80.05, 81.45), (['GOD HIMSELF', 'MAKES YOU HOLY', 'FOR IT'], 81.55, 83.9)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 20'", "REF = 'LEVITICUS 21'")
s = rep(s, "EPISODE 110'", "EPISODE 111'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 20', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 21', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main110.js', 'w')", "open(SRC + 'main111.js', 'w')")
s = rep(s, "print('main110.js'", "print('main111.js'")
s = rep(s, "'Episode 109' in l or 'EPISODE 109' in l or 'LEVITICUS 19\\'' in l or '109.js' in l", "'Episode 110' in l or 'EPISODE 110' in l or 'LEVITICUS 20\\'' in l or '110.js' in l")
open('/home/claude/g11/tools_ep111/mk_main111_run.py', 'w').write(s)
print('derived')
