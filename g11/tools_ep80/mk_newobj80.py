#!/usr/bin/env python3
# newobj80.js = the tent, the court, the altar, the lamp, the garments, the washing, the oil, the fire and the glory (newobj79.js) + the altar of incense, the census, the basin, the spices (newobj80_tail80.js)
T9 = '/home/claude/g11/tools_ep79/'
T = '/home/claude/g11/tools_ep80/'
n79 = open(T9 + 'newobj79.js').read()
assert n79.count('@@SH@@\n') == 1 and n79.rstrip().endswith(';')
t80 = open(T + 'newobj80_tail80.js').read()
open(T + 'newobj80.js', 'w').write(n79.rstrip('\n') + '\n' + t80)
print('newobj80.js', len(n79 + t80))
