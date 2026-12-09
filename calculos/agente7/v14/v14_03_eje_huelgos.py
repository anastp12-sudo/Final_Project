"""V14-eje: epsilon, psi, salida del eje, L expuesto, huelgos y calados de navegacion (hub 1,30; 1,10; z hub = z_fondo - (0,5-p) D_t). Offsets de A3 = dato; sin modulos A3/A4. python3 -I v14_03_eje_huelgos.py"""
import os, sys, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7v14 as V
M = V.M; xs, c = M.cargar_offsets()
from scipy.interpolate import PchipInterpolator as Pc
zk = Pc(xs, c["zk"]); hc = Pc(xs, c["hc"]); zc = Pc(xs, c["zc"])
def zfondo(x, y):
    h = float(hc(x)); return float(zk(x)) + (float(zc(x))-float(zk(x)))*abs(y)/h if abs(y) <= h else float(zc(x))
L = []
def P(s=""): print(s); L.append(s)
D = 1.00; dD = 0.04; p = 0.15; Dt = D*(1+2*dD); xh, yh = 1.30, 1.10
zf = zfondo(xh, yh); hub = zf + (p-0.5)*Dt
P(f"z fondo en (1,30; 1,10) = {zf:.4f} m ; D_t {Dt:.3f} ; hub z = {hub:.4f} (A3/A4 0,2299/0,230)")
for dd, nm in ((0.03, "d/D 3 %"), (0.04, "d/D 4 %")):
    Dt_ = D*(1+2*dd); hub_ = zf+(p-0.5)*Dt_; br = np.array([6.5, 1.1, 0.8688+0.03])
    d = br-np.array([xh, yh, hub_]); eps = np.degrees(np.arctan2(d[2], np.hypot(d[0], d[1]))); plan = np.degrees(np.arctan2(d[1], d[0]))
    P(f"  {nm}: hub {hub_:.4f}  eps {eps:.2f} gr (planta {plan:.2f} gr -> d y = 0: ejes paralelos)  cielo {hub_+Dt_/2:.4f}  punta baja {hub_-D/2:.3f} (bajo LB)")
br = np.array([6.5, 1.1, 0.8688+0.03]); d = br-np.array([xh, yh, hub]); eps = np.degrees(np.arctan2(d[2], d[0]))
for nm, tau in (("tau 3,99", 3.99), ("tau 4,00 (mi Savitsky eps 7,33)", 4.00)):
    P(f"eps {eps:.3f} + {nm} -> psi {eps+tau:.2f} gr (A3/A4 7,331 + 3,99 = 11,32; limite 15 gr Gerr [NV]; ZF 10 gr)")
P(f"motor/ZF proa abajo: eps - 10 = {eps-10:.2f} gr (A3/A4 -2,67)")
# salida del eje: z_eje(x) = hub + (x-xh) tan eps cruza el fondo local en y=1,10
te = np.tan(np.radians(eps))
f = lambda x: hub+(x-xh)*te - zfondo(x, yh)
xx = np.linspace(1.3, 8, 4000); ff = np.array([f(x) for x in xx]); i = np.argmax(ff > 0); xs_ = xx[i]
P(f"el eje sale del casco en x = {xs_:.3f} m (A3 3,66; bocina/pasacasco) ; L expuesto hasta la brida/inversor ~ {np.hypot(1, te)*(xs_-1.3)*0+ (np.hypot(xs_-1.3, (xs_-1.3)*te)):.3f} m dentro del casco->x=1,3: tramo desde salida a hub = {np.hypot(xs_-1.3, (xs_-1.3)*te):.3f} m (A3/A4 L_exp 2,379 m)")
# tunel: fin
tx, tp = V.cargar_tunel(); P(f"tunel: largo (ultima estacion CSV) {tx[-1]:.3f} m (A3 x_fin 2,995; largo 2,99) ; rampa {tx[-1]-1.85:.3f} (A3 1,145)")
# cielo bajo la flotacion en x=1,3: condiciones
cond = json.load(open(os.path.join(H, "salida", "cond_v14_a7.json")))
for k in ("C1", "C5", "C7", "L0"):
    a = cond[k]; tth = np.tan(np.radians(a["th"])); zw = a["T"]+tth*(M.XREF-xh); P(f"  {k}: flotacion local x 1,30 z {zw:.4f}; cielo z {hub+Dt/2:.4f} -> {zw-(hub+Dt/2):.3f} m bajo la flotacion (A4: C1 0,246; C7 0,124; exigido >= 0,05); punta de pala {zw-(hub-D/2):.3f} m bajo la flotacion; Tnav = z flot(hub) - (hub - D/2 cos eps) = {zw-(hub-D/2*np.cos(np.radians(eps))):.3f} (A4 C1 1,282)")
# huelgo punta-techo (circulo tunel excentrico): D_t/2 - D/2
P(f"huelgo nominal punta-techo = (D_t - D)/2 = {(Dt-D)/2*1000:.0f} mm (d/D 4 %); medido por A3 en malla 42 mm; tolerancia +-10 mm -> {100*0.010/((Dt-D)/2):.0f} % del nominal")
# arco 2phi: angulo del tunel que el fondo deja abierto en x_hub: seccion del tunel en x=1.3 (poligono)
k = np.argmin(abs(tx-1.30)); q = np.array(tp[k]); P(f"seccion tunel x {tx[k]:.2f}: y {q[:,0].min():.3f}..{q[:,0].max():.3f}  z {q[:,1].min():.3f}..{q[:,1].max():.3f} ; area {V.pm(list(q) if V.pm(list(q))[0]>0 else list(q)[::-1])[0]:.4f} m2 (1 tunel)")
# arco abierto: puntos del circulo con z > zfondo local
th = np.linspace(0, 2*np.pi, 3600); yc = yh+Dt/2*np.cos(th); zcirc = hub+Dt/2*np.sin(th)
inside = np.array([zcirc[j] >= zfondo(xh, yc[j])-1e-9 for j in range(len(th))]); P(f"arco del tunel en el plano de la helice (parte del circulo dentro del casco): {inside.sum()*360/len(th):.0f} gr (A4 2phi 91 gr?) -> 2 phi Z/360 = {inside.sum()*360/len(th)*5/360:.2f} (Z 5; Blount 3.3: no entrar/salir una pala a la vez)")
open(os.path.join(H, "salida", "v14_03.txt"), "w").write("\n".join(L))
