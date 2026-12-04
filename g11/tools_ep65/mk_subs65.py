"""Derive tools/build_subs65.py (repo) from tools/build_subs64.py: Episode 65 placements, word splits and card end times (midpoints of the pauses measured in the real clips with tools/pauses.py on /home/claude/vo/out_ep65)."""
import re
R = '/home/claude/living-word-films/tools/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)
s = open(R + 'build_subs64.py').read()
s = s.replace('subs64', 'subs65').replace('ep64', 'ep65').replace('out_ep64', 'out_ep65')
old = re.search(r"PLACE = \{.*?\}\n", s).group(0)
s = s.replace(old, "PLACE = {'a1': 0.4, 'a2': 9.6, 'b1': 16.2, 'b2': 24.0, 'c1': 30.6, 'c2': 37.0, 'd1': 45.0, 'd2': 54.6, 'h1': 61.8, 'h2': 66.6, 'h3': 72.4, 'h4': 78.2, 'i': 85.3}\n")
old = re.search(r"SPLIT = \{.*?\}\n", s).group(0)
s = s.replace(old, "SPLIT = {'a1':[2,4,4,4],'a2':[7,3],'b1':[4,3,3,3],'b2':[5,4],'c1':[5,2,3],'c2':[3,4,3,3],'d1':[2,6,6,4],'d2':[4,3,3],'h1':[3,6],'h2':[4],'h3':[7,3],'h4':[7,2],'i':[6]}\n")
old = re.search(r"ENDS = \{.*?\}\n", s).group(0)
s = s.replace(old, "ENDS = {'a1':[1.10,3.76,5.06,7.98],'a2':[3.39,5.22],'b1':[2.09,3.48,4.52,5.74],'b2':[2.79,4.61],'c1':[2.4,3.86,4.99],'c2':[1.68,3.52,4.71,6.44],'d1':[1.0,3.27,6.91,8.18],'d2':[2.44,3.56,5.0],'h1':[1.65,4.15],'h2':[2.48],'h3':[2.91,4.45],'h4':[2.64,3.91],'i':[1.6]}\n")
s = rep(s, "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.5}", "HOLD = {'i':1.6,'h4':1.2,'h3':0.8,'h2':0.8,'h1':0.3}")   # Ep65: h1 ends at 65.95 and h2 starts at 66.6, so the card may not stay up longer than 0.3 s past the clip
for bad in ('ep64', 'subs64', 'out_ep64'):
    assert bad not in s, bad
open(R + 'build_subs65.py', 'w').write(s)
print('ok')
