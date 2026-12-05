"""Derive tools/build_subs73.py (repo) from tools/build_subs72.py: Episode 73 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep73 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep73_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs72.py').read()
s = s.replace('subs72', 'subs73').replace('ep72', 'ep73')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
SPLIT = {'a1': [2, 2, 4], 'a2': [4, 3], 'b1': [6, 3, 3, 2], 'b2': [2, 3, 3], 'c1': [4, 2, 3, 3], 'c2': [7, 3, 2], 'd1': [5, 3, 3], 'd2': [2, 9, 2], 'h1': [3, 3, 2], 'h2': [4], 'h3': [5, 3], 'h4': [2, 2], 'i': [5]}
ENDS = {'a1': [1.32, 3.25, 5.68], 'a2': [2.8, 4.35], 'b1': [3.17, 4.31, 6.38, 7.19], 'b2': [1.78, 3.5, 5.44], 'c1': [2.13, 3.25, 4.9, 6.29], 'c2': [2.35, 4.98, 5.97], 'd1': [2.55, 3.88, 5.45], 'd2': [0.95, 4.62, 5.55], 'h1': [1.2, 2.83, 4.83], 'h2': [2.07], 'h3': [2.17, 4.07], 'h4': [1.74, 3.05], 'i': [2.03]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = re.sub(r"(?m)^# ENDS = .*$", "# ENDS = clip-relative card end time: the midpoint of the pauses measured in the real clips (tools/pauses.py on out_ep73) between the English phrases that the Malayalam card translates, or the word boundary of the forced alignment; the last end is the clip length. Where the Malayalam order differs from the English (d2 'to guard you on the way | I am sending an angel before you', h1 'honesty when it costs you') the card boundary is the nearest English phrase boundary.", s)
assert s.count("HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5}") == 1
for bad in ('ep72', 'subs72', 'Ep72', 'out_ep72'):
    assert bad not in s, bad
open(R + 'build_subs73.py', 'w').write(s)
print('ok')
