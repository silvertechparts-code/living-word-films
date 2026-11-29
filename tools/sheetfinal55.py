import subprocess, sys
from PIL import Image
F='ep55_out/LivingWord_Ep55_Exodus5_NoMoreStraw.mp4'; Q='ep55_qc/final'
T=[0.3, 2.5, 5.0, 6.8, 9.4, 11.0, 12.7, 15.5, 18.9, 21.8, 25.2, 29.2, 32.8, 36.8, 40.0, 41.0, 45.3, 49.0, 53.2, 57.2, 59.8, 61.5, 64.0, 67.0, 69.5, 72.0, 75.0, 79.5, 82.0, 85.6, 88.0, 89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
