import subprocess, sys
from PIL import Image
F='ep71_out/LivingWord_Ep71_Exodus21_LawsAndThePowerless.mp4'; Q='ep71_qc/final'
T=[0.7,2.5,5.0,8.0, 10.5,13.0,15.0,18.0, 20.5,23.5,26.5,29.5, 31.2,34.5,37.5,40.0, 42.9,44.5,46.5,48.2, 50.5,52.8,54.8,56.7, 58.5,60.0,62.0,66.0, 75.0,80.0,86.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
