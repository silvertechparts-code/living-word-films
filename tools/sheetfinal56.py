import subprocess, sys
from PIL import Image
F='ep56_out/LivingWord_Ep56_Exodus6_IWillFreeYou.mp4'; Q='ep56_qc/final'
T=[0.3,2.0,4.5,8.5, 11.0,14.0,17.5,20.5, 24.5,29.0,32.4,35.7, 39.3,42.5,45.5,48.5, 51.2,53.6,57.6,59.8, 61.5,64.0,67.0,69.5, 72.0,75.0,79.5,82.0, 84.5,85.6,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
