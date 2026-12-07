# Shared timing data for Episode 82 (Exodus 32): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep82_words.json; the same as the mix in /home/claude/score/briefs/mix_ep82.py),
# the shot boundaries B, the light runs. One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.5, 'a2': 7.4, 'b1': 15.35, 'b2': 22.05, 'c1': 30.8, 'c2': 37.9, 'd1': 44.6, 'd2': 51.4, 'h1': 62.4, 'h2': 67.0, 'h3': 71.5, 'h4': 78.0, 'i': 85.4}
# shots: 1 mount (Moses is long on the mountain), 2 people (they gather to Aaron), 3 gold (the earrings), 4 calf, 5 cry (these are your gods), 6 revel, 7 lord (they have acted corruptly), 8 anger (let me alone),
# 9 plead (remember Abraham, Isaac, Israel), 10 mind (the LORD changed his mind), 11 descend (Moses comes down with the tablets), 12 sees (the calf and the dancing), 13 throw (he threw them down and broke them),
# 14 burn, 15 powder, 16 call (whoever is for the LORD), 17 levites (they gathered to him), 18 dusk (about three thousand died that day: no killing is shown), 19 up (Moses goes back up), 20 pleads (forgive them),
# 21 angel (my angel will go before you), 22 ahead
B = [0.0, 2.9, 7.3, 9.3, 10.35, 13.15, 15.3, 18.0, 21.95, 26.45, 30.7, 32.95, 35.4, 37.75, 39.05, 40.5, 44.45, 46.55, 50.55, 52.9, 55.55, 58.7, 62.9]
SHOT_IDS = ['mount', 'people', 'gold', 'calf', 'cry', 'revel', 'lord', 'anger', 'plead', 'mind', 'descend', 'sees', 'throw', 'burn', 'powder', 'call', 'levites', 'dusk', 'up', 'pleads', 'angel', 'ahead']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.9, 'HAZE'), (2.9, 13.15, 'GOLD'), (13.15, 15.3, 'GOLDS'), (15.3, 26.45, 'FIRE'), (26.45, 30.7, 'GOLDS'), (30.7, 37.75, 'GOLD'), (37.75, 44.45, 'GOLDS'), (44.45, 50.55, 'DUSK'), (50.55, 55.55, 'DAWN'), (55.55, 62.9, 'MORN')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
