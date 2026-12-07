"""Build subs88.json: wrap every Malayalam narration line to <= 860 px (measured in the real page font), 2 lines per card, timed to the real clips."""
import json, sys, os, soundfile as sf
from playwright.sync_api import sync_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars","--force-color-profile=srgb","--disable-lcd-text","--font-render-hinting=none"]
PLACE = {'a1': 0.5, 'a2': 9.6, 'b1': 17.6, 'b2': 25.6, 'c1': 32.6, 'c2': 44.0, 'd1': 47.2, 'd2': 53.3, 'h1': 62.5, 'h2': 68.0, 'h3': 72.6, 'h4': 79.8, 'i': 85.4}
_B = json.load(open('/home/claude/living-word-films/episodes/ep88/lines.json'))
ML = {x['id']: x['ml'] for x in _B['story'] + _B['reflection'] + [dict(_B['question'], id='i')]}
# Ep88: the split / ends follow the approved Malayalam text order; where the Malayalam order differs from the English (a1 'its four corners / a horn at each', a2 tent-of-meeting entrance before mirrors, b1 courtyard after linen, b2 priest before Ithamar, c1 engraver/embroiderer, d1 twenty-or-older first, h1 mirrors after the tent, h2) the time inside the region is divided by word count.
# One entry per card; the split is given as the number of Malayalam words per card (the wording is NEVER changed: the cards are cut from the approved lines.json text).
# ENDS = clip-relative card end time: the midpoint of the pauses measured by forced alignment (vo/align/ep88_words.json, English words) between the English phrases that the Malayalam card translates, or a word boundary where the clip has no pause there; the last end is the clip length. Where the Malayalam order differs from the English (a1 'inside and out / pure gold' vs 'pure gold ... inside and out'; a2 second half; b1 'beaten gold two cherubim' last; c2 'one piece of beaten gold' first; h2 'not in a flash of inspiration' before 'piece by piece'), the cards follow the Malayalam text order and the time is divided by word count inside the region.
SPLIT = {'a1': [3, 2, 5], 'a2': [3, 2, 2, 2], 'b1': [2, 2, 3, 2, 1], 'b2': [2, 2, 3, 3], 'c1': [2, 4, 2, 2, 2], 'c2': [4], 'd1': [1, 2, 4, 4], 'd2': [2, 2, 4], 'h1': [3, 3], 'h2': [4, 3, 2], 'h3': [3, 2, 4], 'h4': [6], 'i': [3, 3]}
CHUNKS = {}
for k, sp in SPLIT.items():
    ws = ML[k].strip().split(' '); assert sum(sp) == len(ws), (k, sum(sp), len(ws)); o = 0; CHUNKS[k] = []
    for n in sp: CHUNKS[k].append(' '.join(ws[o:o + n])); o += n
