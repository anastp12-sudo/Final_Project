"""A3-114..117: revision de A4-79..84 (Grubisic casco, casillaje fisico, asiento). Reproducir: python3 -I c09_ratif_a4_79_84.py
Usa casco.py + casco_params.json (nuestro casco) y entregables/C0/modelo/arreglo/arreglo_general.json."""
import os, sys, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from casco import Casco
c = Casco(); p = c.p
J = json.load(open(os.path.join(H, "..", "..", "entregables", "C0", "modelo", "arreglo", "arreglo_general.json"), encoding="utf-8"))
Lw, T0 = p.Lw, 0.98
# ---------- 1. areas reales del casco (malla 3D) ----------
xs = np.linspace(0.02, c.x_top - 0.02, 600)
def mesh_area(curv):   # curv(x)-> (n,3) puntos [x,y,z] para cada x; area de banda de babor+estribor
    P = np.array([curv(x) for x in xs]); d1 = P[1:, 1:] - P[:-1, :-1]; d2 = P[1:, :-1] - P[:-1, 1:]
    return 2 * 0.5 * np.linalg.norm(np.cross(d1, d2), axis=2).sum()
def fondo(x, m=12):   # quilla -> pantoque
    zk, hc, zc = float(c.zk(x)), float(c.hc(x)), float(c.zc(x)); t = np.linspace(0, 1, m)
    return np.c_[np.full(m, x), t * hc, zk + t * (zc - zk)]
def costado(x, m=12):  # pantoque -> trancanil
    zc, hc, hd, zd = float(c.zc(x)), float(c.hc(x)), float(c.hd(x)), float(c.zd(x)); t = np.linspace(0, 1, m)
    return np.c_[np.full(m, x), hc + t * (hd - hc), zc + t * (zd - zc)]
def cubierta(x, m=12):  # trancanil -> crujia (con brusca)
    hd, zd, cb = float(c.hd(x)), float(c.zd(x)), float(c.comb(x)); t = np.linspace(0, 1, m)
    return np.c_[np.full(m, x), hd * (1 - t), zd + cb * t]
A_fondo, A_cost, A_cub = mesh_area(fondo), mesh_area(costado), mesh_area(cubierta)
# costado sobre la flotacion (T0) y fondo bajo flotacion = superficie mojada
S_moj = c.sup_mojada(T0)
# costado sobre flotacion ~ costado total - parte mojada del costado; se estima como area costado total * fraccion z>T0
def cost_sobre(x, m=12):
    P = costado(x, 60); z = P[:, 2]; return P
def mesh_area_clip(curv, zc_min):
    tot = 0
    for i in range(len(xs) - 1):
        a, b = curv(xs[i], 40), curv(xs[i + 1], 40)
        for k in range(39):
            q = np.array([a[k], a[k+1], b[k+1], b[k]])
            if q[:, 2].mean() < zc_min: continue
            tot += 0.5 * (np.linalg.norm(np.cross(q[1]-q[0], q[2]-q[0])) + np.linalg.norm(np.cross(q[2]-q[0], q[3]-q[0])))
    return 2 * tot
A_cost_sobre = mesh_area_clip(costado, T0)
# mamparos: area de seccion completa (hasta cubierta de crujia) en x de BH1..BH5 + espejo
def area_seccion(x):
    P = c.poligono_seccion(x); y, z = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1)))
bh = {m['id']: m['x'] for m in J['mamparos'] if m['id'] != 'BH0'}
A_bh = {k: area_seccion(v) for k, v in bh.items()}
print("== 1. Areas reales del casco (casco.py) ==")
print("fondo (quilla-pantoque, ambas bandas) %.1f m2; costado total (pantoque-trancanil) %.1f; costado sobre flotacion T=0,98 %.1f; cubierta (con brusca) %.1f" % (A_fondo, A_cost, A_cost_sobre, A_cub))
print("sup. mojada (sin espejo) %.1f m2" % S_moj)
print("mamparos m2:", {k: round(v, 2) for k, v in A_bh.items()}, "suma %.1f" % sum(A_bh.values()))
# ---------- Grubisic ----------
LOA, LWL, BM, DX, TX, D = 21.0, 19.5, 6.0, 2.45, 0.98, 34.67
S1 = 2.825 * math.sqrt(D * LWL); S2 = 1.09 * (2 * LOA + BM) * (DX - TX); S3 = 0.823 * (LOA + LWL) / 2 * BM
for nw in (5, 6):
    S4 = 0.6 * nw * BM * DX; SR = S1 + .73 * S2 + .69 * S3 + .65 * S4
    fd = 0.7 + 2.4 * (D / 1.025) / (LWL ** 2 - 15.8); ct = 1.144 * (TX / DX) ** 0.244; ES = fd * ct * SR
    W = (0.7202 + 0.0628 * 3) * 1.089 * 7.86e-3 * ES ** 1.33
    print("Grubisic NWTB %d: S1 %.1f S2 %.1f S3 %.1f S4 %.1f SR %.1f fdis %.3f ctd %.3f ES %.1f W %.2f t" % (nw, S1, S2, S3, S4, SR, fd, ct, ES, W))
