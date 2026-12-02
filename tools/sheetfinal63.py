import subprocess, sys
from PIL import Image
F='ep63_out/LivingWord_Ep63_Exodus13_TheLongerRoad.mp4'; Q='ep63_qc/final'
T=[0.3,2.5,5.0,8.5, 11.3,13.5,15.5,18.2, 20.5,23.0,25.5,29.0, 32.5,35.5,38.0,40.5, 43.0,45.5,47.5,49.5, 51.0,52.5,54.5,56.2, 58.0,59.8,62.0,64.0, 68.5,75.0,86.0,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
