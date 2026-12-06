import subprocess, sys
from PIL import Image
F='ep77_out/LivingWord_Ep77_Exodus27_KeepTheLampLit.mp4'; Q='ep77_qc/final'
T=[0.7,3.5,7.5,10.8, 14.0,17.3,20.0,23.2, 25.5,28.0,30.5,34.0, 37.3,39.8,42.0,45.5, 47.5,50.5,54.0,57.5, 60.0,62.0,66.0,70.0, 72.0,77.0,80.5,83.5, 85.8,86.5,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
