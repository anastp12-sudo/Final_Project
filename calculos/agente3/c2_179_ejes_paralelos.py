"""A3-179 (C2.3, decision de Ana 2026-12-08): linea de ejes PARALELA A CRUJIA EN PLANTA (solo inclinacion vertical eps).
Reproducir: python3 -I c2_179_ejes_paralelos.py -> salida_c2/ejes_paralelos_179.txt / .json / .csv   (usa c2_180_geom.py y casco.py de A3)
Metodo (validado contra c2_149/A3-59): huelgo punta-casco 3D = distancia minima del circulo del disco (normal al eje) a la malla del casco (0,02 m).
psi = acos(cos(eps+tau) cos(plan)), plan = 0 (paralelo) -> psi = eps + tau, tau 3,89 gr (A4-95). Brida del reductor fija (6,5; y; 0,869) salvo que se diga.
Regresiones: ninguna (R2 n/a): geometria + aritmetica. [EST] = estimado sin fuente."""
import os, sys, json, math, csv, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from c2_180_geom import *
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
L = []
def P(s=""): print(s); L.append(s)
def toe_out_C0(D=0.90, zh=0.152):
    u = np.array([XF - XH, YF0 - YH0, ZF0 - zh]); u /= np.linalg.norm(u)
    e3 = math.degrees(math.asin(u[2])); exz = eps_de(zh, ZF0); plan = math.degrees(math.atan2(YH0 - YF0, XF - XH))
    return e3, exz, plan, psi(exz, plan)
P("A3-179 | Linea de ejes paralela a crujia en planta (solo eps vertical). Ejes: x desde espejo (+proa), y + estribor, z desde LB. SI.")
# --- (0) premisa y validacion
e3, exz, plan, ps0 = toe_out_C0()
P("\n(0) C0 v13 (referencia): motores/brida en |y| %.2f, helices en |y| %.2f -> los ejes DIVERGEN hacia popa (toe-out %.2f gr): las HELICES estan MAS SEPARADAS que los motores (3,50 m vs 2,20 m), no al reves. eps 3D %.2f, eps x-z %.2f, psi %.2f gr." % (YF0, YH0, plan, e3, exz, ps0))
P("    Validacion del metodo (paralelo y 1,75, hub 0,152, eps 7,85): huelgo %.3f m (toe-out 3D de A3-149: 0,180)" % huelgo(0.90, 0.152, 7.85, 1.75))
P("    Flotacion local en el hub (x 1,30): " + "; ".join("%s %.3f" % (k, v) for k, v in ZW.items()) + " m")
# --- (1) barrido de y (hub = el mas alto que da huelgo >= k D; brida fija z 0,869 -> eps resulta)
rows = []; D0 = 0.90
P("\n(1) BARRIDO de |y| comun (motor = helice), D 0,90, brida fija (6,5; y; 0,869): hub libre hasta huelgo >= k D")
P("  y     k     hub z   eps   psi   | huelgo m  punta-crujia  punta-punta | cob C1 (/D)   cob C7 (/D) | Tnav C1  | cob dinam. fondo-punta | motor inclin.")
for y in (1.10, 1.20, 1.30, 1.40, 1.50, 1.75):
    for k in (0.15, 0.20):
        h = hub_para(D0, k, y, zf=ZF0); e = eps_de(h, ZF0); top = top_z(D0, h, e, y); hl = huelgo(D0, h, e, y)
        r = dict(y=y, k=k, hub=h, eps=e, psi=psi(e), huelgo=hl, p_crujia=y - D0 / 2, p_p=2 * y - D0, cobC1=ZW["C1"] - top, cobC7=ZW["C7"] - top, Tnav=ZW["C1"] - (h - D0 / 2) / 1.0 if False else ZW["C1"] - (h - D0 / 2 * math.cos(math.radians(e))), cob_din=zfondo(XH, y) - top, motor_incl=e - 10.0)
        rows.append(r)
        P("%5.2f %5.2f %7.3f %5.2f %5.2f | %6.3f  %6.2f  %6.2f | %.3f (%.2f) %.3f (%.2f) | %6.3f | %.3f (%.2f D) | %5.2f gr" % (y, k, h, e, r["psi"], hl, r["p_crujia"], r["p_p"], r["cobC1"], r["cobC1"] / D0, r["cobC7"], r["cobC7"] / D0, r["Tnav"], r["cob_din"], r["cob_din"] / D0, r["motor_incl"]))
