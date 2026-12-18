# Shared timing and place data for Episode 99 (Leviticus 9): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep99_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; Moses and Aaron at the altar, Aaron's three sons south-west of them, the elders east of the altar,
# the calf and the ram west, the three animals of the people south-west, the community in three rows to the south).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 6.5, "b1": 15.0, "b2": 21.3, "c1": 30.0, "c2": 36.4, "d1": 46.5, "d2": 56.6, "h1": 62.5, "h2": 69.6, "h3": 74.2, "h4": 81.4, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep99_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    """absolute start (or end) of the n-th spoken word of a line"""
    w = words(line)[n]; return w[2] if end else w[1]
# shots (40): 1 hook (the altar in the first light), 2 called (on the eighth day Moses called Aaron), 3 sons (his sons), 4 elders (and the elders of Israel), 5 assemble (the camp gathers), 6 told (he told Aaron), 7 calf (take a bull calf for a sin offering), 8 ram (and a ram),
# 9 burnt (for a burnt offering), 10 without (both without blemish), 11 turns (Moses turns to the people), 12 tell (tell the Israelites), 13 bring (to bring their offerings), 14 today (for today the LORD will appear to you), 15 stood (the community stood before the LORD),
# 16 moses (Moses said), 17 doas (do as he commanded), 18 gloryfore (and his glory will appear to you), 19 wait (the quiet), 20 made (Aaron made the offerings), 21 first (first for himself), 22 then (then for the people), 23 commanded (as commanded), 24 raised (Aaron raised his hands),
# 25 blessed (and blessed the people), 26 moses2 (Moses and Aaron), 27 went (went into the tent of meeting), 28 inside (inside), 29 came (and came out), 30 blessed2 (and blessed the people), 31 glory (the glory of the LORD appeared), 32 allpeople (to all the people), 33 fire (fire came out from before him),
# 34 consumed (and consumed), 35 fat (the offering and the fat), 36 altar (on the altar), 37 saw (when all the people saw it), 38 shouted (they shouted for joy), 39 fell (and fell on their faces), 40 reach (the glory over the people)
B = [0.0, 1.3, 3.0, 4.1, 5.3, 6.6, 8.0, 10.0, 10.9, 12.1, 13.6, 15.0, 16.3, 17.8, 21.3, 23.6, 25.0, 26.3, 28.2, 30.0, 31.4, 33.0, 34.0, 36.4, 38.0, 39.4, 40.7, 42.0, 42.9, 43.6, 46.5, 48.3, 49.7, 51.4, 53.0, 54.4, 56.2, 57.8, 59.4, 60.9, 62.9]
SHOT_IDS = ['hook', 'called', 'sons', 'elders', 'assemble', 'told', 'calf', 'ram', 'burnt', 'without', 'turns', 'tell', 'bring', 'today', 'stood', 'moses', 'doas', 'gloryfore', 'wait', 'made',
            'first', 'then', 'commanded', 'raised', 'blessed', 'moses2', 'went', 'inside', 'came', 'blessed2', 'glory', 'allpeople', 'fire', 'consumed', 'fat', 'altar', 'saw', 'shouted', 'fell', 'reach']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (first light for the hook, the calling and the gathering, morning for the offerings of the animals, gold from "today the LORD will appear" to the end of the offerings, warm gold for the blessing,
# the gold-white of the glory and the fire, warm gold for the joy and the last picture)
RUNS = [(0.0, 5.3, 'DAWN'), (5.3, 17.8, 'MORN'), (17.8, 34.0, 'GOLD'), (34.0, 46.5, 'GOLDS'), (46.5, 56.2, 'GOLD'), (56.2, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story (x, z): Moses stands at the door of the tent (MD) and then west of the altar (MS), Aaron at the west side of the altar (AS), his sons south-west of them (SR), the elders east of the altar (EP);
# the calf and the ram of Aaron west (CA, RA), the goat, the calf and the lamb of the people south-west (GP, CP, LP) with the three who bring them (BP); the community in three rows to the south (z 12.0, 12.5, 13.0);
# inside the tent (MI, AI) and, for the blessing, before the altar (MB, AB)
MD = (3.78, 9.42)
MS, AS = (3.2, 9.9), (3.62, 10.05)
SR = [(3.3, 10.6), (2.95, 10.45), (2.6, 10.6)]
SARR = [(1.0, 10.7), (0.65, 10.8), (0.3, 10.9)]
AARR = (5.3, 10.6)
AVIA = [(4.5, 10.75), (3.72, 10.5)]
EP = [(5.0, 10.05), (5.3, 10.35), (5.0, 10.8), (5.35, 11.0)]
EARR = [(6.5, 10.2), (6.7, 10.6), (6.5, 11.0), (6.8, 11.3)]
CA, RA = (2.0, 10.0), (2.05, 10.55)
GP, CP, LP = (3.35, 11.0), (2.8, 11.05), (2.25, 11.0)
BP = [(3.35, 11.4), (2.8, 11.45), (2.25, 11.4)]
MI, AI = (3.9, 8.85), (4.14, 8.85)
MB, AB = (3.3, 10.5), (4.55, 10.5)
ROWZ = [12.0, 12.5, 13.0]
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
def F(line, word, nth=0, end=False):
    """absolute start (or end) of the nth occurrence of a word in a line"""
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
T = {'eighth': F('a1', 'eighth'), 'moses': F('a1', 'moses'), 'called': F('a1', 'called'), 'aaron': F('a1', 'aaron'), 'sons': F('a1', 'sons'), 'elders': F('a1', 'elders'), 'israel': F('a1', 'israel'),
     'told': F('a2', 'told'), 'take': F('a2', 'take'), 'bull': F('a2', 'bull'), 'calf': F('a2', 'calf'), 'sin': F('a2', 'sin'), 'ram': F('a2', 'ram'), 'burnt': F('a2', 'burnt'), 'both': F('a2', 'both'), 'without': F('a2', 'without'), 'blemish': F('a2', 'blemish'),
     'tell': F('b1', 'tell'), 'israelites': F('b1', 'israelites'), 'bring': F('b1', 'bring'), 'offerings': F('b1', 'offerings'), 'today': F('b1', 'today'), 'lord': F('b1', 'lord'), 'appear': F('b1', 'appear'),
     'community': F('b2', 'community'), 'stood': F('b2', 'stood'), 'before': F('b2', 'before'), 'moses2': F('b2', 'moses'), 'said': F('b2', 'said'), 'do': F('b2', 'do'), 'commanded': F('b2', 'commanded'), 'glory': F('b2', 'glory'), 'appear2': F('b2', 'appear'),
     'made': F('c1', 'made'), 'offerings2': F('c1', 'offerings'), 'first': F('c1', 'first'), 'himself': F('c1', 'himself'), 'then': F('c1', 'then'), 'people': F('c1', 'people'), 'commanded2': F('c1', 'commanded'),
     'raised': F('c2', 'raised'), 'hands': F('c2', 'hands'), 'blessed': F('c2', 'blessed'), 'people2': F('c2', 'people'), 'moses3': F('c2', 'moses'), 'went': F('c2', 'went'), 'tent': F('c2', 'tent'), 'meeting': F('c2', 'meeting'), 'came': F('c2', 'came'), 'out': F('c2', 'out'), 'blessed2': F('c2', 'blessed', 1), 'people3': F('c2', 'people', 1),
     'glory2': F('d1', 'glory'), 'appeared': F('d1', 'appeared'), 'all': F('d1', 'all'), 'fire': F('d1', 'fire'), 'came2': F('d1', 'came'), 'before2': F('d1', 'before'), 'consumed': F('d1', 'consumed'), 'offering': F('d1', 'offering'), 'fat': F('d1', 'fat'), 'altar': F('d1', 'altar'),
     'saw': F('d2', 'saw'), 'shouted': F('d2', 'shouted'), 'joy': F('d2', 'joy'), 'fell': F('d2', 'fell'), 'faces': F('d2', 'faces')}
