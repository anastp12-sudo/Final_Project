"""A4-91..A4-96  CIERRE v13 (FINAL C0): v12 + casillaje 1,4 t en (x 10,0; z 4,5) [A3-115] + variantes de proa (p_c 1,3 / V profunda) + corrimientos de masas [A3-116].
Cadena = v12 (cierre_v12.py: rosca A3 + habilitacion + electrico + vidrio, margen 15 % SUMA, tanques 4 315 L, Savitsky acotado, eta_o 0,58, servicio 15 %).
El casco se cambia con T3.c (casco.py de A3, solo lectura; las variantes son Params copiados en memoria: NO se escribe casco_params.json).
Reproducir: cd calculos/agente4/cierre_v13 && python3 -I cierre_v13.py  -> salida/cierre_v13.txt, condiciones_carga_v13.csv, variantes_v13.csv"""
import os, sys, csv, copy, json
import numpy as np
from dataclasses import replace
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import layout_A4 as _LA
_LA.TF_X2 = 5.15; _LA.LUTIL_COMB = 4315.0; _LA.V_GEOM_COMB = _LA.LUTIL_COMB/1000/(_LA.F_ESTR*(_LA.LLEN-_LA.INUTIL))
import c04_cierre_trim as T3
import casco as C
import potencia, normativa
from params import OPCION_B_21M
Lw = T3.c.p.Lw; RHO = 1.025; RHO_G = 0.85
D, TK, S = T3.cargar(); cp0 = D["centros_propuestos_t"]
X_FIJO = 12.5   # x original del grupo fondeo/defensas (0,65 t) antes del corrimiento A3-116/A4-92
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
ELEC = dict(id="ELEC_HOTEL", masa_t=0.100, x=3.8, y=0.0, z=1.2)
EPS = 7.85 + 1.4
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=EPS, eta_G=0.97)
# ajustes v11 (A3-96/98) tal como en cierre_v12.py
F11 = [('mastil', .080, 8.70, .080, 8.30, 5.20), ('TAB', .150, 2.75, .150, 3.09, 1.35), ('CO2', .200, 3.00, .200, 3.10, 1.40), ('ESC_AUX', .005, 4.35, .005, 5.30, 1.7),
 ('ESC_ALOJ', .045, 11.20, .045, 11.35, 1.75), ('ESC_SM_herraje', 0, 9.0, .010, 9.80, 2.2), ('ESC_POP', .010, 1.30, .010, 1.20, 2.0), ('butacas1+practicos', .46, 8.80, .46, 8.70, 3.70),
 ('panol_E5', .300, 16.0, .300, 16.10, 1.40), ('ESC_CAD', 0, 18.65, .020, 18.65, 2.55), ('techo', 0, 7.65, .020, 7.65, 5.05), ('peldanos', 0, 12.10, .012, 12.10, .95), ('asideros', 0, 9.50, .020, 9.50, 4.60)]
AJ11 = []
for n, m0, x0, m1, x1, z in F11:
    if m1: AJ11.append(("v11+" + n, m1, x1, 0.0, z))
    if m0: AJ11.append(("v11-" + n, -m0, x0, 0.0, z))
L = []
def P(s=""): print(s); L.append(s)

# ---------------- casco (variantes de proa) ----------------
bC = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 33.0), (0.95, 58.0), (1.04, 64.0))
bF = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 30.0), (0.95, 55.0), (1.04, 62.0))
VARS = {"base": {}, "A p_c1,3": dict(p_c=1.3), "C b33/58": dict(beta_pts=bC), "D A+C": dict(p_c=1.3, beta_pts=bC), "F A+b30/55": dict(p_c=1.3, beta_pts=bF)}
_CASCOS = {}
def casco_var(nm):
    if nm not in _CASCOS:
        p = copy.deepcopy(C.cargar_params())
        for k, v in VARS[nm].items(): setattr(p, k, v)
        _CASCOS[nm] = C.Casco(p)
    return _CASCOS[nm]

