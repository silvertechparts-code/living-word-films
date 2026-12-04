"""Derive tools/build_subs70.py (repo) from tools/build_subs69.py: Episode 70 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep70 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep70_words.json; where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary). The Malayalam wording is never changed: cards are cut from episodes/ep70/lines.json."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs69.py').read()
s = s.replace('subs69', 'subs70').replace('ep69', 'ep70')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# a1 'God spoke: | I am the LORD ... out of Egypt | out of slavery' (the Malayalam puts 'I am the LORD' last, so the middle card is the long one); a2 'no other gods | make no idols | do not bow to them'; b1 'name in vain | sabbath holy | six days ... the LORD'; b2 'honor | land'; c1 'do not kill, do not commit adultery | do not steal | do not bear false witness'; c2 'house or wife | anything that is his'; d1 'the people saw ... mountain | and stood far off, afraid'; d2 'they told Moses ... we will die (two cards) | Moses said: do not be afraid | God has come to test you ... not sin'
SPLIT = {'a1': [2, 4, 5], 'a2': [5, 2, 2], 'b1': [6, 3, 6], 'b2': [4, 9], 'c1': [3, 1, 3], 'c2': [3, 3], 'd1': [6, 4], 'd2': [6, 4, 3, 7], 'h1': [3, 4, 2], 'h2': [5], 'h3': [4, 4], 'h4': [5, 3], 'i': [6]}
ENDS = {'a1': [1.1, 3.4, 5.05], 'a2': [2.35, 3.71, 4.9], 'b1': [2.6, 4.25, 7.0], 'b2': [2.0, 4.57], 'c1': [2.5, 3.85, 6.39], 'c2': [2.53, 4.16], 'd1': [3.43, 5.2], 'd2': [1.95, 3.94, 6.73, 9.81], 'h1': [1.25, 2.88, 4.61], 'h2': [2.84], 'h3': [1.31, 3.0], 'h4': [2.0, 3.16], 'i': [2.48]}
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
for bad in ('ep69', 'subs69', 'Ep69'):
    assert bad not in s, bad
open(R + 'build_subs70.py', 'w').write(s)
print('ok')
