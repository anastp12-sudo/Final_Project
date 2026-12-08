"""A3-182 (C2.3): revision de A4-159...162. Geometria 3D de la linea de ejes PARALELA P1b (y +-1,10, D 0,90, k 0,175) y de la alternativa T2 (toe-out 1,65 gr).
Reproducir: python3 -I c2_182_P1b_T2.py -> salida_c2/ejes_P1b_182.{txt,json}, ejes_P1b_coordenadas_182.csv   (usa c2_180_geom.py y casco.py de A3; A4 solo se lee)
Metodo: huelgo punta-casco 3D = distancia minima del circulo del disco (normal al eje) a la malla del casco (0,02 m). Sin regresiones (R2 n/a): geometria. [EST] = supuesto sin fuente.
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI."""
import os, sys, json, math, csv, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from c2_180_geom import *
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
D = 0.90; Y = 1.10; K_P1B = 0.175
def disco_u(D, H, u, n=240):
    u = np.array(u, float); u /= np.linalg.norm(u); e1 = np.cross(u, [0, 1, 0]); e1 /= np.linalg.norm(e1); e1 = e1 if e1[2] > 0 else -e1; e2 = np.cross(u, e1)
    ph = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.array([np.array(H) + (D / 2) * (math.cos(p) * e1 + math.sin(p) * e2) for p in ph])
def hub_toe(k, yh=1.25, yf=1.10, D=D):
    F = np.array([XF, yf, ZF0]); lo, hi = -0.8, 1.2
    for _ in range(50):
        m = 0.5 * (lo + hi); H = np.array([XH, yh, m]); u = F - H
        if float(TREE.query(disco_u(D, H, u))[0].min()) >= k * D: lo = m
        else: hi = m
    H = np.array([XH, yh, lo]); u = (F - H) / np.linalg.norm(F - H); return H, u
L = []
def Pr(s=""): print(s); L.append(s)
Pr("A3-182 | Revision de A4-159...162: P1b (paralelo, y 1,10, D 0,90, k 0,175) y T2 (toe 1,65 gr). Ejes x(+proa) y(+stbd) z; SI.")
# ---------- P1b: hub, eps, huelgo
hub = hub_para(D, K_P1B, Y, zf=ZF0); eps = eps_de(hub, ZF0); er = math.radians(eps)
dsc = disco(D, hub, eps, Y); dk, ik = TREE.query(dsc); j = int(np.argmin(dk)); top = float(dsc[:, 2].max()); bot = float(dsc[:, 2].min())
Tnav = ZW["C1"] - (hub - D / 2 * math.cos(er)); zl = lambda x: hub + (x - XH) * math.tan(er)
XE = [x for x in np.arange(XH, XF, 0.002) if zl(x) >= zfondo(x, Y)][0]
Pr("\n(1) P1b reproducida con el modulo de A3 (c2_180_geom): hub z %.4f (A4 -0,017), eps %.3f gr (9,67), psi %.3f gr (13,56), huelgo %.3f m = %.3f D (0,158), Tnav C1 %.3f (1,441)" % (hub, eps, psi(eps), dk.min(), dk.min() / D, Tnav))
Pr("    cobertura estatica C1 %.3f m = %.2f D (A4 0,62); C7 %.3f m = %.2f D (0,47); dinamica fondo-punta %.3f m = %.2f D (0,20); punta baja %.3f m bajo la LB (A4 0,46)" % (ZW["C1"] - top, (ZW["C1"] - top) / D, ZW["C7"] - top, (ZW["C7"] - top) / D, zfondo(XH, Y) - top, (zfondo(XH, Y) - top) / D, -bot))
Pr("    motor/ZF a eps - 10 = %.2f gr (margen angular al limite 10 gr del ZF %.2f gr = %.3f m de hub sobre 5,2 m); punta-quilla %.3f m; punta-punta %.3f m = %.2f D" % (eps - 10, 10 - eps, (10 - eps) * math.pi / 180 * 5.2, float(cKDTree(M[np.abs(M[:, 1]) < 1e-9]).query(dsc)[0].min()), 2 * Y - D, (2 * Y - D) / D))
# sensibilidad a la tolerancia de construccion: +-0,02 m de hub y 5 mm de la brida
for dz in (-0.02, 0.0, 0.02):
    h2 = hub + dz; e2 = eps_de(h2, ZF0); Pr("    sensibilidad hub %+.2f m: eps %.2f gr, huelgo %.3f m = %.3f D" % (dz, e2, huelgo(D, h2, e2, Y), huelgo(D, h2, e2, Y) / D))
