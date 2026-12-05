# Shared timing data for Episode 74 (Exodus 24): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep74_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 10.1, 'b1': 16.6, 'b2': 23.5, 'c1': 29.2, 'c2': 36.2, 'd1': 45.4, 'd2': 53.8, 'h1': 63.3, 'h2': 70.4, 'h3': 74.6, 'h4': 80.8, 'i': 85.3}
# shots: 1 mount, 2 summons, 3 distance, 4 alone, 5 tell, 6 answer, 7 write, 8 altar, 9 book, 10 hear, 11 blood, 12 covenant, 13 ascend, 14 sapphire, 15 meal, 16 called, 17 climb, 18 left, 19 cloud, 20 forty
B = [0.0, 2.0, 5.6, 7.4, 10.0, 13.4, 16.4, 18.3, 23.3, 25.6, 29.0, 31.4, 35.4, 40.4, 43.0, 45.2, 48.6, 50.4, 53.6, 58.0, 62.9]
SHOT_IDS = ['mount', 'summons', 'distance', 'alone', 'tell', 'answer', 'write', 'altar', 'book', 'hear', 'blood', 'covenant', 'ascend', 'sapphire', 'meal', 'called', 'climb', 'left', 'cloud', 'forty']
assert len(SHOT_IDS) == len(B) - 1
# the light of the sky: one preset per run, the changes fall on the cuts
RUNS = [(0.0, 5.6, 'DAWN'), (5.6, 16.4, 'MORN'), (16.4, 18.3, 'DAWN'), (18.3, 35.4, 'GOLD'), (35.4, 45.2, 'GOLDS'), (45.2, 53.6, 'HAZE'), (53.6, 58.0, 'FIRE'), (58.0, 62.9, 'DUSK')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
