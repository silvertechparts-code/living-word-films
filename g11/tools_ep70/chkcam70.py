import math, sys
sys.argv=['x']
exec(open('/home/claude/g11/tools_ep70/cams70.py').read())
SINP=(7.2,-.6); SIR=5.0; SIH=4.6
def sinH(x,z):
    dx=(x-SINP[0])*.9; dz=z-SINP[1]; d=math.hypot(dx,dz)/SIR
    return 0 if d>=1 else SIH*(1-d)**1.3
for n,ks in CAMS.items():
    out=[]
    for (t0,t,x,z,hy,az,el,w,dy) in ks:
        dist=3.85*w; a=math.radians(az); e=math.radians(el)
        cx=x+dist*math.sin(a)*math.cos(e); cz=z+dist*math.cos(a)*math.cos(e); cy=.3+hy+dist*math.sin(e)
        r=math.hypot(cx,cz); mh=sinH(cx,cz)
        flag=[]
        if cy<mh+.3: flag.append('INSIDE-MOUNTAIN(h%.1f)'%mh)
        if r>13.5: flag.append('r=%.1f'%r)
        out.append('(%.1f,%.1f,y%.1f) %s'%(cx,cz,cy,' '.join(flag)))
    print(n,' -> '.join(out))