ENDS = {'a1': [3.77, 5.41, 8.145], 'a2': [2.23, 3.84, 5.45, 7.071], 'b1': [1.1, 2.6, 3.615, 6.11, 7.067], 'b2': [1.1, 3.11, 4.57, 6.037], 'c1': [2.135, 5.35, 7.655, 9.35, 10.373], 'c2': [2.254], 'd1': [0.9, 2.06, 3.55, 5.042], 'd2': [1.855, 3.725, 6.002], 'h1': [2.27, 4.546], 'h2': [1.5, 2.45, 3.38], 'h3': [2.495, 3.92, 5.902], 'h4': [1.991], 'i': [1.1, 2.414]}
HOLD = {'a1': 0.5, 'a2': 0.5, 'b1': 0.5, 'b2': 0.5, 'c1': 0.55, 'c2': 0.5, 'd1': 0.55, 'd2': 1.9, 'h1': 0.5, 'h2': 0.7, 'h3': 0.75, 'h4': 2.0, 'i': 1.6}   # the last card of each clip stays up .3 s + HOLD after the clip ends; Ep88 gaps to the next clip are .93-1.06 s inside a part, 3.2 s story to reflection and 3.6 s reflection to question, so HOLD is chosen so that .3 + HOLD stays inside the gap
for k in ML: assert ' '.join(CHUNKS[k])==ML[k].strip(), ('chunks do not rejoin to the approved text', k)
MAXW = 850; LIM = 860   # 10 px inside the 860 rule
JS = """async (a)=>{const [texts,maxw,force]=a; await document.fonts.load('800 52px "Anek Malayalam"', texts.join(' ')+' ,;:.?!'); await document.fonts.ready; const cx=document.createElement('canvas').getContext('2d'); cx.font='800 52px "Anek Malayalam", sans-serif';
 const W=s=>Math.ceil(cx.measureText(s).width);
 const STOP=new Set(['പക്ഷേ','ഒരു','എന്നാൽ','എങ്കിലും','എന്റെ','നിന്റെ','അവന്റെ','തന്റെ','നീ','പിന്നെ','പിന്നീട്','അവൻ','അവന്റെ','അതുകൊണ്ട്','എല്ലാ','അതിലെ','എങ്കിലും','ഈ','ആ','ഒരു']);
 const PUNCT=/[,;:.?!]$/;
 const greedy=(t,mw)=>{const ws=t.split(' '),L=[];let cur='';for(const w of ws){const n=cur?cur+' '+w:w; if(W(n)<=mw||!cur)cur=n; else{L.push(cur);cur=w;}} if(cur)L.push(cur);return L;};
 // every split of the words into n lines (n0, or n0+1 when n0 is odd so that both cards get two lines), each <= maxw;
 // pick the best by reading rules (wording is never changed): no card/line ends on a word that belongs to the next one,
 // prefer breaks after punctuation, avoid one-word orphan lines, keep lines balanced
 const best=(t)=>{const ws=t.split(' '); const n0=greedy(t,maxw).length; let top=null;
  for(const n of [n0]){
   const rec=(i,lines)=>{ if(lines.length===n-1){ const last=ws.slice(i).join(' '); if(!last||W(last)>maxw) return; score([...lines,last]); return; }
    for(let j=i+1;j<ws.length;j++){ const ln=ws.slice(i,j).join(' '); if(W(ln)>maxw) break; rec(j,[...lines,ln]); } };
   const score=(L)=>{ let c=0; const w=L.map(W);
    L.forEach((ln,k)=>{ const last=ln.split(' ').pop(); if(k<L.length-1){ if(STOP.has(last)) c+=1000; if(PUNCT.test(ln)) c-=(k%2===1?500:200); } if(W(ln)<230) c+=400; });
    if(L.length%2===1&&L.length>1) c+=150;
    c+=Math.max(...w)-Math.min(...w);
    if(!top||c<top.c) top={c,L}; };
   rec(0,[]); }
  return top?top.L:greedy(t,maxw); };
 return texts.map((t,i)=>{ const L=force[i]||best(t); return {lines:L, w:L.map(W)}; });}"""
def split_chunk(c, t0, t1):
    ws = c.split(' '); best = None
    for j in range(1, len(ws)):
        l, r = ' '.join(ws[:j]), ' '.join(ws[j:]); cost = abs(len(l) - len(r)) - (40 if l[-1] in ',;:.?!' else 0)
        if best is None or cost < best[0]: best = (cost, l, r)
    _, l, r = best; tm = t0 + (t1 - t0) * len(l) / (len(l) + len(r))
    if t1 - t0 >= 1.8: tm = min(max(tm, t0 + 0.9), t1 - 0.9)   # floor: each half of an automatic split stays up at least 0.9 s (from Ep53)
    return (l, tm), (r, t1)
