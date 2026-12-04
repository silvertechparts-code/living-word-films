import subprocess, sys
from PIL import Image
F='ep66_out/LivingWord_Ep66_Exodus16_BreadFromHeaven.mp4'; Q='ep66_qc/final'
T=[0.3,2.5,5.0,8.0, 11.5,14.5,17.5,19.5, 21.0,24.5,28.0,31.5, 34.5,37.5,40.0,42.5, 45.0,47.5,50.0,51.5, 53.0,55.0,57.5,59.8, 62.0,66.0,68.5,75.0, 80.0,84.0,86.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,660),Image.LANCZOS))
    M=Image.new('RGB',(380*4,660*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*660))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
