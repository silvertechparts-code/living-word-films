#!/usr/bin/env python3
# Derives tools_ep104/mk_main104_run.py from tools_ep103/mk_main103_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep103; the shots, titles and phases are those of Ep104).
s = open('/home/claude/g11/tools_ep103/mk_main103_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main103.js from main102.js (shared page machinery copied) plus the Ep103 shots and titles. No camera shake: the examination and the walk are told plainly.",
        "# Builds g11/src/main104.js from main103.js (shared page machinery copied) plus the Ep104 shots and titles. No camera shake: the rite, the flight and the offering are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep103')", "sys.path.insert(0, '/home/claude/g11/tools_ep104')")
s = rep(s, "from data103 import PLACE, B, SHOT_IDS", "from data104 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main102.js').read()", "t = open(SRC + 'main103.js').read()")
s = rep(s, "head = rep(head, 'Episode 102 - Leviticus 12.', 'Episode 103 - Leviticus 13.')", "head = rep(head, 'Episode 103 - Leviticus 13.', 'Episode 104 - Leviticus 14.')")
s = rep(s, """head = rep(head, "'./%s102.js'" % m, "'./%s103.js'" % m)""", """head = rep(head, "'./%s103.js'" % m, "'./%s104.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep103/cams103.py').read())", "exec(open('/home/claude/g11/tools_ep104/cams104.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-2.45 the LORD gives the law (14:1) | 2.45-8.9 the healed man waits outside the camp and the priest goes out to him (14:1-3) | 8.9-16.1 the priest orders two live clean birds, cedar, scarlet yarn and hyssop (14:4) | 16.1-27.0 one bird is killed over fresh water, the living bird is dipped in the blood, the priest sprinkles him seven times (14:5-7) | '
      '27.0-32.9 he is declared clean and the living bird flies into the open country (14:7) | 32.9-36.85 he washes, shaves and bathes and may enter the camp (14:8-9) | 36.85-40.8 he stays outside his tent seven days (14:8-9) | 40.8-49.8 on the eighth day he brings lambs, flour and oil and the priest puts blood and oil on his right ear, thumb and toe (14:10-18) | '
      '49.8-55.9 a poor man brings one lamb and two birds (14:21-22) | 55.9-62.9 the priest makes atonement and he is clean (14:20, 14:31)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LAW'], 1.45, 2.2), (['A SKIN', 'DISEASE'], 2.55, 3.5), (['IS HEALED'], 3.6, 4.5), (['THE PRIEST', 'GOES OUT'], 4.8, 6.4), (['OUTSIDE', 'THE CAMP'], 6.9, 8.4),
 (['IF HE IS', 'HEALED'], 8.95, 9.75), (['TWO LIVE', 'CLEAN BIRDS'], 10.6, 12.2), (['CEDAR'], 12.7, 13.3), (['SCARLET', 'YARN'], 13.5, 14.4), (['HYSSOP'], 14.65, 15.7),
 (['ONE BIRD', 'IS KILLED'], 16.15, 17.4), (['FRESH WATER'], 17.5, 18.6), (['DIPS THE', 'LIVE BIRD'], 19.3, 20.6), (['CEDAR, YARN', 'AND HYSSOP'], 20.9, 22.95), (['IN THE BLOOD'], 23.3, 24.1), (['SPRINKLES', 'HIM'], 24.2, 24.85), (['SEVEN TIMES'], 24.9, 26.6),
 (['DECLARED', 'CLEAN'], 27.15, 28.4), (['THE LIVING', 'BIRD'], 29.3, 30.2), (['INTO THE', 'OPEN COUNTRY'], 30.55, 32.5),
 (['HE WASHES'], 33.05, 33.8), (['SHAVES'], 33.9, 34.5), (['BATHES'], 34.68, 35.4), (['ENTERS', 'THE CAMP'], 35.9, 36.8), (['OUTSIDE', 'HIS TENT'], 37.6, 38.7), (['SEVEN DAYS'], 38.8, 40.4),
 (['THE EIGHTH', 'DAY'], 41.0, 41.65), (['LAMBS'], 42.1, 42.7), (['FLOUR'], 42.78, 43.4), (['OIL'], 43.6, 44.3), (['BLOOD', 'AND OIL'], 45.3, 46.3), (['RIGHT EAR'], 46.55, 47.35), (['THUMB'], 47.55, 48.0), (['TOE'], 48.15, 49.2),
 (['IF HE IS', 'POOR'], 49.85, 50.9), (['ONE LAMB'], 51.65, 52.35), (['TWO TURTLEDOVES', 'OR PIGEONS'], 52.5, 54.2),
 (['ATONEMENT'], 56.8, 58.0), (['HE IS', 'CLEAN'], 58.2, 59.5)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['WHEN A PERSON', 'WAS HEALED'], 62.1, 63.9), (['A CEREMONY'], 64.55, 65.3), (['WELCOME', 'THEM BACK'], 65.4, 66.9),
 (['THE PRIEST', 'WENT OUT'], 67.7, 69.1), (['OUTSIDE', 'THE CAMP'], 69.6, 70.9),
 (['FAR FROM', 'FAMILY'], 74.0, 75.4), (['FRIENDS', 'OR CHURCH'], 75.6, 77.2),
 (['GO OUT', 'TO MEET THEM'], 78.45, 79.9), (['WELCOME', 'THEM HOME'], 80.0, 81.9)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 13'", "REF = 'LEVITICUS 14'")
s = rep(s, "EPISODE 103'", "EPISODE 104'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 13', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 14', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main103.js', 'w')", "open(SRC + 'main104.js', 'w')")
s = rep(s, "print('main103.js'", "print('main104.js'")
s = rep(s, "'Episode 102' in l or 'EPISODE 102' in l or 'LEVITICUS 12\\'' in l or '102.js' in l", "'Episode 103' in l or 'EPISODE 103' in l or 'LEVITICUS 13\\'' in l or '103.js' in l")
open('/home/claude/g11/tools_ep104/mk_main104_run.py', 'w').write(s)
print('derived')
