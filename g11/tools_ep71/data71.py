# Shared timing data for Episode 71 (Exodus 21): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep71_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 5.65, 'b1': 11.05, 'b2': 20.1, 'c1': 27.4, 'c2': 33.35, 'd1': 44.75, 'd2': 57.55, 'h1': 63.3, 'h2': 67.8, 'h3': 74.6, 'h4': 80.4, 'i': 85.3}
# shots: 1 hall, 2 work, 3 free, 4 daughter, 5 denied, 6 leave, 7 kill, 8 refuge, 9 hurt, 10 pay, 11 rod, 12 avenge, 13 day, 14 property, 15 miscarry, 16 husband, 17 scale, 18 eye, 19 out
B = [0.0, 4.6, 8.0, 10.9, 14.0, 18.2, 20.05, 22.5, 27.2, 29.4, 33.2, 36.2, 38.2, 42.3, 44.7, 48.2, 52.8, 56.7, 60.4, 62.9]
SHOT_IDS = ['hall', 'work', 'free', 'daughter', 'denied', 'leave', 'kill', 'refuge', 'hurt', 'pay', 'rod', 'avenge', 'day', 'property', 'miscarry', 'husband', 'scale', 'eye', 'out']
assert len(SHOT_IDS) == len(B) - 1
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 4.6, 'MORN'), (4.6, 29.4, 'GOLD'), (29.4, 33.2, 'HAZE'), (33.2, 44.7, 'COLD'), (44.7, 56.7, 'GOLDS'), (56.7, 60.4, 'COLD'), (60.4, 62.9, 'SUNSET')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