P("  (y 1,75 con eje paralelo = hipotesis 'motores al ancho de las helices de C0'; no entra: carter fuera del forro, ver (2).)")
# --- (2) limites del lado motor: carter vs forro
P("\n(2) LADO MOTOR (D16 MH + ZF 2050 A en x 6,5-9,4; carter horizontal z 0,699, huelgo 0,05 al forro [A3-150]): descenso/ascenso posible del carter segun |y| del motor")
for y in (1.10, 1.20, 1.30, 1.35, 1.75):
    out = []
    for hw in (0.30, 0.535):
        zm = max(zfondo(x, y + hw) for x in np.arange(6.5, 9.01, 0.1)); out.append("carter semiancho %.3f: forro z %.3f -> carter puede bajar %+.3f m" % (hw, zm, 0.699 - (zm + 0.05)))
    P("  y %.2f: " % y + " | ".join(out))
P("  => con carter 0,535 m (A3-150/A3-172) el motor NO puede moverse hacia afuera de y 1,10 (descenso 0,001 m); con 0,30 m (C0) hasta y 1,33. Mover motores hacia afuera agrava la alerta A3-172 (pata exterior de bancada). **Se adopta y = 1,10: los motores NO se mueven.**")
# --- (3) D maximo
P("\n(3) D MAXIMO alojable con ejes paralelos (hub = el mas alto con huelgo >= k D; Tnav C1 <= Tlim [EST A3-48]; eps <= 10 gr; brida fija 0,869)")
P("  y     k     Tlim | D max  hub z   eps   psi | cob C7/D | cob din/D")
Dm = {}
opc_tn1 = ZW["C1"] - (hub_para(0.9, 0.15, 1.10, zf=ZF0) - 0.45 * math.cos(math.radians(eps_de(hub_para(0.9, 0.15, 1.10, zf=ZF0), ZF0))))
opc_tn2 = ZW["C1"] - (hub_para(0.9, 0.20, 1.10, zf=ZF0) - 0.45 * math.cos(math.radians(eps_de(hub_para(0.9, 0.20, 1.10, zf=ZF0), ZF0))))
for y in (1.10, 1.20, 1.30):
    for k in (0.15, 0.20):
        for Tl in (1.40, 1.45, 1.50):
            best = None
            for D in np.arange(0.70, 1.001, 0.01):
                h = hub_para(float(D), k, y, zf=ZF0); e = eps_de(h, ZF0); T = ZW["C1"] - (h - D / 2 * math.cos(math.radians(e)))
                if T <= Tl and e <= EPS_MAX: best = (round(float(D), 3), h, e)
            if best:
                D, h, e = best; top = top_z(D, h, e, y); Dm["y%.2f|k%.2f|T%.2f" % (y, k, Tl)] = dict(D=D, hub=h, eps=e, psi=psi(e))
                P("  %.2f  %.2f  %.2f | %.3f %6.3f %5.2f %5.2f | %.2f     | %.2f" % (y, k, Tl, D, h, e, psi(e), (ZW["C7"] - top) / D, (zfondo(XH, y) - top) / D))
P("  Comparacion: A3-149 (toe-out C0) D max 0,93 m (k 0,20, 0,5 D en C1, Tnav 1,40). Con ejes paralelos, motores en y 1,10: D max %.3f m (k 0,15, Tnav 1,40) / %.3f m (k 0,20, Tnav 1,40); D 0,90 entra con k 0,15 si se acepta Tnav %.3f (referencia [EST] 1,40: +%.3f m) o con k 0,20 solo con Tnav %.3f." % (Dm["y1.10|k0.15|T1.40"]["D"], Dm["y1.10|k0.20|T1.40"]["D"], opc_tn1, opc_tn1 - 1.40, opc_tn2))
# --- (4) opciones (todas con eje paralelo)
P("\n(4) OPCIONES (comparativa); todas paralelas en planta. C0 v13 = referencia con angulo en planta.")
opc = []
def opcion(nom, y, D, k, xh=XH, zf=ZF0, nota=""):
    # hub con xh libre
    lo, hi = -0.8, 1.2
    for _ in range(50):
        m = 0.5 * (lo + hi); e = eps_de(m, zf, xh=xh)
        if huelgo(D, m, e, y, xh=xh) >= k * D: lo = m
        else: hi = m
    h = lo; e = eps_de(h, zf, xh=xh); top = disco(D, h, e, y, xh=xh)[:, 2].max()
    zwx = lambda kk: cond[kk]["Tm"] + (LW / 2 - xh) * math.tan(math.radians(cond[kk]["thm"]))
    T = zwx("C1") - (h - D / 2 * math.cos(math.radians(e)))
    r = dict(nom=nom, y=y, D=D, k=k, xh=xh, hub=h, eps=e, psi=psi(e), Tnav=T, cobC1=zwx("C1") - top, cobC7=zwx("C7") - top, cob_din=zfondo(xh, y) - top, motor_incl=e - 10, nota=nota); opc.append(r); return r
