"""Derive tools/build_subs76.py (repo) from tools/build_subs75.py: Episode 76 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep76 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep76_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs75.py').read()
s = s.replace('subs75', 'subs76').replace('ep75', 'ep76')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# Words per card (the Malayalam wording is never changed; the cards are cut from the approved lines.json text).
# Where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary:
#   a1 'ten sheets of fine linen' is last in Malayalam (words 10-13) -> the second card carries the yarn and the cherubim until the English 'woven into them' is reached;
#   c1 'inside ... on four gold-covered columns' opens the Malayalam sentence, the colours follow, then the cherubim, the veil and 'hang'.
SPLIT = {'a1': [4, 6, 4], 'a2': [7, 2, 5], 'b1': [4, 2, 4], 'b2': [6, 3], 'c1': [5, 4, 2, 3], 'c2': [4, 3], 'd1': [7, 3, 2], 'd2': [3, 5, 5], 'h1': [3, 4], 'h2': [7, 4], 'h3': [7, 4], 'h4': [4], 'i': [4]}
ENDS = {'a1': [2.47, 7.39, 9.0], 'a2': [2.82, 3.9, 6.59], 'b1': [3.5, 5.33, 7.0], 'b2': [3.43, 4.43], 'c1': [2.15, 3.52, 5.14, 7.43], 'c2': [3.62, 4.73], 'd1': [3.12, 6.03, 7.77], 'd2': [2.42, 4.64, 6.95], 'h1': [1.44, 2.83], 'h2': [2.75, 5.29], 'h3': [2.21, 3.73], 'h4': [1.92], 'i': [2.07]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = re.sub(r"(?m)^# ENDS = .*$", "# ENDS = clip-relative card end time: the midpoint of the pauses measured in the real clips (tools/pauses.py on out_ep76) between the English phrases that the Malayalam card translates, or the word boundary of the forced alignment; the last end is the clip length. Where the Malayalam order differs from the English (a1 'ten sheets of fine linen', c1 'inside ... columns') the card boundary is the nearest English phrase boundary.", s)
for bad in ('ep75', 'subs75', 'Ep75', 'out_ep75'):
    assert bad not in s, bad
open(R + 'build_subs76.py', 'w').write(s)
print('ok')
