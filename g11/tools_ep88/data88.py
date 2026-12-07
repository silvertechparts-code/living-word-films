# Shared timing and place data for Episode 88 (Exodus 38): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep88_words.json; the same as the mix in /home/claude/score/briefs/mix_ep88.py),
# the shot boundaries B, the light runs and the stations of the workyard in the camp (the altar of burnt offering with Bezalel, the anvil and the forge, the tent of meeting with the women and the basin, the court of linen hangings,
# the table of the accounts and of the census, Oholiab's bench, the heaps of the gifts). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 9.6, 'b1': 17.6, 'b2': 25.6, 'c1': 32.6, 'c2': 44.0, 'd1': 47.2, 'd2': 53.3, 'h1': 62.5, 'h2': 68.0, 'h3': 72.6, 'h4': 79.8, 'i': 85.4}
# shots (29): 1 beat (the hook: a mallet beats a sheet of bronze), 2 altar (the altar for burnt offerings), 3 wood (of acacia wood), 4 bronze (covered in bronze), 5 horns (a horn at each of its four corners),
# 6 basin (the bronze basin and its stand), 7 mirrors (made from the mirrors), 8 women (of the women who served at the entrance), 9 meeting (of the tent of meeting; around the tent), 10 court (a courtyard), 11 linen (of fine linen hangings),
# 12 columns (on columns with bronze bases), 13 hooks (and silver hooks), 14 accounts (the accounts of the tent), 15 command (at Moses' command), 16 ithamar (under Ithamar, son of Aaron the priest), 17 bezalel (Bezalel, of the tribe of Judah),
# 18 commanded (made all that the LORD had commanded Moses), 19 oholiab (Oholiab, of Dan), 20 engraver (as engraver), 21 embroiderer (and embroiderer), 22 gold (the gold from the people's offerings), 23 silver (the silver came from the census),
# 24 shekel (a half-shekel from each man), 25 twenty (of twenty or older), 26 bronzegift (the bronze was given too), 27 altar2 (and it all went into the altar), 28 pegs (the pegs and the bases of the court), 29 finale (the finished altar in a pool of light)
B = [0.0, 1.4, 3.0, 4.5, 6.0, 8.9, 11.9, 13.9, 16.2, 18.5, 20.05, 21.55, 23.7, 25.55, 27.25, 28.95, 32.3, 34.8, 38.0, 40.3, 42.15, 43.9, 46.9, 49.3, 51.15, 53.2, 55.2, 57.1, 60.0, 62.9]
SHOT_IDS = ['beat', 'altar', 'wood', 'bronze', 'horns', 'basin', 'mirrors', 'women', 'meeting', 'court', 'linen', 'columns', 'hooks', 'accounts', 'command', 'ithamar', 'bezalel', 'commanded', 'oholiab', 'engraver', 'embroiderer', 'gold',
            'silver', 'shekel', 'twenty', 'bronzegift', 'altar2', 'pegs', 'finale']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 8.9, 'MORN'), (8.9, 25.55, 'GOLD'), (25.55, 38.0, 'GOLDS'), (38.0, 53.2, 'GOLD'), (53.2, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse; the camera is south of the camp
CAMP = (4.0, 8.9)
ST = {'ANV': (5.25, 8.3), 'ALT': (4.0, 8.6), 'TNT': (2.4, 9.0), 'BAS': (3.25, 9.5), 'OHB': (4.75, 9.05), 'CRT': (5.25, 9.6), 'ACC': (4.4, 10.0), 'HG': (3.1, 10.35), 'HBZ': (3.4, 8.6)}
WZ = .15                                            # a worker stands this far north of his station
# the altar of burnt offering: width, depth, height (a model, as in the other episodes); the court: half width, half depth, column height, hanging height
AW, AHT = .26, .15
CHX, CHZ, CCH, CHH = .26, .15, .2, .15
# the times of the work (cinematic interpretation of the verbs of the chapter; word times from the forced alignment)
T = {'wall': 1.62, 'ledge': 3.1, 'plate': 4.49, 'rim': 5.3, 'horn': 6.31, 'hornall': 7.91, 'bowl': 10.0, 'stand': 11.07, 'mirror': 12.68, 'release': 13.0, 'meeting': 16.19,
     'col': 18.77, 'hang': 20.34, 'cols': 21.64, 'base': 22.45, 'band': 23.8, 'hook': 24.2, 'scroll': 25.7, 'command': 27.86, 'ith': 29.17, 'bez': 32.6, 'oho': 38.26, 'eng': 41.33, 'emb': 42.23,
     'gold': 44.08, 'silver': 47.27, 'coin': 49.6, 'bronze': 53.37, 'melt': 55.3, 'altar': 56.27, 'peg': 57.24, 'bases': 58.09, 'light': 60.0}
