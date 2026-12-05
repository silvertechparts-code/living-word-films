# Shared timing data for Episode 75 (Exodus 25): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep75_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 8.2, 'b1': 16.6, 'b2': 22.6, 'c1': 32.2, 'c2': 39.6, 'd1': 45.6, 'd2': 52.4, 'h1': 63.3, 'h2': 70.2, 'h3': 74.4, 'h4': 81.0, 'i': 85.3}
# shots: 1 mount, 2 speak, 3 hearts, 4 metals, 5 cloths, 6 stones, 7 sanct, 8 dwell, 9 ark, 10 gold, 11 covenant, 12 cover, 13 cherubim, 14 meet, 15 voice, 16 table, 17 bread, 18 lampstand, 19 lamps, 20 pattern
B = [0.0, 2.2, 4.4, 8.0, 10.8, 14.0, 16.3, 19.2, 22.4, 24.8, 28.8, 32.0, 34.0, 38.4, 42.0, 45.4, 48.6, 52.2, 55.6, 58.2, 62.9]
SHOT_IDS = ['mount', 'speak', 'hearts', 'metals', 'cloths', 'stones', 'sanct', 'dwell', 'ark', 'gold', 'covenant', 'cover', 'cherubim', 'meet', 'voice', 'table', 'bread', 'lampstand', 'lamps', 'pattern']
assert len(SHOT_IDS) == len(B) - 1
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 2.2, 'DAWN'), (2.2, 16.3, 'MORN'), (16.3, 34.0, 'GOLD'), (34.0, 52.2, 'GOLDS'), (52.2, 62.9, 'DUSK')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
