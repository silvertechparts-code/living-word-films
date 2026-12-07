# Shared timing and place data for Episode 87 (Exodus 37): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep87_words.json; the same as the mix in /home/claude/score/briefs/mix_ep87.py),
# the shot boundaries B, the light runs and the stations of the workshop (the anvil, the forge, the bench with the ark, the table, the lampstand, the altar of incense, the perfumer's stool). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {'a1': 0.5, 'a2': 9.0, 'b1': 15.9, 'b2': 23.4, 'c1': 30.2, 'c2': 38.3, 'd1': 46.2, 'd2': 54.5, 'h1': 62.4, 'h2': 67.4, 'h3': 72.9, 'h4': 78.1, 'i': 85.4}
# shots (28): 1 beat (the hook: a mallet beats a sheet of gold), 2 ark (the ark of acacia wood), 3 gold (covered with pure gold), 4 inside (inside and out), 5 molding (a molding of gold), 6 rings (four gold rings were cast), 7 poles (poles of acacia),
# 8 carry (covered in gold, made to carry it), 9 cover (a cover of pure gold), 10 cherubim (two cherubim of beaten gold), 11 samepiece (from the same piece), 12 face (faced each other), 13 wings (wings spread upward), 14 shield (shielding the cover), 15 faces (faces toward it),
# 16 table (the table of acacia and pure gold), 17 vessels (dishes, cups, pitchers), 18 bowls (bowls for drink offerings), 19 lampstand (one piece of beaten gold), 20 branches (six branches), 21 blossoms (almond blossoms), 22 lamps (seven lamps),
# 23 altar (the altar of incense of acacia), 24 altargold (covered in gold), 25 horns (horns, rings for poles), 26 perfumer (a perfumer prepared the holy anointing oil), 27 incense (the pure, fragrant incense), 28 finale (the finished ark in a pool of light)
B = [0.0, 1.4, 3.0, 4.9, 6.9, 8.8, 11.0, 13.0, 15.8, 18.2, 21.3, 23.2, 25.1, 26.9, 28.2, 30.1, 33.4, 35.8, 38.1, 41.4, 43.0, 44.6, 46.1, 48.8, 50.5, 54.4, 56.7, 60.0, 62.9]
SHOT_IDS = ['beat', 'ark', 'gold', 'inside', 'molding', 'rings', 'poles', 'carry', 'cover', 'cherubim', 'samepiece', 'face', 'wings', 'shield', 'faces', 'table', 'vessels', 'bowls', 'lampstand', 'branches', 'blossoms', 'lamps', 'altar', 'altargold', 'horns', 'perfumer', 'incense', 'finale']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 8.8, 'MORN'), (8.8, 23.2, 'GOLD'), (23.2, 38.1, 'GOLDS'), (38.1, 54.4, 'GOLD'), (54.4, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse; the camera is south of the camp
CAMP = (4.0, 8.9)
ST = {'ANV': (5.25, 8.3), 'FG': (2.75, 8.3), 'BEN': (4.0, 8.45), 'TBS': (3.0, 9.25), 'LPS': (4.0, 9.3), 'ALT': (5.05, 9.25), 'PRF': (4.1, 10.0)}
# the workers (all stand north of their piece, facing the camera): BEZ at the bench (the ark), W1 at the anvil, W2 at the forge, W3 at the table, W4 at the lampstand, W5 at the altar, PF the perfumer at the stool
WZ = .15                                            # a worker stands this far north of his station
# the ark: length (x), width (z), height; the bench; the cherubim stand at the two ends of the cover
AL, AW, AH, BH = .27, .16, .15, .09
# the times of the work (cinematic interpretation of the verbs of the chapter; word times from the forced alignment)
T = {'ark': 1.41, 'wood': 1.86, 'plate': 3.10, 'inside': 5.08, 'mold': 6.94, 'ring': 9.60, 'ring2': 11.0, 'pole': 11.49, 'polegold': 13.03, 'lift': 14.36, 'cover': 15.96, 'cher': 18.68, 'same': 21.49, 'face': 23.48, 'wing': 25.35, 'shield': 26.84, 'head': 28.2,
     'table': 30.26, 'tgold': 32.13, 'dish': 33.79, 'cup': 34.73, 'pitcher': 35.27, 'bowl': 36.03, 'lamp': 38.36, 'stem': 38.5, 'lgold': 40.22, 'branch': 41.82, 'almond': 43.19, 'lit': 44.68, 'altar': 46.3, 'agold': 48.81, 'horn': 50.93, 'arings': 52.65, 'apole': 53.17, 'perf': 54.62, 'oil': 55.8, 'inc': 57.46, 'smoke': 58.0, 'light': 60.0}
