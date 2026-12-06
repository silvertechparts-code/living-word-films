# Shared timing data for Episode 79 (Exodus 29): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep79_words.json),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 8.55, 'b1': 15.4, 'b2': 23.9, 'c1': 29.75, 'c2': 38.2, 'd1': 45.15, 'd2': 52.3, 'h1': 63.2, 'h2': 68.9, 'h3': 72.9, 'h4': 80.5, 'i': 85.3}
# shots: 1 mount, 2 come, 3 wash, 4 dress, 5 oil, 6 tunics, 7 caps, 8 statute, 9 seven, 10 consecrated, 11 lambs, 12 morning, 13 twilight, 14 flour, 15 wine, 16 meet, 17 glory, 18 dwell, 19 out, 20 among
B = [0.0, 2.3, 5.0, 8.5, 11.2, 14.2, 17.05, 19.3, 23.4, 26.3, 29.2, 33.9, 35.5, 38.0, 41.9, 44.9, 48.5, 52.0, 55.5, 58.5, 62.9]
SHOT_IDS = ['mount', 'come', 'wash', 'dress', 'oil', 'tunics', 'caps', 'statute', 'seven', 'consecrated', 'lambs', 'morning', 'twilight', 'flour', 'wine', 'meet', 'glory', 'dwell', 'out', 'among']
assert len(SHOT_IDS) == len(B) - 1
# no shot of this episode is seen from inside the tent
INTER = []
# the light of the sky: one preset per run, the changes fall on the cuts (morning for the consecration and the first lamb, dusk from the twilight lamb on, night for the end)
RUNS = [(0.0, 2.3, 'DAWN'), (2.3, 33.9, 'MORN'), (33.9, 35.5, 'DAWN'), (35.5, 55.5, 'DUSK'), (55.5, 62.9, 'NIGHT')]
for r0, r1 in zip(RUNS, RUNS[1:]): assert abs(r0[1] - r1[0]) < 1e-9
assert all(any(abs(r[0] - b) < 1e-9 for b in B) for r in RUNS)
