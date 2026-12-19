# Shared timing and place data for Episode 109 (Leviticus 19): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep109_words.json), the shot boundaries B, the light runs and the places of the story
# (the camp at the foot of the mountain with the dwelling and the cloud resting on it; the barley field on the plain south-west of the camp; the judge outside the west gate of the walled town; the wall between two neighbours' homes in the yard south of the camp; the houses of Goshen in the west).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 8.35, "b1": 14.1, "b2": 21.5, "c1": 28.2, "c2": 33.3, "d1": 43.0, "d2": 51.5, "h1": 62.0, "h2": 70.0, "h3": 74.7, "h4": 81.2, "i": 85.2}
_W = json.load(open('/home/claude/vo/align/ep109_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (33): 1 camp (the LORD told Moses: the camp at golden hour), 2 moses (to speak to all the people: the people come to the yard), 3 holy (be holy: the people before the dwelling), 4 lordholy (for I, the LORD your God, am holy: the glow of the dwelling),
# 5 parents (revere your mother and father: the son bows before them), 6 sabbath (keep my sabbaths: the family at rest, the lamp lit, the sickle hung up), 7 idols (do not turn to idols: a man walks past a crude idol toward the dwelling),
# 8 harvest (when you harvest: the barley field), 9 reap (do not reap to the edge of your field: the reapers stop before the strip), 10 gleanings (leave the gleanings for the poor: the widow), 11 foreigner (and the foreigner: the foreign mother and child),
# 12 steal (do not steal: the basket of gleaned ears), 13 lie (or deceive: two men with open hands at the boundary stone), 14 withhold (do not withhold a worker's wages: the worker at the gate at evening), 15 wages (overnight: the wages put into his hands),
# 16 deaf (do not curse the deaf: the old man and the young man who speaks clearly), 17 stumble (or put a stumbling block: the stone is lifted from the path), 18 blind (before the blind: the blind man walks on), 19 judge (judge fairly: the elder at the gate),
# 20 poor (no partiality to the poor), 21 great (or deference to the great), 22 standby (do not stand by: a neighbour runs), 23 stake (when your neighbor's life is at stake: the fallen man is lifted),
# 24 hate (do not hate your brother in your heart: two men at the wall), 25 revenge (do not take revenge or bear a grudge: the hand on the stone), 26 love (love: the loaf), 27 neighbor (your neighbor as yourself: the loaf is taken),
# 28 aged (stand up before the aged), 29 foreigner2 (do not mistreat the foreigner among you: the foreign family is welcomed), 30 lovehim (love him as yourself: they share the bread), 31 were (for you were foreigners: the elder looks west),
# 32 egypt (in Egypt: the houses of Goshen), 33 end (the unharvested edge of the field at sunset)
B = [0.0, 1.9, 3.5, 5.0, 8.25, 9.9, 11.4, 13.2, 15.2, 17.7, 19.8, 21.4, 22.7, 24.35, 25.9, 28.1, 29.8, 31.4, 33.2, 34.6, 36.65, 38.5, 40.1, 42.2, 44.9, 47.6, 49.4, 51.3, 53.4, 55.6, 57.6, 58.9, 60.7, 62.9]
SHOT_IDS = ['camp', 'moses', 'holy', 'lordholy', 'parents', 'sabbath', 'idols', 'harvest', 'reap', 'gleanings', 'foreigner', 'steal', 'lie', 'withhold', 'wages', 'deaf', 'stumble', 'blind', 'judge', 'poor', 'great',
            'standby', 'stake', 'hate', 'revenge', 'love', 'neighbor', 'aged', 'foreigner2', 'lovehim', 'were', 'egypt', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the LORD speaks in golden light, the field in the bright morning, the wages at sunset, the gate and the road in a pale haze, the wall in the lower sun, the foreigner and the end in a warm sunset
RUNS = [(0.0, 8.25, 'GOLD'), (8.25, 21.4, 'MORN'), (21.4, 24.35, 'GOLDS'), (24.35, 28.1, 'SUNSET'), (28.1, 42.2, 'HAZE'), (42.2, 51.3, 'GOLDS'), (51.3, 62.9, 'SUNSET')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the family's home (a lean-to awning on four poles, open toward the south, as in Episode 108) and the home of the neighbours, both in the yard south of the altar; the wall stands between them
HA = (5.3, 11.0); KA = 1.55      # centre and scale of the family's home
HBN = (1.5, 11.0); KB = 1.2      # centre and scale of the home of the neighbours
WALL = (3.4, 10.5, 12.5)         # the low wall between the two homes: x, z from, z to
FIELD = (-8.8, -3.2, 5.8, 9.9)   # the barley field on the plain south-west of the camp: x0, x1, z0, z1; the strip left standing is its south edge (z 8.75-9.9)
STRIP = 8.75
GATE = (-10.8, -0.2)             # the gate of the walled town (west wall)
HIDDEN_TENTS = [1, 2, 3, 4]      # ring tents that are not drawn (the yard south of the dwelling is free)
