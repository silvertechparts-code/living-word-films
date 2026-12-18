# The Living Word Films - per-story score and mix system (rule 25)

Location on the build machine: `/home/claude/score/`   (scorekit.py, mixkit.py, briefs/, out/)
Status 7 Dec 2026: both kits rebuilt from the approved Ep80 sample and checked against it: music.wav and the finished mix are sample-for-sample identical
(max abs difference 0.0; mix -14.1 LUFS, LRA 3.4 LU, true peak -1.5 dB).  All checks are machine checks.  Nobody has listened to a new episode until the owner does.

## What an episode needs
1. `briefs/score_epNN.py` - the SCORE BRIEF.  A `compose(S)` function that writes notes onto a `Score` (seed = episode number) and a header that states:
   - story + mood in a few words (what the chapter feels like, not what happens);
   - palette (which instruments/buses), mode/key, meter and bar length;
   - the arc, bar by bar, against the fixed 90 s shape: story 0-60 s, reflection 60-85 s, question 85-90 s;
   - how the reflection and the question sound (rule: softer, hopeful, no drums; the question is a held chord with one or two answering notes and is clearly audible).
2. `briefs/mix_epNN.py` - the MIX BRIEF.  PLACE (start second of each voice clip, from the shot plan), the word-timed CUES (sound effects and ambience, each tied to a measured word time or a fixed time), duck depth, music gain.
3. Voice clips (`/home/claude/vo/out_epNN/*.wav`) generated with the voice config fingerprint in `meta.json`, and `asr_epNN.json` from `mixkit.asr_lines(...)` (word times of the ACTUAL clips).
4. Sound-effect files in `sfx/` made with the earshot skill (`earshot make "..." -o x.wav`); the answer line must say `clean`; one stand-in is not allowed to be passed off as the thing.

## Run
    python3 briefs/score_epNN.py out/epNN/            # music.wav (+ stem_*.wav; add --no-stems to skip stems)
    python3 briefs/mix_epNN.py   out/epNN_mix/        # final mix wav + mix_record.json (gap table, cue times, loudness)
    mixkit.check_mix_asr(final_wav, lines_text, PLACE, lines_dur)   # per-line ASR match of the finished mix against the approved text

## Grid rules
- Bar length that lands on the section starts 60 / 85 / 90 s: 1.25, 2.5 or 5.0 s (e.g. 4/4 at 96 bpm = 2.5 s).  1.5 s (6/8, Ep80) lands on 60 and 90 only, so the question starts inside a bar - allowed, but plan the held chord for it.
- The score has no per-word bells.  Effects are rare, on story moments only, and sit 6-10 dB under the voice (earshot skill).
- Mix targets: -14 LUFS integrated, true peak -1.5 dB, per-line voice-vs-bed gap >= 9 dB (the approved sample ran 9.7-20.1 dB), 2 s tail fade.

