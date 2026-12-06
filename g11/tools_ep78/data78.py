# Shared timing data for Episode 78 (Exodus 28): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep78_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 8.92, 'b1': 16.5, 'b2': 23.75, 'c1': 30.52, 'c2': 38.3, 'd1': 46.41, 'd2': 51.59, 'h1': 63.2, 'h2': 67.9, 'h3': 73.7, 'h4': 80.6, 'i': 85.3}
# shots: 1 mount, 2 bring, 3 line, 4 workshop, 5 yarns, 6 ephod, 7 onyx, 8 breast, 9 gems, 10 enters, 11 heart, 12 hem, 13 bells, 14 turban, 15 plate, 16 sons, 17 glory, 18 anoint, 19 night
B = [0.0, 2.3, 6.0, 8.9, 12.0, 16.5, 19.5, 23.75, 27.0, 30.4, 33.0, 38.3, 42.4, 46.4, 49.5, 51.5, 54.6, 56.7, 59.8, 62.9]
SHOT_IDS = ['mount', 'bring', 'line', 'workshop', 'yarns', 'ephod', 'onyx', 'breast', 'gems', 'enters', 'heart', 'hem', 'bells', 'turban', 'plate', 'sons', 'glory', 'anoint', 'night']
assert len(SHOT_IDS) == len(B) - 1
# the shots seen from inside the tent: the roof is lifted away (cinematic cutaway)
INTER = ['enters', 'heart', 'hem', 'bells']
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 2.3, 'DAWN'), (2.3, 23.75, 'MORN'), (23.75, 46.4, 'GOLD'), (46.4, 56.7, 'GOLDS'), (56.7, 59.8, 'DUSK'), (59.8, 62.9, 'NIGHT')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
