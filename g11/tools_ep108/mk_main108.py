#!/usr/bin/env python3
# Derives tools_ep108/mk_main108_run.py from tools_ep107/mk_main107_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep107; the shots, titles and phases are those of Ep108).
s = open('/home/claude/g11/tools_ep107/mk_main107_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main107.js from main106.js (shared page machinery copied) plus the Ep107 shots and titles. No camera shake: the givers, the blood on the altar, the hunter and the child with the dove are told plainly.",
        "# Builds g11/src/main108.js from main107.js (shared page machinery copied) plus the Ep108 shots and titles. No camera shake: the family at its lamp, the neighbours, the walled town and the father at the front of his home are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep107')", "sys.path.insert(0, '/home/claude/g11/tools_ep108')")
s = rep(s, "from data107 import PLACE, B, SHOT_IDS", "from data108 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main106.js').read()", "t = open(SRC + 'main107.js').read()")
s = rep(s, "head = rep(head, 'Episode 106 - Leviticus 16.', 'Episode 107 - Leviticus 17.')", "head = rep(head, 'Episode 107 - Leviticus 17.', 'Episode 108 - Leviticus 18.')")
s = rep(s, """head = rep(head, "'./%s106.js'" % m, "'./%s107.js'" % m)""", """head = rep(head, "'./%s107.js'" % m, "'./%s108.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep107/cams107.py').read())", "exec(open('/home/claude/g11/tools_ep108/cams108.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-9.4 the LORD tells Moses: I am your God; do not live as they do in Egypt, where you lived, or in Canaan, where I am taking you (18:1-3) | 9.4-16.9 keep my laws and my statutes; the person who keeps them will find life through them (18:4-5) | '
      '16.9-27.3 the LORD protects the family: no one is to have sexual relations with a close relative, a mother, a sister, a granddaughter, an aunt (18:6-18) | 27.3-32.7 nor is anyone to take a neighbor\'s wife; adultery is forbidden (18:20) | '
      '32.7-38.8 do not give your children to Molech; that would profane the name of your God (18:21) | 38.8-46.9 the chapter names other sexual wrongs too, and says such practices defile a person and the land (18:22-25) | '
      '46.9-54.1 the nations before you defiled themselves and the land cast out its inhabitants (18:24-28) | 54.1-62.9 keep my laws, so the land will not cast you out as it cast out the nations before you (18:26-28)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 1.75), (['I AM', 'YOUR GOD'], 2.25, 3.4), (['DO NOT LIVE', 'AS THEY LIVE'], 3.8, 5.0), (['IN EGYPT'], 5.4, 6.75), (['OR IN', 'CANAAN'], 6.95, 8.0), (['WHERE I AM', 'TAKING YOU'], 8.1, 9.35),
 (['KEEP MY', 'LAWS'], 10.35, 11.45), (['AND MY', 'STATUTES'], 11.5, 13.0), (['THE PERSON', 'WHO KEEPS THEM'], 13.1, 14.45), (['WILL FIND LIFE', 'THROUGH THEM'], 14.55, 16.3),
 (['THE LORD', 'PROTECTS', 'THE FAMILY'], 17.15, 19.0), (['NO ONE', 'IS TO HAVE'], 19.25, 20.3), (['SEXUAL RELATIONS', 'WITH A CLOSE', 'RELATIVE'], 20.35, 22.9), (['A MOTHER'], 23.25, 23.9), (['A SISTER'], 24.0, 24.85), (['A GRAND-', 'DAUGHTER'], 24.9, 25.8), (['AN AUNT'], 25.95, 27.0),
 (['NOR A', "NEIGHBOR'S WIFE"], 27.45, 29.7), (['ADULTERY IS', 'FORBIDDEN'], 30.2, 32.0),
 (['DO NOT GIVE', 'YOUR CHILDREN'], 32.8, 34.2), (['TO BE', 'SACRIFICED'], 34.25, 35.25), (['TO MOLECH'], 35.35, 36.4), (['THAT WOULD', 'PROFANE'], 36.5, 37.7), (['THE NAME OF', 'YOUR GOD'], 37.75, 38.7),
 (['THE CHAPTER', 'NAMES OTHER'], 39.75, 41.0), (['SEXUAL WRONGS', 'TOO'], 41.05, 42.5), (['SUCH PRACTICES', 'DEFILE'], 43.2, 44.85), (['A PERSON', 'AND THE LAND'], 44.9, 46.2),
 (['THE NATIONS', 'LIVING THERE'], 47.2, 48.45), (['BEFORE YOU', 'DEFILED', 'THEMSELVES'], 48.5, 50.4), (['THE LAND', 'CAST OUT'], 50.75, 52.1), (['ITS', 'INHABITANTS'], 52.2, 53.7),
 (['KEEP MY', 'LAWS'], 54.1, 55.5), (['SO THE LAND', 'WILL NOT', 'CAST YOU OUT'], 55.7, 57.65), (['AS IT CAST OUT', 'THE NATIONS', 'BEFORE YOU'], 57.7, 59.85)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['GOD SET', 'BOUNDARIES AROUND', 'THE CLOSEST BONDS'], 62.1, 65.0), (['FAMILY,', 'MARRIAGE,', 'CHILDREN'], 65.95, 68.7),
 (['BOUNDARIES DO', 'NOT LIMIT LOVE'], 69.45, 72.1), (['THEY', 'PROTECT IT'], 72.3, 73.9),
 (['GUARDING', 'YOUR FAMILY'], 74.6, 76.9), (['IN A WORLD', 'THAT MAKES', 'IT HARD'], 77.05, 79.4),
 (['PROTECT THE PEOPLE', 'GOD HAS GIVEN YOU'], 80.1, 82.4), (['WITH', 'FAITHFULNESS'], 82.5, 84.4)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 17'", "REF = 'LEVITICUS 18'")
s = rep(s, "EPISODE 107'", "EPISODE 108'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 17', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 18', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main107.js', 'w')", "open(SRC + 'main108.js', 'w')")
s = rep(s, "print('main107.js'", "print('main108.js'")
s = rep(s, "'Episode 106' in l or 'EPISODE 106' in l or 'LEVITICUS 16\\'' in l or '106.js' in l", "'Episode 107' in l or 'EPISODE 107' in l or 'LEVITICUS 17\\'' in l or '107.js' in l")
open('/home/claude/g11/tools_ep108/mk_main108_run.py', 'w').write(s)
print('derived')
