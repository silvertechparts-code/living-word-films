# Shared timing data for Episode 72 (Exodus 22): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep72_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 8.0, 'b1': 16.6, 'b2': 24.0, 'c1': 33.0, 'c2': 41.4, 'd1': 47.1, 'd2': 55.1, 'h1': 63.3, 'h2': 69.6, 'h3': 73.5, 'h4': 81.6, 'i': 85.3}
# shots: 1 hall, 2 thief, 3 graze, 4 fire, 5 good, 6 care, 7 swear, 8 turn, 9 stranger, 10 egypt, 11 widow, 12 cry, 13 listen, 14 lend, 15 pledge, 16 sunset, 17 sleep, 18 cry2, 19 equal
B = [0.0, 4.4, 7.6, 10.9, 13.0, 15.8, 19.0, 23.4, 26.9, 29.0, 32.4, 35.6, 38.0, 40.9, 45.3, 48.9, 50.8, 54.9, 58.0, 62.9]
SHOT_IDS = ['hall', 'thief', 'graze', 'fire', 'good', 'care', 'swear', 'turn', 'stranger', 'egypt', 'widow', 'cry', 'listen', 'lend', 'pledge', 'sunset', 'sleep', 'cry2', 'equal']
assert len(SHOT_IDS) == len(B) - 1
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 4.4, 'MORN'), (4.4, 10.9, 'GOLD'), (10.9, 15.8, 'HAZE'), (15.8, 32.4, 'GOLD'), (32.4, 48.9, 'GOLDS'), (48.9, 62.9, 'SUNSET')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
