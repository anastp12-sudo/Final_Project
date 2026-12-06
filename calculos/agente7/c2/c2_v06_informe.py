"""C2-V22..: verificacion del informe C2 (B5-100, P/D 1,307, 770 rpm). Independiente (usa mi serie B y mi Savitsky).
Uso: python3 -I c2_v06_informe.py"""
import os, sys, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_serieB as B
out=[]
def P(s=""): print(s); out.append(s)
RHO=1025.; KN=0.514444; D=0.9; Z=5; I=2.467; MCR=551.; ETAM=0.951; PSI=0.966; RUG=0.97
PD=1.307; AE=1.00; w=-0.017; t=0.020; etaR=0.85/0.964
Rs={"prueba":39.7,"servicio":45.7,"severo":47.6}
def op(R,PDv=PD,AEv=AE,i=I,w=w,t=t,etaR=etaR,psi=PSI):
    T=R*1e3/(2*(1-t)); V=21*KN
    n=brentq(lambda n:B.kt(V*(1-w)/(n*D),PDv,AEv,Z)*RHO*n**2*D**4-T,6,20); J=V*(1-w)/(n*D)
    Q=B.kq(J,PDv,AEv,Z)*RHO*n**2*D**5; PB=2*np.pi*n*Q/(etaR*psi*RUG)/ETAM
    return dict(T=T/1e3,n=n*60,nm=n*60*i,J=J,e0=B.eta0(J,PDv,AEv,Z),PB=PB/1e3,Qm=PB/(2*np.pi*n*60*i/60))
P("== A. Helice B5-100 P/D 1,307: abierta ==")
J0=B.J0(PD,AE,Z); Js=np.linspace(0.3,1.3,2001); e=[B.eta0(j,PD,AE,Z) for j in Js]; k=int(np.argmax(e))
P(f"J0 {J0:.3f} (inf 1,35); eta0 max {e[k]:.3f} a J {Js[k]:.2f} (inf 0,705 a 1,08); KT0 {B.kt(0,PD,AE,Z):.4f} 10KQ0 {10*B.kq(0,PD,AE,Z):.4f} (inf 0,664 / 1,280)")
P("== B. Regimen 21 kn (canonico w -0,017 t 0,020 etaR 0,882) ==")
for k_,R in Rs.items():
    r=op(R); P(f"{k_}: T {r['T']:.2f} kN; n_hel {r['n']:.0f}; n_mot {r['nm']:.0f} ({r['nm']/19:.1f} %); J {r['J']:.3f}; eta0 {r['e0']:.4f}; con psi*rug {r['e0']*PSI*RUG:.3f}; PB {r['PB']:.1f} kW = {r['PB']/MCR*100:.1f} % MCR; Q {r['Qm']:.0f} N.m = {r['Qm']/2971*100:.0f} % limite caja; P_E/P_B total {429/(2*r['PB']):.3f}")
P("banda P 0,82-0,88 (etaR=P/etaH, mismo rpm):")
for k_,R in Rs.items():
    rr=[op(R,etaR=p/0.964)['PB'] for p in (0.88,0.82)]; P(f"  {k_}: {rr[0]:.0f}-{rr[1]:.0f} kW = {rr[0]/MCR*100:.0f}-{rr[1]/MCR*100:.0f} % MCR")
P("== C. Sensibilidad severo (tabla 9.3.1) ==")
Rsev=47.6
for lab,kw,f in (("canon",{},1),("caso M w0 t.026",dict(w=0,t=0.026),1),("Holtrop w.019 t.032",dict(w=0.019,t=0.032),1),("t .07 w0",dict(w=0,t=0.07),1),("t .12 w0",dict(w=0,t=0.12),1),("R x0,9",{},0.9),("R x1,1",{},1.1),("R x1,2",{},1.2)):
    r=op(Rsev*f,**kw); P(f"  {lab}: {r['nm']:.0f} rpm ({r['nm']/19:.1f} %), PB {r['PB']:.0f} kW = {r['PB']/MCR*100:.0f} %")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import c2_v03_operacion as V3
Rt=V3.Rtot; k=39.7/Rt(21); Qmax=V3.Qmax
n=1900/I/60
tV=lambda V: np.interp(V,[0,12,16,20,21,22,24,26],[.08,.08,.038,.023,.020,.018,.015,.014])
wV=lambda V: np.interp(V,[0,12,16,20,21,22,24,26],[0,-.004,-.004,-.015,-.017,-.019,-.022,-.022])
P("== D. Vmax a 100 % rpm (canonico: w,t(V) NPL, etaR .882, psi, rug .97); R(V) mi curva escalada a 39,70 ==")
for lab,mar,suc in (("calma limpio",0,False),("+15 %",0.15,False),("+15 % + sucio",0.15,True)):
    f=lambda V: 2*(1-tV(V))*B.kt(V*(1-wV(V))*KN/(n*D),PD,AE,Z)*RHO*n**2*D**4/1e3-k*Rt(V,mar,suc)
    Vm=brentq(f,15,27); J=Vm*(1-wV(Vm))*KN/(n*D); PB=2*np.pi*n*B.kq(J,PD,AE,Z)*RHO*n**2*D**5/(etaR*PSI*RUG)/ETAM/1e3
    P(f"  {lab}: Vmax {Vm:.2f} kn; PB {PB:.0f} kW = {PB/MCR*100:.0f} % MCR  (inf 22,24 / 21,30 / 21,00; 69 % calma)")
