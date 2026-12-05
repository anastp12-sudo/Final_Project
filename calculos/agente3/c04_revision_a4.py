"""Ronda 1 del debate A3-A4 (A3-65...): recalculo INDEPENDIENTE de lo esencial de A4-20...46 y 'Valores canonicos C0 v8'.
Independiente = pesos, tanque, Savitsky y huelgo 3D escritos aqui (no se importa potencia.py, cierre_v8.py ni tanques.py de A4).
Compartido (inevitable): casco.py de A3 (hidrostaticas) y arreglo_general.json (datos). Unidades SI; x desde espejo (+proa), y + estribor, z desde linea base.
Reproducir: cd calculos/agente3 && python3 c04_revision_a4.py   (salida: salida_c04/revision_a4_ronda1.txt)"""
import os, json, sys
import numpy as np
from scipy.optimize import fsolve, brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from casco import Casco
c = Casco(); Lw = c.p.Lw; RHO = 1.025; G = 9.80665; KN = 0.514444
D = json.load(open(os.path.join(H, "salida_c04", "arreglo_general.json"), encoding="utf-8")); cp = D["centros_propuestos_t"]
L = []
def P(s=""): print(s); L.append(s)

# ---------------------------------------------------------------- 1. tanque de combustible (integracion propia sobre malla)
def tanque(x1, x2, yi, yo, z2, nx=101, ny=150, nz=200):
    """Volumen geometrico y centroide de la caja [x1,x2]x[yi,yo]x[0,z2] recortada por el casco (lado de estribor)."""
    xs = np.linspace(x1, x2, nx); zs = np.linspace(0, z2, nz); dz = zs[1] - zs[0]
    ys = np.linspace(yi, yo, ny); dy = ys[1] - ys[0]
    V = 0; mx = 0; my = 0; mz = 0
    for x in xs:
        zk = float(c.zk(x)); zd = float(c.zd(x))
        Ax = 0; ay = 0; az = 0
        for z in zs:
            if z < zk or z > zd: continue
            sm = float(c.semimanga(x, z)[0])      # semimanga del casco a esa altura
            if np.isnan(sm) or sm <= yi: continue
            w = min(sm, yo) - yi                   # ancho disponible dentro del casco
            Ax += w * dz; ay += w * dz * (yi + w / 2); az += w * dz * z
        wx = 0.5 if x in (xs[0], xs[-1]) else 1.0
        V += wx * Ax; mx += wx * Ax * x; my += wx * ay; mz += wx * az
    dx = xs[1] - xs[0]
    return V * dx, mx / V, my / V, mz / V
P("=== 1. Tanque de combustible A4-44 (x 2,50-5,05; y 1,87-3,20; z 0-1,857) integrado por malla propia ===")
V1, cx, cy, cz = tanque(2.5, 5.05, 1.87, 3.20, 1.857)
f_util = 0.97 * (0.98 - 0.015); f_neto = 0.97 * 0.98
P(f"  V geometrico c/u {V1*1000:.1f} L (A4: 2216,8) ; util c/u {V1*f_util*1000:.1f} L -> 2 tanques {2*V1*f_util*1000:.0f} L (A4: 4150,0) ; centroide x {cx:.3f} y {cy:.3f} z {cz:.3f} (A4: 3,79 / 2,36 / 1,44)")
m_comb = 2 * V1 * f_neto * 0.85
P(f"  masa de combustible lleno (98 %, f_estr 0,97, rho 0,85): {m_comb:.3f} t (A4: 2 x 1,791 = 3,582)")
xs_ = np.linspace(2.5, 5.05, 52); zdmin = min(float(c.zd(x)) for x in xs_)
P(f"  zd (cubierta en crujia/trancanil) minimo en x 2,5-5,05: {zdmin:.3f} m ; hueco tapa-viga (viga 0,09) = {zdmin-0.09-1.857:.3f} m (A4: 0,522)")
P(f"  Semimanga del casco a z 1,857: x2,5 {float(c.semimanga(2.5,1.857)[0]):.3f} / x3,8 {float(c.semimanga(3.8,1.857)[0]):.3f} / x5,05 {float(c.semimanga(5.05,1.857)[0]):.3f} m (>= 3,20 ? el tanque llega al costado)")
# interferencias con equipos del arreglo vigente (cajas)
def solapa(a, b):
    return all(a[i] < b[j] and b[i] < a[j] for i, j in ((0, 1), (2, 3), (4, 5)))
