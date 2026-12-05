"""A3-48: opciones para reducir el angulo eje-flujo psi (A4-30/31): motores mas a crujia, helice mas adentro, reductor en V, pocket.
Reproducir: python3 c04_eje_psi.py  (salida_c04/eje_psi.txt).  Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI.
psi = arccos(cos(elev+tau) cos(plan)) (misma formula que A4 `helice_tunel.inclinacion`); tau = 4,10 grados (A4-36); perdida 0,25 %/grado [EST A4, sin fuente].
Hipotesis del arreglo (A3-25): motor 2,5 x 1,10 x 1,45 m, carter 0,60 m ancho, cigueñal 0,55 m sobre fondo de carter, reductor angular baja 0,22 m."""
import os, sys, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x)); zd = lambda x: float(c.zd(x))
def zh(x, y): return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
def hy(x, z, t=0.03):
    (_, k), (h1, z1), (h2, z2), _ = c.seccion(x)
    if z <= k: return 0.0
    y = h1 * (z - k) / (z1 - k) if z <= z1 else (h1 + (h2 - h1) * (z - z1) / (z2 - z1) if z <= z2 else h2)
    return max(0.0, y - t)
TAU, PEN, D, CLEAR, DG = 4.10, 0.0025, 0.90, 0.136, 0.03     # grados, 1/grado, m, huelgo punta-casco (A4-32), d/D del pocket 3 %
X_PR, X_FL = 1.30, 6.0; LM, WM, HM, SW, SH, DROP = 2.5, 1.10, 1.45, 0.60, 0.55, 0.22; T_FLOT = 1.018 - 0.0  # flotacion estatica en x 1,3 (A4-31)
MASA_MOT, W_PL = 2.958, 36.08
def psi_de(hub, br):
    d = np.array(br) - np.array(hub); L3 = np.linalg.norm(d)
    el = math.degrees(math.asin(d[2] / L3)); pl = math.degrees(math.atan2(abs(d[1]), d[0]))
    return el, pl, math.degrees(math.acos(math.cos(math.radians(el + TAU)) * math.cos(math.radians(pl)))), L3
def opcion(nom, yf, yp, xf=X_FL, pocket=0.0, drop=DROP):
    zcar = max(zh(x, yf + SW / 2) for x in np.linspace(xf, xf + LM, 30)) + 0.05
    zfl = zcar + SH - drop
    zhub = zh(X_PR, yp) + pocket - (DG * D if pocket > 0 else CLEAR) - D / 2
    el, pl, psi, L3 = psi_de((X_PR, yp, zhub), (xf, yf, zfl))
    cob = T_FLOT - (zhub + D / 2)
    # motor: pared exterior a yf+0,55 a z = carter+0,40 y a la altura del cigueñal; tapa vs cubierta
    xm = np.linspace(xf, xf + LM, 20)
    hold1 = min(hy(x, zcar + 0.40) for x in xm) - (yf + WM / 2); hold2 = min(hy(x, zcar + SH) for x in xm) - (yf + WM / 2)
    tapa = zcar + HM; lib = min(zd(x) for x in xm) - 0.09 - tapa
    pas = 2 * (yf - WM / 2)
    dKG = 2 * 0 + MASA_MOT * ((zcar + 0.6) - 1.228) / W_PL            # maquinaria: z centroide = Z_CARTER + 0,6 (c04_arreglo); base 1,228
    dLCG = MASA_MOT * (xf - X_FL) / W_PL
    return dict(nom=nom, yf=yf, yp=yp, xf=xf, pocket=pocket, hubz=zhub, zfl=zfl, zcar=zcar, elev=el, plan=pl, psi=psi, L3=L3, cob=cob, cobD=cob / D,
                tip=zhub - D / 2, Tnav=T_FLOT - (zhub - D / 2), hold1=hold1, hold2=hold2, tapa=tapa, lib=lib, pas=pas, dKG=dKG, dLCG=dLCG,
                dEta=PEN * 100 * (14.66 - psi) , Y_sep=2 * yp - D)
O = [opcion("R   (A4-32: yf 1,10 / yp 1,75)", 1.10, 1.75), opcion("M1  yf 1,25", 1.25, 1.75), opcion("M2  yf 1,40", 1.40, 1.75), opcion("M3  yf 1,60 (paralelo)", 1.60, 1.60),
     opcion("H1  yp 1,60 (yf 1,10)", 1.10, 1.60), opcion("MH1 yf 1,40 / yp 1,60", 1.40, 1.60), opcion("MH2 yf 1,50 / yp 1,60", 1.50, 1.60), opcion("MH3 yf 1,60 / yp 1,60", 1.60, 1.60),
     opcion("V   reductor en V (xf 4,0, yf 1,40)", 1.40, 1.60, xf=4.0), opcion("P10 pocket 10 % D sobre R", 1.10, 1.75, pocket=0.1 * D), opcion("P20 pocket 20 % D (= T20) sobre R", 1.10, 1.75, pocket=0.2 * D),
     opcion("MH2+P10", 1.50, 1.60, pocket=0.1 * D)]
L = []
def P(s=""): print(s); L.append(s)
P("A3-48 | eje-flujo psi: opciones (D 0,90; huelgo punta-casco 0,136 m; flotacion x 1,3 = 1,018 m; tau 4,10 grados)")
P("%-38s %5s %5s %6s | %5s %5s %6s | %5s %5s %6s | %5s %6s %6s %6s %6s" % ("opcion", "yf", "yp", "hub z", "elev", "plan", "psi", "cob", "cob/D", "Tnav", "d_eta", "hold1", "libTap", "dKG", "dLCG"))
for o in O:
    P("%-38s %5.2f %5.2f %6.3f | %5.1f %5.1f %6.1f | %5.3f %5.2f %6.3f | %+4.1f%% %6.3f %6.3f %+6.3f %+6.3f" % (o["nom"], o["yf"], o["yp"], o["hubz"], o["elev"], o["plan"], o["psi"], o["cob"], o["cobD"], o["Tnav"], o["dEta"], o["hold1"], o["lib"], o["dKG"], o["dLCG"]))
P("hold1 = semimanga interior del casco - (yf + 0,55) a z = carter + 0,40 (>=0 cabe), minimo en x de motor; libTap = cubierta - viga 0,09 - tapa del motor; dKG/dLCG de la rosca total (m) por mover motores; d_eta = ganancia de eta_o vs R [EST 0,25 %/grado]")
P("Pasillo central entre motores: " + "; ".join("%s %.2f m" % (o["nom"].split()[0], o["pas"]) for o in O[:4]))
os.makedirs(os.path.join(HERE, "salida_c04"), exist_ok=True)
open(os.path.join(HERE, "salida_c04", "eje_psi.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
