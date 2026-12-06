"""Derive tools/build_subs77.py (repo) from tools/build_subs76.py: Episode 77 placements, word splits and card end times (pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep77 and the forced alignment /home/claude/vo/align/ep77_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep77')
from data77 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs76.py').read()
s = s.replace('subs76', 'subs77').replace('ep76', 'ep77')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# Words per card (the Malayalam wording is never changed; the cards are cut from the approved lines.json text).
# Where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary:
#   a1 the Malayalam gives wood and horns first, then 'altar for burnt offerings', then the bronze covering: the last card opens at the English 'covered in bronze';
#   c1 'columns set in bronze bases' and 'silver hooks' are given before the linen hangings; c2 the colours come before the Malayalam 'curtain';
#   d1 'lamps burn continually' opens the Malayalam sentence while the English ends with it: the oil card sits on 'clear oil of crushed olives'.
SPLIT = {'a1': [3, 3, 3, 3, 3], 'a2': [3, 2, 2, 2], 'b1': [3, 3, 3], 'b2': [3, 2, 2], 'c1': [5, 3, 2, 2], 'c2': [2, 6, 2, 1], 'd1': [3, 3, 3], 'd2': [2, 2, 4, 3], 'h1': [2, 4], 'h2': [3, 2], 'h3': [2, 2, 4, 4], 'h4': [4], 'i': [5]}
ENDS = {'a1': [1.70, 3.20, 4.70, 6.78, 8.08], 'a2': [1.60, 3.20, 4.66, 6.04], 'b1': [1.25, 2.70, 4.23], 'b2': [1.76, 2.75, 3.87], 'c1': [2.03, 4.60, 6.30, 7.58], 'c2': [1.07, 4.45, 5.78, 6.84], 'd1': [1.60, 3.68, 6.52], 'd2': [1.15, 3.05, 4.26, 6.74], 'h1': [1.35, 4.15], 'h2': [1.08, 2.24], 'h3': [1.0, 2.08, 4.21, 6.26], 'h4': [2.36], 'i': [2.29]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
for bad in ('ep76', 'subs76', 'Ep76', 'out_ep76'):
    assert bad not in s, bad
open(R + 'build_subs77.py', 'w').write(s)
print('ok')