caja = (2.5, 5.05, 1.87, 3.20, 0.0, 1.857)
P("  Interferencias 3D del tanque (caja recta) con equipos/espacios de arreglo_general.json:")
n_i = 0
for e in D["equipos"]:
    b = (e["x0"], e["x1"], min(e["y0"], e["y1"]), max(e["y0"], e["y1"]), e["z0"], e["z1"])
    if solapa(caja, b): P(f"    SOLAPE con {e['id']} {b}"); n_i += 1
for t in D["tanques"]:
    if t["id"].startswith("TF"): continue
    yy = (t["y_interior"], t["y_exterior_max"]) if t["signo_banda"] > 0 else (-t["y_exterior_max"], -t["y_interior"])
    b = (t["x0"], t["x1"], yy[0], yy[1], t["z0"], t["z1"])
    if solapa(caja, b): P(f"    SOLAPE con {t['id']} {b}"); n_i += 1
P(f"    -> {n_i} solapes. Corredores (y): BAT_E y1 1,15 -> {1.87-1.15:.2f} m ; TAB y1 1,15 -> {1.87-1.15:.2f} m ; TAC y 1,20 -> {1.87-1.2:.2f} m. BH1 x 2,0: {2.5-2.0:.2f} m ; BH2 x 5,5: {5.5-5.05:.2f} m")
P(f"  Zona TF de arreglo_general.json (A3) VIGENTE: x {D['tanques'][0]['x0']}-{D['tanques'][0]['x1']}, y_int {D['tanques'][0]['y_interior']}, z1 {D['tanques'][0]['z1']} -> el JSON NO refleja aun el tanque de A4-44 (y_int 1,87 / z2 1,857 / x 2,5-5,05): A3 debe regenerarlo (A3-65).")

# ---------------------------------------------------------------- 2. pesos y cierre (propio)
P("\n=== 2. Cierre de pesos, T, asiento, KG, GMt (propio; casco de A3) ===")
KEYS = [k for k in cp if k not in ("margen_de_diseno", "alojamiento_cocina_toilette") and k in (
    'casco','superestructura','maquinaria_motores_y_reductores','maquinaria_lineas_helices_timones','sistemas_electricos','sistemas_tuberias_y_fluidos',
    'sistemas_gobierno_y_contra_incendio','sistemas_ventilacion_HVAC','habilitacion_butacas_y_acomodacion','equipo_navegacion_comunicaciones','equipo_cubierta_fondeo_defensas')]
items = [(k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]) for k in KEYS]
Wg = sum(i[1] for i in items)
nuevos = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"]
Wn = sum(i["masa_t"] for i in nuevos); Wel = 0.100
P(f"  Grupos sin margen {Wg:.3f} t ; items nuevos A3-40/41 {Wn:.3f} t ; ELEC 0,100 t ; margen 15 % = {0.15*(Wg+Wn+Wel):.3f} t (A4: 3,973 t) -> rosca {1.15*(Wg+Wn+Wel):.3f} t (A4: 30,457)")
items += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in nuevos] + [("ELEC", Wel, 3.8, 0.0, 1.2)]
Wb = sum(i[1] for i in items); items.append(("margen15", 0.15 * Wb, 8.78, 0.0, 1.75))
# consumibles: personas, seguridad, viveres (cp); liquidos: combustible propio; agua/aceite/residuos segun A4-14 (masas de A4-01/14)
fijos = [("pers", cp["personas y equipaje (11)"]), ("seg", cp["equipos de seguridad removibles"])]
def cond(fc, fr):
    it = list(items) + [(n, d["peso_t"], d["x"], 0.0, d["z"]) for n, d in fijos]
    v = cp["viveres"]; it.append(("viv", v["peso_t"] * fc, v["x"], 0, v["z"]))
    it.append(("comb", m_comb * fc, cx, 0.0, cz))               # fraccion lineal (centroide fijo: aprox. al 10 %, ver nota)
    # liquidos pequenos con las posiciones de las zonas de arreglo_general.json (TAD, TAN, TAG, TAC_L/S, TSL) y masas de A4-14 (L x rho x 0,98 x 0,97 aprox.)
    it += [("agua", 0.200 * fc, 11.695, 0, 0.708), ("aceite_limpio", 0.107 * fc, 3.85, 0, 1.03),
           ("negras", 0.121 * fr, 10.748, 0, 0.702), ("grises", 0.100 * fr, 11.695, 0, 0.708), ("aceite_sucio", 0.108 * fr, 3.85, 0, 1.03), ("sentinas", 0.095 * fr, 7.5, 0, 0.21)]
    W = sum(i[1] for i in it); return W, sum(i[1]*i[2] for i in it)/W, sum(i[1]*i[4] for i in it)/W
