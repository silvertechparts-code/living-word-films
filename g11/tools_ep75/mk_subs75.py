"""Derive tools/build_subs75.py (repo) from tools/build_subs74.py: Episode 75 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep75 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep75_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep75')
from data75 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs74.py').read()
s = s.replace('subs74', 'subs75').replace('ep74', 'ep75')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# Words per card (the Malayalam wording is never changed; the cards are cut from the approved lines.json text).
# Where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary:
#   b1 'the LORD said' comes after 'that I may dwell in their midst' in Malayalam -> one card for it; c1 'wings spread' leads the second card in Malayalam; d2 'lampstand' follows 'six branches and seven lamps'; h1 'Before God asked for any gold, he said why'.
SPLIT = {'a1': [3, 3, 3], 'a2': [3, 4, 3, 3], 'b1': [5, 7], 'b2': [4, 4, 4, 3], 'c1': [3, 4, 4], 'c2': [7, 5], 'd1': [6, 6], 'd2': [2, 4, 3, 6], 'h1': [7, 4], 'h2': [5], 'h3': [4, 4], 'h4': [4], 'i': [6]}
ENDS = {'a1': [1.7, 3.9, 6.37], 'a2': [1.7, 3.43, 5.19, 7.04], 'b1': [1.73, 4.64], 'b2': [1.77, 4.03, 6.31, 8.18], 'c1': [1.68, 4.4, 5.94], 'c2': [2.1, 4.44], 'd1': [2.96, 5.34], 'd2': [2.15, 4.7, 5.9, 7.71], 'h1': [2.95, 4.97], 'h2': [1.99], 'h3': [2.3, 4.73], 'h4': [1.42], 'i': [1.86]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = re.sub(r"(?m)^# ENDS = .*$", "# ENDS = clip-relative card end time: the midpoint of the pauses measured in the real clips (tools/pauses.py on out_ep75) between the English phrases that the Malayalam card translates, or the word boundary of the forced alignment; the last end is the clip length. Where the Malayalam order differs from the English (b1 'the LORD said', c1 'wings spread', d2 'lampstand') the card boundary is the nearest English phrase boundary.", s)
old = "HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5,'a2':0.4}"
assert s.count(old) == 1
s = s.replace(old, "HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5}")
for bad in ('ep74', 'subs74', 'Ep74', 'out_ep74'):
    assert bad not in s, bad
open(R + 'build_subs75.py', 'w').write(s)
print('ok')
