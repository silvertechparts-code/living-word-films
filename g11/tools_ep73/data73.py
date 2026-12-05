# Shared timing data for Episode 73 (Exodus 23): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep73_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 8.2, 'b1': 14.6, 'b2': 23.9, 'c1': 31.5, 'c2': 40.0, 'd1': 48.2, 'd2': 55.8, 'h1': 63.3, 'h2': 70.2, 'h3': 74.4, 'h4': 80.6, 'i': 85.3}
# shots: 1 hall, 2 report, 3 crowd, 4 court, 5 bribe, 6 stray, 7 return, 8 fallen, 9 stranger, 10 egypt, 11 harvest, 12 fallow, 13 gleaning, 14 work, 15 rest, 16 pilgrims, 17 feasts, 18 angel, 19 follow
B = [0.0, 1.9, 3.8, 7.6, 10.9, 14.0, 17.4, 19.3, 23.6, 27.0, 31.2, 33.9, 36.5, 39.8, 42.4, 46.3, 50.9, 55.4, 59.8, 62.9]
SHOT_IDS = ['hall', 'report', 'crowd', 'court', 'bribe', 'stray', 'return', 'fallen', 'stranger', 'egypt', 'harvest', 'fallow', 'gleaning', 'work', 'rest', 'pilgrims', 'feasts', 'angel', 'follow']
assert len(SHOT_IDS) == len(B) - 1
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 7.6, 'MORN'), (7.6, 23.6, 'GOLD'), (23.6, 31.2, 'HAZE'), (31.2, 39.8, 'GOLDS'), (39.8, 46.3, 'GOLD'), (46.3, 55.4, 'GOLDS'), (55.4, 62.9, 'SUNSET')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