def equil(W, lcg):
    f = lambda z: [c.volumen(z[0], 0.0, z[1], n=121)["V"] - W / RHO, c.volumen(z[0], 0.0, z[1], n=121)["LCB"] - lcg]
    s = fsolve(f, [0.98, 0.0], xtol=1e-8); return float(s[0]), float(s[1])
res = {}
for nm, fc, fr in (("Plena carga", 1, 1), ("Salida", 1, 0), ("Llegada 10 %", 0.1, 1)):
    W, lcg, kg = cond(fc, fr); T, th = equil(W, lcg); h0 = c.hidrostaticas(T, RHO); h1 = c.hidrostaticas(T, RHO, asiento_deg=th)
    res[nm] = dict(W=W, lcg=lcg, kg=kg, T=T, th=th, lcb=h0["LCB"])
    P(f"  {nm:13s} Delta {W:.3f} t | LCG {lcg:.3f} m ({lcg/Lw:.4f} Lw) | KG {kg:.3f} | T(Lw/2) {T:.3f} m | asiento {Lw*np.tan(np.radians(th))*100:+.1f} cm (+popa) | LCG-LCB {lcg-h0['LCB']:+.3f} m = {100*(lcg-h0['LCB'])/Lw:+.2f} % Lw | KMt {h0['KMt']:.3f} / con asiento {h1['KMt']:.3f} | GMt {h0['KMt']-kg:.2f} / {h1['KMt']-kg:.2f}")
P("  (A4 v8: 36,11/35,69/32,57 t ; LCG-LCB -0,76/-0,83/+1,31 ; KG 1,818/1,832/1,862 ; GMt 2,87-2,97/2,84-2,96/2,77-2,62.  Residuos y aceite: masas simplificadas de A4-01/14; el combustible al 10 % usa centroide del tanque lleno: error < 0,01 m en LCG.)")
# motores: 2,4 kg/kW
P(f"  Motores+reductores: cp {cp['maquinaria_motores_y_reductores']['peso_t']:.3f} t = {1000*cp['maquinaria_motores_y_reductores']['peso_t']/1038:.2f} kg/kW sobre 1 038 kW (A4-10: 2,4 kg/kW = {2.4*1038/1000:.2f} t; la diferencia {cp['maquinaria_motores_y_reductores']['peso_t']-2.4*1038/1000:+.2f} t es conservadora; F04: 1,94 kg/kW solo motor)")

# sensibilidad del trimado de llegada
dm = res["Llegada 10 %"]; Wl, lcgl = dm["W"], dm["lcg"]
exceso = (lcgl - dm["lcb"]) - 0.01 * Lw
P(f"\n  Llegada: LCG-LCB excede +1 % Lw por {exceso:.3f} m ; momento a corregir {Wl*exceso:.2f} t.m ; p.ej. mover los motores (2,958 t) {Wl*exceso/2.958:.2f} m a popa (BH2 a 1,00 m: NO cabe) o 0,5 t de lastre/equipo {Wl*exceso/0.5:.1f} m a popa")

