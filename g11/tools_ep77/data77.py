# Shared timing data for Episode 77 (Exodus 27): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep77_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 9.7, 'b1': 17.0, 'b2': 22.4, 'c1': 27.6, 'c2': 36.6, 'd1': 44.9, 'd2': 52.9, 'h1': 63.3, 'h2': 69.0, 'h3': 73.4, 'h4': 81.4, 'i': 85.3}
# shots: 1 mount, 2 altar, 3 horns, 4 pots, 5 basins, 6 grating, 7 poles, 8 hollow, 9 mountain, 10 court, 11 hangings, 12 bases, 13 gate, 14 curtain, 15 pegs, 16 bring, 17 olives, 18 lamp, 19 aaron, 20 night
B = [0.0, 2.3, 5.7, 9.5, 12.15, 16.5, 18.25, 22.2, 24.2, 27.2, 29.5, 32.3, 36.4, 38.3, 41.2, 44.8, 46.3, 48.6, 52.6, 56.1, 62.9]
SHOT_IDS = ['mount', 'altar', 'horns', 'pots', 'basins', 'grating', 'poles', 'hollow', 'mountain', 'court', 'hangings', 'bases', 'gate', 'curtain', 'pegs', 'bring', 'olives', 'lamp', 'aaron', 'night']
assert len(SHOT_IDS) == len(B) - 1
# the shots seen from inside the tent: the roof is lifted away (cinematic cutaway)
INTER = ['lamp', 'aaron']
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 2.3, 'DAWN'), (2.3, 27.2, 'MORN'), (27.2, 44.8, 'GOLD'), (44.8, 52.6, 'GOLDS'), (52.6, 56.1, 'DUSK'), (56.1, 62.9, 'NIGHT')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
