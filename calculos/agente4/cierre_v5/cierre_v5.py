"""A4-27..A4-29  Cierre FINAL C0 v5: habilitacion de A3 (A3-40, coordenadas reales) SUMADA a rosca, casco con astilla P1 (A3-35),
tanques reubicados bajo cuchetas, potencia y balance electrico preliminar.
Reproducir: cd calculos/agente4/cierre_v5 && python3 -I cierre_v5.py  ->  salida/cierre_v5.txt
Ejes A3: x desde espejo (+proa), y + estribor, z desde linea base.  SI: m, t, kN, kW, kn, L."""
import os, sys, json
import numpy as np
from dataclasses import replace
from scipy.optimize import fsolve, brentq
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import c04_cierre_trim as T3          # A3 (solo importado: no escribe nada)
import potencia, normativa
from params import OPCION_B_21M
c = T3.c; Lw = c.p.Lw; RHO = 1.025; L = []
def P(s=""): print(s); L.append(s)
D, TK, S = T3.cargar(); cp = D["centros_propuestos_t"]
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"]
ELEC = dict(id="ELEC_HOTEL", nombre="inversor/cargador 3 kVA 20 kg + banco de servicio LiFePO4 24 V 200 Ah (~5 kWh) 50 kg + cables/protecciones 100 A 30 kg (A4-29)", masa_t=0.100, x=3.8, y=0.0, z=1.2)  # junto a sistemas_electricos
W_old_sm = sum(cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN)
P(f"Rosca sin margen y sin habilitacion nueva: {W_old_sm:.3f} t ; margen vigente 15 % = {0.15*W_old_sm:.3f} t (A3 lo reducia a {cp['margen_de_diseno']['peso_t']:.3f} t para absorber 0,391 t)")
W_nuevo = sum(i["masa_t"] for i in NUEVOS); W_nuevo_e = W_nuevo + ELEC["masa_t"]
P(f"Items nuevos A3-40: {W_nuevo:.3f} t (7 items) + electricidad A4 {ELEC['masa_t']:.3f} t = {W_nuevo_e:.3f} t")

def items_rosca(modo):
    it = [(k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0) for k in ROSCA_SIN_MARGEN]
    if modo == "ABSORBE":     # propuesta A3: 0,391 t dentro del margen (margen 3,475 t); sin electricidad
        it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [("margen_de_diseno", cp["margen_de_diseno"]["peso_t"], 8.78, 0.0, 1.75, 0.0)]
    else:                     # SUMA: items + electricidad y margen 15 % recalculado sobre la base nueva
        nu = [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"], 0.0)]
        it += nu; it.append(("margen_de_diseno", 0.15 * (W_old_sm + W_nuevo_e), 8.78, 0.0, 1.75, 0.0))
    return it

def condicion(modo, fc, fr):
    items = items_rosca(modo)
    for k in T3.PERS: items.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0))
    items.append((T3.VIV, cp[T3.VIV]["peso_t"] * fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"], 0.0))
    for nm, f in [(n, fc) for n in T3.CONSUM] + [(n, fr) for n in T3.RESID]:
        cd = TK[nm].condicion(f); items.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    W = sum(i[1] for i in items)
    return dict(W=W, LCG=sum(i[1]*i[2] for i in items)/W, TCG=sum(i[1]*i[3] for i in items)/W, KG=sum(i[1]*i[4] for i in items)/W, FSM=sum(i[5] for i in items), items=items,
                Wr=sum(i[1] for i in items_rosca(modo)))
CONDS = [("Plena carga", 1.0, 1.0), ("Salida", 1.0, 0.0), ("Llegada (10 %)", 0.10, 1.0)]
res = {}
for modo in ("ABSORBE", "SUMA"):
    P(); P(f"=== Cierre, modo {modo} (casco con P1: KMt {c.hidrostaticas(0.98, RHO)['KMt']:.3f} m; LCB 0,98 m = {c.hidrostaticas(0.98, RHO)['LCB']:.3f} m) ===")
    for nm, fc, fr in CONDS:
        cd = condicion(modo, fc, fr); Tm, th = T3.equilibrio(cd["W"], cd["LCG"])
        h = c.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = c.hidrostaticas(Tm, RHO)
        cd.update(T=Tm, th=th, asiento_cm=Lw*np.tan(np.radians(th))*100, dif=cd["LCG"]-h0["LCB"], KMt0=h0["KMt"], KMt=h["KMt"], GM0=h0["KMt"]-cd["KG"], GM=h["KMt"]-cd["KG"],
                  GMc=h["KMt"]-cd["KG"]-cd["FSM"]/cd["W"], Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)))
        res[(modo, nm)] = cd
        P(f"{nm:15s} Delta {cd['W']:.3f} t (rosca {cd['Wr']:.3f}) | LCG {cd['LCG']:.3f} m = {cd['LCG']/Lw:.4f} Lw | KG {cd['KG']:.3f} | T(Lw/2) {Tm:.3f} m, asiento {cd['asiento_cm']:+.1f} cm (+popa) Tpp {cd['Tpp']:.3f}/Tpr {cd['Tpr']:.3f} | LCG-LCB {cd['dif']:+.3f} m = {100*cd['dif']/Lw:+.2f} % Lw | KMt sin asiento {cd['KMt0']:.3f}, con asiento {cd['KMt']:.3f} | GMt sin asiento {cd['GM0']:.3f}, con asiento {cd['GM']:.3f}, con SL {cd['GMc']:.3f}")
