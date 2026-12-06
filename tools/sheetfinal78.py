import subprocess, sys
from PIL import Image
F='ep78_out/LivingWord_Ep78_Exodus28_NamesOnHisHeart.mp4'; Q='ep78_qc/final'
T=[0.7,3.5,7.5,10.8, 14.0,17.3,20.0,22.5, 25.5,28.5,31.5,35.0, 40.0,44.0,47.5,50.5, 53.0,55.5,58.0,60.5, 62.5,65.0,68.5,71.0, 75.0,78.0,81.5,83.8, 85.8,86.6,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
