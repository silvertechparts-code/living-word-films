import subprocess, sys
from PIL import Image
F='ep102_out/LivingWord_Ep102_Leviticus12_AWayBackAfterBirth.mp4'; Q='ep102_qc/final'
sys.path.insert(0, '/home/claude/g11/tools_ep102'); import data102
B = data102.B; MID = [round((a + b) / 2, 1) for a, b in zip(B, B[1:])]
T = sorted(set(MID + [1.0, 14.0, 59.5, 88.0]))[:40]   # the shot midpoints (data102.B) and four extra moments
for k in range(5):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
