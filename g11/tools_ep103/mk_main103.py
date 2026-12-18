#!/usr/bin/env python3
# Derives tools_ep103/mk_main103_run.py from tools_ep102/mk_main102_run.py by exact replacements (the page machinery, the shot list and the title machinery are those of Ep102; the shots, titles and phases are those of Ep103).
s = open('/home/claude/g11/tools_ep102/mk_main102_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main102.js from main101.js (shared page machinery copied) plus the Ep102 shots and titles. No camera shake: the homes and the offerings are told plainly.",
        "# Builds g11/src/main103.js from main102.js (shared page machinery copied) plus the Ep103 shots and titles. No camera shake: the examination and the walk are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep102')", "sys.path.insert(0, '/home/claude/g11/tools_ep103')")
s = rep(s, "from data102 import PLACE, B, SHOT_IDS", "from data103 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main101.js').read()", "t = open(SRC + 'main102.js').read()")
s = rep(s, "head = rep(head, 'Episode 101 - Leviticus 11.', 'Episode 102 - Leviticus 12.')", "head = rep(head, 'Episode 102 - Leviticus 12.', 'Episode 103 - Leviticus 13.')")
s = rep(s, """head = rep(head, "'./%s101.js'" % m, "'./%s102.js'" % m)""", """head = rep(head, "'./%s102.js'" % m, "'./%s103.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep102/cams102.py').read())", "exec(open('/home/claude/g11/tools_ep103/cams103.py').read())")
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-2.95 the LORD speaks to Moses and Aaron (13:1) | 2.95-10.9 a swelling, a rash or a spot is brought to the priest (13:2) | 10.9-17.1 the first man is examined and declared unclean (13:3) | 17.1-23.5 the second man is kept apart seven days and examined again (13:4-5) | '
      '23.5-32.4 the mark has faded, he is clean and washes his clothes (13:6) | 32.4-36.2 the third mans mark has spread and he is declared unclean (13:7-8) | 36.2-43.1 the same examination for boils, burns, sores on the head or beard (13:18-44) | '
      '43.1-52.6 torn clothes, loose hair, a cloth over the lip, unclean, unclean (13:45) | 52.6-62.9 he lives alone, outside the camp (13:46)\\n"')
s = s[:a] + PH + s[b:]
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['MOSES'], 1.45, 2.15), (['AND AARON'], 2.3, 2.95), (['SKIN', 'DISEASES'], 3.0, 4.45), (['ANYONE'], 4.75, 5.35), (['A SWELLING'], 5.5, 6.4), (['A RASH'], 6.55, 7.25), (['A SPOT'], 7.4, 8.05), (['MAY BE', 'SERIOUS'], 8.2, 9.15),
 (['BROUGHT TO', 'THE PRIEST'], 9.4, 10.8), (['THE PRIEST', 'EXAMINES'], 11.2, 12.15), (['THE MARK'], 12.3, 13.1), (['LOOKS LIKE', 'THE DISEASE'], 13.45, 14.75), (['HE DECLARES'], 14.95, 15.65), (['UNCLEAN'], 15.85, 16.9),
 (['NOT CLEAR'], 17.5, 18.6), (['KEEPS THE', 'PERSON'], 19.2, 19.95), (['APART'], 20.1, 20.65), (['SEVEN DAYS'], 20.8, 21.9), (['EXAMINED', 'AGAIN'], 22.3, 23.4),
 (['THE MARK', 'HAS FADED'], 24.2, 25.4), (['AND NOT SPREAD'], 25.45, 26.3), (['DECLARED', 'CLEAN'], 26.9, 28.0), (['ONLY', 'A SCAB'], 28.55, 29.75), (['HE WASHES', 'HIS CLOTHES'], 30.3, 32.0),
 (['IT HAS', 'SPREAD'], 32.65, 33.45), (['DECLARES HIM'], 34.0, 34.75), (['UNCLEAN'], 34.9, 36.0),
 (['THE SAME', 'EXAMINATION'], 36.45, 38.05), (['BOILS'], 38.8, 39.6), (['BURNS'], 39.8, 40.45), (['SORES ON', 'THE HEAD'], 40.65, 41.75), (['OR BEARD'], 41.95, 43.0),
 (['WITH THE', 'DISEASE'], 43.8, 44.55), (['TORN', 'CLOTHES'], 45.15, 46.5), (['HAIR', 'LOOSE'], 46.9, 48.0), (['COVER HIS', 'UPPER LIP'], 48.25, 49.25), (['CRY OUT'], 49.4, 50.5), (['UNCLEAN,', 'UNCLEAN'], 50.65, 52.4),
 (['AS LONG AS', 'THE DISEASE'], 53.2, 54.55), (['HE IS', 'UNCLEAN'], 54.8, 56.1), (['HE LIVES', 'ALONE'], 56.35, 57.25), (['OUTSIDE', 'THE CAMP'], 57.4, 58.9)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['A HARD', 'CHAPTER'], 62.85, 64.0), (['WORSHIP,', 'NOT GUILT'], 65.6, 67.2),
 (['A PERSON', 'LIVED ALONE'], 68.5, 70.0), (['A WARNING'], 70.85, 71.7),
 (['SOMEONE', 'NEAR YOU'], 72.7, 73.8), (['A SICKNESS,', 'A LABEL'], 74.5, 76.4), (['A SECRET'], 76.75, 77.8),
 (['DO NOT LEAVE', 'THEM OUTSIDE'], 78.65, 80.5), (['GO TO THEM'], 80.95, 82.4)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 12'", "REF = 'LEVITICUS 13'")
s = rep(s, "EPISODE 102'", "EPISODE 103'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 12', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 13', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main102.js', 'w')", "open(SRC + 'main103.js', 'w')")
s = rep(s, "print('main102.js'", "print('main103.js'")
s = rep(s, "'Episode 101' in l or 'EPISODE 101' in l or 'LEVITICUS 11\\'' in l or '101.js' in l", "'Episode 102' in l or 'EPISODE 102' in l or 'LEVITICUS 12\\'' in l or '102.js' in l")
open('/home/claude/g11/tools_ep103/mk_main103_run.py', 'w').write(s)
print('derived')
