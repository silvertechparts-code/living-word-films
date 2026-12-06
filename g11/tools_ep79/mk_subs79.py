"""Derive tools/build_subs79.py (repo) from tools/build_subs78.py: Episode 79 placements, word splits and card end times (pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep79 and the forced alignment /home/claude/vo/align/ep79_words.json)."""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep79')
from data79 import PLACE
R = '/home/claude/living-word-films/tools/'
s = open(R + 'build_subs78.py').read()
s = s.replace('subs78', 'subs79').replace('ep78', 'ep79')
old = re.search(r"(?m)^PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = %r\n" % (PLACE,))
# Words per card (the Malayalam wording is never changed; the cards are cut from the approved lines.json text).
# Where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary:
#   a1 'Aaron and his sons' (2.34-3.55) is its own card; the card with 'priests ... rite given' ends on the pause (4.20-4.67); the last card carries 'at the tent entrance, them, washed' on 'They were washed at the tent entrance' (4.45-6.65);
#   a2 the Malayalam gives 'sacred garments' before 'dressed': one card on 'Aaron was dressed in the sacred garments' to the pause (2.34-2.72); 'the anointing' (2.73-3.55) is a one-word card; 'on his head, poured' sits on 'oil was poured on his head';
#   b1 'His sons ... tunics' (to the pause 1.88-2.16), 'sashes and caps' (2.16-3.53) with 'dressed'; 'the priesthood ... theirs by a perpetual statute' in two cards (4.04-7.01);
#   b2 'seven days' (0-1.04), 'offerings were made' (to the pause 2.25-2.66), 'the priests were consecrated' (2.62-4.34);
#   c1 the Malayalam puts 'at the entrance of the tent' first: the first two cards sit inside 'two yearling lambs were to be offered' (0-2.5) and the third on 'at the entrance of the tent' (to the pause 3.95-4.5); 'one in the morning' / 'one at twilight' follow the pauses (5.58-5.96);
#   c2 'with each lamb' (0-0.88), 'olive oil mixed', 'fine flour' (to the pause 3.47-3.9), 'a drink offering of wine' (3.95-5.50);
#   d1 the Malayalam gives 'I will meet you and speak to you' before 'the LORD said': the cards sit on the English phrases 'There, the LORD said, I will meet you' / 'and speak to you' / 'and my glory will make the place holy' and 'said the LORD' is carried by the third card;
#   d2 'I will dwell among the Israelites' (0-1.95), 'and be their God' (to the pause 2.95-3.56), then three cards across 'They shall know that I brought them out of Egypt' and 'to dwell among them' (to the pause 6.06-6.36);
#   h1 the list 'twice a day, every day' is one card (to the pause 1.55-2.02), then 'Israel ... the altar' in two; h3 the pause (2.54-3.18) separates the two sentences.
SPLIT = {'a1': [2, 2, 3, 3], 'a2': [3, 1, 3], 'b1': [3, 3, 2, 2], 'b2': [2, 2, 3], 'c1': [2, 3, 2, 2, 2], 'c2': [2, 2, 2, 2], 'd1': [3, 3, 4, 2, 3], 'd2': [4, 3, 3, 3, 3], 'h1': [5, 2, 2], 'h2': [3, 4], 'h3': [4, 3, 3], 'h4': [2, 2, 2], 'i': [3, 2]}
ENDS = {'a1': [1.31, 3.45, 4.45, 6.65], 'a2': [2.53, 3.62, 5.28], 'b1': [2.02, 3.78, 5.20, 7.01], 'b2': [1.04, 2.46, 4.34], 'c1': [1.30, 2.50, 4.22, 5.77, 6.94], 'c2': [0.88, 2.10, 3.69, 5.50], 'd1': [1.90, 3.05, 4.15, 4.75, 5.66], 'd2': [1.95, 3.27, 4.70, 6.21, 7.44], 'h1': [1.78, 3.40, 4.16], 'h2': [1.22, 2.44], 'h3': [2.86, 4.40, 5.94], 'h4': [1.00, 1.85, 2.73], 'i': [1.00, 2.06]}
old = re.search(r"(?m)^SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = %r\n" % (SPLIT,))
old = re.search(r"(?m)^ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = %r\n" % (ENDS,))
for bad in ('ep78', 'subs78', 'Ep78', 'out_ep78'):
    assert bad not in s, (bad, [m.start() for m in re.finditer(bad, s)][:3])
open(R + 'build_subs79.py', 'w').write(s)
print('ok')
