"""Derive tools/build_subs69.py (repo) from tools/build_subs68.py: Episode 69 placements, word splits and card end times (the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep69 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep69_words.json; where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary). The Malayalam wording is never changed: cards are cut from episodes/ep69/lines.json."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep69')
from data69 import PLACE
R = '/home/claude/living-word-films/tools/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = open(R + 'build_subs68.py').read()
s = s.replace('subs68', 'subs69').replace('ep68', 'ep69')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
SPLIT = {'a1': [4, 5], 'a2': [4, 2, 3, 7], 'b1': [6, 4, 3], 'b2': [7, 4], 'c1': [7], 'c2': [5, 3, 6], 'd1': [4, 3, 3, 3], 'd2': [7, 2, 2, 4], 'h1': [3, 3, 5], 'h2': [5], 'h3': [3, 4], 'h4': [5, 4], 'i': [5]}
ENDS = {'a1': [2.32, 4.6], 'a2': [1.65, 2.8, 4.84, 6.57], 'b1': [2.27, 4.29, 7.02], 'b2': [3.1, 5.68], 'c1': [3.81], 'c2': [2.38, 3.82, 6.91], 'd1': [1.82, 3.58, 5.07, 6.59], 'd2': [3.34, 4.75, 6.15, 7.85], 'h1': [1.12, 3.84, 5.53], 'h2': [1.73], 'h3': [1.18, 3.31], 'h4': [1.84, 3.5], 'i': [1.97]}
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
s = rep(s, "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.6,'h1':0.5}", "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.6,'h1':0.5}")   # Ep69: h1 ends 68.13 (next card at 68.2); h2 ends 70.83, h3 starts 72.4
for bad in ('ep68', 'subs68', 'build_subs67'):
    assert bad not in s, bad
open(R + 'build_subs69.py', 'w').write(s)
print('ok')