# E_S con areas reales (sustituyendo S1..S4 por las medidas; mamparos estructurales = BH1..BH5; el espejo aparte)
S4r = sum(A_bh.values()); S4r6 = S4r + area_seccion(0.001) if False else S4r
SRr = S_moj + .73 * A_cost_sobre + .69 * A_cub + .65 * S4r
ESr = fd * ct * SRr; Wr = (0.7202 + 0.0628 * 3) * 1.089 * 7.86e-3 * ESr ** 1.33
print("Con areas reales: S1(mojada) %.1f S2(sobre flot.) %.1f S3(cubierta) %.1f S4 %.1f -> SR %.1f ES %.1f W %.2f t" % (S_moj, A_cost_sobre, A_cub, S4r, SRr, ESr, Wr))
SRr2 = A_fondo + .73 * A_cost + .69 * A_cub + .65 * S4r; ESr2 = fd * ct * SRr2
print("Con areas geometricas totales (fondo+costado total): SR %.1f ES %.1f W %.2f t" % (SRr2, ESr2, (0.7202 + 0.0628 * 3) * 1.089 * 7.86e-3 * ESr2 ** 1.33))
# sensibilidad de W a los valores de entrada: W ~ ES^1,33
print("dW/W = 1,33 dES/ES; ES +-10 %% -> W %+.0f %% / %+.0f %%" % (100 * (1.1 ** 1.33 - 1), 100 * (0.9 ** 1.33 - 1)))
# ---------- 2. Casillaje: envolvente ----------
cab = J['cabina']; poly = np.array(cab['planta_exterior']); zp, zt = cab['z_piso'], cab['z_techo']; h = zt - zp
seg = np.hypot(*(np.roll(poly, -1, 0) - poly).T); per = seg.sum() - 0  # poligono cerrado (incluye mamparo de popa)
area_planta = 0.5 * abs(np.dot(poly[:, 0], np.roll(poly[:, 1], -1)) - np.dot(poly[:, 1], np.roll(poly[:, 0], -1)))
techo_x1 = J['cubierta']['techo']['x1']; visera = 0.308 * 2.0   # visera sobre parabrisas aprox 0,308 x ancho frontal ~2 m + chaflanes
A_techo = area_planta + visera
A_par_bruta = per * h
print("\n== 2. Casillaje (envolvente real del JSON) ==")
print("perimetro %.2f m, altura piso-techo %.2f m -> paredes brutas %.1f m2; planta %.2f m2; techo con visera %.1f m2" % (per, h, A_par_bruta, area_planta, A_techo))
# aberturas
puertas = [s for s in cab['salidas'] if s['id'] in ('S_POP', 'S_LAT_E', 'S_LAT_B')]
A_puertas = sum(s['ancho'] * s['alto'] for s in puertas)
A_vent = sum(s['ancho'] * s['alto'] for s in cab['salidas'] if s['id'].startswith('S_VENT'))
# ventanas laterales: entre alfeizar (3,55 popa / 3,80 proa) y cielorraso 4,95 -> alto ~1,25 m; laterales 4,6 m c/u menos puerta 0,7; chaflanes 2 x 1,082 m; popa 3,2-0,7
alf = 3.675; hv = 4.95 - alf
L_lat = 4.6; L_chaf = math.hypot(0.9, 0.6)
A_vid_lat = (2 * (L_lat - 0.7) + 2 * L_chaf) * hv * 0.90   # 90 % vidriado (montantes)
A_vid_pop = (3.2 - 0.7) * hv * 0.90 * 0.0                  # popa: sin ventanas supuestas (separa de cocina/toilette)? se da como alternativa
A_vid_pop_alt = (3.2 - 0.7) * hv * 0.90
print("puertas %.2f m2 (3 x 0,7 x 1,95); S_VENT %.2f m2; vidrio lateral+chaflanes %.1f m2 (sin popa), con popa %.1f" % (A_puertas, A_vent, A_vid_lat, A_vid_lat + A_vid_pop_alt))
# parabrisas: frente 2,0 m, de z 3.8 a 4.95; ya contado (0,30 t)
A_par_frente_vidrio = 2.0 * (4.95 - 3.8)
RHO = 2700.0
def chapa(tp, tt, apert_extra):
    A_net = A_par_bruta - A_puertas - A_vent - A_vid_lat - A_par_frente_vidrio - apert_extra
    return A_net, A_net * tp * 1e-3 * RHO, A_techo * tt * 1e-3 * RHO
