# Shared timing and place data for Episode 86 (Exodus 36): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep86_words.json; the same as the mix in /home/claude/score/briefs/mix_ep86.py),
# the shot boundaries B, the light runs and the places (the camp, the work table, the two heaps of gifts, the rack of the ten linen curtains, the frames of the dwelling). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 8.5, 'b1': 16.1, 'b2': 22.7, 'c1': 30.5, 'c2': 36.0, 'd1': 43.7, 'd2': 52.6, 'h1': 62.4, 'h2': 68.4, 'h3': 75.4, 'h4': 79.5, 'i': 85.4}
# shots: 1 dawn (Bezalel), 2 oholiab, 3 skilled (every skilled worker), 4 heart (whose heart moved him), 5 began (began the work the LORD had commanded), 6 gave (Moses gave them everything the Israelites had brought), 7 bringing (the people kept bringing more),
# 8 morning (morning after morning), 9 craftsmen (the craftsmen came to Moses), 10 said (and said), 11 more (the people are bringing much more than is needed), 12 message (Moses had a message sent through the camp), 13 herald (let no one, man or woman),
# 14 lower (bring any more for the sanctuary), 15 stopped (the people stopped giving), 16 enough (what they had was more than enough), 17 curtains (the workers made ten curtains), 18 cherubim (of fine linen with cherubim woven in),
# 19 goathair (and over them a tent of goat hair), 20 frames (they made frames of acacia wood), 21 bases (set on silver bases), 22 bars (with bars to hold them together), 23 gold (all overlaid with gold), 24 veil (the veil with cherubim, the screen), 25 columns (hung them on gold-covered columns, the camp at work)
B = [0.0, 1.3, 2.6, 4.4, 5.8, 8.3, 11.5, 13.8, 16.0, 18.4, 19.9, 22.7, 25.2, 28.0, 30.3, 32.2, 35.5, 37.7, 40.1, 43.0, 45.9, 47.9, 50.0, 52.5, 56.5, 62.9]
SHOT_IDS = ['dawn', 'oholiab', 'skilled', 'heart', 'began', 'gave', 'bringing', 'morning', 'craftsmen', 'said', 'more', 'message', 'herald', 'lower', 'stopped', 'enough', 'curtains', 'cherubim', 'goathair', 'frames', 'bases', 'bars', 'gold', 'veil', 'columns']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.6, 'DAWN'), (2.6, 16.0, 'MORN'), (16.0, 30.3, 'GOLD'), (30.3, 35.5, 'GOLDS'), (35.5, 43.0, 'MORN'), (43.0, 52.5, 'GOLD'), (52.5, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse; the camera is south of the camp
CAMP = (4.0, 8.9)
MC = (5.3, 8.22)                                   # Moses stands at the east end of the work table
WT = (4.0, 8.35); WTL = 1.9; WTW = .28; WTH = .17  # the work table (long axis east-west): x 3.05-4.95
WORKX = [3.25, 3.55, 3.85, 4.15, 4.45, 4.75]       # the six workers stand north of the table (z 8.08), facing the camera; 2 = Bezalel, 3 = Oholiab
WORKZ = 8.08
HW = (2.7, 8.5); HE = (6.05, 8.6)                  # the two heaps of gifts
LR = (3.2, 9.45); LRW = 1.3; LRH = .5              # the rack of the ten linen curtains (hung side by side): x 2.55-3.85
TS = (4.75, 9.75); TSW = .6; TSL = 1.4; TSH = .55  # the frames of the dwelling: a U open to the south; x 4.45-5.05, z 9.05-10.45
# the people of the camp: 5 children (0-4), 4 women (5-8), 8 men (9-16), 14 Hebrews (17-30); workers = 17, 19, 21, 23 (+ Bezalel and Oholiab), the herald = 25; the 26 others carry the gifts
WORKERS = [17, 19, 21, 23]; HERALD = 25
BEARERS = [i for i in range(31) if i not in WORKERS + [HERALD]]
assert len(BEARERS) == 26
import random
_r = random.Random(86); RANK = list(range(26)); _r.shuffle(RANK)
HERALD_PATH = [(5.0, 8.75), (5.75, 9.0), (6.1, 9.7), (5.5, 10.5), (4.2, 10.75), (3.0, 10.4), (2.25, 9.5), (2.5, 8.8), (3.3, 8.7)]   # the round of the herald through the camp (25.0-32.6)