# ---------- coordenadas
H = [("centro de helice (hub)", XH), ("cojinete del arbotante (cara de popa a 0,3 D de la maza; 4 d = 0,42 m)", XH + 0.58 * math.cos(er)), ("pasacasco / bocina (salida por el fondo)", XE), ("mamparo BH1 (x 2,0)", 2.0), ("prensaestopa en BH2 (x 5,5)", 5.5), ("brida de salida del reductor ZF 2050 A", XF)]
rows = [dict(punto=n, x_m=round(x, 3), y_m=Y, z_m=round(zl(x), 3)) for n, x in H]
Pr("\n(2) COORDENADAS P1b (estribor; babor y -> -y): z(x) = %.4f + (x - 1,30) tan(%.3f gr); paralela a crujia en planta (toe 0)" % (hub, eps))
for r in rows: Pr("    %-70s x %.3f  y %.2f  z %.3f" % (r["punto"], r["x_m"], r["y_m"], r["z_m"]))
xc = XH + 0.58 * math.cos(er); zc_ = zl(xc)
Pr("    arbotante: fondo del casco sobre el eje z %.3f -> brazo %.3f m = %.2f D (pata unica sobre forro con V %.1f gr: cartela/zapata [EST, C3])" % (zfondo(xc, Y), zfondo(xc, Y) - zc_, (zfondo(xc, Y) - zc_) / D, math.degrees(math.atan2(zc(xc) - zk(xc), hc(xc)))))
Pr("    tramo expuesto %.3f m = %.0f d (d 0,105 [NV clase]); largo hub-brida %.3f m; extremos de la helice: punta sup. (%.3f; z %.3f), inf. (%.3f; z %.3f)" % ((XE - XH) / math.cos(er), (XE - XH) / math.cos(er) / 0.105, (XF - XH) / math.cos(er), XH - D / 2 * math.sin(er), top, XH + D / 2 * math.sin(er), bot))
xm, ch = 0.40, 0.30; zb = hub - D / 2 * math.cos(er)
Pr("    timon (mecha x 0,40; cuerda 0,30 [orden de magnitud]): envergadura %.3f m = %.2f D; huelgo pala-timon %.3f m = %.2f D (>= 0,15 D)" % (zfondo(xm, Y) - zb, (zfondo(xm, Y) - zb) / D, XH + D / 2 * math.sin(er) - (xm + 0.25 * ch), (XH + D / 2 * math.sin(er) - (xm + 0.25 * ch)) / D))
# BH2/sala: motor
th0 = eps_de(0.152, ZF0)
Pr("    sala de maquinas: extremo de proa del motor (2,9 m de la brida) sube %.3f m respecto de C0 (inclinacion %.2f vs -2,15 gr); luz tapa-viga 0,212 -> %.3f m; desnivel de calzas en 2,5 m %.3f m (C0 0,094)" % (2.9 * (math.tan(er) - math.tan(math.radians(th0))), eps - 10, 0.212 - 2.9 * (math.tan(er) - math.tan(math.radians(th0))), 2.5 * math.tan(math.radians(abs(eps - 10)))))
# ---------- T2 (alternativa documentada)
Pr("\n(3) ALTERNATIVA T2 (toe-out 1,65 gr; hub y 1,25 -> brida y 1,10; k 0,20), con el disco ROTADO por el toe (A4 lo desprecia):")
res = {}
for nm, k, yh in (("T2", 0.20, 1.25), ("T2b (k 0,175)", 0.175, 1.25)):
    Hh, u = hub_toe(k, yh); toe = math.degrees(math.atan2(yh - 1.10, XF - XH)); e3 = math.degrees(math.asin(u[2])); ex = eps_de(Hh[2], ZF0)
    d = disco_u(D, Hh, u); top2 = float(d[:, 2].max()); bot2 = float(d[:, 2].min()); hlg = float(TREE.query(d)[0].min())
    T = ZW["C1"] - (Hh[2] - D / 2 * math.cos(math.radians(e3)))
    plan = math.degrees(math.atan2(yh - 1.10, XF - XH)); psi_ = psi(ex, plan)
    xs = [x for x in np.arange(XH, XF, 0.002) if Hh[2] + (x - XH) * math.tan(math.radians(ex)) >= zfondo(x, Hh[1] + (1.10 - Hh[1]) * (x - XH) / (XF - XH))][0]
    res[nm] = dict(k=k, hub_y=yh, hub_z=float(Hh[2]), eps_xz=ex, eps_3d=e3, toe=toe, psi=psi_, huelgo=hlg, Tnav=float(T), cobC1=float(ZW["C1"] - top2), cobC7=float(ZW["C7"] - top2), cob_din=float(zfondo(XH, Hh[1]) - top2), motor_yaw=2.9 * math.tan(math.radians(toe)), x_salida=float(xs))
    r = res[nm]
    Pr("    %-14s hub (1,30; %.2f; %.4f)  eps x-z %.2f (3D %.2f)  toe %.2f gr  psi %.2f gr  huelgo %.3f m = %.3f D | Tnav C1 %.3f | cob C1 %.2f D, C7 %.2f D, dinamica %.2f D | corrimiento lateral motor+ZF (2,9 m) %.3f m | pasacasco x %.2f" % (nm, yh, Hh[2], ex, e3, toe, psi_, hlg, hlg / D, T, r["cobC1"] / D, r["cobC7"] / D, r["cob_din"] / D, r["motor_yaw"], xs))