casos = {"bajo": dict(tp=3, tt=4, esp_par=0.50, esp_te=0.55, fr=0.25, vid=8, kgv=0.0),
         "central": dict(tp=4, tt=5, esp_par=0.45, esp_te=0.45, fr=0.30, vid=10, kgv=0.0),
         "alto": dict(tp=5, tt=6, esp_par=0.40, esp_te=0.40, fr=0.35, vid=12, kgv=0.0)}
print("caso | A pared neta | chapa pared kg | chapa techo kg | refuerzos kg | puertas kg | otros kg | vidrio lat kg | TOTAL t (con vidrio) / (sin vidrio)")
res = {}
for k, v in casos.items():
    A_net, kp, kt = chapa(v['tp'], v['tt'], 0)
    # refuerzos: perfiles Al ~1,3 kg/m (angulo/bulbo 50x5) en paredes cada esp_par; vigas de techo 2,0 kg/m cada esp_te, + 2 esloras 3 kg/m + vagras perimetrales
    L_ref_par = (per / v['esp_par']) * h * 1.0 * (1.28)
    girder = per * 2 * 1.5            # 2 cinturones horizontales (tope y alfeizar) 1,5 kg/m
    L_ref_te = (5.5 / v['esp_te']) * 3.2 * 0.85 * 2.0 + 2 * 5.5 * 3.0
    refu = L_ref_par + girder + L_ref_te
    soldadura = 0.06 * (kp + kt + refu)
    puertas_kg = 3 * 40 + 3 * 15          # 3 puertas Al c/ marco 40 kg; escotilla S_TECHO 15 kg x?; ver nota
    puertas_kg = 3 * 40 + 20 + 2 * 12      # +escotilla de techo 20 + 2 rejillas S_VENT 12
    otros = 45 + 45 + 15 + 35             # barandilla de techo (~14 m x 3 kg/m) 45; mastil abatible 3 m + base 45; escala exterior 15; trunks/marcos de aberturas de piso 35
    vid = A_vid_lat * (v['vid'] * 2.5) + A_vid_lat * 8   # kg: vidrio (espesor mm x 2,5 kg/m2/mm) + marco 8 kg/m2
    tot_sin = (kp + kt + refu + soldadura + puertas_kg + otros) / 1000
    res[k] = (tot_sin, tot_sin + vid / 1000)
    print("%-8s| %.1f | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f | %.2f / %.2f" % (k, A_net, kp, kt, refu + soldadura, puertas_kg, otros, vid, res[k][1], tot_sin))
print("Vigente 2,935 t sobre %.1f m2 (paredes+techo): %.0f kg/m2; A4 1,1 t -> %.0f kg/m2; mi central %.2f t -> %.0f kg/m2" % (A_par_bruta + A_techo, 2935 / (A_par_bruta + A_techo), 1100 / (A_par_bruta + A_techo), res['central'][1], 1000 * res['central'][1] / (A_par_bruta + A_techo)))
# area del vigente pesos.py
a_sup = 5.5 * 0.85 * 6.0 + 2 * (5.5 + 0.85 * 6.0) * 2.0
print("a_sup pesos.py = %.1f m2 (cabina_L 5,5; 0,85 B; h 2,0)" % a_sup, "vs envolvente real (paredes+techo) %.1f m2" % (A_par_bruta + A_techo))
# ---------- 3. Asiento / LCG / LCB ----------
print("\n== 3. Asiento ==")
def hid(Dt):
    T = c.calado_para_delta(Dt); h = c.hidrostaticas(T)
    return T, h
for Dt in (34.67, 32.56):
    T, h = hid(Dt); print("Delta %.2f t -> T %.3f; LCB %.3f; MTC %s" % (Dt, T, h['LCB'] if 'LCB' in h else -1, {k: round(v, 3) for k, v in h.items() if k in ('MTC', 'TPC', 'LCF', 'KMt', 'KB')}))
# centroide del casillaje (planta): paredes por perimetro, techo por area, mastil/puertas
def cent_poly(P):
    x, y = P[:, 0], P[:, 1]; x1, y1 = np.roll(x, -1), np.roll(y, -1); cr = x * y1 - x1 * y; A = cr.sum() / 2
    return ((x + x1) * cr).sum() / (6 * A)
