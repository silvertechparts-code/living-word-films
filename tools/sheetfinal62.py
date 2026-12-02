import subprocess, sys
from PIL import Image
F='ep62_out/LivingWord_Ep62_Exodus12_TheNightOfThePassover.mp4'; Q='ep62_qc/final'
T=[0.3,2.5,5.0,8.5, 11.0,13.5,15.5,17.5, 19.5,22.0,23.8,26.0, 28.7,30.5,32.5,34.8, 37.5,40.0,42.5,44.0, 46.5,49.3,51.0,53.5, 56.0,58.5,62.0,64.0, 68.5,75.0,86.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
