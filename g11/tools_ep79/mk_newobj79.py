#!/usr/bin/env python3
# newobj79.js = the tent, the court, the altar and the lamp (Exodus 26-27), the garments of Exodus 28 (newobj78.js) + the washing, the oil, the flour and the wine, the fire on the altar, the glory (newobj79_tail79.js)
T8 = '/home/claude/g11/tools_ep78/'
T = '/home/claude/g11/tools_ep79/'
n78 = open(T8 + 'newobj78.js').read()
assert n78.count('@@SH@@\n') == 1 and n78.rstrip().endswith('};')
t79 = open(T + 'newobj79_tail79.js').read()
open(T + 'newobj79.js', 'w').write(n78 + t79)
print('newobj79.js', len(n78 + t79))