CAS_V12 = (2.935, 10.25, 3.95)   # superestructura vigente (v12)
def cierre(m_casco=12.5, cas=CAS_V12, hull="base", fc=1.0, fr=1.0, rosca_extra=0.0, ancla_x=None, seg_x=None, tad_x=None, lastre=None):
    """Condicion (modo SUMA). cas=(masa, x, z) del casillaje. ancla_x: nuevo x de 0,4 t de fondeo; seg_x: nuevo x de los equipos de seguridad; tad_x: nuevo LCG del tanque de agua dulce; lastre=(t,x,z)."""
    cc = casco_var(hull); T3.c = cc
    cp = copy.deepcopy(cp0)
    cp["superestructura"] = dict(peso_t=cas[0], x=cas[1], z=cas[2])
    # CORRECCION (C1 ronda 2): arreglo_general.json ya trae el grupo en x 14,654 (A3-118: 0,4 t a x 16,0 + 0,25 t de defensas fijas a x 12,5). Se parte SIEMPRE de la posicion original (0,4 t moviles a x 12,5 = X_FIJO) para no aplicar el corrimiento dos veces.
    f = cp["equipo_cubierta_fondeo_defensas"]; m = f["peso_t"]; f["x"] = X_FIJO if ancla_x is None else ((m-0.4)*X_FIJO + 0.4*ancla_x)/m
    if seg_x is not None: cp["equipos de seguridad removibles"]["x"] = seg_x
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = m_casco
    it = [(k, base[k]*(1+rosca_extra), cp[k]["x"], 0.0, cp[k]["z"]) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"])] + AJ11
    if lastre: it.append(("LASTRE", lastre[0], lastre[1], 0.0, lastre[2]))
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15*Wsm, 8.78, 0.0, 1.75)); Wr = sum(i[1] for i in it)
    for k in T3.PERS: it.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]))
    it.append((T3.VIV, cp[T3.VIV]["peso_t"]*fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"]))
    for nm, f in [(n, fc) for n in T3.CONSUM] + [(n, fr) for n in T3.RESID]:
        cd = TK[nm].condicion(f); x = tad_x if (nm == "AGUA_DULCE" and tad_x is not None) else cd["LCG"]
        it.append((nm, cd["masa"], x, cd["TCG"], cd["VCG"]))
    W = sum(i[1] for i in it); LCG = sum(i[1]*i[2] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W
    Tm, th = T3.equilibrio(W, LCG); h = cc.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = cc.hidrostaticas(Tm, RHO)
    return dict(W=W, Wr=Wr, LCG=LCG, KG=KG, T=Tm, th=th, asiento_cm=Lw*np.tan(np.radians(th))*100, LCB=h0["LCB"], dif=LCG-h0["LCB"], KMt0=h0["KMt"], KMt=h["KMt"],
                GM0=h0["KMt"]-KG, GM=h["KMt"]-KG, Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)))

def pot(r, eta_o=0.58, ms=0.15, sfoc=0.215, V=21.0, MCRinst=1102.0):
    d = replace(d0, eta_o=eta_o, margen_servicio=ms, V_kn=V)
    s = potencia.savitsky_acotado(d, r["W"], r["LCG"], r["KG"]); pf = potencia.potencia_freno(d, s["PE_kW"])
    q = pf["PB_servicio_kW"]*sfoc/RHO_G/V; qe = pf["PB_calma_kW"]*0.205/RHO_G/V
    return dict(R=s["R_tot_kN"], PE=s["PE_kW"], tau=s["tau"], PBc=pf["PB_calma_kW"], PBs=pf["PB_servicio_kW"], MCR=pf["MCR_adoptada_kW"], q=q, Lh=q*V, qe=qe, Lh_e=qe*V,
                res=100*(4315/(300*q)-1), aut=4315/q, aut_res=4315/q/1.2, Lreq=300*1.2*q, pct_inst=100*pf["PBs"]/MCRinst if False else 100*pf["PB_servicio_kW"]/MCRinst)
def fila(nm, r, p=None):
    s = f"{nm:44s} D {r['W']:6.2f} T {r['T']:.3f} LCG {r['LCG']:.3f} KG {r['KG']:.3f} LCB {r['LCB']:.3f} ast {r['asiento_cm']:+5.1f} cm ({r['th']:+.2f} gr) dif {100*r['dif']/Lw:+5.2f} %Lw KMt {r['KMt0']:.2f} GMt {r['GM0']:.2f}"
    if p: s += f" | MCR {p['MCR']:5.0f} L/MN {p['q']:5.2f} res {p['res']:4.1f} %"
    return s

# ---------- [0] control v12 ----------
r = cierre(); P(f"[0] Control v12 (casillaje 2,935 t en 10,25/3,95; casco base): Delta {r['W']:.3f} (v12 34,673), LCG {r['LCG']:.3f} (8,257), KG {r['KG']:.3f} (1,860), T {r['T']:.3f}, asiento {r['asiento_cm']:.1f} cm (5,5)")
# ---------- [1] casillaje: sensibilidades y casillaje en el centro de A3 vs de A4 ----------
P("\n[1] Casillaje (casco 12,5 t, hull base, SIN corrimientos): efecto de masa, x y z")
for nm, cas in [("A4-83: 1,1 t (10,25; 3,95)", (1.1, 10.25, 3.95)), ("A3-115: 1,4 t (10,0; 4,5)", (1.4, 10.0, 4.5)), ("1,4 t en (10,25; 3,95)", (1.4, 10.25, 3.95)), ("1,2 t (10,0; 4,5)", (1.2, 10.0, 4.5)), ("1,6 t (10,0; 4,5)", (1.6, 10.0, 4.5))]:
    r = cierre(cas=cas); P(fila(nm, r, pot(r)))
# ---------- [2] variantes de proa con casillaje 1,4 (A3-115) ----------
CAS = (1.4, 10.0, 4.5)
P("\n[2] Casillaje 1,4 t (10,0; 4,5), casco 12,5 t: variantes de proa, SIN corrimientos")
VR = {}
for hn in VARS:
    r = cierre(cas=CAS, hull=hn); VR[hn] = r; P(fila(hn, r))
P("   Con los corrimientos A3-116 (ancla/cadena 0,4 t a x 16,0; seguridad a x 17; TAD a x 14,5)")
for hn in VARS:
    r = cierre(cas=CAS, hull=hn, ancla_x=16.0, seg_x=17.0, tad_x=14.5); P(fila(hn + " + corr. A3 completos", r))
# ---------- [3] descomposicion de corrimientos ----------
P("\n[3] Efecto individual de cada corrimiento (hull base, casillaje 1,4): dLCG [m] / dasiento [cm]")
b0 = cierre(cas=CAS)
for nm, kw in [("ancla/cadena 0,4 t 12,5 -> 16,0", dict(ancla_x=16.0)), ("ancla/cadena 0,4 t 12,5 -> 19,0 (caja de cadenas real x 18,2-19,8)", dict(ancla_x=19.0)),
               ("seguridad 0,275 t 15,0 -> 17,0", dict(seg_x=17.0)), ("seguridad 0,275 t 15,0 -> 16,0", dict(seg_x=16.0)), ("TAD x 10,7 -> 14,5", dict(tad_x=14.5)),
               ("lastre 0,3 t x 16,5 z 1,4", dict(lastre=(0.3, 16.5, 1.4)))]:
    r = cierre(cas=CAS, **kw); P(f"  {nm:62s} dLCG {r['LCG']-b0['LCG']:+.3f} m  dT {1000*(r['T']-b0['T']):+.1f} mm  asiento {r['asiento_cm']:+5.1f} cm (base {b0['asiento_cm']:+.1f})  dif {100*r['dif']/Lw:+.2f} %Lw")

# ---------- [4] casillaje: verificacion aritmetica independiente de A3-115 y centro ----------
P("\n[4] Casillaje A3-115: reproduccion de la tabla (central) y centro ponderado")
per, h = 16.56, 2.10; paredes = per*h; techo = 17.06 + 0.6
abert = 4.09 + 0.96 + 11.4 + 2.3                       # puertas, rejillas, vidrios laterales/chaflanes, parabrisas (A3-115)
cp_ = paredes - abert; rho_al = 2.700
chapa_p = cp_*0.004*rho_al*1000; chapa_t = techo*0.005*rho_al*1000
vidrio = 11.4*(0.010*2.5*1000 + 8.0)                 # 10 mm (25 kg/m2) + marco 8 kg/m2
refu, puertas, otros = 288.0, 164.0, 140.0              # A3-115 (perfiles: ver tabla de A3; [NV])
tot = chapa_p + chapa_t + vidrio + refu + puertas + otros
P(f"  paredes brutas {paredes:.1f} m2 (A3 34,8), techo {techo:.1f} (17,7), aberturas {abert:.1f}, chapa neta pared {cp_:.1f} m2 (A3 16,0)")
P(f"  chapa pared 4 mm {chapa_p:.0f} kg (173), techo 5 mm {chapa_t:.0f} (239), vidrio {vidrio:.0f} (377), refuerzos/puertas/otros (A3, no recalculados) {refu+puertas+otros:.0f} -> total {tot/1000:.3f} t (A3 1,38 t; 1,00 sin vidrio)")
zc_ = (chapa_p*4.0 + chapa_t*5.05 + refu*4.5 + puertas*3.9 + otros*4.8 + vidrio*4.25)/tot
P(f"  z ponderado (paredes 4,0; techo 5,05; refuerzos 4,5; puertas 3,9; otros 4,8; vidrio 4,25) = {zc_:.2f} m (A3 4,5; A4-80 3,95): dKG por usar {zc_:.2f} en vez de 4,5 = {1.4*(zc_-4.5)/32.9:+.4f} m")
P("  Contraste A4-80 (central 0,91 t + vidrios laterales 0,12-0,16 t = 1,03-1,07 t): A3 es +30 % (techo 5 mm caminable, 11,4 m2 de vidrio de 10 mm + marcos vs 6-8 m2 de 8 mm). Banda ADOPTADA 1,0-1,7 t (A4+A3).")
for m in (1.0, 1.4, 1.7):
    r = cierre(cas=(m, 10.0, 4.5), hull="A p_c1,3", ancla_x=16.0); p = pot(r); P(f"  casillaje {m:.1f} t (A + ancla 16,0): D {r['W']:.2f} T {r['T']:.3f} LCG {r['LCG']:.3f} KG {r['KG']:.3f} asiento {r['asiento_cm']:+.1f} cm ({r['th']:+.2f} gr) dif {100*r['dif']/Lw:+.2f} %Lw GMt {r['GM0']:.2f} MCR {p['MCR']:.0f}")

# ---------- [5] Tanques de agua y panoles contra el casco (base / A / D): recorte ----------
P("\n[5] Tanques TAD/TAN/TAG (cajas x 0,8 m, |y| 0,9-1,8, base z 0; el volumen es el de la caja INTERSECTADA con el casco, tanques.py): V con z2 actual y z2 necesario para conservar V_geom")
import tanques as TQ
TOPE = 1.00 - 0.05   # base de cucheta 1,00 menos 0,05 m [EST]
tks = {t.nombre: t for t in T3.LA.construir_A3(D)[0]}
TANQ = {}
for hn in ("base", "A p_c1,3", "D A+C"):
    TQ._CASCO = casco_var(hn)
    for nm in ("AGUA_DULCE", "AGUAS_NEGRAS", "AGUAS_GRISES"):
        t = tks[nm]; Vg = tks[nm].V_geom
        e = T3.LA.Espacio(nm, t.x1, t.x2, t.y1, t.y2, 0.0, t.z2, fluido=t.fluido, rho=t.rho, material=t.material)
        z2n = T3.LA._dimensionar(nm, "z2", (0.4, 1.5), Vg, x1=t.x1, x2=t.x2, y1=t.y1, y2=t.y2, z1=0.0, fluido=t.fluido, rho=t.rho, material=t.material)
        TANQ[(hn, nm)] = (Vg, e.V_geom, e.V_util, z2n)
        P(f"  {hn:9s} {nm:13s} x {t.x1:.1f}-{t.x2:.1f} y {abs(t.y1):.1f}-{abs(t.y2):.1f}: V_geom objetivo {Vg*1000:5.0f} L; con z2 {t.z2:.3f}: {e.V_geom*1000:5.0f} L ({100*(e.V_geom/Vg-1):+.1f} %, util {e.V_util*1000:5.1f} L); z2 necesario {z2n:.3f} m {'<=' if z2n <= TOPE else '>'} {TOPE:.2f} -> {'CABE' if z2n <= TOPE else 'NO CABE'}")
TQ._CASCO = None
TW = 0.03
P("  Panoles de proa (E5) y caja de cadenas (E6): esquina inferior exterior de cada caja contra el casco (claro 0,03 m)")
PAN = [("PANOL_E5_E (x 14,2-17,8; |y| 0,45-1,0; z0 1,0)", 14.2, 17.8, 1.0, 1.0), ("PANOL_E5_B1 (x 14,2-15,0)", 14.2, 15.0, 1.0, 1.0), ("PANOL_E5_B2 (x 15,9-17,8)", 15.9, 17.8, 1.0, 1.0), ("CAJA_CAD (x 18,2-19,8; |y| 0,5; z0 1,4)", 18.2, 19.8, 0.5, 1.4)]
for hn in ("base", "A p_c1,3", "D A+C"):
    cc = casco_var(hn); out = []
    for nm, xa, xb, yy, z0 in PAN:
        hs = [float(cc.semimanga(np.array([x]), z0)[0]) - yy - TW for x in np.linspace(xa, xb, 15)]
        xs = np.linspace(xa, xb, 15); ok = [x for x, h_ in zip(xs, hs) if np.isnan(h_) or h_ < 0]
        out.append(f"{nm.split(' ')[0]}: huelgo min {np.nanmin(hs):+.3f} m" + (f" (interfiere desde x {min(ok):.2f})" if ok else ""))
    P(f"  {hn:9s} " + " | ".join(out))
open(os.path.join(OUT, "cierre_v13.txt"), "w", encoding="utf-8").write("\n".join(L))
P("  Volumen de los panoles/caja de cadenas realmente dentro del casco (caja INTERSECTADA con el casco, sin claro de pared)")
BOX = {e["id"]: e for e in D["equipos"]}
VOLP = {}
for hn in ("base", "A p_c1,3", "D A+C"):
    TQ._CASCO = casco_var(hn); tot_p = 0.0; txt = []
    for k in ("PANOL_E5_E", "PANOL_E5_B1", "PANOL_E5_B2", "CAJA_CAD"):
        e = BOX[k]; y0, y1 = sorted((abs(e["y0"]), abs(e["y1"]))) if k != "CAJA_CAD" else (0.0, 0.5)
        sp = T3.LA.Espacio(k, e["x0"], e["x1"], y0, y1, e["z0"], e["z1"], fluido="-", rho=0)
        Vbox = (e["x1"]-e["x0"])*(y1-y0)*(e["z1"]-e["z0"]); VOLP[(hn, k)] = (Vbox, sp.V_geom)
        txt.append(f"{k} {sp.V_geom:.2f}/{Vbox:.2f} m3 ({100*(sp.V_geom/Vbox-1):+.0f} %)")
        if k.startswith("PANOL"): tot_p += sp.V_geom
    P(f"  {hn:9s} " + "; ".join(txt) + f" | panol total {tot_p:.2f} m3")
TQ._CASCO = None
# x maximo del panol con casco y 0,45..1,0 : donde la semimanga a z 1,0 deja de cubrir el modulo (0,03 de claro)
for hn in ("base", "A p_c1,3", "D A+C"):
    cc = casco_var(hn); xs = np.linspace(14.0, 19.8, 581)
    s1 = np.array([float(cc.semimanga(np.array([x]), 1.0)[0]) for x in xs])
    x_full = xs[np.where(np.nan_to_num(s1, nan=0) >= 1.0 + TW)[0].max()]; x_min = xs[np.where(np.nan_to_num(s1, nan=0) >= 0.45 + TW)[0].max()]
    P(f"  {hn:9s} a z 1,0 la semimanga cubre |y| 1,0 (+0,03) hasta x {x_full:.2f} m y |y| 0,45 hasta x {x_min:.2f} m (modulo pedido hasta 17,8)")
open(os.path.join(OUT, "cierre_v13.txt"), "w", encoding="utf-8").write("\n".join(L))

# ---------- [5b] TAD a x 14,5 (A3-116 punto 1): geometria ----------
P("\n[5b] TAD trasladado a x 14,1-14,9 (E5, a proa de BH4 x 14,0), |y| 0,9-1,8, hull A: volumen necesario 210 L")
TQ._CASCO = casco_var("A p_c1,3")
for z0 in (1.0,):
    sp = T3.LA.Espacio("TAD_E5", 14.1, 14.9, 0.9, 1.8, z0, 1.8, fluido="-", rho=0); P(f"  Caja sobre el piso de E5 (z 1,0-1,8): {sp.V_geom*1000:.0f} L (cabe en volumen), pero ocupa el pañol E5 (solapa PANOL_E5_E en |y| 0,9-1,0), queda a z ~1,4 (KG +0,006 m) y exige cruzar BH4 (estanco) con la tuberia de E4. Beneficio: dLCG +0,023 m (0,12 % Lw, -0,9 cm de asiento): NO justifica; no adoptado.")
TQ._CASCO = None

# ================= CIERRE v13 (configuracion adoptada como propuesta) =================
HN = "A p_c1,3"; KW = dict(cas=CAS, hull=HN, ancla_x=16.0)
def cv(m=12.5, ex=0.0, fc=1.0, fr=1.0, cas=CAS, hull=HN, ancla_x=16.0, **k): return cierre(m_casco=m, cas=cas, hull=hull, fc=fc, fr=fr, rosca_extra=ex, ancla_x=ancla_x, **k)
P("\n[6] Casos de casco y rosca (v13: p_c 1,3; casillaje 1,4 t (10,0; 4,5); fondeo 0,4 t a x 16,0). eta_o 0,58, margen de servicio 15 %")
P(f"{'caso':30s} {'rosca':>6s} {'Delta':>6s} {'T m':>6s} {'ast cm':>6s} {'LCG m':>6s} {'KG m':>6s} {'GMt0':>5s} {'dif%Lw':>6s} {'R kN':>5s} {'MCRreq':>6s} {'vs1102':>6s} {'L/MN':>5s} {'res %':>5s} {'aut MN':>6s}")
casos = [("v12 (referencia)", dict(hull="base", cas=CAS_V12, ancla_x=None)), ("v13 DISENO casco 12,5 t", {}), ("casco 9,1 t (Grubisic corr., cota inf.)", dict(m=9.1)), ("casco BAJO 10,9 t", dict(m=10.9)),
         ("casco ALTO 14,3 t", dict(m=14.3)), ("12,5 t + rosca +10 %", dict(ex=0.10)), ("14,33 t + rosca +10 %", dict(m=14.333, ex=0.10)), ("casillaje 1,0 t", dict(cas=(1.0, 10.0, 4.5))), ("casillaje 1,7 t", dict(cas=(1.7, 10.0, 4.5))),
         ("rosca +13,22 % (1 sigma EB06)", dict(ex=0.1322))]
R = {}
for nm, k in casos:
    r = cv(**k); p = pot(r); R[nm] = (r, p)
    P(f"{nm:30s} {r['Wr']:6.2f} {r['W']:6.2f} {r['T']:6.3f} {r['asiento_cm']:6.1f} {r['LCG']:6.3f} {r['KG']:6.3f} {r['GM0']:5.2f} {100*r['dif']/Lw:+6.2f} {p['R']:5.1f} {p['MCR']:6.0f} {100*(p['MCR']/1102-1):+5.1f}% {p['q']:5.2f} {p['res']:5.1f} {p['aut']:6.0f}")
P("\n[7] MCR requerida [kW] segun eta_o y casco; instalada 2 x 551 = 1 102 kW")
P(f"{'casco':26s} " + " ".join(f"eta {e:4.2f}" for e in (0.55, 0.58, 0.62, 0.65)))
for nm in ("casco 9,1 t (Grubisic corr., cota inf.)", "casco BAJO 10,9 t", "v13 DISENO casco 12,5 t", "casco ALTO 14,3 t", "12,5 t + rosca +10 %", "14,33 t + rosca +10 %"):
    r = R[nm][0]; P(f"{nm:40s} " + " ".join(f"{pot(r, e)['MCR']:8.0f}" for e in (0.55, 0.58, 0.62, 0.65)))
r13 = R["v13 DISENO casco 12,5 t"][0]; p13 = R["v13 DISENO casco 12,5 t"][1]; pe = pot(r13, 0.62)
P(f"\n[8] Consumo a 21 kn: R {p13['R']:.1f} kN, P_E {p13['PE']:.0f} kW, tau {p13['tau']:.2f}; P_B serv {p13['PBs']:.0f} kW ({p13['pct_inst']:.0f} % de 1 102); diseno {p13['q']:.2f} L/MN = {p13['Lh']:.0f} L/h; esperado {pe['qe']:.2f} L/MN = {pe['Lh_e']:.0f} L/h")
P(f"  Necesario 300 MN x 1,2 x q = {p13['Lreq']:.0f} L; tanque 4 315 L (sin cambio) -> reserva real {p13['res']:.1f} %; autonomia {p13['aut']:.0f} MN ({p13['aut_res']:.0f} con reserva 20 %)")
P("\n[9] Velocidad al 90 % de 1 102 kW (Ord. 4-17 4.11)")
for eo in (0.55, 0.58, 0.62):
    d = replace(d0, eta_o=eo)
    v = normativa.velocidad_a_fraccion(d, r13["W"], r13["LCG"], r13["KG"], 1102, 0.90); vs = normativa.velocidad_a_fraccion(d, r13["W"], r13["LCG"], r13["KG"], 1102, 0.90, servicio=True)
    P(f"  eta_o {eo}: {v:.1f} kn calma / {vs:.1f} kn con +15 % de servicio {'(>= 21 CUMPLE)' if vs >= 21 else '(< 21)'}")
P(f"  4.3.1.1 Lw/Vol^(1/3) = {Lw/(r13['W']/1.025)**(1/3):.2f} (> 4,2 CUMPLE); 4.3.1.3 Lw/b = {Lw/5.15:.2f} con b 5,15 (3-5 CUMPLE; A3 confirma b de flotacion)")
P("\n[10] Condiciones de carga v13")
cond = {}
for nm, fc, fr in [("Plena carga", 1.0, 1.0), ("Salida", 1.0, 0.0), ("Llegada (10 %)", 0.10, 1.0)]:
    r = cv(fc=fc, fr=fr); cond[nm] = r
    P(f"{nm:15s} Delta {r['W']:.3f} t (rosca {r['Wr']:.3f}) | LCG {r['LCG']:.3f} m = {r['LCG']/Lw:.4f} Lw | KG {r['KG']:.3f} | T {r['T']:.3f} m, asiento {r['asiento_cm']:+.1f} cm Tpp {r['Tpp']:.3f}/Tpr {r['Tpr']:.3f} | LCB {r['LCB']:.3f} LCG-LCB {r['dif']:+.3f} m = {100*r['dif']/Lw:+.2f} % Lw | asiento {r['th']:+.2f} gr | KMt {r['KMt0']:.3f} ({r['KMt']:.3f} c/asiento) | GMt {r['GM0']:.3f} / c/asiento {r['GM']:.3f}")
with open(os.path.join(OUT, "condiciones_carga_v13.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion","Delta_t","rosca_t","LCG_m","LCG/Lw","KG_m","T_m","asiento_cm_(+popa)","asiento_gr","Tpp_m","Tpr_m","LCB_m","LCG-LCB_%Lw","KMt_m","GMt_sin_asiento_m","GMt_con_asiento_m"])
    for nm, r in cond.items(): w.writerow([nm, round(r["W"],3), round(r["Wr"],3), round(r["LCG"],3), round(r["LCG"]/Lw,4), round(r["KG"],3), round(r["T"],3), round(r["asiento_cm"],1), round(r["th"],3), round(r["Tpp"],3), round(r["Tpr"],3), round(r["LCB"],3), round(100*r["dif"]/Lw,2), round(r["KMt0"],3), round(r["GM0"],3), round(r["GM"],3)])
with open(os.path.join(OUT, "variantes_v13.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["variante","casillaje_t","corrimientos","Delta_t","T_m","LCG_m","LCB_m","asiento_cm_(+popa)","LCG-LCB_%Lw","KMt_m","GMt_m"])
    for hn in VARS:
        for cn, kw in (("ninguno", {}), ("ancla 0,4 t a x 16,0", dict(ancla_x=16.0)), ("A3 completos (ancla 16,0 + seg 17 + TAD 14,5)", dict(ancla_x=16.0, seg_x=17.0, tad_x=14.5))):
            r = cierre(cas=CAS, hull=hn, **kw); w.writerow([hn, 1.4, cn, round(r["W"],2), round(r["T"],3), round(r["LCG"],3), round(r["LCB"],3), round(r["asiento_cm"],1), round(100*r["dif"]/Lw,2), round(r["KMt0"],3), round(r["GM0"],3)])
# ---- eje: epsilon fijo (arreglo), psi = f(tau) ----
EL3, PL = 7.79, 7.13
P("\n[11] Eje: epsilon (3D, estatico, del arreglo) no cambia con v13; psi = arccos(cos(eps + tau) cos(planta)), tau = trimado dinamico de Savitsky a 21 kn")
for nm, r_, p_ in (("v12 (2,935 t)", R["v12 (referencia)"][0], R["v12 (referencia)"][1]), ("v13 (1,4 t, p_c 1,3)", r13, p13)):
    tau = p_["tau"]; psi = np.degrees(np.arccos(np.cos(np.radians(EL3 + tau))*np.cos(np.radians(PL))))
    P(f"  {nm:22s}: tau {tau:.2f} gr; eps 3D {EL3:.2f} gr; eps_din = eps + tau = {EL3+tau:.2f} gr; planta {PL:.2f}; psi {psi:.2f} gr (limite 15 gr de Gerr [NV, F19]); asiento estatico {r_['th']:+.2f} gr suma {r_['th']+EL3:.2f} gr sobre la horizontal en reposo")
P(f"  Huelgo de punta de helice a la quilla/casco: depende de T en Ppp: v12 Tpp {R['v12 (referencia)'][0]['Tpp']:.3f} m, v13 Tpp {r13['Tpp']:.3f} m ({1000*(r13['Tpp']-R['v12 (referencia)'][0]['Tpp']):+.0f} mm: el calado a popa baja: la cobertura estatica de la helice baja ~12 mm (0,42 D -> 0,41 D, criterio NV); el huelgo geometrico de Gerr (0,181 m = 0,201 D) no depende de T)")
open(os.path.join(OUT, "cierre_v13.txt"), "w", encoding="utf-8").write("\n".join(L))

# ---------- [12] Balance transversal v13 (escora por tanques/solidos asimetricos) ----------
import itertools
def carga_trans(fc, fr, sani, comb_BR_frac=None):
    cp = copy.deepcopy(cp0); cp["superestructura"] = dict(peso_t=CAS[0], x=CAS[1], z=CAS[2])
    f = cp["equipo_cubierta_fondeo_defensas"]; m = f["peso_t"]; f["x"] = ((m-0.4)*X_FIJO + 0.4*16.0)/m
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = 12.5
    it = [(k, base[k], cp[k]["x"], 0.0, cp[k]["z"]) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"])] + AJ11
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15*Wsm, 8.78, 0.0, 1.75))
    for k in T3.PERS: it.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]))
    it.append((T3.VIV, cp[T3.VIV]["peso_t"]*fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"]))
    fs = 0.0
    fr_ = dict(AGUA_DULCE=sani[0], AGUAS_NEGRAS=sani[1], AGUAS_GRISES=sani[2], ACEITE_LIMPIO=fc, ACEITE_SUCIO=fr, SENTINAS_LODOS=fr, COMB_ES=fc, COMB_BR=fc if comb_BR_frac is None else comb_BR_frac)
    for nm, f_ in fr_.items():
        cd = TK[nm].condicion(f_); it.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"])); fs += cd["rhoIT"]
    W = sum(i[1] for i in it); TCG = sum(i[1]*i[3] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W; LCG = sum(i[1]*i[2] for i in it)/W
    cc = casco_var(HN); T3.c = cc; Tm, th = T3.equilibrio(W, LCG); KMt = cc.hidrostaticas(Tm, RHO)["KMt"]; GMc = KMt - KG - fs/W
    return dict(W=W, TCG=TCG, GMc=GMc, escora=np.degrees(np.arctan(TCG/GMc)), momento=W*TCG)
P("\n[12] Balance transversal v13 (tan escora = TCG / GMt corregido por superficie libre)")
rp = carga_trans(1.0, 1.0, (1, 1, 1)); P(f"  Plena carga: TCG {rp['TCG']:+.4f} m, escora {rp['escora']:+.3f} gr (GMt corr. {rp['GMc']:.3f}); v12: +0,135 gr")
worst = (0, None)
for sani in itertools.product((0.0, 0.5, 1.0), repeat=3):
    for fc in (1.0, 0.10):
        r = carga_trans(fc, 1.0 if sani[1] > 0 else 0.0, sani)
        if abs(r["escora"]) > abs(worst[0]): worst = (r["escora"], (sani, fc, r))
sw, fw, rw = worst[1]; P(f"  Peor de 54 combinaciones: (TAD,TAN,TAG) {sw}, comb {fw:.2f}: TCG {rw['TCG']:+.4f} m, escora {rw['escora']:+.2f} gr, GMt corr. {rw['GMc']:.2f} (criterio [EST A4] <= 1 gr: {'CUMPLE' if abs(rw['escora']) <= 1 else 'NO CUMPLE'}); v12 +0,26 gr")
rd = carga_trans(1.0, 1.0, (1, 0, 1), comb_BR_frac=0.10); P(f"  Combustible desbalanceado ES 100 % / BR 10 %: escora {rd['escora']:+.2f} gr (v12 +2,7: consumo alternado obligatorio, sin cambio)")
open(os.path.join(OUT, "cierre_v13.txt"), "w", encoding="utf-8").write("\n".join(L))