x_techo = cent_poly(poly)
mid = 0.5 * (poly + np.roll(poly, -1, 0)); x_par = (mid[:, 0] * seg).sum() / seg.sum()
print("\ncentroide x: techo %.2f; paredes (perimetro) %.2f; mastil 8,3; (A4 supone 10,25)" % (x_techo, x_par))
# hipotesis: chapa pared 0.17 t, techo 0.24, refuerzos 0.29, puertas 0.16, otros 0.14 (mastil 0.045 en 8,3 y escala/barandilla), vidrio 0.38 (centroide laterales ~ 10.0)
masas = [(0.173, x_par, 3.95), (0.239 + 0.045, x_techo, 5.05), (0.288, 0.5 * (x_par + x_techo), 4.4), (0.164, 9.9, 4.0), (0.095, 10.0, 5.2), (0.045, 8.3, 6.5), (0.377, 10.0, 4.3)]
W = sum(m[0] for m in masas); xc = sum(m[0] * m[1] for m in masas) / W; zc_ = sum(m[0] * m[2] for m in masas) / W
print("casillaje A3: %.2f t, x_cg %.2f m, z_cg %.2f m (A4: 10,25 / 3,95)" % (W, xc, zc_))
# trimado con momentos: partir de A4 caso 1,1 t: D 32.56, LCG 8.141, KG 1.744 (A4-83). Efecto de pasar a 1,4 t (A3) y opciones de correccion
D0, L0 = 32.56, 8.141
def trim(Dt, LCG, LCB):    # cm, + = por popa (LCG<LCB)
    h = c.hidrostaticas(c.calado_para_delta(Dt)); return (LCB - LCG) * Dt / h['MTC']
def lcb(Dt): return c.hidrostaticas(c.calado_para_delta(Dt))['LCB']
print("\n== 3. Trimado (MTC y LCB de casco.py) ==")
print("v12:  D 34.67 LCG 8.257 LCB %.3f -> %.1f cm popa (A4 5,5)" % (lcb(34.67), trim(34.67, 8.257, lcb(34.67))))
print("A4-83: D 32.56 LCG 8.141 LCB %.3f -> %.1f cm popa (A4 10,7)" % (lcb(32.56), trim(32.56, 8.141, lcb(32.56))))
dw = 1.4 - 1.1; dm = dw * 1.15  # el margen 15 % acompana
Dn = D0 + dm; Ln = (D0 * L0 + dm * xc) / Dn
print("A3 1,4 t (margen 15 %% incluido): D %.2f LCG %.3f -> %.1f cm popa" % (Dn, Ln, trim(Dn, Ln, lcb(Dn))))
# LCG requerido
for obj in (0, 3, 5):
    Lreq = lcb(Dn) - obj * c.hidrostaticas(c.calado_para_delta(Dn))['MTC'] / Dn
    print("  para asiento %d cm popa: LCG %.3f m (corrimiento %+.3f m = %+.1f t.m)" % (obj, Lreq, Lreq - Ln, (Lreq - Ln) * Dn))
# opciones: (a) llevar a proa masas existentes; (b) lastre fijo en el pañol (x 16,5); (c) mover LCB del casco
print("(a) 0,40 t de ancla/cadena/defensas 12,5 -> 16,0: %+.3f m" % (0.40 * 3.5 / Dn))
print("(a2) equipos de seguridad 0,275 t 15,0 -> 17,0: %+.3f m ; TAD 0,148 t 11,9 -> 14,5: %+.3f m" % (0.275 * 2 / Dn, 0.148 * 2.6 / Dn))
for w in (0.3, 0.6):
    print("(b) lastre %.1f t en x 16,5: LCG %+.3f m, D +%.1f t, T +%.1f mm" % (w, w * (16.5 - Ln) / (Dn + w), w, 1000 * w / (c.hidrostaticas(c.calado_para_delta(Dn))['TPC'] * 100) * 1))
print("(c) casco con LCB -0,045 m (p_c 1,3) / -0,307 m (beta 33/58, A3-113): asiento %.1f / %.1f cm popa" % (trim(Dn, Ln, lcb(Dn) - 0.045), trim(Dn, Ln, lcb(Dn) - 0.307)))
# sensibilidad al peso de casco (Grubisic corregido 9,1 vs 12,5): quita masa en x 8,97 y margen en 8,78
for wc in (9.1, 10.9, 12.5, 14.3):
    dwc = (wc - 12.5); dmm = dwc * 0.15; Dc = Dn + dwc + dmm; Lc = (Dn * Ln + dwc * 8.97 + dmm * 8.78) / Dc
    print("casco %.1f t: D %.2f LCG %.3f asiento %.1f cm popa" % (wc, Dc, Lc, trim(Dc, Lc, lcb(Dc))))
