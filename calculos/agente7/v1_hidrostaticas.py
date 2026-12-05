import csv, numpy as np
f='/home/claude/Final_Project/calculos/agente3/salida_c03/offsets_semimangas.csv'
rows=list(csv.reader(open(f)))
hdr=rows[1]; data=rows[2:]
zl=[float(h.split('=')[1]) for h in hdr if h.startswith('y@z')]
secs=[]
for r in data:
    x=float(r[1]); zk=float(r[2]); yp=float(r[3]); zp=float(r[4]); yt=float(r[5]); zt=float(r[6])
    pts=[(0.0,zk),(yp,zp),(yt,zt)]
    for i,z in enumerate(zl):
        v=r[8+i]
        if v!='': pts.append((float(v),z))
    pts.sort(key=lambda p:(p[1],p[0]))
    secs.append((x,zk,pts))
T=0.98
def half(pts,z):
    zs=np.array([p[1] for p in pts]); ys=np.array([p[0] for p in pts])
    return float(np.interp(z,zs,ys))
def secprops(pts,zk,T):
    if zk>=T: return 0,0,0
    zz=np.linspace(zk,T,4001)
    yy=np.array([half(pts,z) for z in zz])
    A=2*np.trapezoid(yy,zz); Mz=2*np.trapezoid(yy*zz,zz)
    return A,Mz,yy[-1]
def run(T,rho=1.025,simpson=True):
    xs=np.array([s[0] for s in secs]); n=int(round(19.5/0.5))+1
    xs=xs[:n]
    A=np.zeros(n);Mz=np.zeros(n);yw=np.zeros(n)
    for i in range(n):
        A[i],Mz[i],yw[i]=secprops(secs[i][2],secs[i][1],T)
    # estaciones sobre flotacion: roda en 19.5 -> y=0
    def integ(f):
        # Simpson sobre 0..19 (38 intervalos) + trapecio ultimo
        s=np.sum(f[0:38:2]+4*f[1:39:2]+f[2:39:2])*0.5/3
        return s+0.5*(f[38]+f[39])*0.5
    V=integ(A); LCB=integ(A*xs)/V; KB=integ(Mz)/V
    Awp=integ(2*yw); LCF=integ(2*yw*xs)/Awp
    IT=integ(2/3*yw**3); IL=integ(2*yw*xs**2)-Awp*LCF**2
    BMt=IT/V; BMl=IL/V
    Am=A.max(); Lw=19.5; bwl=2*yw.max()
    return dict(V=V,Delta=V*rho,Delta1=V*1.0,LCB=LCB,KB=KB,Awp=Awp,LCF=LCF,BMt=BMt,KMt=KB+BMt,BMl=BMl,Am=Am,bwl=bwl,
      CB=V/(Lw*bwl*T),CP=V/(Am*Lw),CWP=Awp/(Lw*bwl),CM=Am/(bwl*T),TPC=Awp*rho/100,MTC=rho*IL/(100*Lw) if False else rho*IL/(100*Lw))
if __name__=='__main__':
    r=run(T); import json,os; json.dump(r,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hidro.json'),'w'))
    for k,v in r.items(): print(f'{k:8s} {v:10.4f}')
    # T para delta 34.884 agua dulce
    from scipy.optimize import brentq
    Tf=brentq(lambda t:run(t)['V']*1.0-34.884,0.9,1.1); print('T agua dulce para 34.884 t',Tf)
    Tm=brentq(lambda t:run(t)['V']*1.025-35.80,0.9,1.1); print('T mar para 35.80 t',Tm, run(Tm)['LCB'])
    print('T mar para 35.38', brentq(lambda t:run(t)['V']*1.025-35.38,0.9,1.1))
    print('T mar para 32.31', brentq(lambda t:run(t)['V']*1.025-32.31,0.8,1.1), run(0.953)['LCB'])
