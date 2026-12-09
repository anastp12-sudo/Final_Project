"""C1.2.3 (A4-99): condiciones de carga de C1 con peso y centro por item, superficie libre, embarco en el costado, hombre al agua, y la mas desfavorable.
Base: C0 v13 (A4-95; reproduce cierre_v13.py: rosca 27,112 t con margen 15 % SUMA, casillaje 1,4 t (10,0; 4,5), fondeo 0,4 t a x 16,0, casco p_c 1,3).
Ejes: x desde el espejo (+proa), y + estribor, z desde la linea base. Persona: 95 kg practico con equipo, 85 kg tripulante (A4-01, acordado A3).
Metodo de personas: el agregado v13 'personas y equipaje (11)' (1,015 t; 9,9; 0; 3,75) se conserva; los corrimientos (sacar de butaca / poner en borde) se hacen por DELTA item a item.
GM corregido = KMt(Delta, asiento libre) - KG - sum(rho*iT)/Delta  (superficie libre en tanques con llenado < 98 %, F29 Ag.1 3.1.2). Escora estatica: tan(phi) = TCG/GMc (angulo chico, solo orientativo; GZ completo en C1.3.4).
Reproducir: cd calculos/agente4 && python3 -I c1_condiciones.py -> c1_salida/c1_condiciones_items.csv, c1_condiciones_resumen.csv, c1_condiciones.txt"""
import os, sys, csv, copy, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); A4 = H; A3 = os.path.join(H, "..", "agente3"); OUT = os.path.join(H, "c1_salida"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import layout_A4 as _LA
_LA.TF_X2 = 5.15; _LA.LUTIL_COMB = 4315.0; _LA.V_GEOM_COMB = _LA.LUTIL_COMB/1000/(_LA.F_ESTR*(_LA.LLEN-_LA.INUTIL))
import c04_cierre_trim as T3
import casco as C
from dataclasses import replace
RHO = 1.025
cc = C.Casco(C.cargar_params()); T3.c = cc; Lw = cc.p.Lw
assert abs(cc.p.p_c - 1.3) < 1e-9, "casco_params.json no es v13 (p_c 1,3)"
D, TK, S = T3.cargar(); cp0 = D["centros_propuestos_t"]
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
ELEC = dict(id="ELEC_HOTEL", masa_t=0.100, x=3.8, y=0.0, z=1.2)
F11 = [('mastil', .080, 8.70, .080, 8.30, 5.20), ('TAB', .150, 2.75, .150, 3.09, 1.35), ('CO2', .200, 3.00, .200, 3.10, 1.40), ('ESC_AUX', .005, 4.35, .005, 5.30, 1.7),
 ('ESC_ALOJ', .045, 11.20, .045, 11.35, 1.75), ('ESC_SM_herraje', 0, 9.0, .010, 9.80, 2.2), ('ESC_POP', .010, 1.30, .010, 1.20, 2.0), ('butacas1+practicos', .46, 8.80, .46, 8.70, 3.70),
 ('panol_E5', .300, 16.0, .300, 16.10, 1.40), ('ESC_CAD', 0, 18.65, .020, 18.65, 2.55), ('techo', 0, 7.65, .020, 7.65, 5.05), ('peldanos', 0, 12.10, .012, 12.10, .95), ('asideros', 0, 9.50, .020, 9.50, 4.60)]
AJ11 = []
for n, m0, x0, m1, x1, z in F11:
    if m1: AJ11.append(("v11+" + n, m1, x1, 0.0, z))
    if m0: AJ11.append(("v11-" + n, -m0, x0, 0.0, z))
CAS = (1.4, 10.0, 4.5)
Z_SENT = 3.75          # CG de persona sentada = piso de cabina 2,95 + 0,80 (coherente con el agregado v13)
Z_PIE = 0.90           # CG de persona de pie sobre cubierta: 0,90 m sobre la cubierta [EST A4, ~52 % de 1,75 m; sin fuente en fuentes/]
M_PRAC, M_TRIP = 0.095, 0.085
# butacas (arreglo_general.json -> cabina.butacas): centro x = (x_respaldo+x_frente)/2 ; y = yc
BUT = {b["id"]: ((b["x_respaldo"]+b["x_frente"])/2, b["yc"]) for b in D["cabina"]["butacas"]}
PRAC = [f"P{i}" for i in range(1, 9)]; TRIP = ["T1", "T2", "T3"]
perfil = D["cubierta"]["perfil"]
def cub(x, k): return float(np.interp(x, [p["x"] for p in perfil], [p[k] for p in perfil]))

def items_base(fc, fr, fracs=None):
    """Items de la condicion base v13 (rosca + margen + personas agregadas + consumibles). fracs: dict tanque->fraccion (override)."""
    cp = copy.deepcopy(cp0); cp["superestructura"] = dict(peso_t=CAS[0], x=CAS[1], z=CAS[2])
    # NOTA: arreglo_general.json ya trae el fondeo 0,4 t a x 16,0 (centro del grupo 14,654; A3-118): NO se vuelve a corrimiento (cierre_v13.py lo aplicaria dos veces con el JSON actual)
    assert abs(cp["equipo_cubierta_fondeo_defensas"]["x"] - 14.654) < 1e-3
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = 12.5
    it = [(k, base[k], cp[k]["x"], 0.0, cp[k]["z"], 0.0) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"], 0.0)] + [(a, b, c, d, e, 0.0) for a, b, c, d, e in AJ11]
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15*Wsm, 8.78, 0.0, 1.75, 0.0))
    return it
