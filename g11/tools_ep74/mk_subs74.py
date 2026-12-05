"""Derive tools/build_subs74.py (repo) from tools/build_subs73.py: Episode 74 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep74 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep74_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs73.py').read()
s = s.replace('subs73', 'subs74').replace('ep73', 'ep74')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
SPLIT = {'a1': [3, 3, 2, 3, 3], 'a2': [5, 3, 4], 'b1': [3, 5, 5], 'b2': [5, 2, 3], 'c1': [5, 6], 'c2': [4, 4, 4, 5], 'd1': [6, 3, 4], 'd2': [3, 2, 3, 6], 'h1': [5, 6], 'h2': [5], 'h3': [3, 2, 2], 'h4': [3, 3], 'i': [4]}
ENDS = {'a1': [1.53, 3.88, 5.29, 6.95, 8.68], 'a2': [2.6, 3.7, 5.43], 'b1': [1.61, 3.4, 5.83], 'b2': [2.15, 3.28, 4.5], 'c1': [2.72, 5.87], 'c2': [2.7, 4.62, 6.45, 7.93], 'd1': [3.67, 5.04, 7.02], 'd2': [1.56, 3.1, 4.74, 7.24], 'h1': [2.44, 5.91], 'h2': [2.3], 'h3': [1.6, 2.75, 4.52], 'h4': [1.28, 2.32], 'i': [1.72]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = re.sub(r"(?m)^# ENDS = .*$", "# ENDS = clip-relative card end time: the midpoint of the pauses measured in the real clips (tools/pauses.py on out_ep74) between the English phrases that the Malayalam card translates, or the word boundary of the forced alignment; the last end is the clip length. Where the Malayalam order differs from the English (b1 'one for each tribe', c2 'sapphire beneath his feet', d1 'for stone tablets', h1 'sealed with blood and a shared meal') the card boundary is the nearest English phrase boundary.", s)
assert s.count("HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5}") == 1
s = s.replace("HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5}", "HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5,'a2':0.4}")   # a2: its closing two-word card ('we will do') would otherwise be up for only 0.85 s
for bad in ('ep73', 'subs73', 'Ep73', 'out_ep73'):
    assert bad not in s, bad
open(R + 'build_subs74.py', 'w').write(s)
print('ok')
