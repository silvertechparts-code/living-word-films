# Shared timing data for Episode 69 (Exodus 19): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep69_words.json),
# the shot boundaries B, the times of the lightning (FLS) and of the shock rings of the horn (RINGS). One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 6.2, 'b1': 13.8, 'b2': 22.0, 'c1': 28.8, 'c2': 33.6, 'd1': 41.8, 'd2': 50.6, 'h1': 61.8, 'h2': 68.2, 'h3': 72.4, 'h4': 78.4, 'i': 85.3}
# shots: 1 peak, 2 camp, 3 climb, 4 ledge, 5 hear, 6 nation, 7 elders, 8 answer, 9 wash, 10 limits, 11 horn, 12 dawn, 13 blast, 14 tremble, 15 smoke, 16 answerth, 17 end
B = [0.0, 4.1, 6.2, 9.5, 13.8, 17.5, 22.0, 24.8, 28.8, 33.6, 37.3, 41.8, 44.9, 47.1, 50.6, 54.6, 58.2, 60.6]
# the flashes of the third day (19:16, 19:18-19): the thunder of the audio follows each flash
FLS = [43.05, 43.9, 45.0, 46.15, 47.4, 48.9, 49.9, 51.3, 52.55, 53.3, 54.6, 56.2, 57.5, 58.0, 59.3]
BOLT = [[7.4, -0.8], [5.6, -.4], [8.8, .6], [6.4, -1.8], [9.4, -1.6], [4.8, .2], [7.0, -2.4], [8.2, 1.8], [5.8, 1.2], [6.6, -.2], [9.8, 0.0], [7.8, -1.4], [5.2, -1.4], [7.0, .2], [8.0, -.8]]
# the very loud horn (19:16) and the horn that grows louder and louder (19:19): a ring of shock through the camp each time
RINGS = [46.15, 46.85, 53.9, 55.3, 56.9]
# (t, preset) keys of the light of the sky; a pair of keys .1 s apart is a cut
LKEYS = [(0.0, 'MORN'), (6.1, 'MORN'), (6.2, 'GOLD'), (28.7, 'GOLD'), (28.8, 'MORN'), (33.5, 'MORN'), (33.6, 'SUNSET'), (41.7, 'SUNSET'), (41.8, 'PRE'), (42.4, 'PRE'), (43.0, 'STORM'), (50.5, 'STORM'), (50.6, 'FIRE'), (60.6, 'FIRE')]
