# Shared timing and place data for Episode 98 (Leviticus 8): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep98_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; the stage of the consecration west of the basin: the cloth with the garments, Moses, Aaron and his sons, the bull and the two rams further west).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 11.4, "b1": 19.9, "b2": 24.9, "c1": 33.3, "c2": 38.0, "d1": 47.5, "d2": 54.8, "h1": 62.5, "h2": 67.4, "h3": 72.2, "h4": 80.5, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep98_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    """absolute start (or end) of the n-th spoken word of a line"""
    w = words(line)[n]; return w[2] if end else w[1]
# shots (36): 1 hook (the breastpiece in the first light), 2 told (the LORD told Moses), 3 gather (gather the community at the tent of meeting), 4 aaron (bring Aaron and his sons), 5 garments (their garments), 6 oilbull (oil, a bull), 7 ramsbread (two rams and bread),
# 8 washed (Moses washed Aaron and his sons), 9 dressed (and dressed Aaron), 10 tunicsash (in the tunic, the sash), 11 robe (the robe), 12 ephodbreast (the ephod and the breastpiece), 13 turban (he set the turban on Aaron's head), 14 plate (with the gold plate), 15 front (in front),
# 16 anoint (Moses anointed the tabernacle), 17 allinit (and all in it with oil), 18 poured (and poured oil), 19 onhead (on Aaron's head), 20 consecrate (to consecrate him), 21 sons (he clothed Aaron's sons in tunics), 22 sashheads (sashes and headbands),
# 23 offerings (offerings were made), 24 ram (with blood from the ram of ordination), 25 ear (Moses touched Aaron's right ear), 26 thumb (right thumb), 27 toe (and right big toe), 28 sprinkled (he sprinkled Aaron and his sons), 29 garments2 (and their garments),
# 30 oilblood (with oil and blood), 31 consecrated (and consecrated them), 32 stay (they were to stay at the tent's entrance), 33 seven (for seven days), 34 aaronsons (Aaron and his sons), 35 didall (did all the LORD had commanded), 36 reach (pull back to the cloud)
B = [0.0, 1.3, 2.5, 4.7, 6.3, 7.6, 8.9, 11.4, 13.6, 14.8, 16.4, 17.4, 19.0, 21.7, 23.4, 24.7, 26.9, 28.7, 30.4, 31.3, 33.2, 35.5, 37.5, 39.5, 41.9, 44.3, 45.4, 47.2, 49.4, 51.0, 52.6, 54.5, 56.7, 58.3, 59.7, 61.7, 62.9]
SHOT_IDS = ['hook', 'told', 'gather', 'aaron', 'garments', 'oilbull', 'ramsbread', 'washed', 'dressed', 'tunicsash', 'robe', 'ephodbreast', 'turban', 'plate', 'front', 'anoint', 'allinit', 'poured', 'onhead', 'consecrate',
            'sons', 'sashheads', 'offerings', 'ram', 'ear', 'thumb', 'toe', 'sprinkled', 'garments2', 'oilblood', 'consecrated', 'stay', 'seven', 'aaronsons', 'didall', 'reach']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (dawn for the hook and the call, morning for the washing and the dressing, gold for the turban and the gold plate, warm gold for the anointing, gold for the sons and the offerings,
# warm gold for the sprinkling and the consecration, gold at the entrance, night for the seven days, dawn for the last picture)
RUNS = [(0.0, 2.5, 'DAWN'), (2.5, 19.0, 'MORN'), (19.0, 24.7, 'GOLD'), (24.7, 33.2, 'GOLDS'), (33.2, 47.2, 'GOLD'), (47.2, 54.5, 'GOLDS'), (54.5, 56.7, 'GOLD'), (56.7, 58.3, 'NIGHT'), (58.3, 62.9, 'DAWN')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story (x, z): the stage of the consecration is one row at z 9.95 west of the basin and the altar: from the west the three sons (S2, S1, S0), Moses (MS) and Aaron (AS); the cloth with the garments lies in front of the row (GC);
# the bull and the two rams stand west of the cloth; the community stands in two rows to the south (z 12.0 and 12.45); at the end Aaron and his sons sit before the entrance of the tent (E0..E3) with Moses standing at its door (MD)
MD = (3.78, 9.42)
MS, AS = (3.3, 9.95), (3.68, 9.95)
SR = [(2.9, 9.95), (2.5, 9.95), (2.1, 9.95)]
SARR = [(1.0, 10.4), (0.65, 10.5), (0.3, 10.6)]
AARR = (4.9, 10.9)
GC = (3.1, 10.65)
BU, R1, R2 = (2.3, 10.8), (1.75, 11.15), (1.4, 10.85)
ES = [(3.3, 9.5), (2.9, 9.55), (2.5, 9.6), (2.1, 9.62)]
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
def F(line, word, nth=0, end=False):
    """absolute start (or end) of the nth occurrence of a word in a line"""
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
T = {'told': F('a1', 'told'), 'moses': F('a1', 'moses'), 'gather': F('a1', 'gather'), 'community': F('a1', 'community'), 'tent': F('a1', 'tent'), 'bring': F('a1', 'bring'), 'aaron': F('a1', 'aaron'), 'sons': F('a1', 'sons'), 'garments': F('a1', 'garments'),
     'oil': F('a1', 'oil'), 'bull': F('a1', 'bull'), 'rams': F('a1', 'rams'), 'bread': F('a1', 'bread'),
     'washed': F('a2', 'washed'), 'dressed': F('a2', 'dressed'), 'tunic': F('a2', 'tunic'), 'sash': F('a2', 'sash'), 'robe': F('a2', 'robe'), 'ephod': F('a2', 'ephod'), 'breastpiece': F('a2', 'breastpiece'),
     'turban': F('b1', 'turban'), 'head': F('b1', 'head'), 'gold': F('b1', 'gold'), 'plate': F('b1', 'plate'), 'front': F('b1', 'front'),
     'anointed': F('b2', 'anointed'), 'tabernacle': F('b2', 'tabernacle'), 'all': F('b2', 'all'), 'oil2': F('b2', 'oil'), 'poured': F('b2', 'poured'), 'head2': F('b2', 'head'), 'consecrate': F('b2', 'consecrate'),
     'clothed': F('c1', 'clothed'), 'tunics': F('c1', 'tunics'), 'sashes': F('c1', 'sashes'), 'headbands': F('c1', 'headbands'),
     'offerings': F('c2', 'offerings'), 'blood': F('c2', 'blood'), 'ram': F('c2', 'ram'), 'ordination': F('c2', 'ordination'), 'touched': F('c2', 'touched'), 'ear': F('c2', 'ear'), 'thumb': F('c2', 'thumb'), 'toe': F('c2', 'toe'),
     'sprinkled': F('d1', 'sprinkled'), 'garments2': F('d1', 'garments'), 'oil3': F('d1', 'oil'), 'blood2': F('d1', 'blood'), 'consecrated': F('d1', 'consecrated'),
     'stay': F('d2', 'stay'), 'entrance': F('d2', 'entrance'), 'seven': F('d2', 'seven'), 'days': F('d2', 'days'), 'aaron2': F('d2', 'aaron'), 'did': F('d2', 'did'), 'commanded': F('d2', 'commanded')}
