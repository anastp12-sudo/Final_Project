"""A7 C0-CL: Savitsky acotado propio (sin importar A3/A4) -> R, PE, tau, MCR, consumo, autonomia, V al 90 % MCR, eje eps/psi. python3 -I cl_potencia.py"""
import numpy as np, json
from scipy.optimize import fsolve, brentq
g=9.80665; rho=1025.0; nu=1.1883e-6; kn=0.514444
b=5.15; beta_d=19.14; Lw=19.5; zeje=0.35; B=6.0; hcab=2.0; CA=0.0004; apend=0.12
def cf(Re): return 0.075/(np.log10(Re)-2)**2
def sav(W_t,lcg,vcg,Vkn=21.0,eps_d=9.25,apend=apend,aire=True):
    eps=np.radians(eps_d); V=Vkn*kn; W=W_t*1000*g; Cv=V/np.sqrt(g*b); bt=np.radians(beta_d)
    def eq(x):
        td,lam,T=abs(x[0])+1e-6,abs(x[1])+1e-6,x[2]; tau=np.radians(td)
        CL0=td**1.1*(0.012*lam**0.5+0.0055*lam**2.5/Cv**2); CLb=CL0-0.0065*beta_d*CL0**0.6
        N=0.5*rho*V**2*b**2*CLb; lcp=lam*b*(0.75-1/(5.21*Cv**2/lam**2+2.39))
        a0=0.012*np.sqrt(lam)*td**1.1; V1=V*np.sqrt(1-(a0-0.0065*beta_d*a0**0.6)/(lam*np.cos(tau)))
        Re=V1*lam*b/nu; S=lam*b**2/np.cos(bt); Rf=0.5*rho*V1**2*S*(cf(Re)+CA); zp=0.25*b*np.tan(bt)
        return [(T*np.cos(eps)-Rf-W*np.sin(tau))/W,(N+T*np.sin(eps)-W*np.cos(tau))/W,(N*(lcp-lcg)-Rf*(vcg-zp)+T*(vcg-zeje)*np.cos(eps))/(W*b)],dict(tau=td,lam=lam,T=T,N=N,Rf=Rf)
    for t0 in (3,5,7):
        for l0 in (2,3,4):
            s=fsolve(lambda x:eq(x)[0],[t0,l0,0.15*W],full_output=True)
            if s[2]==1 and max(abs(np.array(eq(s[0])[0])))<1e-7: break
        else: continue
        break
    r=eq(s[0])[1]; tau=np.radians(r['tau']); Lk=r['lam']*b+b*np.tan(bt)/(2*np.pi*np.tan(tau))
    Rc=r['N']*np.sin(tau)+r['Rf']*np.cos(tau); Ra=0.5*1.225*V**2*0.8*(0.9*B*hcab*2.0+0.5*B*1.0) if aire else 0
    Rt=Rc*(1+apend)+Ra
    return dict(tau=r['tau'],lam=r['lam'],Lk=Lk,Rc=Rc/1e3,Raire=Ra/1e3,Rt=Rt/1e3,PE=Rt*V/1e3)
def sav_acot(W,lcg,vcg,Vkn=21.0,**k):
    s=sav(W,lcg,vcg,Vkn,**k)
    if s['Lk']<=Lw: s['acot']=False; return s
    x=brentq(lambda x:sav(W,x,vcg,Vkn,**k)['Lk']-Lw,0.25*Lw,lcg); s=sav(W,x,vcg,Vkn,**k); s['acot']=True; s['lcg_eq']=x; return s
if __name__=='__main__':
    W,lcg,vcg=32.906,8.193,1.787
    for eps in (7.85,9.25):
        for ap,ai,nm in ((0.0,False,'solo casco (Rc)'),(0.12,False,'+12 % apendices'),(0.12,True,'+12 % apend. + aire')):
            s=sav_acot(W,lcg,vcg,eps_d=eps,apend=ap,aire=ai)
            print(f'eps {eps} {nm:22s}: tau {s["tau"]:.2f} lam {s["lam"]:.2f} Lk {s["Lk"]:.2f} acot {s["acot"]} Rt {s["Rt"]:.1f} kN PE {s["PE"]:.0f} kW')
    ep=9.25
    # busqueda de la combinacion que reproduce A4 (R 38,5 / PE 416 / tau 3,89)
    s=sav_acot(W,lcg,vcg,eps_d=ep); PE=s['PE']; print('base A7 (eps 9,25, +12 %, aire):',s)
    etaS=0.98*0.97; eo=0.58; ms=1.15
    PB=PE/eo/etaS; PBs=PB*ms; MCR=PBs/0.9
    print(f'PB calma {PB:.0f} PB serv {PBs:.0f} MCRreq {MCR:.0f} (instalada 1102: +{100*(1102/MCR-1):.1f} %)')
    q=PBs*0.215/0.85; print(f'consumo diseno {q:.1f} L/h = {q/21:.3f} L/MN; necesario 300 MN x1,2 = {300*1.2*q/21:.0f} L; reserva real {100*(4315/(300*q/21)-1):.1f} %; autonomia {4315/(q/21):.0f} MN ({4315/(q/21)/1.2:.0f} con 20 %); % MCR {100*PBs/1102:.1f}')
    qe=PB*0.205/0.85; print(f'esperado {qe:.1f} L/h = {qe/21:.2f} L/MN; rinde {4315/(qe/21):.0f} MN')
    for eo in (0.55,0.58,0.62,0.65): print(' eta_o',eo,'MCRreq',round(PE/eo/etaS*ms/0.9))
    for nm,fac in (('calma',1.0),('servicio +15 %',1.15)):
        Pav=0.9*1102/fac; f=lambda v:sav_acot(W,lcg,vcg,v,eps_d=ep)['PE']/eo_/etaS-Pav
        for eo_ in (0.55,0.58,0.62):
            print(f' V al 90 % MCR {nm} eta_o {eo_}: {brentq(f,18,30):.1f} kn')
    # reserva con 14.33 t + rosca 10 %: solo masa mayor (Delta 37.81, LCG 8.262, KG 1.761)
    s2=sav_acot(37.81,8.262,1.761,eps_d=ep); PBs2=s2['PE']/0.58/etaS*1.15; print('Extremo 14,33 t+10 %%: PE %.0f MCRreq %.0f res %.1f %%'%(s2['PE'],PBs2/0.9,100*(4315/(300*PBs2*0.215/0.85/21)-1)))
    # eje
    br=np.array([6.5,1.1,0.8688460923531137]); hub=np.array([1.3,1.75,0.152]); d=br-hub
    eps3=np.degrees(np.arctan2(d[2],np.hypot(d[0],d[1]))); epsxz=np.degrees(np.arctan2(d[2],d[0])); plan=np.degrees(np.arctan2(d[1],d[0]))
    print(f'eje: eps 3D {eps3:.2f} eps x-z {epsxz:.2f} planta {plan:.2f}')
    for tau in (s['tau'],3.89):
        psi=np.degrees(np.arccos(np.cos(np.radians(eps3+tau))*np.cos(np.radians(plan))))
        print(f' tau {tau:.2f}: eps_din {eps3+tau:.2f} psi {psi:.2f}')
    for tau in (s['tau'],):
        ast=np.degrees(np.arctan(0.0066))
