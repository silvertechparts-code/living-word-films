import subprocess, sys
from PIL import Image
F='ep51_out/LivingWord_Ep51_Exodus1_TheMidwivesWhoSaidNo.mp4'; Q='ep51_qc/final'
T=[0.3,2.5,5.0,7.6, 9.5,11.5,14.0,16.8, 18.5,21.0,24.0,27.5, 31.0,34.5,37.5,39.5, 42.0,45.0,48.5,52.0, 55.0,58.0,60.0,63.0, 67.0,70.0,73.0,76.0, 79.0,82.0,85.6,89.4]
for k in range(4):
    ims=[]
    for t in T[k*8:(k+1)*8]:
        p=f'{Q}/f_{t:05.1f}.png'
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',F,'-frames:v','1',p],check=True)
        ims.append(Image.open(p).convert('RGB').resize((380,640),Image.LANCZOS))
    M=Image.new('RGB',(380*4,640*2))
    for i,im in enumerate(ims): M.paste(im,((i%4)*380,(i//4)*640))
    M.save(f'{Q}/final_sheet_{k+1}.png'); print('sheet',k+1,T[k*8:(k+1)*8])