## Mood -> starting palette (a starting point; each brief decides, and no two episodes should share seed + mode + meter)
| Chapter feel | Palette now in the kit | Mode / meter idea | Needs a new instrument? |
|---|---|---|---|
| Ordered ritual, census, tabernacle, law (Ep80) | oud, reed, frame drum, bowed bass, pad, harp | D Phrygian-dominant -> D major, 6/8 | no |
| Wilderness, journey, complaint | oud (sparse), bowed bass drone, frame drum walking pulse, reed | A Dorian / E Phrygian, 4/4 at 2.5 s bars | no |
| Covenant, blessing, worship, Sabbath | harp, glass pad, reed, soft bass | major / Lydian, slow | no |
| Lament, death, exile | solo reed, bowed bass, glass pad, almost no drums | minor, free tempo feel | no |
| Judgement, plague, storm, battle | frame drum (heavy), bowed bass, dissonant pad, oud low | Phrygian / Locrian colour | a low tom / taiko-like drum (added for Ep82 as `tom` / `Score.TM`) |
| Victory, celebration, ark journey | dense frame drum + zils + oud, reed lead | Mixolydian, 6/8 or 4/4 | a flute / shawm lead is better than the reed |
| Craft, building, making by hand (Ep87) | oud, anvil (struck metal bar), harp, reed, bowed bass, pad | D Lydian dominant, 11/8 grouped 2+2+3+2+2, 2.5 s bars | the anvil (added to `scorekit.py` for Ep87) |
| Giving, gifts handed over, washing (Ep88) | bronze bowl (struck bowl, its slow shimmer), oud, anvil for the altar only, harp, reed, bowed bass, pad | B-flat Mixolydian b6 (the 'mirror scale': whole, whole, half, whole, half, whole, whole, the same read backwards), 13/8 grouped 3+3+3+2+2, 2.5 s bars | the bowl (added to `scorekit.py` for Ep88 as `bowl` / `Score.W`) |
| Faithful finishing, garments, 'just as commanded' (Ep89) | struck bell (short golden ring with a clapper tick), oud, harp weave, reed, bowed bass, pad, light frame-drum taps in the story only | F Dorian b2 (the Phrygian-flavoured Dorian) in the story, F major in the reflection, 10/8 grouped 3+2+3+2, 2.5 s bars | the bell (added to `scorekit.py` for Ep89 as `bell` / `Score.BL`) |
| Setting in place, the glory filling the tent, waiting for the cloud (Ep90) | a small choir (four detuned voices on one vowel, 'oo' and 'ah', slow shared vibrato and a little breath), oud, harp (the five placed things), reed, bowed bass, pad, bell, light frame-drum taps in the march | B harmonic minor opening into B major when the glory comes, 8/8 grouped 3+3+2, 2.5 s bars | the choir (added to `scorekit.py` for Ep90 as `choir` / `Score.CH`) |
| Bringing a gift, the hand laid on its head, the smoke that rises (Ep91) | a breathy wooden flute (the call, the unblemished note, the doves), harp (a flowing figure in eighths), a soft frame-drum tread in the story only, a few small bells, bowed bass (an A-flat drone), glass pad, zil | A-flat harmonic major (a major tonic with a lowered sixth; D-flat minor is the shadow chord), 6/4 grouped 3+3, 3.0 s bars | the flute (added to `scorekit.py` for Ep91 as `flute`) |
| Daily bread: flour, oil, frankincense and salt, the turning of the quern, the ordinary work offered (Ep92) | a gourd rattle of dry grain (a soft tick on the eighths, a 'pour' of falling grain), harp (a four-eighth quern figure), flute (the call, the pure note, the arrival), a reed in the reflection, small bells, a very soft frame drum on the beat in the baking and the harvest, bowed bass, glass pad | F-sharp melodic minor (warm: a major subdominant and dominant) lifted to F-sharp major at 'it becomes a gift', 2/4 at quarter = 80, 1.5 s bars | the grain rattle (added to `scorekit.py` for Ep92 as `rattle` / `Score.RT`) |
| Fellowship meal, hands laid on the offering, a way made to come near (Ep93) | a hand clap (a soft flam of two hands, kept to the dance), harp (a low and a high tone to each group of three eighths; the table-song), a reed in the reflection, a small choir on one line, a bronze bowl and bells for the altar, a very soft frame drum for the knife, the blood and 'never eat', a breathy flute only at the end, bowed bass, glass pad | D-flat major pentatonic (Db Eb F Ab Bb: open sus and add9 chords only; the missing fourth Gb is played only at 'he made a way'), 15/8 grouped 3+3+3+3+3, eighth 0.3 s, 4.5 s bars (90 s = 20 bars) | the hand clap (added to `scorekit.py` for Ep93 as `clap` / `Score.CP`) |
| Sin by mistake, the hand laid on the head, a bull, a goat, a lamb, and 'they are forgiven' (Ep94) | the low tom (a single soft weight for the bull and the head), harp (the seven-note stumble tune, one note to each quarter; plain low notes for the hand and the head; a rising column for the burned fat), reed (the minor tune in the reflection, the held atonement note), a small choir for the community and for 'forgiven', a bronze bowl and bells for the altar and the unblemished, a breathy flute for the way out, bowed bass, glass pad; no clap, rattle, anvil or dance | G Hungarian minor (G A Bb C# D Eb F#: the raised fourth, the leading tone and the augmented second Eb-F# that makes the stumble), the world turning to G major at 'forgiven' (Bb to B natural, the same tune with its flat third lifted), 7/4 grouped 3+2+2, quarter 0.714 s, 5.0 s bars (90 s = 18 bars) | no |
| Confession, the silent witness, the forgotten oath, a lamb or two doves or a handful of flour, 'he is forgiven' (Ep95) | a soft frame-drum heartbeat (a pair of low beats, only while something is still unsaid: in the story before 'confess' and again in the reflection at 'too big or too shameful'), harp (the five-note tune E D C# B A with its third left out, then filled; low single notes for 'big' and 'shameful'), oud, reed and flute (the unsaid tune, the question that stops at the hole), a bell on C# (the third, at 'confess', at 'atonement', at 'forgiven'), a small choir for 'forgiven' and 'God', bowed bass, glass pad; no clap, rattle, anvil or tom | A suspended pentatonic (A B D E G: the scale with no third, so the tune has a hole where C# should be), the world filling to A major when he is forgiven, 14/8 grouped 3+3+2+3+3, eighth 0.357 s, 5.0 s bars (90 s = 18 bars) | no |
New instruments are added to `scorekit.py` only when a brief needs them, built the same way (code-synthesised, seeded), and listed in the brief header as NEW.

## Honest limits
- The kits cannot hear.  They report levels, loudness, cue times and an ASR transcript.  The ASR misreads rare words and numbers ("twenty" heard as "120", "cassia" as "acacia") - that is the recogniser, not proof of a voice fault - so the transcript is a flag, not a verdict.
- Music is code-synthesised and original; no licensed audio is used.  Effects are earshot designs (free to use).
