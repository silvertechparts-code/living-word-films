import subprocess, sys
from PIL import Image
F='ep57_out/LivingWord_Ep57_Exodus7_TheNileTurnsToBlood.mp4'; Q='ep57_qc/final'
T=[0.3,2.5,5.0,8.5, 12.0,14.0,17.5,21.0, 24.5,30.5,36.5,40.5, 42.5,43.6,45.0,47.5, 50.4,51.8,53.8,56.5, 58.5,59.8,61.5,64.0, 67.0,72.0,79.5,82.0, 84.5,85.6,88.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
