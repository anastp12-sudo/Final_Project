"""C1.2.3 (A4-99, REHECHO v14 en A4-181): condiciones de carga de C1 (L0, C1-C8, E1-E3, H1, I1) con la base v14: motor+reductor real D16 MH + ZF 2050 A, tunel parcial (vacio), helices D 1,00,
motor elevado 0,03 m, corrimientos de equipos (fondeo movil x 18,2; seguridad x 16,0 [A3-193 aceptada]), margen 15 % SUMA, casillaje 1,4 t. TODA la logica de pesos esta en cierre_v14/a4_174 (escenario V14C);
este modulo la expone con la misma interfaz que usaban los scripts de C1 (CONDS, items_carga, mover, resolver, BUT, B_PROA...) y escribe los mismos archivos que v13.
GM corregido = KMt(Delta, asiento libre, CON vacio del tunel) - KG - sum(rho*iT)/Delta (superficie libre, F29 Ag.1 3.1.2). Escora estatica tan(phi) = TCG/GMc (orientativo).
La version v13 (historica, no ejecutable: el JSON de A3 ya es v14) esta en c1_condiciones_v13_historico.py; sus salidas en c1_salida/v13_previo/.
Reproducir: cd calculos/agente4 && python3 -I c1_condiciones.py -> c1_salida/c1_condiciones_items.csv, c1_condiciones_resumen.csv, c1_condiciones.txt   (~2 min)"""
import os, sys, csv, io, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); A4 = H; A3 = os.path.join(H, "..", "agente3"); OUT = os.path.join(H, "c1_salida"); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(H, "cierre_v14"))
with contextlib.redirect_stdout(io.StringIO()):
    import a4_174_pesos_condiciones_v14 as M14
from a4_174_pesos_condiciones_v14 import T3, TK, BUT, PRAC, TRIP, M_PRAC, M_TRIP, Z_SENT, Z_PIE, cub, borde, B_PROA, B_POP, CAS
RHO = 1.025; Lw = M14.Lw; OP = M14.V14C
Y_HAA, Z_HAA = 3.2, 3.3
def items_carga(fc, fr, fracs=None, personas="todas"): return M14.items_carga(OP, fc, fr, fracs=fracs, personas=personas)
def mover(it, ids, destino, etiqueta): return M14.mover(it, ids, destino, etiqueta)
def resolver(it):
    r = M14.resolver(it, True); W = r["W"]; Tm = r["T"]
    h0 = M14.hid(Tm, 0.0, True); r["dGM_FS"] = r["FS_tm"]/W; r["GMc_sin_asiento"] = h0["KMt"] - r["KG"] - r["FS_tm"]/W
    r["escora_deg"] = float(np.degrees(np.arctan(r["TCG"]/r["GMc"]))); return r
CONDS = [(cid, nm, it, "") for cid, nm, it in M14.conds(OP)]
NOMBRES = {"L0": "Rosca (referencia; no es condicion operativa)", "C1": "Plena carga de diseno: 8 practicos + 3 trip., consumibles 100 %, residuos 100 %", "C2": "Salida de puerto con practicos: 11 pers., consumibles 100 %, residuos 0 %",
 "C3": "Salida solo tripulacion (sin practicos), consumibles 100 %, residuos 0 %", "C4": "Media carga: 11 pers., consumibles 50 %, residuos 50 % (base del francobordo 4-17 4.3.1.2)", "C5": "Llegada / retorno con practicos: 11 pers., consumibles 10 %, residuos 100 %",
 "C6": "Llegada solo tripulacion (sin practicos), consumibles 10 %, residuos 100 %", "C7": "Ligera: rosca + 3 tripulantes + equipos de seguridad, tanques vacios", "C8": "Superficie libre maxima (envolvente): cada tanque al llenado que maximiza rho*iT; 11 pers.",
 "E1-C1": "Embarco costado, 1 practico en el borde (estribor, proa) - base C1", "E2-C1": "Embarco costado, 4 practicos esperando en el borde (estribor, proa) - base C1", "E3-C1": "Embarco costado EXTREMO, 8 practicos + 1 trip. en el borde (estribor, proa) - base C1",
 "E1-C5": "Embarco costado, 1 practico en el borde (estribor, proa) - base C5", "E2-C5": "Embarco costado, 4 practicos esperando en el borde (estribor, proa) - base C5", "E3-C5": "Embarco costado EXTREMO, 8 practicos + 1 trip. en el borde (estribor, proa) - base C5",
 "E4-C5": "Embarco por la popa-costado, 4 practicos en el borde estribor de popa - base C5", "H1-C5": "Recuperacion de hombre al agua: +0,12 t izados en el brazo articulado (4-17 6.1.1), y 3,2 m, z 3,3 - base C5", "I1": "INFORMATIVA (no aprobable): combustible ES 100 % / BR 10 %, resto como C1"}
