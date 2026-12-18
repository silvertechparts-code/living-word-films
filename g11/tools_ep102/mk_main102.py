#!/usr/bin/env python3
# Builds g11/src/main102.js from main101.js (shared page machinery copied) plus the Ep102 shots and titles: derived from tools_ep101/mk_main101_run.py by exact replacements. No camera shake: the homes and the offerings are told plainly.
import re
s = open('/home/claude/g11/tools_ep101/mk_main101_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main101.js from main100.js (shared page machinery copied) plus the Ep101 shots and titles. No camera shake: the table and the animals are told plainly.",
        "# Builds g11/src/main102.js from main101.js (shared page machinery copied) plus the Ep102 shots and titles. No camera shake: the homes and the offerings are told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep101')", "sys.path.insert(0, '/home/claude/g11/tools_ep102')")
s = rep(s, "from data101 import PLACE, B, SHOT_IDS", "from data102 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main100.js').read()", "t = open(SRC + 'main101.js').read()")
s = rep(s, "head = rep(head, 'Episode 100 - Leviticus 10.', 'Episode 101 - Leviticus 11.')", "head = rep(head, 'Episode 101 - Leviticus 11.', 'Episode 102 - Leviticus 12.')")
s = rep(s, """head = rep(head, "'./%s100.js'" % m, "'./%s101.js'" % m)""", """head = rep(head, "'./%s101.js'" % m, "'./%s102.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep101/cams101.py').read())", "exec(open('/home/claude/g11/tools_ep102/cams102.py').read())")
# the phases comment (one python line inside SHOTS_BLOCK)
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-3.7 the LORD tells Moses to speak to the Israelites (12:1-2) | 3.7-12.3 a woman who bears a son is unclean seven days, as in her monthly period (12:2) | 12.3-16.1 on the eighth day the boy is circumcised (12:3) | '
      '16.1-26.9 thirty-three more days of purification, nothing holy and not the sanctuary until the days are complete (12:4) | 26.9-33.3 for a daughter the times are doubled: two weeks, then sixty-six days (12:5) | 33.3-46.9 the days are complete: a yearling lamb, a pigeon or a turtledove, to the priest at the entrance of the tent of meeting (12:6) | '
      '46.9-51.4 the priest makes atonement for her and she is clean (12:7) | 51.4-60.0 a poorer woman brings two turtledoves or two pigeons (12:8) | 60.0-62.9 dusk at the lamp\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep102, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['THE LORD'], 0.55, 1.3), (['TOLD MOSES'], 1.35, 2.3), (['TO THE', 'ISRAELITES'], 2.4, 3.5), (['A WOMAN'], 3.8, 4.45), (['WHO GIVES', 'BIRTH'], 4.5, 5.7),
 (['IF SHE', 'BEARS A SON'], 6.1, 7.1), (['UNCLEAN'], 7.9, 8.55), (['SEVEN DAYS'], 8.7, 9.7), (['HER MONTHLY', 'PERIOD'], 10.3, 11.7),
 (['THE EIGHTH', 'DAY'], 12.5, 13.4), (['THE BABY', 'BOY'], 13.5, 14.3), (['CIRCUMCISED'], 14.4, 15.4),
 (['SHE WAITS'], 16.35, 17.0), (['THIRTY-THREE', 'MORE DAYS'], 17.0, 18.4), (['HER', 'PURIFICATION'], 18.6, 19.6), (['NOT TO', 'TOUCH'], 20.4, 21.3), (['ANYTHING', 'HOLY'], 21.3, 22.3), (['THE', 'SANCTUARY'], 22.55, 23.6), (['UNTIL THE DAYS', 'ARE COMPLETE'], 24.15, 25.9),
 (['A DAUGHTER'], 27.5, 28.2), (['THE TIMES', 'DOUBLED'], 28.4, 29.35), (['TWO WEEKS'], 29.9, 30.6), (['SIXTY-SIX', 'DAYS'], 30.85, 32.4),
 (['WHEN THE DAYS', 'ARE COMPLETE'], 33.6, 34.85), (['A YEARLING', 'LAMB'], 35.9, 37.0), (['A BURNT', 'OFFERING'], 37.3, 38.25), (['A PIGEON'], 38.4, 39.4), (['A TURTLEDOVE'], 39.6, 40.4), (['A PURIFICATION', 'OFFERING'], 40.6, 42.1),
 (['TO THE PRIEST'], 42.75, 43.55), (['AT THE ENTRANCE'], 43.6, 44.3), (['OF THE TENT', 'OF MEETING'], 44.4, 45.7),
 (['THE PRIEST'], 47.05, 47.75), (['ATONEMENT'], 47.8, 48.6), (['CLEAN AGAIN'], 49.3, 50.6),
 (['IF SHE CANNOT', 'AFFORD A LAMB'], 51.65, 53.1), (['TWO', 'TURTLEDOVES'], 54.4, 55.5), (['OR TWO', 'PIGEONS'], 55.6, 56.6), (['ATONEMENT'], 57.95, 58.55), (['FOR HER TOO'], 58.6, 59.8)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['A NEW', 'MOTHER'], 62.8, 63.8), (['A WAY BACK', 'TO WORSHIP'], 64.4, 66.0),
 (['IF SHE', 'WAS POOR'], 67.5, 68.4), (['TWO BIRDS', 'WERE ENOUGH'], 68.7, 70.3),
 (['RECOVERING', 'FROM A BIRTH'], 72.9, 74.2), (['AN ILLNESS', 'OR A HARD YEAR'], 74.7, 76.7),
 (['TAKE THE TIME', 'YOU NEED'], 78.65, 80.0), (['THERE IS', 'A WAY BACK'], 80.4, 82.2)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "REF = 'LEVITICUS 11'", "REF = 'LEVITICUS 12'")
s = rep(s, "EPISODE 101'", "EPISODE 102'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 11', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 12', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main101.js', 'w')", "open(SRC + 'main102.js', 'w')")
s = rep(s, "print('main101.js'", "print('main102.js'")
s = rep(s, "'Episode 100' in l or 'EPISODE 100' in l or 'LEVITICUS 10\\'' in l or '100.js' in l", "'Episode 101' in l or 'EPISODE 101' in l or 'LEVITICUS 11\\'' in l or '101.js' in l")
open('/home/claude/g11/tools_ep102/mk_main102_run.py', 'w').write(s)
print('derived')
