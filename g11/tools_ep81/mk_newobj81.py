#!/usr/bin/env python3
# newobj81.js = everything of the previous episodes (newobj80.js) + the craftsmen's tools and materials, the carved board, the stones, the camp lamps, the sparks of the days, the tablets (newobj81_tail81.js)
T0 = '/home/claude/g11/tools_ep80/'
T = '/home/claude/g11/tools_ep81/'
n80 = open(T0 + 'newobj80.js').read()
assert n80.count('@@SH@@\n') == 1 and n80.rstrip().endswith(';')
t81 = open(T + 'newobj81_tail81.js').read()
open(T + 'newobj81.js', 'w').write(n80.rstrip('\n') + '\n' + t81)
print('newobj81.js', len(n80 + t81))