def items_carga(fc, fr, fracs=None, personas="todas"):
    it = items_base(fc, fr)
    cp = cp0
    it.append(("equipos de seguridad removibles", cp["equipos de seguridad removibles"]["peso_t"], 15.0, 0.0, cp["equipos de seguridad removibles"]["z"], 0.0))
    pe = cp["personas y equipaje (11)"]; assert abs(pe["peso_t"] - (8*M_PRAC+3*M_TRIP)) < 1e-9
    it.append(("personas y equipaje (11) [agregado v13]", pe["peso_t"], pe["x"], 0.0, pe["z"], 0.0))
    if personas == "tripulacion":     # sacar los 8 practicos de sus butacas (delta)
        for p in PRAC: it.append((f"-{p} (practico no a bordo)", -M_PRAC, BUT[p][0], BUT[p][1], Z_SENT, 0.0))
    it.append(("viveres", cp[T3.VIV]["peso_t"]*fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"], 0.0))
    F = {n: fc for n in T3.CONSUM}; F.update({n: fr for n in T3.RESID})
    if fracs: F.update(fracs)
    for nm in T3.CONSUM + T3.RESID:
        cd = TK[nm].condicion(F[nm]); it.append((f"TQ {nm} {100*F[nm]:.0f} %", cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    return it
def mover(it, ids, destino, etiqueta):
    """Mueve personas de sus butacas a destino=[(x,y,z)...] (delta: resta en butaca, suma en destino)."""
    out = list(it)
    for p, (x, y, z) in zip(ids, destino):
        m = M_PRAC if p.startswith("P") else M_TRIP
        out.append((f"-{p} butaca ({etiqueta})", -m, BUT[p][0], BUT[p][1], Z_SENT, 0.0)); out.append((f"+{p} {etiqueta}", m, x, y, z, 0.0))
    return out
def resolver(it):
    W = sum(i[1] for i in it); LCG = sum(i[1]*i[2] for i in it)/W; TCG = sum(i[1]*i[3] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W; FS = sum(i[5] for i in it)
    Tm, th = T3.equilibrio(W, LCG); h = cc.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = cc.hidrostaticas(Tm, RHO)
    GMc = h["KMt"] - KG - FS/W; GM0c = h0["KMt"] - KG - FS/W
    return dict(W=W, LCG=LCG, TCG=TCG, KG=KG, FS_tm=FS, dGM_FS=FS/W, T=Tm, asiento_deg=th, asiento_cm=Lw*np.tan(np.radians(th))*100, Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)),
                KMt=h["KMt"], GMs=h["KMt"]-KG, GMc=GMc, GMc_sin_asiento=GM0c, escora_deg=np.degrees(np.arctan(TCG/GMc)), LCB=h0["LCB"])

# --- posiciones de personas en el borde (costado) ---
# Zona de embarco lateral: pasillo de cubierta a proa de la cabina (x 13,5-17,0, area de embarco de proa de A3) y a popa (x 1,0-2,2, aberturas de pasamanos PE_POP).
# Persona en el borde: centro a 0,45 m del borde de cubierta (trancanil 0,10 + 0,35 de media persona) -> y = semimanga_cub - 0,45; z = z_cub + Z_PIE.
def borde(x, banda=+1): return (x, banda*(cub(x, "semimanga_cub")-0.45), cub(x, "z_cub")+Z_PIE)
B_PROA = [borde(x) for x in (14.0, 14.6, 15.2, 15.8, 16.4, 14.3, 14.9, 15.5)]    # 8 puestos en banda de estribor, zona de proa x 14-16,4 (pasamanos x<=17 con abertura a proa)
B_POP = [borde(x) for x in (1.2, 1.6, 2.0, 1.4, 1.8, 2.2, 1.0, 1.5)]               # zona de popa (aberturas de pasamanos x 1,0-2,2)
Y_HAA, Z_HAA = 3.2, 3.3   # hombre al agua: dispositivo articulado (4-17 6.1.1), posicion NO definida por A3: [EST] a 0,2 m fuera del cinton (semimanga 3,0 + 0,275), z de la punta del brazo

CONDS = []   # (id, nombre, items, nota)
def add(i, nm, it, nota=""): CONDS.append((i, nm, it, nota))
add("L0", "Rosca (referencia; no es condicion operativa)", [i for i in items_carga(0, 0, personas="tripulacion") if not (i[0].startswith("TQ") or i[0] in ("viveres", "equipos de seguridad removibles") or "personas" in i[0] or i[0].startswith("-"))], "27,112 t")
add("C1", "Plena carga de diseno: 8 practicos + 3 trip., consumibles 100 %, residuos 100 %", items_carga(1.0, 1.0), "= v13 plena (Delta max)")
add("C2", "Salida de puerto con practicos: 11 pers., consumibles 100 %, residuos 0 %", items_carga(1.0, 0.0), "= v13 salida")
add("C3", "Salida solo tripulacion (sin practicos), consumibles 100 %, residuos 0 %", items_carga(1.0, 0.0, personas="tripulacion"))
add("C4", "Media carga: 11 pers., consumibles 50 %, residuos 50 % (base del francobordo 4-17 4.3.1.2)", items_carga(0.5, 0.5))
add("C5", "Llegada / retorno con practicos: 11 pers., consumibles 10 %, residuos 100 %", items_carga(0.10, 1.0), "= v13 llegada; menor GMt de C0")
add("C6", "Llegada solo tripulacion (sin practicos), consumibles 10 %, residuos 100 %", items_carga(0.10, 1.0, personas="tripulacion"))
add("C7", "Ligera: rosca + 3 tripulantes + equipos de seguridad, tanques vacios", items_carga(0.0, 0.0, personas="tripulacion"), "condicion minima de Delta")
# superficie libre maxima: barrer llenado de cada tanque y tomar el que maximiza rho*iT (por tanque) - sin que sea 'operativo' (envolvente)
fmax = {}
for nm in T3.CONSUM + T3.RESID:
    best = max(np.linspace(0.05, 0.95, 91), key=lambda f: TK[nm].condicion(f)["rhoIT"]); fmax[nm] = float(best)
add("C8", "Superficie libre maxima (envolvente): cada tanque al llenado que maximiza rho*iT; 11 pers.", items_carga(1.0, 1.0, fracs=fmax), "envolvente, no operativa: solo para verificar que la SL maxima no cambia la conclusion")
# embarco / desembarco de practico en el costado
for base_id, fc, fr in (("C1", 1.0, 1.0), ("C5", 0.10, 1.0)):
    b = items_carga(fc, fr)
    add(f"E1-{base_id}", f"Embarco costado, 1 practico en el borde (estribor, proa) - base {base_id}", mover(b, PRAC[:1], B_PROA[:1], "borde proa E"), "1 practico transita por el borde")
    add(f"E2-{base_id}", f"Embarco costado, 4 practicos esperando en el borde (estribor, proa) - base {base_id}", mover(b, PRAC[:4], B_PROA[:4], "borde proa E"), "caso operativo adoptado (propuesta)")
    add(f"E3-{base_id}", f"Embarco costado EXTREMO, 8 practicos + 1 trip. en el borde (estribor, proa) - base {base_id}", mover(b, PRAC+TRIP[2:], B_PROA, "borde proa E"), "limite no operativo: define el max. de personas en el borde")
add("E4-C5", "Embarco por la popa-costado, 4 practicos en el borde estribor de popa - base C5", mover(items_carga(0.10, 1.0), PRAC[:4], B_POP[:4], "borde popa E"), "aberturas PE_POP, x 1,0-2,2")
# hombre al agua (izado de peso): 0,095 t [EST persona + equipo mojado 0,12 t] en el brazo articulado
b = items_carga(0.10, 1.0)
add("H1-C5", "Recuperacion de hombre al agua: +0,12 t izados en el brazo articulado (4-17 6.1.1), y 3,2 m, z 3,3 - base C5", b + [("+hombre al agua (izado) 0,12 t [EST]", 0.12, 3.0, Y_HAA, Z_HAA, 0.0)], "posicion del dispositivo NO definida por A3 (pedido); x [EST] 3,0 popa")
# informativa: consumo no alternado
add("I1", "INFORMATIVA (no aprobable): combustible ES 100 % / BR 10 %, resto como C1", items_carga(1.0, 1.0, fracs={"COMB_BR": 0.10}), "consumo no alternado: escora permanente; justifica la instruccion al Capitan")

rows = []; items_csv = []
for cid, nm, it, nota in CONDS:
    r = resolver(it); r.update(id=cid, nombre=nm, nota=nota); rows.append(r)
    for i in it: items_csv.append(dict(cond=cid, item=i[0], masa_t=round(i[1], 4), x=round(i[2], 3), y=round(i[3], 3), z=round(i[4], 3), rho_iT_t_m=round(i[5], 4)))
L = []
def P(s=""): print(s); L.append(s)
P(f"{'id':6s} {'Delta':>7s} {'LCG':>6s} {'TCG':>7s} {'KG':>6s} {'T':>6s} {'ast cm':>7s} {'KMt':>6s} {'GMs':>6s} {'dGM_SL':>6s} {'GMc':>6s} {'escora gr':>9s}  nombre")
for r in rows:
    P(f"{r['id']:6s} {r['W']:7.3f} {r['LCG']:6.3f} {r['TCG']:+7.4f} {r['KG']:6.3f} {r['T']:6.3f} {r['asiento_cm']:+7.1f} {r['KMt']:6.3f} {r['GMs']:6.3f} {r['dGM_FS']:6.4f} {r['GMc']:6.3f} {r['escora_deg']:+9.2f}  {r['nombre'][:78]}")
# validacion contra v13
P("\nValidacion contra C0 v13 (condiciones_carga_v13.csv): Delta / KG / LCG / GMt c/asiento")
for cid, ref in (("C1", (32.908, 1.787, 8.193, 2.733)), ("C2", (32.484, 1.802, 8.181, 2.717)), ("C5", (29.235, 1.838, 8.684, 2.322))):
    r = [x for x in rows if x["id"] == cid][0]
    P(f"  {cid}: Delta {r['W']:.3f} (v13 {ref[0]}) KG {r['KG']:.3f} ({ref[1]}) LCG {r['LCG']:.3f} ({ref[2]}) GMs c/asiento {r['GMs']:.3f} ({ref[3]})  -> max dif {max(abs(r['W']-ref[0])/ref[0], abs(r['KG']-ref[1])/ref[1], abs(r['LCG']-ref[2])/ref[2], abs(r['GMs']-ref[3])/ref[3])*100:.2f} %")
P("\nSuperficie libre (llenados que maximizan rho*iT, condicion C8): " + ", ".join(f"{k} {100*v:.0f} %" for k, v in fmax.items()))
P("Tanques (rho*iT a esos llenados, t.m): " + ", ".join(f"{k} {TK[k].condicion(v)['rhoIT']:.3f}" for k, v in fmax.items()))
# mas desfavorable por GM corregido (condiciones aprobables: sin L0, sin I1)
ap = [r for r in rows if r["id"] not in ("L0", "I1")]
w = min(ap, key=lambda r: r["GMc"]); P(f"\nMinimo GMt corregido (con asiento libre) entre condiciones aprobables: {w['id']} = {w['GMc']:.3f} m ({w['nombre'][:70]})")
w2 = max(ap, key=lambda r: abs(r["escora_deg"])); P(f"Maxima escora estatica (angulo chico, GMc): {w2['id']} = {w2['escora_deg']:+.2f} gr")
w3 = max(ap, key=lambda r: r["KG"]); P(f"Maximo KG: {w3['id']} = {w3['KG']:.3f} m")
# sensibilidad de densidad y de KG para la condicion de menor GM
r5 = [r for r in rows if r["id"] == "C5"][0]; it5 = [c for c in CONDS if c[0] == "C5"][0][2]
RHO0 = RHO
for rho in (1.000, 1.025):
    RHO = rho; T3.RHO = rho; r = resolver(it5); P(f"C5 con rho {rho:.3f}: T {r['T']:.3f} m, KMt {r['KMt']:.3f}, GMc {r['GMc']:.3f}")
RHO = RHO0; T3.RHO = RHO0
for dk in (0.05, 0.10, 0.20):
    P(f"C5 con KG +{dk:.2f} m (incertidumbre del peso en rosca, margen): GMc {r5['GMc']-dk:.3f} m")
P("\nCoherencia de personas: centro de las 11 en butacas (x, y) vs agregado v13 (9,9; 0,0)")
mx = sum((M_PRAC if p in PRAC else M_TRIP)*BUT[p][0] for p in PRAC+TRIP)/1.015; my = sum((M_PRAC if p in PRAC else M_TRIP)*BUT[p][1] for p in PRAC+TRIP)/1.015
P(f"  butacas: x {mx:.3f} m (dif {mx-9.9:+.3f} m = {1.015*(mx-9.9)/32.9*100:.2f} cm de LCG), y {my:+.4f} m (T1 estribor 1,175; T2/T3 babor)")
P("Puestos en el borde (x, y, z): proa " + "; ".join(f"({a:.1f},{b:.2f},{c:.2f})" for a, b, c in B_PROA[:4]) + " ... popa " + "; ".join(f"({a:.1f},{b:.2f},{c:.2f})" for a, b, c in B_POP[:2]))
# A4-112 (errata A7 C1-V15): el momento escorante de mover un practico de su butaca al borde es m*(y_borde - y_butaca); antes 1 practico = m*y_borde = 0,226 (omitia la butaca P1 en y -1,025 -> 0,324)
mom = lambda n: sum(M_PRAC*(B_PROA[i][1] - BUT[PRAC[i]][1]) for i in range(n))
P("Momento escorante (de la butaca al borde de proa, m*(y_borde - y_butaca)): 1 practico %.3f t.m; 4: %.3f; 8: %.3f (E3 mueve solo 8 puestos B_PROA: el 9.o, T3, no se mueve, ver A4-112)  [A4-99 decia 0,226 para 1 (errata, solo m*y_borde)]" % (mom(1), mom(4), mom(8)))
open(os.path.join(OUT, "c1_condiciones.txt"), "w", encoding="utf-8").write("\n".join(L))
with open(os.path.join(OUT, "c1_condiciones_items.csv"), "w", newline="", encoding="utf-8") as f:
    w_ = csv.DictWriter(f, fieldnames=list(items_csv[0].keys())); w_.writeheader(); w_.writerows(items_csv)
keys = ["id", "nombre", "W", "LCG", "TCG", "KG", "FS_tm", "dGM_FS", "T", "asiento_cm", "asiento_deg", "Tpp", "Tpr", "KMt", "GMs", "GMc", "GMc_sin_asiento", "escora_deg", "nota"]
with open(os.path.join(OUT, "c1_condiciones_resumen.csv"), "w", newline="", encoding="utf-8") as f:
    w_ = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w_.writeheader(); w_.writerows([{k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in rows])
