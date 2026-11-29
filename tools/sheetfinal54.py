import subprocess, sys
from PIL import Image
F='ep54_out/LivingWord_Ep54_Exodus4_SendSomeoneElse.mp4'; Q='ep54_qc/final'
T=[0.3,2.5,5.0,6.8, 9.4,12.7,14.0,16.2, 18.9,21.1,25.2,29.6, 31.9,34.3,37.6,41.3, 44.3,47.4,49.0,51.1, 54.0,58.0,60.0,63.0, 67.0,70.0,73.0,76.0, 79.0,82.0,85.6,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