opc.append(dict(nom="C0 v13 (con angulo en planta)", y=YH0, D=0.90, k=0.20, xh=XH, hub=0.152, eps=exz, psi=ps0, Tnav=ZW["C1"] - (0.152 - 0.45 * math.cos(math.radians(exz))), cobC1=ZW["C1"] - 0.598, cobC7=ZW["C7"] - 0.598, cob_din=zfondo(XH, YH0) - 0.598, motor_incl=exz - 10, nota="motor y 1,10; helice y 1,75; toe-out 7,13"))
opcion("P1  y 1,10, D 0,90, k 0,15 (RECOMENDADA)", 1.10, 0.90, 0.15, nota="motores sin mover")
opcion("P2  y 1,10, D 0,90, k 0,20", 1.10, 0.90, 0.20, nota="Tnav 1,47")
opcion("P3  y 1,10, D 0,85, k 0,20", 1.10, 0.85, 0.20, nota="D -0,05")
opcion("P4  y 1,10, D 0,80, k 0,20", 1.10, 0.80, 0.20, nota="D -0,10")
opcion("P5  y 1,10, D 0,90, k 0,15, hub x 1,00", 1.10, 0.90, 0.15, xh=1.00, nota="timon y espejo se reubican")
opcion("P6  y 1,20, D 0,90, k 0,15", 1.20, 0.90, 0.15, nota="motores +0,10 m afuera (C3 empeora)")
opcion("P7  y 1,30, D 0,90, k 0,15", 1.30, 0.90, 0.15, nota="motores +0,20 m afuera; carter <= 0,30")
P("  opcion                                   y     D    k    hubx hub z   eps   psi   motor | Tnav C1 | cob C1 /D   cob C7 /D   cob din /D")
for o in opc:
    P("  %-40s %.2f %.2f %.2f %.2f %6.3f %5.2f %5.2f %6.2f | %.3f | %.3f %.2f  %.3f %.2f  %.2f" % (o["nom"], o["y"], o["D"], o["k"], o["xh"], o["hub"], o["eps"], o["psi"], o["motor_incl"], o["Tnav"], o["cobC1"], o["cobC1"] / o["D"], o["cobC7"], o["cobC7"] / o["D"], o["cob_din"] / o["D"]))
# --- (5) geometria detallada de la opcion recomendada P1
R = opc[1]; y = R["y"]; D = R["D"]; zh = R["hub"]; e = R["eps"]; u = eje_u(e); er = math.radians(e)
P("\n(5) GEOMETRIA DE LA OPCION RECOMENDADA P1 (y = +-%.2f en TODA la linea; D %.2f; k 0,15)" % (y, D))
H = np.array([XH, y, zh]); Fl = np.array([XF, y, ZF0]); Ls = np.linalg.norm(Fl - H)
P("  hub (centro de helice) (%.3f; +-%.3f; %.3f); brida del reductor (%.3f; +-%.3f; %.4f); largo hub-brida %.3f m (C0: 5,289)" % (H[0], y, H[2], Fl[0], y, Fl[2], Ls))
P("  eps = %.2f gr (C0 7,85; 3D 7,79); toe-out = 0 gr; psi = eps + tau = %.2f + 3,89 = %.2f gr (cos(elev+tau) cos 0; C0 13,71; limite Gerr 15 [NV]); inclinacion del motor = eps - 10 = %.2f gr (C0 -2,15: motor mas horizontal)" % (e, e, psi(e), e - 10))
zl = lambda x: zh + (x - XH) * math.tan(er)
xs = [x for x in np.arange(XH, XF, 0.002) if zl(x) >= zfondo(x, y)]; xe = xs[0] if xs else None
P("  disco: cara de la helice normal al eje; punta superior (%.3f; z %.3f), inferior (%.3f; z %.3f) (la punta baja queda %.3f m a proa del hub por el rake de eje); punta inferior z %.3f m (LB = 0): %.3f m bajo la LB" % (XH - D / 2 * math.sin(er), zh + D / 2 * math.cos(er), XH + D / 2 * math.sin(er), zh - D / 2 * math.cos(er), D / 2 * math.sin(er), zh - D / 2 * math.cos(er), -(zh - D / 2 * math.cos(er))))
dsc = disco(D, zh, e, y); dk, ik = TREE.query(dsc); j = int(np.argmin(dk))
P("  huelgo punta-casco 3D %.3f m = %.3f D (Gerr F19 0,15-0,20 D; k 0,15 = MINIMO); punto del disco (%.3f; %.3f; %.3f)" % (dk.min(), dk.min() / D, dsc[j][0], dsc[j][1], dsc[j][2]))
# punta-quilla: distancia del disco a la quilla (y=0)
Mq = M[np.abs(M[:, 1]) < 1e-9]; dq, _ = cKDTree(Mq).query(dsc)
P("  punta-quilla (crujia, y = 0): distancia 3D minima %.3f m (punta interior a %.3f m de crujia en planta)" % (dq.min(), y - D / 2))
P("  punta-punta entre helices %.3f m = %.2f D (Gerr >= 0,5 D = %.2f m; C0 2,60 m = 2,89 D); eje a eje %.2f m = %.2f D (C0 3,50)" % (2 * y - D, (2 * y - D) / D, 0.5 * D, 2 * y, 2 * y / D))
P("  punta exterior - pantoque: pantoque |y| %.3f en x 1,30 -> %.3f m (C0 0,43 m en la vista de popa; el costado queda lejos)" % (hc(XH), hc(XH) - (y + D / 2)))
for kk in ("C1", "C5", "C7"):
    P("  cobertura estatica %s: flotacion %.3f - punta sup. %.3f = %.3f m = %.2f D" % (kk, ZW[kk], zh + D / 2 * math.cos(er), ZW[kk] - (zh + D / 2 * math.cos(er)), (ZW[kk] - (zh + D / 2 * math.cos(er))) / D))
