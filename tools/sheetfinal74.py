import subprocess, sys
from PIL import Image
F='ep74_out/LivingWord_Ep74_Exodus24_ACovenantSealed.mp4'; Q='ep74_qc/final'
T=[0.7,2.8,5.7,8.5, 11.5,14.5,17.4,20.5, 23.9,26.6,30.3,33.0, 37.5,39.9,41.5,44.2, 46.5,49.3,51.5,54.8, 56.6,58.8,60.2,62.0, 66.0,72.0,76.0,78.5, 82.0,86.0,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