CONDS = [(c, NOMBRES.get(c, n), it, "") for c, n, it, _ in CONDS]
fmax = {}
for nm in T3.CONSUM + T3.RESID:
    fmax[nm] = float(max(np.linspace(0.05, 0.95, 91), key=lambda f: TK[nm].condicion(f)["rhoIT"]))
rows = []; items_csv = []
for cid, nm, it, nota in CONDS:
    r = resolver(it); r.update(id=cid, nombre=nm, nota=nota); rows.append(r)
    for i in it: items_csv.append(dict(cond=cid, item=i[0], masa_t=round(i[1], 4), x=round(i[2], 3), y=round(i[3], 3), z=round(i[4], 3), rho_iT_t_m=round(i[5], 4)))
L = []
def P(s=""): print(s); L.append(s)
P(f"{'id':6s} {'Delta':>7s} {'LCG':>6s} {'TCG':>7s} {'KG':>6s} {'T':>6s} {'ast cm':>7s} {'KMt':>6s} {'GMs':>6s} {'dGM_SL':>6s} {'GMc':>6s} {'escora gr':>9s}  nombre")
for r in rows:
    P(f"{r['id']:6s} {r['W']:7.3f} {r['LCG']:6.3f} {r['TCG']:+7.4f} {r['KG']:6.3f} {r['T']:6.3f} {r['asiento_cm']:+7.1f} {r['KMt']:6.3f} {r['GMs']:6.3f} {r['dGM_FS']:6.4f} {r['GMc']:6.3f} {r['escora_deg']:+9.2f}  {r['nombre'][:78]}")
# validacion: A4-179 (cadena a4_174) y comparacion con v13
P("\nValidacion: Delta / KG / LCG / GMc contra A4-179 (seg 17,0 -> 16,0: LCG -0,008 m) y v13 (c1_salida/v13_previo)")
v13 = {r["id"]: r for r in csv.DictReader(open(os.path.join(OUT, "v13_previo", "c1_salida", "c1_condiciones_resumen.csv")))}
for cid in ("C1", "C2", "C5"):
    r = [x for x in rows if x["id"] == cid][0]; o = v13[cid]
    P(f"  {cid}: Delta {r['W']:.3f} (v13 {float(o['W']):.3f}) KG {r['KG']:.3f} ({float(o['KG']):.3f}) LCG {r['LCG']:.3f} ({float(o['LCG']):.3f}) T {r['T']:.4f} ({float(o['T']):.4f}) asiento {r['asiento_cm']:+.1f} cm ({float(o['asiento_cm']):+.1f}) GMc {r['GMc']:.3f} ({float(o['GMc']):.3f})")
P("\nSuperficie libre (llenados que maximizan rho*iT, condicion C8): " + ", ".join(f"{k} {100*v:.0f} %" for k, v in fmax.items()))
P("Tanques (rho*iT a esos llenados, t.m): " + ", ".join(f"{k} {TK[k].condicion(v)['rhoIT']:.3f}" for k, v in fmax.items()))
# mas desfavorable por GM corregido (condiciones aprobables: sin L0, sin I1)
ap = [r for r in rows if r["id"] not in ("L0", "I1")]
w = min(ap, key=lambda r: r["GMc"]); P(f"\nMinimo GMt corregido (con asiento libre) entre condiciones aprobables: {w['id']} = {w['GMc']:.3f} m ({w['nombre'][:70]})")
w2 = max(ap, key=lambda r: abs(r["escora_deg"])); P(f"Maxima escora estatica (angulo chico, GMc): {w2['id']} = {w2['escora_deg']:+.2f} gr")
w3 = max(ap, key=lambda r: r["KG"]); P(f"Maximo KG: {w3['id']} = {w3['KG']:.3f} m")
# sensibilidad de densidad y de KG para la condicion de menor GM
r5 = [r for r in rows if r["id"] == "C5"][0]; it5 = [c for c in CONDS if c[0] == "C5"][0][2]
P(f"C5 con rho 1,025: T {r5['T']:.3f} m, KMt {r5['KMt']:.3f}, GMc {r5['GMc']:.3f} (agua dulce: ver c1_a118.py)")
for dk in (0.05, 0.10, 0.20):
    P(f"C5 con KG +{dk:.2f} m (incertidumbre del peso en rosca, margen): GMc {r5['GMc']-dk:.3f} m")
P("\nCoherencia de personas: centro de las 11 en butacas (x, y) vs agregado v13 (9,9; 0,0)")
mx = sum((M_PRAC if p in PRAC else M_TRIP)*BUT[p][0] for p in PRAC+TRIP)/1.015; my = sum((M_PRAC if p in PRAC else M_TRIP)*BUT[p][1] for p in PRAC+TRIP)/1.015
P(f"  butacas: x {mx:.3f} m (dif {mx-9.9:+.3f} m = {1.015*(mx-9.9)/34.4*100:.2f} cm de LCG), y {my:+.4f} m (T1 estribor 1,175; T2/T3 babor)")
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