r0 = res[("SUMA", "Plena carga")]; rA = res[("ABSORBE", "Plena carga")]
P(f"\n  Diferencia SUMA - ABSORBE en plena carga: Delta {r0['W']-rA['W']:+.3f} t ({100*(r0['W']/rA['W']-1):+.2f} %), T {1000*(r0['T']-rA['T']):+.1f} mm, LCG {r0['LCG']-rA['LCG']:+.3f} m, KG {r0['KG']-rA['KG']:+.3f} m")
# --- criterio del margen: cuanto margen queda frente a la incertidumbre de la rosca (sigma 10,3 % de F05) ---
P(f"  Margen de rosca: ABSORBE -> {cp['margen_de_diseno']['peso_t']:.3f} t sobre {W_old_sm+W_nuevo:.3f} t = {100*cp['margen_de_diseno']['peso_t']/(W_old_sm+W_nuevo):.1f} % (< 15 % de A4-08) ; SUMA -> {0.15*(W_old_sm+W_nuevo_e):.3f} t = 15,0 %")
# --- potencia con el casco nuevo ---
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9, eta_G=0.97)
P("\n=== Potencia a 21 kn (Savitsky acotado; mismos parametros que A4-25), Delta/LCG/KG de SUMA plena carga ===")
RHO_G = 0.85; lmn = lambda kW, sf, V: kW*sf/RHO_G/V
pots = {}
for eo in (0.58, 0.62):
    d = replace(d0, eta_o=eo); s = potencia.savitsky_acotado(d, r0["W"], r0["LCG"], r0["KG"]); pf = potencia.potencia_freno(d, s["PE_kW"]); pots[eo] = (s, pf)
    v90 = normativa.velocidad_a_fraccion(d, r0["W"], r0["LCG"], r0["KG"], 1038, 0.90); v90s = normativa.velocidad_a_fraccion(d, r0["W"], r0["LCG"], r0["KG"], 1038, 0.90, servicio=True)
    P(f"  eta_o {eo}: R {s['R_tot_kN']:.1f} kN, P_E {s['PE_kW']:.0f} kW, tau {s['tau']:.2f} gr, P_B calma {pf['PB_calma_kW']:.0f}, serv. {pf['PB_servicio_kW']:.0f}, MCR req. {pf['MCR_adoptada_kW']:.0f} ({100*(pf['MCR_adoptada_kW']/1038-1):+.1f} % vs 1 038), MCR min 4.11 {pf['MCR_min_Ord411_kW']:.0f}; V al 90 % de 1 038 kW: {v90:.1f} kn calma / {v90s:.1f} kn con +15 % mar")
