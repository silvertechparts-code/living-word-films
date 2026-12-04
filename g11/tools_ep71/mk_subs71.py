"""Derive tools/build_subs71.py (repo) from tools/build_subs70.py: Episode 71 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep71 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep71_words.json; where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary, and h1 is a single card because its two halves are in reverse order). The Malayalam wording is never changed: cards are cut from episodes/ep71/lines.json."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs70.py').read()
s = s.replace('subs70', 'subs71').replace('ep70', 'ep71')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# a1 'After the commandments | the LORD gave Moses laws to set before the people'; a2 'A Hebrew slave served six years | then went free ... owing nothing'; b1 'sold as a slave did not go free like men | but if her master withheld food, clothing or marriage rights | she could leave'; b2 'whoever killed on purpose was to die | whoever killed by accident ... refuge';
# c1 'a quarrel left a man hurt | the attacker paid for (a card of its own because the Malayalam words are wide) | recovery time | and full healing'; c2 'if a slave died under his master's rod (5 words) | the act was to be avenged | if the slave lived a day or two | the master was not punished | the slave was his property';
# d1 'men fighting ... miscarried | but no further injury followed | the offender paid what her husband demanded | if injury followed | life for life, eye for eye'; d2 'knocked out a slave's eye or tooth | the slave went free'
SPLIT = {'a1': [1, 7], 'a2': [6, 6], 'b1': [3, 2, 4, 2, 2], 'b2': [3, 4], 'c1': [3, 3, 2, 3], 'c2': [5, 4, 5, 2, 3], 'd1': [5, 2, 4, 1, 4], 'd2': [5, 3], 'h1': [8], 'h2': [5, 7], 'h3': [6, 6], 'h4': [4], 'i': [6]}
ENDS = {'a1': [1.36, 4.41], 'a2': [2.24, 4.54], 'b1': [1.55, 3.1, 5.97, 7.2, 8.2], 'b2': [2.6, 6.43], 'c1': [1.84, 3.1, 4.2, 5.07], 'c2': [2.6, 4.67, 6.75, 8.75, 10.51], 'd1': [3.35, 5.52, 8.08, 9.72, 11.86], 'd2': [2.78, 4.07], 'h1': [3.36], 'h2': [2.27, 5.55], 'h3': [2.05, 4.52], 'h4': [2.26], 'i': [1.76]}
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
for bad in ('ep70', 'subs70', 'Ep70'):
    assert bad not in s, bad
open(R + 'build_subs71.py', 'w').write(s)
print('ok')
