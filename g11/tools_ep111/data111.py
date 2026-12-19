# Shared timing and place data for Episode 111 (Leviticus 21): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep111_words.json), the shot boundaries B, the light runs and the places of the story
# (the camp at the foot of the mountain with the dwelling and the cloud resting on it; the court south of the dwelling with the laver and the altar where the priests serve; the home of a priest's family east of the altar;
# the low rope on the south edge of the court where the families wait with their gifts).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 7.5, "b1": 18.8, "b2": 25.4, "c1": 34.5, "c2": 41.4, "d1": 47.2, "d2": 53.6, "h1": 62.0, "h2": 68.0, "h3": 74.0, "h4": 80.0, "i": 85.2}
_W = json.load(open('/home/claude/vo/align/ep111_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (28): 1 camp (the LORD told Moses), 2 moses (speak to the priests: Moses and the three sons of Aaron), 3 sons (the sons of Aaron: the three stand in a row), 4 keep (tell them what they must keep: the priests listen),
# 5 priest (a priest must not make himself unclean: one priest in the court), 6 dead (for the dead: he stays where he is, his gaze turns aside), 7 walk (except for his closest family: he walks to the home of his family),
# 8 family (mother, father, son, daughter: the family on the mat), 9 siblings (brother or unmarried sister), 10 hair (shave their heads, trim the edges of their beards: the priest's head and beard whole), 11 hands (or cut their bodies: his arms open, whole),
# 12 holy (they shall be holy to their God: a priest washes his hands at the laver), 13 name (and must not profane his name: the glow of the dwelling over the row of priests), 14 bring (they bring the LORD's offerings: a priest carries the loaves),
# 15 food (the food of their God: the loaves on the altar), 16 high (the high priest: Aaron at the door of the dwelling), 17 anointed (anointed with oil and consecrated: Aaron's head), 18 stricter (stricter rules still: Aaron, grave),
# 19 near (he must not go near any dead body: Aaron stays at the door), 20 parents (not even for his father or his mother: Aaron's face, eyes lowered), 21 leave (he must not leave the sanctuary: Aaron at the threshold),
# 22 oil (because the oil of his God's anointing: the gleam on his brow), 23 onhim (is on him: Aaron in the golden light), 24 amholy (I am the LORD who makes them holy: the glow of the dwelling), 25 told (Moses told this: Moses speaks),
# 26 sons2 (to Aaron, his sons: Aaron and his sons stand together), 27 israel (and all Israel: the families wait behind the rope), 28 end (the court in the morning light)
B = [0.0, 2.0, 3.4, 5.0, 7.2, 9.6, 11.0, 13.1, 15.6, 18.6, 22.7, 25.0, 27.2, 29.2, 31.7, 33.9, 35.9, 39.0, 41.0, 43.9, 46.8, 49.4, 51.8, 53.4, 55.9, 57.3, 58.9, 60.4, 62.9]
SHOT_IDS = ['camp', 'moses', 'sons', 'keep', 'priest', 'dead', 'walk', 'family', 'siblings', 'hair', 'hands', 'holy', 'name', 'bring', 'food', 'high', 'anointed', 'stricter', 'near', 'parents', 'leave', 'oil', 'onhim', 'amholy', 'told', 'sons2', 'israel', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the LORD speaks in golden light, a priest and his family in a clear morning, the head and the hands in the dawn, the offerings in a warm gold, the high priest in gold, the dead in a pale haze, the anointing in gold, the families in the morning
RUNS = [(0.0, 7.2, 'GOLD'), (7.2, 18.6, 'MORN'), (18.6, 25.0, 'DAWN'), (25.0, 33.9, 'GOLDS'), (33.9, 41.0, 'GOLD'), (41.0, 46.8, 'HAZE'), (46.8, 53.4, 'GOLDS'), (53.4, 60.4, 'GOLD'), (60.4, 62.9, 'MORN')]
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
