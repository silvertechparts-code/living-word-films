import subprocess, sys
from PIL import Image
F='ep85_out/LivingWord_Ep85_Exodus35_GiftsFromTheHeart.mp4'; Q='ep85_qc/final'
T=[1.0,3.2,6.2,8.8, 10.6,13.0,15.4,18.2, 20.7,22.7,24.4,26.1, 28.7,31.6,34.0,36.4, 39.4,42.2,44.6,46.8, 49.4,53.3,57.0,59.2, 61.6,65.0,69.0,73.0, 77.0,81.0,84.0,88.0]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
