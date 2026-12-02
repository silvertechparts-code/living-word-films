import subprocess, sys
from PIL import Image
F='ep58_out/LivingWord_Ep58_Exodus8_PharaohsPromises.mp4'; Q='ep58_qc/final'
T=[0.3,2.5,5.0,8.5, 11.0,13.0,16.0,19.0, 22.9,24.5,26.5,28.7, 31.0,34.0,36.5,38.5, 40.5,43.5,46.0,49.0, 52.0,55.0,57.0,59.0, 61.0,64.0,68.5,72.0, 75.0,80.0,86.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
