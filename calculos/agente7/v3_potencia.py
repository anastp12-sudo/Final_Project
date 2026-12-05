import numpy as np
from scipy.optimize import fsolve, brentq
g=9.80665; rho=1025.0; nu=1.1883e-6; kn=0.514444
b=5.15; beta_d=19.14; Lw=19.5; eps=np.radians(9.9); zeje=0.35; B=6.0; hcab=2.0
CA=0.0004; apend=0.12
def cf(Re): return 0.075/(np.log10(Re)-2)**2
def sav(W_t,lcg,vcg,Vkn=21.0):
    V=Vkn*kn; W=W_t*1000*g; Cv=V/np.sqrt(g*b); bt=np.radians(beta_d)
    def eq(x):
        td,lam,T=abs(x[0])+1e-6,abs(x[1])+1e-6,x[2]; tau=np.radians(td)
        CL0=td**1.1*(0.012*lam**0.5+0.0055*lam**2.5/Cv**2)
        CLb=CL0-0.0065*beta_d*CL0**0.6
        N=0.5*rho*V**2*b**2*CLb
        lcp=lam*b*(0.75-1/(5.21*Cv**2/lam**2+2.39))
        a0=0.012*np.sqrt(lam)*td**1.1
        V1=V*np.sqrt(1-(a0-0.0065*beta_d*a0**0.6)/(lam*np.cos(tau)))
        Re=V1*lam*b/nu; S=lam*b**2/np.cos(bt)
        Rf=0.5*rho*V1**2*S*(cf(Re)+CA)
        zp=0.25*b*np.tan(bt)
        Fx=T*np.cos(eps)-Rf-W*np.sin(tau)
        Fz=N+T*np.sin(eps)-W*np.cos(tau)
        M=N*(lcp-lcg)-Rf*(vcg-zp)+T*(vcg-zeje)*np.cos(eps)
        return [Fx/W,Fz/W,M/(W*b)],dict(tau=td,lam=lam,T=T,N=N,Rf=Rf,V1=V1,S=S)
    for t0 in (3,5,7):
        for l0 in (2,3,4):
            s=fsolve(lambda x:eq(x)[0],[t0,l0,0.15*W],full_output=True)
            if s[2]==1 and max(abs(np.array(eq(s[0])[0])))<1e-7: break
        else: continue
        break
    r=eq(s[0])[1]; tau=np.radians(r['tau'])
    Lk=r['lam']*b+b*np.tan(bt)/(2*np.pi*np.tan(tau))
    Rc=r['N']*np.sin(tau)+r['Rf']*np.cos(tau)
    Raire=0.5*1.225*V**2*0.8*(0.9*B*hcab*2.0+0.5*B*1.0)
    Rt=Rc*(1+apend)+Raire
    return dict(tau=r['tau'],lam=r['lam'],Lk=Lk,Rc=Rc/1e3,Rt=Rt/1e3,PE=Rt*V/1e3,Rf=r['Rf']/1e3,Raire=Raire/1e3)
def sav_acot(W,lcg,vcg,Vkn=21.0):
    s=sav(W,lcg,vcg,Vkn)
    if s['Lk']<=Lw: s['acot']=False; return s
    x=brentq(lambda x:sav(W,x,vcg,Vkn)['Lk']-Lw,0.25*Lw,lcg)
    s=sav(W,x,vcg,Vkn); s['acot']=True; s['lcg_eq']=x; return s
if __name__=='__main__':
    W,lcg,vcg=35.799,8.190,1.822
    sl=sav(W,lcg,vcg); print('libre',sl)
    s=sav_acot(W,lcg,vcg); print('acot',s)
    for eo in (0.58,0.62):
        PD=s['PE']/eo; PB=PD/(0.98*0.97); PBs=PB*1.15; MCR=PBs/0.9
        print(f'eta_o {eo}: PB calma {PB:.0f} serv {PBs:.0f} MCRreq {MCR:.0f} ({100*(MCR/1038-1):+.1f} %), MCR min 4.11 {PB/0.9:.0f}')
    s=s; PB=s['PE']/0.58/(0.98*0.97)
    print('--- consumo')
    q=PB*1.15*0.215/0.85; print('L/h',q,'L/MN',q/21,'aut MN',4083/(q/21),'con reserva',4083/(q/21)/1.2,'L req',300*1.2*q/21)
    qe=(s['PE']/0.62/(0.98*0.97))*0.205/0.85; print('esperado L/h',qe,'L/MN',qe/21)
    # velocidad al 90 % MCR: potencia freno disponible 0.9*1038 /1.15?  (A4: 'calma' y 'con +15%')
    for nm,fac in (('calma',1.0),('servicio',1.15)):
        Pav=0.9*1038/fac
        f=lambda v:(lambda r:r['PE']/0.58/(0.98*0.97))(sav_acot(W,lcg,vcg,v))-Pav
        print('V al 90% MCR',nm,brentq(f,18,28))