P("== E. Performance (par maximo [EST]; t,w NPL aproximados, etaR .882, psi, rug) ==")
for Vk in (0,1,2,4,6,8,10,12,14,16,18,20,21,22,24,26):
    tt,ww=tV(Vk),wV(Vk)
    Qmot=lambda nh:B.kq(Vk*(1-ww)*KN/(nh*D),PD,AE,Z)*RHO*nh**2*D**5/(etaR*PSI*RUG)/(I*ETAM)
    try: nh=brentq(lambda nh:Qmot(nh)-Qmax(nh*60*I),3,n)
    except ValueError: nh=n
    nh=min(nh,n); J=Vk*(1-ww)*KN/(nh*D); T=B.kt(J,PD,AE,Z)*RHO*nh**2*D**4/1e3
    Q=Qmot(nh); PBm=Q*2*np.pi*nh*60*I/60/1e3
    P(f"  V {Vk}: n_hel {nh*60:.0f}; J {J:.2f}; T {T:.1f}; Tn {2*T*(1-tt):.1f}; Qm {Q:.0f}; PB {PBm:.0f} = {PBm/MCR*100:.0f} % MCR; Rcalma {k*Rt(Vk) if Vk>0 else 0:.1f}")
P("== F. Bollard B5-100 ==")
KT0,KQ0=B.kt(0,PD,AE,Z),B.kq(0,PD,AE,Z)
for X in (1.0,PSI*RUG,etaR*PSI*RUG):
    nb=brentq(lambda n_:KQ0*RHO*n_**2*D**5/X/(I*ETAM)-Qmax(n_*60*I),4,14); Tb=KT0*RHO*nb**2*D**4/1e3
    Pabs=2*np.pi*nb*KQ0*RHO*nb**2*D**5/X/ETAM/1e3
    P(f"  divisor {X:.3f}: n {nb*60:.0f}; T {Tb:.1f}; neto {2*Tb:.1f}/{2*Tb*.84:.1f}; PB/motor {Pabs:.0f} kW; N/bhp {2*Tb*1e3/(2*Pabs*1.341):.0f}")
P("== G. MCR tabla 7.2.1 ==")
f=lambda PE,e0,p,em=ETAM: PE*1.15/(0.9*e0*p*em)
P(f"  central {f(429,.62,.85):.0f}; PE416 {f(416,.62,.85):.0f}; PE442 {f(442,.62,.85):.0f}; e0 .58 {f(429,.58,.85):.0f}; .66 {f(429,.66,.85):.0f}; .648 {f(429,.648,.85):.0f} (informe 1 068); P .82 {f(429,.62,.82):.0f}; P .88 {f(429,.62,.88):.0f}; etaM .94 {f(429,.62,.85,.94):.0f}; .97 {f(429,.62,.85,.97):.0f}")
P(f"  banda 962/1249: {f(416,.66,.88):.0f} / {f(442,.58,.82):.0f}; control 410*2*1.15/.9 = {410*2*1.15/.9:.0f}; cobertura 1102/1046.5: {(1102/f(429,.648,.85)-1)*100:.1f} %; 1102/1068 {(1102/1068-1)*100:.1f} %")
P(f"  tabla cobertura: "+"; ".join(f"{x:.1f}" for x in [(1102/v-1)*100 for v in (1094,1061,1127,1170,1028,1068,1134,1057,1107,1073)]))
P("== H. Autonomia ==")
P(f"  956/868 = {956/868:.4f}; 413/1.101 = {413/(956/868):.0f}; 344/1.101 = {344/(956/868):.0f}")
P("== I. Candidatos B (i 2,250, P/D 1,158) y C (i 2,029, P/D 1,015), severo ==")
for lab,pd_,i_ in (("A",1.307,2.467),("B",1.158,2.250),("C",1.015,2.029)):
    rr=[]
    for Rn in (39.7,45.7,47.6):
        # P/D ajustado para que severo = 100 % rpm
        pass
    # hallar P/D tal que severo = 1900 rpm
    g=lambda pd:op(47.6,PDv=pd,i=i_)['nm']-1900
    pdx=brentq(g,0.8,1.5); r=[op(R,PDv=pdx,i=i_) for R in (39.7,45.7,47.6)]
    P(f"  {lab}: P/D resuelto {pdx:.3f} (inf {pd_}); eta0 prueba c/psi,rug {r[0]['e0']*PSI*RUG:.3f}; %rpm "+" / ".join(f"{x['nm']/19:.1f}" for x in r)+"; PB "+" / ".join(f"{x['PB']:.0f}" for x in r)+"; %MCR "+" / ".join(f"{x['PB']/MCR*100:.0f}" for x in r))
P("== J. M1 a otras V (tabla 3.1) ==")
for Vk in (14,16,18,20,22,24,26): P(f"  {Vk}: M1 {V3.Rcasco(Vk*KN):.1f} kN")
P("== K. 10.4.1/9.3.2 ==")
P(f"  dV por 1 % rpm: ver C; R x1,05 Vmax libre")
open(os.path.join(H,"salida","c2_v06_informe.txt"),"w").write("\n".join(out)+"\n")
