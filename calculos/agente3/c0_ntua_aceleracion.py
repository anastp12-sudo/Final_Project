"""Estimacion ORDEN DE MAGNITUD de la aceleracion vertical RMS en el puesto de mando (Ord. 4-17, 4.3.3.2: <= 0,275 g, mar de proa,
Hs 4 m, a 60-80 % de v_min = 4*sqrt(Lw) kn) con los RAO de aceleracion en olas regulares de la serie NTUA (NTUA_3, Figs. 10, 28, 46).
RAO_a = a*Lwl/(g*A).  Lectura GRAFICA aproximada (+-25 %) de Fn = 0,34 (el mas cercano a Fn_L 0,39-0,53 exigido), CDL = 4,23 (el mas
cercano al nuestro 4,59).  a_rms/g = sqrt( int RAO(w)^2 S(w) dw ) / L  (invariante al pasar a frecuencia de encuentro)."""
import numpy as np
g=9.80665; Lw=19.5
vmin=4*np.sqrt(Lw); print(f"v_min = 4 sqrt(Lw) = {vmin:.2f} kn ; 60-80 % = {0.6*vmin:.1f}-{0.8*vmin:.1f} kn ; Fn_L = {0.6*vmin*.514444/np.sqrt(g*Lw):.2f}-{0.8*vmin*.514444/np.sqrt(g*Lw):.2f}")
lam=np.array([0.5,0.75,1.0,1.25,1.5,1.75,2.0,2.5,3.0,3.75])        # lambda/Lwl
RAO={ # (LCG, proa) Fn = 0,34, CDL 4,23, lectura grafica
 '4.00':(np.array([4,5,6,12,12,8,6.5,5.5,5,4.0]), np.array([10,20,28,38,43,29,22,12,8,6.0])),
 '5.50':(np.array([3,5,7,9,9,7,6,5,4.5,4.0]),     np.array([11,22,30,40,38,27,20,13,9,6.0])),
 '7.00':(np.array([4,8,10,20,23,23,15,9,7,5.0]),   np.array([10,20,45,50,52,45,22,10,8,6.0]))}
def rms(Hs,Tp,rao):
    w=np.linspace(0.25,3.0,2000); lw=2*np.pi*g/(w**2*Lw)            # lambda/L por frecuencia
    r=np.interp(lw,lam,rao)                                         # constante fuera de rango (extrapolacion)
    wp=2*np.pi/Tp; S=(5/16)*Hs**2*wp**4/w**5*np.exp(-1.25*(wp/w)**4)  # Bretschneider/ITTC
    m0=np.trapezoid(S,w); return np.sqrt(np.trapezoid(r**2*S,w))/Lw, np.sqrt(m0)
print("a_rms/g en Hs = 4 m (Bretschneider), por Tp, interpolando LCG->proa para x/Lw del puesto de mando (cabina x = 8,0-13,5 m)")
print("L/B   Tp   x/Lw=0.42(LCG)  0.55   0.65   proa(FP)")
for k,(a,b) in RAO.items():
    for Tp in (7,8.5,10):
        out=[]
        for xi in (0.42,0.55,0.65,1.0):
            f=(xi-0.42)/(1-0.42); out.append(rms(4,Tp,a+f*(b-a))[0])
        print(f"{k}  {Tp:4.1f}   "+"   ".join(f"{o:6.3f}" for o in out))
