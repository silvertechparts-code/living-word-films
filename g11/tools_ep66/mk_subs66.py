"""Derive tools/build_subs66.py (repo) from tools/build_subs65.py: Episode 66 placements, word splits and card end times (midpoints of the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep66; where a phrase break has no measurable pause the time is interpolated by character count inside the measured span)."""
import re
R = '/home/claude/living-word-films/tools/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = open(R + 'build_subs65.py').read()
s = s.replace('subs65', 'subs66').replace('ep65', 'ep66').replace('out_ep65', 'out_ep66')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 6.4, 'b1': 13.0, 'b2': 21.0, 'c1': 26.8, 'c2': 37.4, 'd1': 45.6, 'd2': 53.4, 'h1': 61.8, 'h2': 67.4, 'h3': 72.2, 'h4': 78.3, 'i': 85.3}\n")
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = {'a1':[2,7],'a2':[4,5,3,2],'b1':[2,4,5,3],'b2':[5,5],'c1':[8,2,2,2,4],'c2':[2,3,4,2,3],'d1':[5,2,3,2],'d2':[5,5,5],'h1':[6,2],'h2':[7],'h3':[4,4],'h4':[3,3],'i':[6]}\n")
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = {'a1':[1.49,4.69],'a2':[1.7,3.1,4.05,4.93],'b1':[0.94,3.02,5.13,6.2],'b2':[2.05,4.02],'c1':[3.64,4.71,5.74,6.97,8.7],'c2':[1.03,2.36,3.71,4.5,6.38],'d1':[2.47,3.48,5.19,6.08],'d2':[1.2,4.15,6.23],'h1':[3.06,4.13],'h2':[3.01],'h3':[3.15,4.35],'h4':[1.43,2.88],'i':[2.31]}\n")
s = rep(s, "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.3}", "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.5}")   # Ep66: h1 ends at 65.93 and h2 starts at 67.4, so the card may stay up 0.8 s past the clip
for bad in ('ep65', 'subs65', 'out_ep65'):
    assert bad not in s, bad
open(R + 'build_subs66.py', 'w').write(s)
print('ok')
