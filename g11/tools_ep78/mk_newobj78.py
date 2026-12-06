#!/usr/bin/env python3
# newobj78.js = the tent of Exodus 26 and the court, the altar and the lamp of Exodus 27 (newobj77.js, all finished by exo27(99)) + the workshop, the garments and the anointing of Exodus 28 (newobj78_tail78.js)
T7 = '/home/claude/g11/tools_ep77/'
T = '/home/claude/g11/tools_ep78/'
n77 = open(T7 + 'newobj77.js').read()
assert n77.count('@@SH@@\n') == 1 and n77.rstrip().endswith('};')
t78 = open(T + 'newobj78_tail78.js').read()
open(T + 'newobj78.js', 'w').write(n77 + t78)
print('newobj78.js', len(n77 + t78))