P("  calado navegacional Tnav C1 %.3f m (C0 1,278; referencia [EST A3-48] 1,40); cobertura dinamica fondo-punta %.3f m = %.2f D [EST; A4 verifica; C0 0,23 D]" % (R["Tnav"], R["cob_din"], R["cob_din"] / D))
P("  salida del eje por el fondo (pasacasco/bocina): x %.3f; y %.2f; z %.3f; tramo expuesto %.3f m = %.0f d (d 0,105); C0 x 4,50 / y 1,35 / z 0,593, 3,25 m" % (xe, y, zl(xe), (xe - XH) / math.cos(er), (xe - XH) / math.cos(er) / 0.105))
xb = 5.5; P("  paso por BH2 (x 5,5): y %.3f, z %.3f (C0 y 1,225 / z 0,731; el prensaestopa de BH2 se mueve 0,125 m a crujia y 0,03 m abajo); alineacion: eje, reductor y brida en una recta (paralela a crujia en planta)" % (y, zl(xb)))
# arbotante
d_p = 0.105; s_c = 0.58; xc = XH + s_c * math.cos(er); zc_ = zl(xc)
P("  arbotante (d 105, cojinete 4 d = 0,42 m, cara de popa a 0,3 D de la maza, A3-168): centro (%.3f; %.2f; %.3f); fondo del casco sobre el eje z %.3f -> brazo (eje-fondo) %.3f m = %.2f D (C0: 0,542 m); con eje paralelo el brazo es VERTICAL en la vista de popa y apoya sobre un forro inclinado (V %.1f gr en x %.2f): pata unica con zapata/cartela [EST, C3]" % (xc, y, zc_, zfondo(xc, y), zfondo(xc, y) - zc_, (zfondo(xc, y) - zc_) / D, math.degrees(math.atan2(zc(xc) - zk(xc), hc(xc))), xc))
# timon
xm, ch = 0.40, 0.30; xba, xte = xm + 0.25 * ch, xm - 0.75 * ch; zb = zh - D / 2 * math.cos(er)
span = zfondo(xm, y) - zb
P("  timon (mecha x 0,40, cuerda 0,30 [orden de magnitud], compensacion 25 %%): BA x %.3f, BF x %.3f; fondo del casco en la mecha z %.3f (y %.2f); pie del timon z %.3f (a la altura de la punta baja); envergadura %.3f m = %.2f D; area %.2f m2 (C0: 1,13 m, 0,34); huelgo pala-timon (punta baja - BA) %.3f m = %.2f D (>= 0,15 D)" % (xba, xte, zfondo(xm, y), y, zb, span, span / D, span * ch, XH + D / 2 * math.sin(er) - xba, (XH + D / 2 * math.sin(er) - xba) / D))
P("  timon: el chorro de cada helice (y %.2f +- %.2f) coincide con su timon (mecha en el mismo y); efecto: sin toe-out el timon queda alineado con el eje (C0: eje divergente 7 gr)" % (y, D / 2))
# --- (6) lado motor y sala de maquinas
P("\n(6) SALA DE MAQUINAS / ARREGLO (opcion P1: motores y brida NO se mueven, y 1,10):")
rise = 2.9 * (math.tan(er) - math.tan(math.radians(exz)))
P("  Motor: pivote en la brida (6,5); eps %.2f en vez de 7,85 -> inclinacion %.2f gr (antes -2,15) [limite D16 MH: NV]: el extremo de proa del motor (x 9,4, 2,9 m de la brida) SUBE %.3f m; luz tapa-viga 0,212 -> %.3f m; calzas de bancada: desnivel en 2,5 m 0,094 -> %.3f m (A3-172)." % (e, e - 10, rise, 0.212 - rise, 2.5 * math.tan(math.radians(abs(e - 10)))))
P("  Brida/ZF: sin cambio (z 0,869 = cigueñal 1,249 - descenso 0,38 [EST A3-88]); pasillo central 1,10 m (semiancho 0,55) igual; escotillas ESC_MOT (y 0,45-1,75) igual; BH2/BH3, tanques TF (y_int 1,87, x 2,5-5,15; eje a 0,77 m), TAC_L/TAC_S (x 3,55-4,15): la linea queda debajo del piso de E2 (z 0,9) y fuera de los tanques: sin interferencia.")
P("  Cambia: prensaestopa de BH2 y 1,225 -> 1,10 (z 0,731 -> %.3f); pasacasco/bocina x 4,50 -> %.2f (y 1,35 -> 1,10; z 0,593 -> %.3f); arbotante x 1,87 -> %.2f (y 1,10); timones y +-1,75 -> +-1,10; refuerzo local de forro en la bocina (cuaderna #9, igual que C0)." % (zl(5.5), xe, zl(xe), xc))
# peso/KG
dz_lin = (zl(0.5 * (XH + XF)) - (0.152 + (0.5 * (XH + XF) - XH) * math.tan(math.radians(exz))))
P("  Peso/centros (grupo 'lineas, helices, timones' 0,904 t, x 3,25, z 0,40): el eje medio baja %.3f m (hub %.3f -> %.3f; brida igual) y los timones/pies bajan %.3f m -> dKG ~ 0,904 x (-0,07)/33,9 = %.4f m (despreciable, orden de magnitud [EST]); LCG, tanques y peso: sin cambio (el eje es 0,02 m mas corto, 5,27 vs 5,29 m)." % (dz_lin, 0.152, zh, 0.152 - zh - 0.0, -0.904 * 0.07 / 33.9))
# --- (7) alineacion: coordenadas
P("\n(7) COORDENADAS DE LA LINEA DE EJES (estribor; babor y -> -y), P1: z(x) = %.4f + (x - 1,30) tan(%.2f gr)" % (zh, e))
P("  punto                        x       y      z")
for nm, x in (("centro de helice (hub)", XH), ("cojinete del arbotante", xc), ("pasacasco/bocina (salida)", xe), ("mamparo BH1 (x 2,0)", 2.0), ("mamparo BH2 (x 5,5) prensaestopa", 5.5), ("brida del reductor ZF 2050 A", XF)):
    P("  %-30s %6.3f  %5.2f  %6.3f" % (nm, x, y, zl(x)))
