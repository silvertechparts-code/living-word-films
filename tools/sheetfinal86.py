import subprocess, sys
from PIL import Image
F='ep86_out/LivingWord_Ep86_Exodus36_MoreThanEnough.mp4'; Q='ep86_qc/final'
sys.path.insert(0, '/home/claude/g11/tools_ep86'); import data86
B = data86.B; MID = [round((a + b) / 2, 1) for a, b in zip(B, B[1:])]
T = sorted(set(MID + [1.0, 24.0, 33.9, 51.6, 61.2, 66.0, 77.0, 88.0]))[:32]   # the 25 shot midpoints (data86.B) and eight extra moments: opening, the hush, 'enough', 'gold', two reflection moments, the question
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