s58, pf58 = pots[0.58]; s62, pf62 = pots[0.62]
q = lmn(pf58["PB_servicio_kW"], 0.215, 21); qe = lmn(pf62["PB_calma_kW"], 0.205, 21)
P(f"  Consumo de diseno {q:.2f} L/MN = {pf58['PB_servicio_kW']*0.215/RHO_G:.0f} L/h ; esperado {qe:.2f} L/MN = {pf62['PB_calma_kW']*0.205/RHO_G:.0f} L/h ({100*pf62['PB_calma_kW']/1038:.0f} % MCR)")
P(f"  Tanque util 4 083 L: autonomia {4083/q:.0f} MN diseno ({4083/q/1.2:.0f} MN con reserva 20 %); {4083/qe:.0f} MN esperado ({4083/qe/1.2:.0f} con reserva). Requerido 300 MN x 1,2 x {q:.2f} = {300*1.2*q:.0f} L ({100*(300*1.2*q/4083-1):+.1f} % vs 4 083 L)")
# --- balance electrico preliminar (24 V CC / 230 V CA) ---
P("\n=== Balance electrico preliminar [EST: potencias tipicas de equipo marino; detalle y fabricantes en C5] ===")
# (nombre, W, factor de uso medio, en_navegacion, atracada/espera con cocina)
CARGAS = [("Instrumentos de motores, alarmas, gobierno (4.7)",120,1.0,1,1),("Navegacion: radar 40, plotter/ecosonda 40, GPS/AIS 20",100,1.0,1,1),
 ("VHF x2 (rx 10 W, tx 60 W al 10 %) + sirena",50,1.0,1,1),("Luces de navegacion/cubierta LED",90,1.0,1,1),("Proyector de busqueda 100 W",100,0.2,1,0),
 ("Limpiaparabrisas 3 x 60 W",180,0.5,1,0),("Extractores de sala de maquinas 2 x 150 W (4.8)",300,1.0,1,1),("Bombas de achique 2 x 120 W",240,0.1,1,1),
 ("Iluminacion interior LED",150,0.8,1,1),("Ventilacion alojamiento (A3-36) + extractor cocina",260,0.7,1,1),("Bomba de agua a presion + inodoro electrico (0,10+0,25 kW al 15 %)",350,0.15,1,1),
 ("Heladera 60 L (A3-38)",60,0.5,1,1),("Climatizacion de cabina (split inverter ~1,2 kW electricos) [HVAC: sin dato en fuentes]",1200,0.6,1,0),
 ("Anafe electrico 2 x 1,2 kW (A3-38), uso 1 h por comida",2400,0.5,0,1)]
tot_nav = sum(w*f for n,w,f,a,b in CARGAS if a); pk_nav = sum(w for n,w,f,a,b in CARGAS if a)
tot_cook = sum(w*f for n,w,f,a,b in CARGAS if b); pk_cook = sum(w for n,w,f,a,b in CARGAS if b)
for n,w,f,a,b in CARGAS: P(f"  {n:90s} {w:5d} W x {f:.2f} = {w*f:6.0f} W   nav {'x' if a else '-'}  coc {'x' if b else '-'}")
P(f"  Navegando a 21 kn (sin cocina): media {tot_nav/1000:.2f} kW (pico {pk_nav/1000:.2f} kW) -> a 24 V: {tot_nav/24:.0f} A medios, pico {pk_nav/24:.0f} A")
P(f"  Atracada/espera con cocina (sin HVAC ni limpiaparabrisas): media {tot_cook/1000:.2f} kW (pico {pk_cook/1000:.2f} kW)")
ALT = 2 * 24 * 100 * 0.85   # 2 alternadores 24 V 100 A, 85 % de su corriente nominal en caliente
P(f"  Alternadores (4.9.4, uno por motor, 24 V, 100 A [EST: oferta tipica del fabricante, no verificada]): {ALT/1000:.2f} kW utiles totales con 2 motores; con 1 motor {ALT/2000:.2f} kW")
P(f"  Margen navegando: {100*(ALT/tot_nav-1):+.0f} % sobre la carga media; a ralenti (~35 % de corriente) 2 alt. dan {ALT*0.35/1000:.2f} kW vs cocina {tot_cook/1000:.2f} kW")
hotel_W = 120 + 30 + 150 + 60          # luces + heladera + instrumentos/VHF + ventilacion alojamiento, motores parados
cook_kwh = 2.4*0.5*1.0; E_use = 24*200*0.8/1000
P(f"  Motores parados: hotel {hotel_W} W ; 1 h de cocina ({cook_kwh:.1f} kWh) + t horas de hotel; banco LiFePO4 24 V 200 Ah = {24*200/1000:.1f} kWh nominales, {E_use:.1f} kWh utiles (DoD 80 %) -> 1 comida + {(E_use-cook_kwh)/hotel_W*1000:.1f} h de hotel")
P(f"  Inversor/cargador: pico anafe 2,4 kW + heladera + extractores ~0,5 kW = {2.4+0.5:.1f} kW -> 3 kVA continuos (el 2 kVA de A4-26 era corto); 2 zonas solo con motores en marcha o toma de muelle 230 V/16 A (3,7 kW)")
G_kW = (2400*0.5 + 1200*0.6 + hotel_W + 300*0)/1000
P(f"  Si se exigiera cocina + climatizacion prolongadas con motores parados: ~{G_kW:.1f} kW medios (pico {(2400+1200+hotel_W)/1000:.1f} kW) -> grupo de 6 kW (7,5 kVA), ~250-300 kg [EST], con bancada y escape: a decidir en C5 (NO incluido en el peso ni en el arreglo)")
open(os.path.join(OUT, "cierre_v5.txt"), "w", encoding="utf-8").write("\n".join(L))
