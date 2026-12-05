"""Derive tools/build_subs72.py (repo) from tools/build_subs71.py: Episode 72 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep72 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep72_words.json; where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary). The Malayalam wording is never changed: cards are cut from episodes/ep72/lines.json."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs71.py').read()
s = s.replace('subs71', 'subs72').replace('ep71', 'ep72')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
SPLIT = {'a1': [5, 3, 3], 'a2': [5, 6, 3], 'b1': [3, 7], 'b2': [5, 2, 3], 'c1': [3, 3, 6], 'c2': [5, 3], 'd1': [4, 3, 5], 'd2': [5, 5], 'h1': [4, 2, 5], 'h2': [4], 'h3': [6, 4, 4], 'h4': [2, 3], 'i': [4]}
ENDS = {'a1': [2.0, 3.72, 5.99], 'a2': [2.52, 5.51, 6.79], 'b1': [2.59, 5.56], 'b2': [3.14, 5.0, 6.98], 'c1': [2.58, 3.97, 6.37], 'c2': [1.99, 3.73], 'd1': [2.0, 3.93, 6.14], 'd2': [2.25, 4.54], 'h1': [1.78, 2.78, 4.19], 'h2': [1.88], 'h3': [2.2, 4.42, 6.24], 'h4': [1.27, 2.58], 'i': [1.71]}
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = re.sub(r"(?m)^# ENDS = .*$", "# ENDS = clip-relative card end time: the midpoint of the pauses measured in the real clips (tools/pauses.py on out_ep72) between the English phrases that the Malayalam card translates, or the word boundary of the forced alignment; the last end is the clip length. Where the Malayalam order differs from the English (b1 'he did not take them | he swears before God', c1 'they cry out | I will listen, says the LORD') the card boundary is the nearest English phrase boundary.", s)
assert s.count("HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.6,'h1':0.5}") == 1
s = s.replace("HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.6,'h1':0.5}", "HOLD = {'i':1.6,'h4':0.7,'h3':0.8,'h2':0.6,'h1':0.5}")   # h4 ends 84.18 + .3 + .7 = 85.18, before the question card at 85.3
for bad in ('ep71', 'subs71', 'Ep71'):
    assert bad not in s, bad
open(R + 'build_subs72.py', 'w').write(s)
print('ok')
