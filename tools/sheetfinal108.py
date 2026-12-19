import subprocess, sys
from PIL import Image
F='ep108_out/LivingWord_Ep108_Leviticus18_ProtectingTheFamily.mp4'; Q='ep108_qc/final'
sys.path.insert(0, '/home/claude/g11/tools_ep108'); import data108
B = data108.B; MID = [round((a + b) / 2, 1) for a, b in zip(B, B[1:])]
T = sorted(set(MID + [1.0, 19.6, 49.5, 88.0]))[:40]   # the shot midpoints (data108.B) and four extra moments
for k in range(5):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
