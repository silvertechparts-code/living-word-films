import subprocess, sys
from PIL import Image
F='ep79_out/LivingWord_Ep79_Exodus29_MorningAndEvening.mp4'; Q='ep79_qc/final'
T=[0.7,3.5,6.4,9.8, 12.9,15.6,18.2,21.5, 24.8,27.8,31.5,34.7, 37.0,40.2,43.2,46.5, 49.8,53.5,57.0,60.5, 62.5,65.0,68.5,71.0, 75.0,78.0,81.5,83.8, 85.8,86.6,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