P("  Alineacion: eje de salida del ZF = eje de cola (misma recta, 0 gr en planta); motor/ZF a eps - 10 = %.2f gr (10 gr dentro del ZF en el plano vertical); sin toe-out no hay juntas ni cardanes en planta; acople rigido/semirigido [NV: clase/ZF]. Tolerancias de alineacion: [NV, ZF/clase]." % (e - 10))
# --- guardar
json.dump(dict(barrido=rows, D_max=Dm, opciones=opc, P1=dict(y=y, D=D, hub=zh, eps=e, psi=psi(e), x_salida=xe, z_salida=zl(xe), x_arbotante=xc, z_arbotante=zc_, Tnav=R["Tnav"], cob_din=R["cob_din"], huelgo=float(dk.min()), punta_quilla=float(dq.min()), z_BH2=zl(5.5), tim_envergadura=span)), open(os.path.join(OUT, "ejes_paralelos_179.json"), "w"), indent=1, default=float)
with open(os.path.join(OUT, "ejes_paralelos_179.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(opc[0].keys())); w.writeheader(); [w.writerow({a: (round(b, 4) if isinstance(b, float) else b) for a, b in o.items()}) for o in opc]
open(os.path.join(OUT, "ejes_paralelos_179.txt"), "w", encoding="utf-8").write("\n".join(L) + "\nRegresiones usadas: ninguna (R2 n/a).\n")
