"""Derive tools/build_subs67.py (repo) from tools/build_subs66.py: Episode 67 placements, word splits and card end times (midpoints of the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep67; where a phrase break has no measurable pause the time is interpolated by character count inside the measured span). b2: the Malayalam sentences are in the order of the English narration (see episodes/ep67/lines.json note). h3 is one Malayalam sentence and stays one card."""
import re
R = '/home/claude/living-word-films/tools/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = open(R + 'build_subs66.py').read()
s = s.replace('subs66', 'subs67').replace('ep66', 'ep67').replace('out_ep66', 'out_ep67')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 7.4, 'b1': 12.4, 'b2': 17.8, 'c1': 26.2, 'c2': 34.0, 'd1': 44.2, 'd2': 53.0, 'h1': 61.8, 'h2': 66.9, 'h3': 71.3, 'h4': 77.7, 'i': 85.3}\n")
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = {'a1':[2,3,5],'a2':[3,5],'b1':[2,8],'b2':[3,8,3,5],'c1':[2,7,5],'c2':[3,5,5,3],'d1':[3,6,7],'d2':[4,4,3],'h1':[3,5],'h2':[2,4],'h3':[7],'h4':[4,3],'i':[5]}\n")
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = {'a1':[1.96,3.89,6.04],'a2':[1.86,3.86],'b1':[0.99,4.4],'b2':[1.15,3.99,5.72,7.35],'c1':[1.15,4.12,6.62],'c2':[1.12,3.72,7.08,9.12],'d1':[1.98,3.68,7.65],'d2':[2.41,4.28,5.79],'h1':[1.98,3.66],'h2':[1.17,2.86],'h3':[4.66],'h4':[1.85,3.15],'i':[2.01]}\n")
s = rep(s, "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.5}", "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.5}")   # Ep67: h1 ends 65.46, h2 starts 66.9; h2 ends 69.76, h3 starts 71.3; h3 ends 75.96, h4 starts 77.7
for bad in ('ep66', 'subs66', 'out_ep66'):
    assert bad not in s, bad
open(R + 'build_subs67.py', 'w').write(s)
print('ok')
