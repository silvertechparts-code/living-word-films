# Shared timing and place data for Episode 112 (Leviticus 22): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep112_words.json), the shot boundaries B, the light runs and the places of the story
# (the camp at the foot of the mountain with the dwelling and the cloud resting on it; the court south of the dwelling with the laver and the altar where the priests serve; the home of a priest's family east of the altar;
# the low rope on the south edge of the court where the families wait with their gifts).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 9.9, "b1": 19.2, "b2": 29.2, "c1": 36.6, "c2": 44.3, "d1": 49.6, "d2": 54.4, "h1": 62.0, "h2": 68.0, "h3": 73.4, "h4": 80.6, "i": 85.2}
_W = json.load(open('/home/claude/vo/align/ep112_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (24), Leviticus 22: see SHOT_IDS
B = [0.0, 2.2, 3.7, 6.1, 9.8, 11.8, 13.3, 14.6, 16.2, 19.0, 21.3, 24.4, 26.4, 28.9, 31.9, 36.4, 39.3, 41.3, 44.1, 46.9, 49.4, 51.0, 54.2, 58.6, 62.9]
SHOT_IDS = ['camp', 'moses', 'offer', 'name', 'unclean', 'food', 'bathe', 'sunset', 'eat', 'outsider', 'daughter', 'welcome', 'again', 'lamb', 'blemish', 'newborn', 'seven', 'eighth', 'ox', 'sheep', 'keep', 'holy', 'makes', 'end']
assert len(SHOT_IDS) == len(B) - 1
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
RUNS = [(0.0, 9.8, 'GOLD'), (9.8, 13.3, 'MORN'), (13.3, 19.0, 'SUNSET'), (19.0, 28.9, 'GOLDS'), (28.9, 49.4, 'MORN'), (49.4, 58.6, 'GOLD'), (58.6, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
HA = (5.3, 11.0); KA = 1.55      # centre and scale of the home of the priest's family (a lean-to awning on four poles, open toward the south, as in Episodes 108-110)
HBN = (1.5, 11.0); KB = 1.2      # centre and scale of the home of the neighbours
AD = (4.0, 9.32)                 # the threshold of the dwelling where Aaron stands
ROPE = (2.0, 6.2, 12.35)         # the low rope on the south edge of the court: x0, x1, z
HIDDEN_TENTS = [1, 2, 3, 4]      # ring tents that are not drawn (the court south of the dwelling is free)
PEN = (1.7, 11.1)
