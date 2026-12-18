#!/usr/bin/env python3
# Builds g11/src/main100.js from main99.js (shared page machinery copied) plus the Ep100 shots and titles: derived from tools_ep99/mk_main99_run.py by exact replacements. No camera shake: the fire is told plainly.
import re
s = open('/home/claude/g11/tools_ep99/mk_main99_run.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = rep(s, "# Builds g11/src/main99.js from main98.js (shared page machinery copied) plus the Ep99 shots and titles. No camera shake: the glory is told plainly.",
        "# Builds g11/src/main100.js from main99.js (shared page machinery copied) plus the Ep100 shots and titles. No camera shake: the fire is told plainly.")
s = rep(s, "sys.path.insert(0, '/home/claude/g11/tools_ep99')", "sys.path.insert(0, '/home/claude/g11/tools_ep100')")
s = rep(s, "from data99 import PLACE, B, SHOT_IDS", "from data100 import PLACE, B, SHOT_IDS")
s = rep(s, "t = open(SRC + 'main98.js').read()", "t = open(SRC + 'main99.js').read()")
s = rep(s, "head = rep(head, 'Episode 98 - Leviticus 8.', 'Episode 99 - Leviticus 9.')", "head = rep(head, 'Episode 99 - Leviticus 9.', 'Episode 100 - Leviticus 10.')")
s = rep(s, """head = rep(head, "'./%s98.js'" % m, "'./%s99.js'" % m)""", """head = rep(head, "'./%s99.js'" % m, "'./%s100.js'" % m)""")
s = rep(s, "exec(open('/home/claude/g11/tools_ep99/cams99.py').read())", "exec(open('/home/claude/g11/tools_ep100/cams100.py').read())")
# the phases comment
a = s.index(' "// phases of the world:'); b = s.index("\n", a)
PH = (' "// phases of the world: 0-9.75 Nadab and Abihu take censers with fire and incense and offer unholy fire before the LORD (10:1) | 9.75-16.3 fire comes out from the LORD and consumes them and they die before the LORD (10:2) | 16.3-28.2 Moses tells Aaron what the LORD meant; Aaron is silent (10:3) | '
      '28.2-36.45 their cousins carry the bodies out of the camp; Aaron and his sons may not show mourning, but all Israel may mourn (10:4-6) | 36.45-48.9 the LORD speaks to Aaron: no wine or strong drink, to tell the holy from the common and the clean from the unclean (10:8-10) | '
      '48.9-54.0 teach the Israelites the laws (10:11) | 54.0-62.9 Moses questions how the sin offering was handled; Aaron answers and Moses accepts it (10:16-20)\\n"')
s = s[:a] + PH + s[b:]
# the titles (word times of out_ep100, forced alignment + PLACE)
a = s.index("S_ = ["); b = s.index("STORY = [")
S_ = """S_ = [(['NADAB'], 0.55, 1.2), (['AND ABIHU'], 1.25, 2.1), (["AARON'S SONS"], 2.2, 3.4), (['EACH TOOK', 'A CENSER'], 3.55, 4.65), (['FIRE AND', 'INCENSE'], 4.75, 6.6), (['AND OFFERED'], 6.75, 7.5), (['BEFORE', 'THE LORD'], 7.6, 8.15), (['A FIRE HE HAD', 'NOT COMMANDED'], 8.2, 9.7, {'size': 84}),
 (['FIRE CAME OUT', 'FROM THE LORD'], 10.65, 12.3), (['AND CONSUMED', 'THEM'], 12.35, 13.65), (['THEY DIED', 'BEFORE THE LORD'], 13.75, 15.45),
 (['MOSES TOLD', 'AARON'], 16.45, 17.95), (['THIS IS WHAT', 'THE LORD MEANT'], 18.05, 20.1), (['AMONG THOSE', 'NEAR ME'], 20.3, 22.1), (['I WILL BE', 'SHOWN HOLY'], 22.2, 23.4), (['AND AARON', 'WAS SILENT'], 24.0, 26.3),
 (['THEIR COUSINS'], 28.3, 28.95), (['CARRIED THE', 'BODIES'], 28.98, 30.2), (['OUT OF', 'THE CAMP'], 30.25, 31.3), (['AARON AND', 'HIS SONS'], 31.4, 32.6), (['NOT TO SHOW', 'MOURNING'], 32.7, 34.55), (['BUT ALL ISRAEL', 'COULD MOURN'], 34.65, 36.4),
 (['THEN THE LORD', 'SPOKE TO AARON'], 37.45, 39.5), (['NO WINE OR', 'STRONG DRINK'], 39.65, 42.0), (['WHEN YOU ENTER', 'THE TENT'], 42.1, 43.8), (['THE HOLY'], 43.95, 45.0), (['THE COMMON'], 45.1, 46.1), (['THE CLEAN'], 46.15, 47.1), (['THE UNCLEAN'], 47.15, 48.7),
 (['TEACH THE', 'ISRAELITES'], 48.95, 50.65), (['ALL THE LAWS'], 50.7, 52.2), (['THROUGH MOSES'], 52.3, 53.5),
 (['LATER'], 54.15, 54.6), (['MOSES', 'QUESTIONED'], 54.65, 55.85), (['THE SIN', 'OFFERING'], 55.95, 57.1), (['HOW IT WAS', 'HANDLED'], 57.15, 58.3), (['AARON', 'ANSWERED'], 58.4, 59.7), (['MOSES', 'ACCEPTED IT'], 59.8, 61.3)]
"""
s = s[:a] + S_ + s[b:]
a = s.index("R_ = ["); b = s.index("REFL = [")
R_ = """R_ = [(['THE HARDEST', 'CHAPTERS'], 63.3, 64.7), (['GOD IS HOLY'], 65.25, 66.8), (['NEARNESS IS', 'NOT CASUAL'], 66.95, 69.0), (['A FATHER WHO', 'LOST TWO SONS'], 71.2, 73.0), (['HE IS SILENT'], 73.45, 74.6),
 (['THE LORD SPOKE', 'TO AARON'], 76.75, 78.1), (['HIMSELF'], 78.15, 78.8), (['WHEN WORDS', 'FAIL'], 80.5, 81.4), (['STAY NEAR', 'HIM'], 81.45, 82.45), (['HE STILL', 'SPEAKS'], 82.55, 84.6)]
"""
s = s[:a] + R_ + s[b:]
s = rep(s, "    y = o.get('y', y)\n", "    y = o.get('y', y)\n    size = o.get('size', size)\n")
s = rep(s, "REF = 'LEVITICUS 9'", "REF = 'LEVITICUS 10'")
s = rep(s, "EPISODE 99'", "EPISODE 100'")
s = rep(s, "capLine(cx, t, 'LEVITICUS 9', 62.5, 69.0, 520", "capLine(cx, t, 'LEVITICUS 10', 62.5, 69.0, 520")
s = rep(s, "open(SRC + 'main99.js', 'w')", "open(SRC + 'main100.js', 'w')")
s = rep(s, "print('main99.js'", "print('main100.js'")
s = rep(s, "'Episode 98' in l or 'EPISODE 98' in l or 'LEVITICUS 8\\'' in l or '98.js' in l", "'Episode 99' in l or 'EPISODE 99' in l or 'LEVITICUS 9\\'' in l or '99.js' in l")
open('/home/claude/g11/tools_ep100/mk_main100_run.py', 'w').write(s)
print('derived')
