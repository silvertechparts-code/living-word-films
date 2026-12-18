#!/usr/bin/env python3
# Builds g11/src/main101.js from main100.js (shared page machinery copied) plus the Ep101 shots and titles: derived from tools_ep100/mk_main100_run.py by exact replacements. No camera shake: the table and the animals are told plainly.
import re
s = open('/home/claude/g11/tools_ep100/mk_main100_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main100.js from main99.js (shared page machinery copied) plus the Ep100 shots and titles. No camera shake: the fire is told plainly.",
        "# Builds g11/src/main101.js from main100.js (shared page machinery copied) plus the Ep101 shots and titles. No camera shake: the table and the animals are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep100')", "sys.path.insert(0, '/home/claude/g11/tools_ep101')")
s = rep(s, "from data100 import PLACE, B, SHOT_IDS", "from data101 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main99.js').read()", "t = open(SRC + 'main100.js').read()")
s = rep(s, "head = rep(head, 'Episode 99 - Leviticus 9.', 'Episode 100 - Leviticus 10.')", "head = rep(head, 'Episode 100 - Leviticus 10.', 'Episode 101 - Leviticus 11.')")
s = rep(s, """head = rep(head, "'./%s99.js'" % m, "'./%s100.js'" % m)""", """head = rep(head, "'./%s100.js'" % m, "'./%s101.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep100/cams100.py').read())", "exec(open('/home/claude/g11/tools_ep101/cams101.py').read())")
# the phases comment (one python line inside SHOTS_BLOCK)
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-3.0 the LORD tells Moses and Aaron (11:1) | 3.0-23.7 which living creatures may be eaten: land animals with a divided hoof that chew the cud, the camel, the hare and the pig are unclean (11:2-8) | 23.7-30.7 water creatures with fins and scales may be eaten, those without are loathsome (11:9-12) | '
      '30.7-38.2 some birds are unclean: the vulture, the kite, the crow and the owl (11:13-19) | 38.2-45.9 winged insects with jointed legs for hopping, like locusts and crickets, may be eaten (11:20-23) | 45.9-52.5 touching the carcass of an unclean animal makes a person unclean until evening (11:24-28) | '
      '52.5-62.9 I am the LORD your God: make yourselves holy, because I am holy; I brought you up from Egypt (11:44-45)\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep101, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD'], 0.55, 1.25), (['TOLD MOSES'], 1.3, 2.15), (['AND AARON'], 2.2, 3.0), (['THE LIVING', 'CREATURES'], 3.1, 4.8), (['YOU MAY EAT'], 4.85, 6.0),
 (['LAND ANIMALS'], 6.15, 7.65), (['YOU MAY EAT'], 7.7, 8.75), (['A DIVIDED', 'HOOF'], 8.9, 10.05), (['AND CHEW', 'THE CUD'], 10.2, 11.5),
 (['THE CAMEL'], 12.4, 13.05), (['AND THE HARE'], 13.1, 14.2), (['BUT NO', 'DIVIDED HOOF'], 14.55, 16.0), (['SO THEY', 'ARE UNCLEAN'], 16.2, 17.9), (['THE PIG'], 18.45, 19.1), (['A DIVIDED', 'HOOF'], 19.15, 20.05), (['BUT NO', 'CUD'], 20.25, 21.6), (['IT IS', 'UNCLEAN'], 21.8, 23.4),
 (['WATER', 'CREATURES'], 24.6, 26.2), (['FINS AND', 'SCALES'], 26.8, 28.3), (['THOSE WITHOUT'], 28.6, 29.55), (['LOATHSOME'], 29.6, 30.7),
 (['SOME BIRDS'], 31.35, 32.55), (['ARE UNCLEAN'], 32.65, 34.2), (['THE VULTURE'], 34.45, 35.25), (['THE KITE'], 35.3, 36.0), (['THE CROW'], 36.05, 36.9), (['THE OWL'], 36.95, 38.1),
 (['WINGED', 'INSECTS'], 38.6, 40.0), (['JOINTED LEGS'], 40.6, 41.65), (['FOR HOPPING'], 41.7, 42.4), (['LOCUSTS'], 42.45, 43.15), (['CRICKETS'], 43.2, 44.1), (['MAY BE', 'EATEN'], 44.2, 45.8),
 (['TOUCHING THE', 'CARCASS'], 46.15, 47.55), (['OF AN UNCLEAN', 'ANIMAL'], 47.6, 49.05), (['MAKES A PERSON', 'UNCLEAN'], 49.15, 50.9), (['UNTIL EVENING'], 50.95, 52.4),
 (['I AM THE LORD', 'YOUR GOD'], 52.95, 54.6), (['MAKE YOURSELVES', 'HOLY'], 54.9, 56.15), (['BECAUSE', 'I AM HOLY'], 56.2, 57.9), (['I BROUGHT YOU UP', 'FROM EGYPT'], 58.05, 59.4), (['TO BE', 'YOUR GOD'], 59.5, 60.9)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['FOOD LAWS'], 62.95, 63.95), (['SET ISRAEL', 'APART'], 64.0, 65.1), (['EVERY MEAL', 'A REMINDER'], 65.5, 67.0), (['YOU BELONG', 'TO GOD'], 67.6, 69.0),
 (['THE DETAILS', 'ARE FAR'], 70.5, 72.1), (['THE CALL', 'IS NOT FAR'], 72.8, 74.2),
 (['HOLINESS STARTS', 'AT THE TABLE'], 75.6, 77.9), (['A THANK YOU', 'BEFORE YOU EAT'], 78.3, 80.1),
 (['MAKE YOUR', 'NEXT MEAL'], 81.5, 82.65), (['A PRAYER'], 82.7, 84.6)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "    y = o.get('y', y)\n", "    y = o.get('y', y)\n    size = o.get('size', size)\n") if False else s
s = rep(s, "REF = 'LEVITICUS 10'", "REF = 'LEVITICUS 11'")
s = rep(s, "EPISODE 100'", "EPISODE 101'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 10', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 11', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main100.js', 'w')", "open(SRC + 'main101.js', 'w')")
s = rep(s, "print('main100.js'", "print('main101.js'")
s = rep(s, "'Episode 99' in l or 'EPISODE 99' in l or 'LEVITICUS 9\\'' in l or '99.js' in l", "'Episode 100' in l or 'EPISODE 100' in l or 'LEVITICUS 10\\'' in l or '100.js' in l")
open('/home/claude/g11/tools_ep101/mk_main101_run.py', 'w').write(s)
print('derived')
