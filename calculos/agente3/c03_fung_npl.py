"""A3-54: comparacion de forma con Fung (F23), NPL (F20), Art.4808 (F21). Reproducir: python3 -I c03_fung_npl.py
No modifica casco_params.json (variantes en memoria)."""
import sys, numpy as np
sys.path.insert(0, '.')
import casco as C, c03_ajuste as J
G = 9.80665; KN = 0.514444
c = C.Casco(); T = c.p.T; Lw = c.p.Lw
h = c.hidrostaticas(T, C.RHO_SW, n=801)
xs = np.linspace(0.05, Lw, 79)
A = np.array([c.area_sumergida(x, T)['area'] for x in xs])
Am = A.max(); xm = xs[A.argmax()]
AT = c.area_sumergida(0.05, T)['area']   # x=0,05 m: el espejo inclinado 4° corta el casco en x 0 (flotacion) a 0,045 (quilla)
Fn = 21*KN/np.sqrt(G*Lw)
print(f"Fn_L={Fn:.3f}  Fn_vol={21*KN/np.sqrt(G*h['V']**(1/3)):.2f}")
print(f"Area maxima {Am:.3f} m2 en x={xm:.2f} m ({xm/Lw:.3f} Lw desde espejo); Am(Lw/2)={h['Am']:.3f}")
CP_m = h['V']/(Am*Lw); CP_mid = h['CP']
print(f"CP con Am maxima {CP_m:.3f}; CP con Am a Lw/2 {CP_mid:.3f}; CM {h['CM']:.3f}; CB {h['CB']:.3f}")
print(f"A_T (x=0,05 m, espejo inclinado) = {AT:.3f} m2 -> A_T/A_X = {AT/Am:.3f} (Fung 0,29; NPL 0,40; semidesplaz. 0,5-0,8)")
Tt = T - c.zk(0.0); print(f"inmersion del espejo {Tt:.3f} m;  Fn_T = {21*KN/np.sqrt(G*Tt):.2f} (espejo seco desde ~2,5-3)")
lcb_mid = (h['LCB_Lw']-0.5)*100
print(f"LCB = {h['LCB']:.3f} m desde el espejo = {h['LCB_Lw']*100:.1f} % Lw desde espejo = {-lcb_mid:.1f} % Lw a popa de Lw/2")
Fn_ = Fn
CPf = 0.56867+0.15380*Fn_-0.07006*Fn_**2
LCBf = -2.2189+12.3505*Fn_-5.4048*Fn_**2
ATf = -0.08573+0.396727*Fn_+0.10606*Fn_**2
print(f"Fung: CP {CPf:.3f}; LCB {LCBf:.2f} % aft de Lw/2 = {50-LCBf:.1f} % desde espejo; A_T/A_X {ATf:.3f}")
print(f"NPL: LCB 6,4 % aft = 43,6 % desde espejo; CP 0,693; A_T/A_X 0,40")
print("Superficie mojada Fung Eq.3.5-1 (m2):", end=' ')
V=h['V']; L=Lw; BT=h['bwl']/T
S=V**(2/3)*2.262*np.sqrt(L/V**(1/3))*(1+0.046*BT+0.00287*BT**2); print(f"{S:.1f} (casco: {h['S']:.1f} sin espejo)")
# Que CM haria falta para CP Fung con nuestro CB:
print(f"CM necesario para CP 0,646 con CB {h['CB']:.3f}: {h['CB']/0.646:.3f} (hoy {h['CM']:.3f}); Am necesaria {V/(0.646*Lw):.2f} m2 vs {Am:.2f}")
# Variantes de LCB (en memoria): ajuste con LCB objetivo distinto
LCG = 8.183/Lw
print(f"\nLCG canonico (A4 v7 plena carga) = {LCG:.4f} Lw = {(0.5-LCG)*100:.1f} % Lw a popa de Lw/2")
for lcb in (0.430, 0.4413, 0.459):
    best=None
    for tr in range(3):
        s=np.clip(J.x0+(np.random.default_rng(tr).uniform(-1,1,3)*(J.hi-J.lo)*0.2 if tr else 0),J.lo,J.hi)
        J.LCB_OBJ=lcb
        r=J.least_squares(J.res,s,bounds=(J.lo,J.hi))
        if best is None or r.cost<best.cost: best=r
    cv=C.Casco(J.build(best.x)); hv=cv.hidrostaticas(T,C.RHO_SW,n=801)
    Av=np.array([cv.area_sumergida(x,T)['area'] for x in xs])
    print(f"LCB obj {lcb:.4f}: LCB {hv['LCB_Lw']:.4f} Delta {hv['Delta']:.2f} CP(Am max) {hv['V']/(Av.max()*Lw):.3f} CM {hv['CM']:.3f} CWP {hv['CWP']:.3f} A_T/A_X {Av[0]/Av.max():.3f} "
          f"rocker {best.x[2]:.2f} x_ks {best.x[0]:.2f} m_k {best.x[1]:.2f}; LCG-LCB {(LCG-hv['LCB_Lw'])*100:+.2f} % Lw")
