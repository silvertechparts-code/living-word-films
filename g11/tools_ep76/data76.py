# Shared timing data for Episode 76 (Exodus 26): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep76_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 10.4, 'b1': 18.0, 'b2': 26.0, 'c1': 31.4, 'c2': 39.8, 'd1': 45.5, 'd2': 54.3, 'h1': 63.3, 'h2': 68.3, 'h3': 75.3, 'h4': 81.0, 'i': 85.3}
# shots: 1 mount, 2 linen, 3 yarn, 4 woven, 5 goat, 6 skins, 7 frames, 8 gold, 9 bases, 10 bars, 11 setup, 12 mountain, 13 veil, 14 columns, 15 divide, 16 ark, 17 table, 18 lampstand, 19 screen, 20 entrance
B = [0.0, 2.9, 5.0, 7.9, 10.2, 15.0, 17.7, 20.0, 21.5, 23.4, 25.6, 29.3, 31.3, 35.0, 39.3, 45.2, 48.7, 51.7, 54.1, 58.9, 62.9]
SHOT_IDS = ['mount', 'linen', 'yarn', 'woven', 'goat', 'skins', 'frames', 'gold', 'bases', 'bars', 'setup', 'mountain', 'veil', 'columns', 'divide', 'ark', 'table', 'lampstand', 'screen', 'entrance']
assert len(SHOT_IDS) == len(B) - 1
# the shots seen from inside the tent: the roof is lifted away (cinematic cutaway)
INTER = ['veil', 'columns', 'divide', 'ark', 'table', 'lampstand']
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 2.9, 'DAWN'), (2.9, 25.6, 'MORN'), (25.6, 45.2, 'GOLD'), (45.2, 58.9, 'GOLDS'), (58.9, 62.9, 'DUSK')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
