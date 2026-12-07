# Shared timing and place data for Episode 85 (Exodus 35): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep85_words.json; the same as the mix in /home/claude/score/briefs/mix_ep85.py),
# the shot boundaries B, the light runs and the places (the camp, the spread cloth of the offering, the ring of the people). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 8.2, 'b1': 14.4, 'b2': 20.1, 'c1': 27.5, 'c2': 33.1, 'd1': 41.0, 'd2': 51.3, 'h1': 62.4, 'h2': 67.6, 'h3': 72.6, 'h4': 81.0, 'i': 85.4}
# shots: 1 gather (Moses gathered the whole community), 2 whole (the whole Israelite community), 3 commanded (the things the LORD has commanded), 4 six (six days you shall work), 5 seventh (the seventh is a holy day), 6 rest (a sabbath of complete rest),
# 7 contrib (take up a contribution for the LORD), 8 heart (everyone whose heart prompts them), 9 metals (gold, silver, bronze), 10 fabrics (yarns, linen, goat hair, skins), 11 wood (acacia wood), 12 spices (oil, spices, gems),
# 13 skilled (every skilled person among you come), 14 make (and make what the LORD has commanded), 15 left (the people left Moses), 16 moved (everyone whose heart and spirit moved them), 17 brought (came and brought a contribution),
# 18 brooches (men and women brought brooches, earrings), 19 gold (rings, necklaces of gold), 20 spin (skilled women spun yarn and linen by hand), 21 goathair (and spun goat hair), 22 singled (the LORD had singled out Bezalel and Oholiab),
# 23 skill (filled them with skill), 24 teach (the gift to teach), 25 finale (the camp at work)
B = [0.0, 2.1, 4.4, 8.0, 9.6, 11.7, 14.2, 16.7, 19.8, 21.7, 23.8, 25.0, 27.2, 30.2, 33.0, 35.0, 37.8, 41.0, 43.5, 45.7, 48.0, 50.8, 55.9, 58.0, 60.4, 62.9]
SHOT_IDS = ['gather', 'whole', 'commanded', 'six', 'seventh', 'rest', 'contrib', 'heart', 'metals', 'fabrics', 'wood', 'spices', 'skilled', 'make', 'left', 'moved', 'brought', 'brooches', 'gold', 'spin', 'goathair', 'singled', 'skill', 'teach', 'finale']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.1, 'DAWN'), (2.1, 8.0, 'MORN'), (8.0, 9.6, 'GOLD'), (9.6, 14.2, 'GOLDS'), (14.2, 27.2, 'MORN'), (27.2, 33.0, 'GOLD'), (33.0, 35.0, 'HAZE'), (35.0, 41.0, 'MORN'), (41.0, 50.8, 'GOLD'), (50.8, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places: the camp (4.0, 8.9) with its ten tents; Moses stands at MC on the north side, the spread cloth of the offering (the mat) lies before him at OC, the people stand in two arcs round it (south half)
CAMP = (4.0, 8.9); OC = (4.0, 8.75); MC = (4.0, 7.85)
def ring(n, rx, rz, th0, th1):
    return [(round(OC[0] + rx * math.cos(math.radians(th0 + (th1 - th0) * i / (n - 1))), 3), round(OC[1] + rz * math.sin(math.radians(th0 + (th1 - th0) * i / (n - 1))), 3)) for i in range(n)]
INNER = ring(15, 1.5, .9, 14, 166); OUTER = ring(16, 1.9, 1.2, 16, 164)
# the crowd of the camp: 5 children (0-4), 4 women (5-8), 8 men (9-16), 14 Hebrews (17-30); the arcs are filled with the children and the women in front
ORDER_IN = [0, 9, 5, 1, 17, 10, 2, 6, 18, 3, 11, 7, 4, 19, 12]
ORDER_OUT = [20, 13, 21, 14, 22, 8, 23, 15, 24, 25, 16, 26, 27, 28, 29, 30]
assert sorted(ORDER_IN + ORDER_OUT) == list(range(31))
SLOT = [None] * 31
for p, ci in zip(INNER, ORDER_IN): SLOT[ci] = p
for p, ci in zip(OUTER, ORDER_OUT): SLOT[ci] = p
# those who step forward when "every skilled person" is called (27.5-30.0): the three women of the front and one man
SKILLED = [5, 6, 7, 18]
# the order in which the people bring their offerings (arrival times 37.9 + .095 x rank)
import random
_r = random.Random(85); RANK = list(range(31)); _r.shuffle(RANK)
# the spinning women (45.7-50.8) and Bezalel and Oholiab
SPN = [(5.05, 7.75), (5.35, 7.95), (5.6, 7.7), (5.05, 8.2)]
# the offerings on the cloth (name, appears at, dx, dz): in the order of the words (20.10 gold ... 26.24 gems); jewellery on the front half (41.89 brooches ... 45.09 gold)
ITEMS = [('gold', 20.10, -1.0, -.14), ('silver', 20.60, -.8, -.14), ('bronze', 21.18, -.6, -.14), ('yarns', 21.81, -.4, -.14), ('linen', 22.33, -.2, -.14), ('goathair', 22.75, 0.0, -.14), ('skins', 23.31, .2, -.14),
         ('wood', 23.95, .42, -.14), ('oil', 25.02, .66, -.14), ('spices', 25.41, .86, -.14), ('gems', 26.24, 1.04, -.14),
         ('brooches', 41.89, -.7, .16), ('earrings', 42.93, -.35, .16), ('rings', 43.76, 0.0, .16), ('necklaces', 44.44, .35, .16), ('goldj', 45.09, .7, .16)]