# ---------------------------------------------------------------- 3. Savitsky 1964 propio
def cf(Re): return 0.075 / (np.log10(Re) - 2) ** 2
def savitsky(Delta, LCG, VCG, b=5.15, beta=19.14, V_kn=21.0, eps_deg=9.25, z_eje=0.35, acotar=False):
    V = V_kn * KN; Cv = V / np.sqrt(G * b); W = Delta * 1e3 * G; rho = 1025.0; be = np.radians(beta); ep = np.radians(eps_deg)
    def modelo(x, LCGx):
        td, lam, Tn = abs(x[0]) + 1e-6, abs(x[1]) + 1e-6, x[2]; t = np.radians(td)
        CL0 = td ** 1.1 * (0.012 * lam ** 0.5 + 0.0055 * lam ** 2.5 / Cv ** 2); CLb = CL0 - 0.0065 * beta * CL0 ** 0.6
        N = 0.5 * rho * V ** 2 * b ** 2 * CLb; lcp = lam * b * (0.75 - 1 / (5.21 * Cv ** 2 / lam ** 2 + 2.39))
        a0 = 0.012 * np.sqrt(lam) * td ** 1.1; V1 = V * np.sqrt(max(1 - (a0 - 0.0065 * beta * a0 ** 0.6) / (lam * np.cos(t)), 0.3))
        Rf = 0.5 * rho * V1 ** 2 * (lam * b ** 2 / np.cos(be)) * (cf(V1 * lam * b / 1.1883e-6) + 0.0004)
        zp = 0.25 * b * np.tan(be); f = VCG - z_eje
        return [(Tn * np.cos(ep) - Rf - W * np.sin(t)) / W, (N + Tn * np.sin(ep) - W * np.cos(t)) / W, (N * (lcp - LCGx) - Rf * (VCG - zp) + Tn * f * np.cos(ep)) / (W * b)], (td, lam, Tn, N, Rf)
    def resolver(LCGx):
        for t0 in (3, 5, 7, 9):
            for l0 in (2, 3, 4):
                s, _, ier, _ = fsolve(lambda x: modelo(x, LCGx)[0], [t0, l0, 0.15 * W], full_output=True)
                if ier == 1 and np.max(np.abs(modelo(s, LCGx)[0])) < 1e-7 and 0.5 < s[0] < 20 and 0.5 < s[1] < 8 and s[2] > 0: return s
        raise RuntimeError("sin convergencia")
    def sal(LCGx):
        s = resolver(LCGx); _, (td, lam, Tn, N, Rf) = modelo(s, LCGx); t = np.radians(td)
        Lk = lam * b + b * np.tan(be) / (2 * np.pi * np.tan(t)); Rc = N * np.sin(t) + Rf * np.cos(t)
        Ra = 0.5 * 1.225 * V ** 2 * 0.8 * (0.9 * 6.0 * 2.5 * 2.0 + 0.5 * 6.0 * 1.0)      # = A4 (B 6,0; cabina_h 2,5 supuesta igual que params.py)
        return dict(tau=td, lam=lam, Lk_Lw=Lk / Lw, R=(Rc * 1.12 + Ra) / 1e3, Rc=Rc / 1e3, LCG=LCGx, Cv=Cv)
    s = sal(LCG)
    if acotar and s["Lk_Lw"] > 1.0:
        x = brentq(lambda xx: sal(xx)["Lk_Lw"] - 1.0, 0.25 * Lw, LCG, xtol=1e-4); s2 = sal(x); s2["libre"] = s; return s2
    return s
P("\n=== 3. Savitsky 1964 propio (b 5,15; beta 19,14; apendices +12 %; aire Cd 0,8; eps 9,25 gr) ===")
pl = res["Plena carga"]
sl = savitsky(pl["W"], pl["lcg"], pl["kg"]); sa = savitsky(pl["W"], pl["lcg"], pl["kg"], acotar=True)
P(f"  Plena carga libre  : tau {sl['tau']:.2f} gr, lam {sl['lam']:.2f}, Lk/Lw {sl['Lk_Lw']:.3f}, R {sl['R']:.1f} kN  (A4: libre Lk/Lw 1,175, tau 3,24)")
P(f"  Plena carga acotado: tau {sa['tau']:.2f} gr, Lk/Lw {sa['Lk_Lw']:.3f}, R {sa['R']:.1f} kN, LCG equiv {sa['LCG']:.2f} m (A4: R 42,4, tau 4,10)  -> libre/acotado {sl['R']/sa['R']:.3f}")
Vm = 21 * KN; PE = sa["R"] * Vm
for eo in (0.58, 0.62):
    PB = PE / (eo * 0.98 * 0.97); MCR = PB * 1.15 / 0.90
    P(f"  eta_o {eo}: PE {PE:.0f} kW ; P_B calma {PB:.0f} ; servicio +15 % {PB*1.15:.0f} ; MCR req. {MCR:.0f} kW ({100*(MCR/1038-1):+.1f} % vs 1 038)")
etaT = 0.58 * 0.98 * 0.97
PBs = PE / etaT * 1.15
q = PBs * 0.215 / 0.85 / 21; qe = (PE / (0.62 * 0.98 * 0.97)) * 0.205 / 0.85 / 21
P(f"  Consumo de diseno {q:.2f} L/MN ({q*21:.0f} L/h) (A4 11,52) ; esperado {qe:.2f} L/MN (A4 8,93) ; 300 MN = {300*q:.0f} L ; reserva con 4 150 L = {100*(4150/(300*q)-1):.1f} % ; autonomia {4150/q:.0f} MN ({4150/q/1.2:.0f} con 20 %)")
P(f"  Nota: el consumo de diseno ya incluye +15 % de mar; con el esperado la reserva es {100*(4150/(300*qe)-1):.0f} %. La reserva 20 % se aplica sobre un consumo ya cargado (doble conservadurismo).")
# trimado de llegada: efecto en R
ll = res["Llegada 10 %"]
sA = savitsky(ll["W"], ll["lcg"], ll["kg"], acotar=True); sB = savitsky(ll["W"], ll["lcb"] + 0.01 * Lw, ll["kg"], acotar=True)
P(f"  Llegada a 21 kn (Delta {ll['W']:.2f} t): R/Delta = {sA['R']/ (ll['W']*G):.4f} con LCG real ; {sB['R']/(ll['W']*G):.4f} con LCG-LCB = +1,00 % Lw  (dif {100*(sA['R']/sB['R']-1):+.2f} %)")
P(f"  Plena carga R/Delta {sa['R']/(pl['W']*G):.4f}")
for dl in (-0.3, 0.0, 0.3):
    s = savitsky(pl["W"], pl["lcg"] + dl, pl["kg"], acotar=True); P(f"    barrido LCG {pl['lcg']+dl:.2f} m ({100*(pl['lcg']+dl-pl['lcb'])/Lw:+.2f} % Lw): R {s['R']:.1f} kN, tau {s['tau']:.2f}")

