"""Derive tools/build_subs68.py (repo) from tools/build_subs67.py: Episode 68 placements, word splits and card end times (midpoints of the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep68 and checked against the pocketsphinx forced alignment in /home/claude/vo/align/ep68_words.json; where the Malayalam order differs from the English the card boundary is the nearest English phrase boundary). The Malayalam wording is never changed: cards are cut from episodes/ep68/lines.json."""
import re
R = '/home/claude/living-word-films/tools/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = open(R + 'build_subs67.py').read()
s = s.replace('subs67', 'subs68').replace('ep67', 'ep68')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 6.95, 'b1': 12.1, 'b2': 17.5, 'c1': 27.4, 'c2': 34.6, 'd1': 44.0, 'd2': 52.9, 'h1': 61.8, 'h2': 66.9, 'h3': 71.7, 'h4': 78.0, 'i': 85.3}\n")
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = {'a1':[5,4],'a2':[5,4],'b1':[4,5],'b2':[2,7,2,5],'c1':[8,2,4],'c2':[6,4,4,5],'d1':[4,4,3,2],'d2':[4,4,2,3],'h1':[3,5],'h2':[6,3],'h3':[4,5],'h4':[1,4],'i':[5]}\n")
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = {'a1':[3.52,5.72],'a2':[2.52,4.62],'b1':[1.88,4.56],'b2':[1.5,4.7,6.27,9.19],'c1':[3.66,5.1,6.35],'c2':[2.7,4.44,7.12,8.74],'d1':[1.65,5.3,7.1,8.22],'d2':[1.95,3.58,5.03,6.73],'h1':[1.66,3.48],'h2':[2.49,3.79],'h3':[2.55,4.76],'h4':[1.0,3.07],'i':[2.18]}\n")
s = rep(s, "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.5}", "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.6,'h1':0.5}")   # Ep68: h2 ends 70.69 and h3 starts 71.7, so h2 holds .6 s
for bad in ('ep67', 'subs67', 'build_subs66'):
    assert bad not in s, bad
open(R + 'build_subs68.py', 'w').write(s)
print('ok')
