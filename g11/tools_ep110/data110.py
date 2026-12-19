# Shared timing and place data for Episode 110 (Leviticus 20): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep110_words.json), the shot boundaries B, the light runs and the places of the story
# (the camp at the foot of the mountain with the dwelling and the cloud resting on it; the yard south of the dwelling where the people gather; the home of the family; the idol on its stones east of the dwelling; the road and the walled town in the haze to the north-west; the barley field on the plain south-west of the camp).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 9.14, "b1": 15.67, "b2": 21.0, "c1": 32.0, "c2": 41.05, "d1": 47.1, "d2": 52.25, "h1": 62.0, "h2": 69.0, "h3": 75.5, "h4": 80.5, "i": 85.2}
_W = json.load(open('/home/claude/vo/align/ep110_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (27): 1 camp (the LORD told Moses), 2 family (no one among you may give his children: the family keeps its children close), 3 idol (to Molech: the idol on its stones, nobody near it), 4 look (the community must not look away: the people stand and look steadily),
# 5 moses (the LORD said: Moses speaks), 6 turn (he would turn against anyone who did this: the glow of the dwelling), 7 cutoff (and cut him off from his people: a man stands apart from the people), 8 walk (he would turn against: a man walks alone toward the idol),
# 9 medium (anyone who consults mediums and spirits: the man before the idol), 10 speak (consecrate yourselves and be holy: Moses and the people), 11 lordholy (for I am the LORD your God: the glow of the dwelling), 12 statutes (keep my statutes and follow them: the elder and the young man walk in step),
# 13 makes (I am the LORD who makes you holy: the people before the glowing dwelling), 14 listen (the chapter then repeats earlier laws: the people listen), 15 moses2 (on family and sexual wrongs: Moses speaks), 16 elder (here each carries a penalty: the elder listens),
# 17 dusk (some of them death: the dwelling in the dusk, the people stand with bowed heads), 18 nations (do not follow the customs of the nations: the people look toward the town in the haze), 19 turnaway (I am driving out before you: the people walk back toward the camp),
# 20 point (you shall possess their land: the elder points west), 21 land (a land flowing: the barley field), 22 milk (with milk and honey: the bowls on the mat), 23 holyme (you shall be holy to me: the people before the dwelling), 24 amholy (for I, the LORD, am holy: the glow),
# 25 apart (I have set you apart from the other peoples: the camp seen from above), 26 own (to be my own: the family at its lamp, the child asleep), 27 end (the home at sunset)
B = [0.0, 2.4, 4.4, 5.65, 7.9, 10.4, 12.6, 15.2, 17.9, 19.9, 22.9, 25.6, 28.5, 31.7, 34.0, 36.4, 38.6, 40.7, 43.6, 46.2, 48.8, 50.6, 52.0, 53.9, 56.4, 58.8, 60.9, 62.9]
SHOT_IDS = ['camp', 'family', 'idol', 'look', 'moses', 'turn', 'cutoff', 'walk', 'medium', 'speak', 'lordholy', 'statutes', 'makes', 'listen', 'moses2', 'elder', 'dusk', 'nations', 'turnaway', 'point', 'land', 'milk', 'holyme', 'amholy', 'apart', 'own', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the LORD speaks in golden light, the turning away and the mediums in a pale haze, the call to be holy in a clear morning, the laws in a grave sunset, the nations in the haze, the land in gold, the people set apart in a warm copper sunset
RUNS = [(0.0, 7.9, 'GOLD'), (7.9, 19.9, 'HAZE'), (19.9, 31.7, 'MORN'), (31.7, 40.7, 'SUNSET'), (40.7, 46.2, 'HAZE'), (46.2, 52.0, 'GOLD'), (52.0, 58.8, 'GOLDS'), (58.8, 62.9, 'SUNSET')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
HA = (5.3, 11.0); KA = 1.55      # centre and scale of the home of the family (a lean-to awning on four poles, open toward the south, as in Episodes 108 and 109)
HBN = (1.5, 11.0); KB = 1.2      # centre and scale of the home of the neighbours
FIELD = (-8.8, -3.2, 5.8, 9.9)   # the barley field on the plain south-west of the camp: x0, x1, z0, z1
IDOL = (7.0, 9.7)                # the idol on its stones east of the dwelling
CITY = (-8.2, -0.2)              # the walled town on the plain north-west of the camp
FEAST = (1.45, 12.35)            # the mat with the jug, the bowl of milk and the bowl of honey
HIDDEN_TENTS = [1, 2, 3, 4]      # ring tents that are not drawn (the yard south of the dwelling is free)
