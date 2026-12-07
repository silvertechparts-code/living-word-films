# Shared timing and place data for Episode 84 (Exodus 34): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep84_words.json; the same as the mix in /home/claude/score/briefs/mix_ep84.py),
# the shot boundaries B, the light runs and the places (the quarry at the foot of the mountain, the ledge, the camp). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 8.1, 'b1': 13.9, 'b2': 23.0, 'c1': 29.8, 'c2': 38.4, 'd1': 45.6, 'd2': 53.1, 'h1': 62.4, 'h2': 67.4, 'h3': 73.0, 'h4': 78.0, 'i': 85.4}
# shots: 1 mount (the LORD told Moses), 2 hew (cut two stone tablets like the first ones), 3 climb (come up Mount Sinai alone), 4 cloud (the LORD came down in a cloud), 5 stood (stood with Moses; passed before him),
# 6 proclaim (he proclaimed: the LORD, the LORD), 7 gracious (a God gracious and merciful), 8 love (slow to anger, abounding in love and fidelity), 9 forgive (he forgives wickedness, rebellion and sin), 10 justice (yet does not declare the guilty guiltless),
# 11 bowed (Moses bowed to the ground), 12 prayer (go with us, though this is a stiff-necked people), 13 takeus (forgive us, and take us as yours), 14 said (the LORD said: I will make a covenant), 15 wonders (wonders such as have never been done),
# 16 stayed (Moses stayed there), 17 days (forty days), 18 nights (and forty nights), 19 words (the words of the covenant were written on the tablets), 20 down (when he came down), 21 radiant (his face was radiant, though he did not know it), 22 afraid (the people were afraid to come near)
B = [0.0, 2.1, 4.9, 8.0, 10.2, 13.8, 16.8, 18.3, 23.0, 25.9, 29.7, 31.6, 34.9, 38.3, 41.0, 45.5, 46.6, 47.6, 48.9, 53.0, 54.3, 57.1, 62.9]
SHOT_IDS = ['mount', 'hew', 'climb', 'cloud', 'stood', 'proclaim', 'gracious', 'love', 'forgive', 'justice', 'bowed', 'prayer', 'takeus', 'said', 'wonders', 'stayed', 'days', 'nights', 'words', 'down', 'radiant', 'afraid']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.1, 'DAWN'), (2.1, 4.9, 'MORN'), (4.9, 8.0, 'GOLD'), (8.0, 13.8, 'HAZE'), (13.8, 23.0, 'GOLD'), (23.0, 25.9, 'GOLDS'), (25.9, 29.7, 'HAZE'), (29.7, 38.3, 'GOLDS'), (38.3, 41.0, 'MORN'), (41.0, 45.5, 'GOLD'),
        (45.5, 46.6, 'MORN'), (46.6, 47.6, 'DUSK'), (47.6, 53.0, 'NIGHT'), (53.0, 57.1, 'MORN'), (57.1, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places: the quarry at the foot of the mountain (34:1, the tablets are cut), the ledge where Moses stands with the LORD (34:2-5), the camp below (34:30)
CAMP = (4.0, 8.9); LEDP = (5.5, .5); QRY = (4.9, 4.7)
