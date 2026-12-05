import subprocess, sys
from PIL import Image
F='ep73_out/LivingWord_Ep73_Exodus23_NotWithTheCrowd.mp4'; Q='ep73_qc/final'
T=[0.7,2.8,5.7,9.2, 12.4,15.7,18.4,21.4, 23.5,25.3,29.1,32.5, 35.2,38.1,41.1,44.3, 48.6,52.0,55.0,57.5, 60.0,62.0,64.5,68.0, 71.0,75.0,78.0,81.5, 84.0,86.0,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
