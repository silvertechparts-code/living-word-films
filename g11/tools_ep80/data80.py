# Shared timing data for Episode 80 (Exodus 30): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep80_words.json; the same as the mix in /home/claude/score/briefs/mix_ep80.py),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.5, 'a2': 9.3, 'b1': 17.4, 'b2': 23.3, 'c1': 31.3, 'c2': 37.9, 'd1': 45.0, 'd2': 53.6, 'h1': 62.4, 'h2': 67.6, 'h3': 71.2, 'h4': 78.0, 'i': 85.4}
# shots: 1 mount, 2 altar, 3 incense, 4 count, 5 coin, 6 ransom, 7 rich, 8 service, 9 basin, 10 wash, 11 oil, 12 spices, 13 tent, 14 ark, 15 priests, 16 recipe, 17 four, 18 grind, 19 covenant, 20 night
B = [0.0, 2.3, 5.5, 9.1, 12.0, 15.1, 17.3, 20.3, 23.2, 26.5, 31.2, 33.8, 37.8, 39.5, 41.2, 44.9, 48.0, 51.8, 55.7, 58.5, 62.9]
SHOT_IDS = ['mount', 'altar', 'incense', 'count', 'coin', 'ransom', 'rich', 'service', 'basin', 'wash', 'oil', 'spices', 'tent', 'ark', 'priests', 'recipe', 'four', 'grind', 'covenant', 'night']
assert len(SHOT_IDS) == len(B) - 1
# the shots seen from above with the roof lifted away (cutaway: the inside of the tent)
INTER = ['altar', 'incense', 'ark', 'covenant']
# the light of the sky: one preset per run; the changes fall on the cuts, except in the incense shot where the light turns from morning to evening on the words "morning" and "evening" (a ramp between two runs)
RUNS = [(0.0, 2.3, 'DAWN'), (2.3, 7.6, 'MORN'), (8.5, 9.1, 'DUSK'), (9.1, 23.2, 'GOLD'), (23.2, 31.2, 'MORN'), (31.2, 44.9, 'GOLDS'), (44.9, 55.7, 'HAZE'), (55.7, 58.5, 'DUSK'), (58.5, 62.9, 'NIGHT')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
