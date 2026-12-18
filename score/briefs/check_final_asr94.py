"""Ep94: machine-only ASR check of the audio decoded from the final MP4 against the approved English lines (a person still has to listen once)."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit, soundfile as sf
L = json.load(open('/home/claude/living-word-films/episodes/ep94/lines.json'))
texts = {s['id']: s['en'] for s in L['story'] + L['reflection']}; texts['i'] = L['question']['en']
sys.path.insert(0, '/home/claude/score/briefs'); import mix_ep94
dur = {k: len(sf.read(f'/home/claude/vo/out_ep94/{k}.wav')[0]) / sf.info(f'/home/claude/vo/out_ep94/{k}.wav').samplerate for k in mix_ep94.PLACE}
full, res = mixkit.check_mix_asr('/tmp/ep94_final_audio.wav', texts, mix_ep94.PLACE, dur, '/home/claude/ep94_audio/final_asr.json')
for k, v in res.items(): print(k, v['ratio'], '|', v['heard'])
print('min ratio', min(v['ratio'] for v in res.values()))
