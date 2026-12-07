import subprocess, sys
from PIL import Image
F='ep84_out/LivingWord_Ep84_Exodus34_GraciousAndMerciful.mp4'; Q='ep84_qc/final'
T=[1.0,3.5,6.4,9.1, 12.0,15.3,17.5,20.6, 24.4,27.8,30.6,33.2, 36.6,39.6,43.2,46.0, 47.1,48.2,50.9,53.7, 55.7,59.0,61.5,64.0, 67.0,70.0,73.5,77.0, 80.5,83.5,86.0,89.0]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
