"""Derive tools/build_subs78.py (repo) from tools/build_subs77.py: Episode 78 placements, word splits and card end times (pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep78 and the forced alignment /home/claude/vo/align/ep78_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep78')
from data78 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs77.py').read()
s = s.replace('subs77', 'subs78').replace('ep77', 'ep78')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# Words per card (the Malayalam wording is never changed; the cards are cut from the approved lines.json text).
# Where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary:
#   a1 the four names are cut at the word boundary of the alignment (Nadab, Abihu | Eleazar, Ithamar, 'and'); the last card carries 'to serve me as priests ... bring' and starts on the pause before 'to serve';
#   b2 'On the breastpiece' is a one-word card (0.96 s), the 'four rows / twelve gems' card follows;
#   c1 the Malayalam gives 'before the LORD ... constant reminder' before 'the names over his heart ... carry': both cards sit inside the English sentence (2.18-7.28 s);
#   c2 the Malayalam gives 'when he enters and leaves' before 'their sound is heard': the two last cards sit on the English 'their sound is heard when he enters and leaves' (4.34-7.41 s);
#   d1 the first card runs 0.3 s past the pause so that it stays readable; 'engraved' comes after 'Sacred to the LORD' in the Malayalam: the last card sits on the English 'engraved: Sacred to the LORD';
#   h3 the list of three is two cards: the question, then 'a struggling friend', then 'a sick relative, family far away'; h4 / i: four words do not fit two lines at 860 px, so the cards are cut by two words.
SPLIT = {'a1': [3, 3, 2, 3, 4], 'a2': [3, 2, 2, 5], 'b1': [2, 2, 6], 'b2': [1, 4, 3, 3], 'c1': [3, 4, 5], 'c2': [3, 3, 3, 5], 'd1': [2, 3, 4], 'd2': [3, 3, 2, 3, 2], 'h1': [4, 2], 'h2': [4, 2], 'h3': [4, 3, 5], 'h4': [2, 2, 3], 'i': [4, 2]}
ENDS = {'a1': [1.56, 3.40, 4.80, 6.35, 8.02], 'a2': [1.50, 2.92, 4.60, 6.98], 'b1': [1.76, 3.39, 6.75], 'b2': [0.99, 3.10, 4.52, 6.07], 'c1': [2.18, 4.75, 7.28], 'c2': [1.30, 4.34, 5.70, 7.41], 'd1': [1.15, 2.30, 4.68], 'd2': [1.55, 2.95, 4.85, 6.30, 7.87], 'h1': [2.32, 3.43], 'h2': [2.36, 4.34], 'h3': [1.27, 2.62, 5.04], 'h4': [1.02, 2.02, 3.24], 'i': [1.10, 2.03]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
for bad in ('ep77', 'subs77', 'Ep77', 'out_ep77', '77'):
    assert bad not in s, bad
open(R + 'build_subs78.py', 'w').write(s)
print('ok')