P("  Sensibilidad de R a LCG con Savitsky LIBRE (sin tope Lk; no fisico si Lk>Lw, solo indicador) y con el acotado (R constante por construccion):")
for dl in (-0.30, -0.15, 0.0, 0.15, 0.30, 0.45):
    s_ = savitsky(pl["W"], pl["lcg"] + dl, pl["kg"]); P(f"    LCG-LCB {100*(pl['lcg']+dl-pl['lcb'])/Lw:+.2f} % Lw: libre tau {s_['tau']:.2f} gr, Lk/Lw {s_['Lk_Lw']:.2f}, R {s_['R']:.1f} kN")
s_a = savitsky(ll["W"], ll["lcg"], ll["kg"]); s_b = savitsky(ll["W"], ll["lcb"] + 0.01 * Lw, ll["kg"])
P(f"  Llegada, Savitsky libre: R/Delta {s_a['R']/(ll['W']*G):.4f} (LCG real, +{100*(ll['lcg']-ll['lcb'])/Lw:.2f} %) vs {s_b['R']/(ll['W']*G):.4f} (+1,00 %): {100*(s_a['R']/s_b['R']-1):+.2f} %")

# ---------------------------------------------------------------- 4. eje: epsilon, psi, huelgo punta-casco 3D
P("\n=== 4. Eje / hélice A4-40..42 (geometria de arreglo_general.json) ===")
me = D["sala_maquinas"]["motores"][0]["eje"]; hub = np.array(me["helice"]); br = np.array(me["brida"]); Dh = me["diam_helice"]
v = br - hub; Lv = np.linalg.norm(v); eps = np.degrees(np.arcsin(v[2] / Lv)); pl_ = np.degrees(np.arctan(abs(v[1]) / v[0]))
tau = 4.10; psi = np.degrees(np.arccos(np.cos(np.radians(eps + tau)) * np.cos(np.radians(pl_))))
P(f"  hub {hub} brida {br} L {Lv:.3f} m: eps 3D {eps:.2f} gr ; planta {pl_:.2f} gr ; psi(tau 4,10) {psi:.2f} gr (A4: 7,79 / 7,13 / 13,83)")
# huelgo 3D: circulo de puntas (plano normal al eje) vs fondo (malla de la superficie)
u = v / Lv; e1 = np.cross(u, [0, 0, 1]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
th_ = np.linspace(0, 2 * np.pi, 721); ring = hub[None] + (Dh / 2) * (np.cos(th_)[:, None] * e1 + np.sin(th_)[:, None] * e2)
from scipy.spatial import cKDTree
xs = np.arange(0.2, 4.01, 0.02); ys = np.arange(0.0, 3.2, 0.02); pts = []
for x in xs:
    zk = float(c.zk(x)); hc = float(c.hc(x)); zc = float(c.zc(x))
    for y in ys:
        if y <= hc: pts.append((x, y, zk + (zc - zk) * y / hc))       # fondo en V (quilla -> pantoque); el costado queda lejos
tree = cKDTree(np.array(pts)); dmin, _ = tree.query(ring)
P(f"  huelgo punta-casco 3D = {dmin.min():.3f} m = {dmin.min()/Dh:.3f} D (A4: 0,181 m = 0,201 D ; F19: 0,15-0,20 D) ; punta mas baja z {ring[:,2].min():.3f} ; calado a esa cota {1.278:.3f} (A4)")
P(f"  cobertura estatica: punta superior z {ring[:,2].max():.3f} -> sumergencia {(0.98-ring[:,2].max()):.3f} m = {(0.98-ring[:,2].max())/Dh:.2f} D (A4: 0,42 D)")

open(os.path.join(H, "salida_c04", "revision_a4_ronda1.txt"), "w", encoding="utf-8").write("\n".join(L))