Pr("    A4: T2 hub z 0,004, eps 9,45, psi 13,44, Tnav 1,421, cob 0,59/0,45 D, din 0,23 D, corrimiento 0,084 m  -> %s" % ("coincide" if abs(res["T2"]["hub_z"] - 0.004) < 0.01 and abs(res["T2"]["Tnav"] - 1.421) < 0.01 else "DIFIERE (ver cifras)"))
Pr("    Costos de T2 (cualitativos [EST]): acople elastico/cardan con 1,65 gr en planta, brida del reductor con eje de salida no colineal con el de cola; prensaestopa en BH2 a y %.3f (no 1,10); timon, arbotante y pasacasco con y distinto; a cambio: huelgo 0,20 D (cobertura dinamica 0,23 D = C0) con Tnav ~ P1." % (1.25 + (1.10 - 1.25) * (5.5 - XH) / (XF - XH)))
json.dump(dict(P1b=dict(hub=hub, eps=eps, psi=psi(eps), huelgo=float(dk.min()), Tnav=Tnav, x_salida=float(XE), z_salida=zl(XE), z_BH2=zl(5.5), x_arb=xc, z_arb=zc_, cobC1=ZW["C1"] - top, cobC7=ZW["C7"] - top, cob_din=zfondo(XH, Y) - top, punta_baja_bajo_LB=-bot), alternativas=res), open(os.path.join(OUT, "ejes_P1b_182.json"), "w"), indent=1, default=float)
with open(os.path.join(OUT, "ejes_P1b_coordenadas_182.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["punto", "x_m", "y_m", "z_m"]); w.writeheader(); w.writerows(rows)
    for nm, x in (("(babor: igual con y negativo)", None),):
        pass
open(os.path.join(OUT, "ejes_P1b_182.txt"), "w", encoding="utf-8").write("\n".join(L) + "\nRegresiones usadas: ninguna (R2 n/a).\n")
