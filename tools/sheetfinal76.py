import subprocess, sys
from PIL import Image
F='ep76_out/LivingWord_Ep76_Exodus26_VeilAndTent.mp4'; Q='ep76_qc/final'
T=[0.7,2.8,5.7,8.5, 11.5,14.8,18.5,21.0, 23.9,27.5,30.3,33.0, 36.0,38.2,41.0,44.2, 46.5,48.2,50.5,52.5, 55.5,57.5,59.5,61.0, 66.0,72.0,77.0,80.5, 83.5,86.5,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