with sync_playwright() as p:
    b=p.chromium.launch(args=ARGS); pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    pg.goto('file://' + os.environ.get('SUBS_PAGE', '/home/claude/g11/ep88.html') + '?render=1'); pg.wait_for_function('window.__ready===true',timeout=90000)
    keys=list(ML)
    for rnd in range(4):   # cards whose text needs more than two lines are split in two; their end time is interpolated by character count
        items=[(k,i,c) for k in keys for i,c in enumerate(CHUNKS[k])]
        res=pg.evaluate(JS,[[c for _,_,c in items],MAXW,[None]*len(items)])
        bad_=[(it[0],it[1]) for it,rr in zip(items,res) if len(rr['lines'])>2]
        if not bad_: break
        for k in keys:
            nc=[]; ne=[]; prev=0
            for i,(c,e) in enumerate(zip(CHUNKS[k],ENDS[k])):
                if (k,i) in bad_: (l,tm),(r,te)=split_chunk(c,prev,e); nc+=[l,r]; ne+=[round(tm,2),e]; print('split',k,i,'->',l,'|',r)
                else: nc.append(c); ne.append(e)
                prev=e
            CHUNKS[k]=nc; ENDS[k]=ne
    # merge phase (added after the first Ep40 build had 55 cards, 14 under 1 s and two under 0.4 s): a card shorter than MINDUR is joined to its shorter neighbour when the joined text still fits in two lines of <= MAXW px
    MINDUR, MAXDUR = 1.0, 3.6
    fits = lambda text: len(pg.evaluate(JS, [[text], MAXW, [None]])[0]['lines']) <= 2
    for k in keys:
        changed = True
        while changed:
            changed = False; starts = [0] + ENDS[k][:-1]; durs = [e - s_ for s_, e in zip(starts, ENDS[k])]
            for i in sorted(range(len(durs)), key=lambda i: durs[i]):
                if durs[i] >= MINDUR: break
                for j in sorted([j for j in (i - 1, i + 1) if 0 <= j < len(durs)], key=lambda j: durs[j]):
                    lo, hi = min(i, j), max(i, j); text = CHUNKS[k][lo] + ' ' + CHUNKS[k][hi]
                    if durs[lo] + durs[hi] <= MAXDUR and fits(text):
                        print('merge', k, lo, hi, '->', text); CHUNKS[k][lo:hi + 1] = [text]; ENDS[k][lo:hi + 1] = [ENDS[k][hi]]; changed = True; break
                if changed: break
    items = [(k, i, c) for k in keys for i, c in enumerate(CHUNKS[k])]
    res = pg.evaluate(JS, [[c for _, _, c in items], MAXW, [None] * len(items)])
    b.close()
bad=[(it[0],it[1],rr['lines']) for it,rr in zip(items,res) if len(rr['lines'])>2]
print('TOO LONG:'); [print('  ',b) for b in bad]
cards=[]; widest=0
for k in keys:
    d=len(sf.read(f'/home/claude/vo/out_ep88/{k}.wav')[0])/sf.info(f'/home/claude/vo/out_ep88/{k}.wav').samplerate
    t0=PLACE[k]; ends=ENDS[k]; assert len(ends)==len(CHUNKS[k]); assert abs(ends[-1]-d)<.06,(k,ends[-1],d); prev=0
    for n,((kk,i,c),r) in enumerate([(it,rr) for it,rr in zip(items,res) if it[0]==k]):
        L=r['lines']; assert len(L)<=2,('more than 2 lines',k,L); widest=max(widest,max(r['w']))
        a=t0+prev; bb=t0+ends[n]; last=n==len(ends)-1
        cards.append({'a':round(a+(.03 if n else 0),2),'b':round(bb+((.3+HOLD.get(k,0)) if last else -.03),2),'t':'|'.join(L),'clip':k}); prev=ends[n]
        print(k,n,r['w'],'|'.join(L))
for x, y in zip(cards, cards[1:]): assert x['b'] <= y['a'] + 1e-6, ('overlap', x, y)
for k in keys: assert ' '.join(CHUNKS[k]) == ML[k].strip(), ('merged chunks do not rejoin to the approved text', k)
json.dump(cards,open(os.environ.get('SUBS_OUT','/home/claude/g11/src/subs88.json'),'w'),ensure_ascii=False,indent=0)
print(len(cards),'cards; widest line', widest)
