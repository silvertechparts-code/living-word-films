import subprocess, sys
from PIL import Image
F='ep81_out/LivingWord_Ep81_Exodus31_HandsThatMake.mp4'; Q='ep81_qc/final'
T=[1.2,3.9,7.3,10.6, 13.5,16.9,19.1,20.9, 23.7,27.4,30.4,32.7, 35.9,39.0,42.6,46.6, 49.8,52.8,55.0,56.5, 60.8,62.5,65.0,68.5, 71.0,75.0,78.0,81.5, 83.8,85.8,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
