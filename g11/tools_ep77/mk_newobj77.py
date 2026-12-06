#!/usr/bin/env python3
# newobj77.js = the tent of Exodus 26 (newobj76_head.js, the ark, the table and the lampstand of Exodus 25, newobj76_tail.js: all finished by exo26) + the altar, the court and the lamp of Exodus 27 (newobj77_tail77.js)
T6 = '/home/claude/g11/tools_ep76/'
T = '/home/claude/g11/tools_ep77/'
head = open(T6 + 'newobj76_head.js').read()
e75 = open('/home/claude/g11/tools_ep75/newobj75.js').read().split('\n')
mid = '\n'.join(e75[36:75]) + '\n'
assert mid.lstrip().startswith('// ---------------- the ark (25:10-16)'), mid[:80]
assert 'const lampL = new THREE.PointLight' in e75[74], e75[74][:60]
tail = open(T6 + 'newobj76_tail.js').read()
t77 = open(T + 'newobj77_tail77.js').read()
open(T + 'newobj77.js', 'w').write(head + mid + tail + t77)
print('newobj77.js', len(head + mid + tail + t77))
