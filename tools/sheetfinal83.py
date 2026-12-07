import subprocess, sys
from PIL import Image
F='ep83_out/LivingWord_Ep83_Exodus33_FaceToFace.mp4'; Q='ep83_qc/final'
T=[1.4,4.2,7.3,10.2, 12.2,14.2,16.8,19.5, 22.8,25.9,28.9,31.5, 33.8,36.9,39.9,43.0, 46.6,50.5,53.8,56.6, 60.5,62.5,65.0,68.5, 71.0,75.0,78.0,81.5, 83.8,85.8,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,690),Image.LANCZOS))
    M=Image.new('RGB',(380*4,690*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*690))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
