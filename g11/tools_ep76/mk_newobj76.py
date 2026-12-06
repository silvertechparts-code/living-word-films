#!/usr/bin/env python3
# newobj76.js = the head (tent, frames, sheets, veil, columns, screen) + the ark, the table and the lampstand of Exodus 25 (lines 37-75 of newobj75.js) + the tail (exo26)
T = '/home/claude/g11/tools_ep76/'
head = open(T + 'newobj76_head.js').read()
e75 = open('/home/claude/g11/tools_ep75/newobj75.js').read().split('\n')
mid = '\n'.join(e75[36:75]) + '\n'
assert mid.lstrip().startswith('// ---------------- the ark (25:10-16)'), mid[:80]
assert 'const lampL = new THREE.PointLight' in e75[74], e75[74][:60]
tail = open(T + 'newobj76_tail.js').read()
open(T + 'newobj76.js', 'w').write(head + mid + tail)
print('newobj76.js', len(head + mid + tail))
