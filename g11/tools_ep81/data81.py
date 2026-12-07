# Shared timing data for Episode 81 (Exodus 31): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep81_words.json; the same as the mix in /home/claude/score/briefs/mix_ep81.py),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.5, 'a2': 8.3, 'b1': 15.6, 'b2': 22.0, 'c1': 29.6, 'c2': 37.8, 'd1': 45.2, 'd2': 51.4, 'h1': 62.4, 'h2': 67.0, 'h3': 71.5, 'h4': 79.0, 'i': 85.4}
# shots: 1 mount, 2 singled (Bezalel), 3 filled, 4 craft, 5 metals, 6 stones, 7 wood, 8 pair (Oholiab), 9 others, 10 tent, 11 inside, 12 garments, 13 sabbath, 14 sign, 15 six, 16 seventh, 17 sinai, 18 tablets, 19 night
B = [0.0, 2.3, 8.2, 11.3, 15.4, 18.4, 19.9, 21.9, 25.5, 29.4, 31.35, 34.0, 37.7, 40.3, 44.9, 48.3, 51.3, 54.3, 58.7, 62.9]
SHOT_IDS = ['mount', 'singled', 'filled', 'craft', 'metals', 'stones', 'wood', 'pair', 'others', 'tent', 'inside', 'garments', 'sabbath', 'sign', 'six', 'seventh', 'sinai', 'tablets', 'night']
assert len(SHOT_IDS) == len(B) - 1
# the shots seen from above with the roof lifted away (cutaway: the inside of the tent)
INTER = ['inside']
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.3, 'DAWN'), (2.3, 11.3, 'MORN'), (11.3, 29.4, 'GOLD'), (29.4, 37.7, 'GOLDS'), (37.7, 44.9, 'DUSK'), (44.9, 51.3, 'NIGHT'), (51.3, 58.7, 'HAZE'), (58.7, 62.9, 'NIGHT')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
