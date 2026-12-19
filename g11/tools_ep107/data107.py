# Shared timing and place data for Episode 107 (Leviticus 17): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep107_words.json), the shot boundaries B, the light runs and the places of the story
# (the dwelling with the cloud resting on it at the middle of the camp, the altar before it, the yard to the south with the givers, the priests and the people, the plain to the west with the post of the goat demons and the hunter, the east edge of the camp).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 6.4, "b1": 14.6, "b2": 22.1, "c1": 30.1, "c2": 36.7, "d1": 44.2, "d2": 52.7, "h1": 62.0, "h2": 67.4, "h3": 73.6, "h4": 81.3, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep107_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (35): 1 camp (the LORD told Moses: the camp at golden hour), 2 moses (to speak to Aaron), 3 sons (his sons), 4 israel (and all Israel: the people gather)
# 5 ox (anyone who slaughters an ox), 6 lamb (lamb), 7 goat (or goat must first), 8 bring (bring it to the tent of meeting), 9 offer (as an offering)
# 10 priest (the priest splashes the blood on the altar), 11 altar (the horn of the altar), 12 fat (and burns the fat), 13 aroma (as a pleasing aroma to the LORD)
# 14 nolonger (they must no longer sacrifice), 15 demons (to the goat demons), 16 law (a lasting law), 17 generations (for all generations)
# 18 israelite (anyone, Israelite), 19 foreigner (or foreigner), 20 eats (who eats blood), 21 cutoff (will be cut off from his people)
# 22 life (for the life of the flesh), 23 blood (is in the blood), 24 given (I have given it to you), 25 atone (to make atonement for your lives), 26 peace (the giver goes home)
# 27 hunter (a hunter who catches an animal), 28 bird (or bird fit to eat), 29 pour (must pour out its blood), 30 cover (and cover it with earth)
# 31 child (the life of every creature), 32 release (is its blood: the child lets the dove go), 33 lord (so the LORD said), 34 noblood (you shall not eat the blood of any creature), 35 end (the camp at sunset)
B = [0.0, 1.75, 3.1, 4.0, 6.35, 8.3, 9.5, 10.5, 12.8, 14.5, 16.5, 17.4, 18.9, 22.2, 24.1, 25.6, 27.5, 30.0, 31.8, 32.9, 34.3, 36.6, 38.4, 39.6, 41.1, 43.0, 44.4, 46.6, 47.9, 49.6, 51.4, 53.6, 55.5, 57.0, 59.5, 62.9]
SHOT_IDS = ['camp', 'moses', 'sons', 'israel', 'ox', 'lamb', 'goat', 'bring', 'offer', 'priest', 'altar', 'fat', 'aroma', 'nolonger', 'demons', 'law', 'generations', 'israelite', 'foreigner', 'eats', 'cutoff',
            'life', 'blood', 'given', 'atone', 'peace', 'hunter', 'bird', 'pour', 'cover', 'child', 'release', 'lord', 'noblood', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the afternoon at the tent of meeting, the lasting law and the cutting off in the lower sun, the hunter, the dove and the end in the sunset
RUNS = [(0.0, 22.2, 'GOLD'), (22.2, 44.4, 'GOLDS'), (44.4, 62.9, 'SUNSET')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
POST = (-1.9, 11.3)                 # the post of the goat demons on the plain west of the camp
HUNT = (-3.2, 10.5)                 # where the hunter kneels
