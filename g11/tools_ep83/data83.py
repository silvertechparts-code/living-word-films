# Shared timing and place data for Episode 83 (Exodus 33): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep83_words.json; the same as the mix in /home/claude/score/briefs/mix_ep83.py),
# the shot boundaries B, the light runs and the places of the tent of meeting. One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 9.2, 'b1': 15.5, 'b2': 24.7, 'c1': 30.8, 'c2': 39.0, 'd1': 45.2, 'd2': 52.5, 'h1': 62.4, 'h2': 67.2, 'h3': 72.4, 'h4': 78.0, 'i': 85.4}
# shots: 1 mount (the LORD told Moses), 2 land (go on to the promised land), 3 stiff (I will not go with you, a stiff-necked people), 4 mourn (the people heard this bad news), 5 weep (they mourned), 6 bare (no one wore ornaments),
# 7 pitch (Moses pitched a tent outside the camp), 8 watch (the people at their tent doors; Moses goes in), 9 pillar (the cloud came down at its entrance), 10 face (the LORD spoke to Moses face to face), 11 friend (as one speaks to a friend),
# 12 pray (Moses prayed), 13 favor (if I have found favor, show me your ways), 14 yours (remember that this people is yours), 15 answer (the LORD answered), 16 rest (my presence will go with you, I will give you rest),
# 17 said (if your presence does not go with us), 18 goup (do not make us go up from here), 19 glory (show me your glory), 20 cleft (you cannot see my face), 21 back (you will see my back)
B = [0.0, 2.9, 5.5, 9.1, 11.3, 13.1, 15.4, 18.1, 20.9, 24.6, 27.2, 30.7, 32.3, 35.2, 38.6, 41.2, 44.8, 48.5, 52.4, 55.2, 58.0, 62.9]
SHOT_IDS = ['mount', 'land', 'stiff', 'mourn', 'weep', 'bare', 'pitch', 'watch', 'pillar', 'face', 'friend', 'pray', 'favor', 'yours', 'answer', 'rest', 'said', 'goup', 'glory', 'cleft', 'back']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.9, 'HAZE'), (2.9, 5.5, 'GOLD'), (5.5, 15.4, 'HAZE'), (15.4, 24.6, 'GOLD'), (24.6, 38.6, 'GOLDS'), (38.6, 44.8, 'MORN'), (44.8, 52.4, 'GOLDS'), (52.4, 55.2, 'GOLD'), (55.2, 62.9, 'MORN')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
# the places (the same numbers are computed in newobj83.js): the tent of meeting stands outside the camp (33:7), its door toward the camp; the cloud stands at its door (33:9); Moses stands before it (33:11)
CAMP = (4.0, 8.9); TM = (10.6, 6.4)
_dx, _dz = CAMP[0] - TM[0], CAMP[1] - TM[1]; _l = math.hypot(_dx, _dz); D = (_dx / _l, _dz / _l)
at = lambda k: (round(TM[0] + k * D[0], 3), round(TM[1] + k * D[1], 3))
TD, PIL, MS = at(.85), at(1.15), at(1.8)
LEDP = (5.5, .5)
