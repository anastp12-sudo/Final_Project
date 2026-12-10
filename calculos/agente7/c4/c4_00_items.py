"""A7 C4-V00: items C4 reconstruidos de forma INDEPENDIENTE a partir de la tabla de valores canonicos (valores_canonicos_C4.md, seccion 1: masa y centro por equipo)
y de las masas retiradas de C0 v14 (pesos.py/carga.py leidos como DATO; ver A4-213). No importa modulos de A3/A4.
Resultado: salida/items_c4_a7.csv = items v14 de las 18 condiciones (c1_condiciones_items.csv, dato) + deltas C4 + margen_15 reducido (el margen absorbe: W igual).
Tambien: salida/c4_00_pesos.txt (suma por rama, dLCG, dKG, dTCG, asiento primer orden). Sin regresiones (R2 n/a). [EST] = +-30 %."""
import csv, os, json
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
ITEMS = os.path.join(R, "agente4", "c1_salida", "c1_condiciones_items.csv")
# masas derivadas con mi propia aritmetica (no copiadas)
R4 = os.environ.get("C4_R4") == "1"   # ronda 4: Ord. 7/94 Tabla B2 (3,7 kg/m, grado 2), cabos 72 m, escalas 3,2 m
cadena = 96.25*(3.7 if R4 else 0.0218*12.5**2)   # kg; R4: 3,7 kg/m Tabla B2 7/94 (texto local); si no 0,0218 d2 [EST NV]
d_est = 0.0     # (reservado)
# (nombre, rama, masa kg, x, y, z) -- centros: tabla canonica (rangos: punto medio)
D = [
 ("ancla HHP 90 kg","fondeo",90,19.55,0,3.05),
 ("cadena 96,25 m Ø12,5 gr.1","fondeo",cadena,18.5,0,1.8),
 ("molinete Maxwell HWC3500","fondeo",57,19.3,0,3.2),
 ("estopor+escobén+boza","fondeo",23,19.8,0,3.0),
 ("estachas+cabo de remolque","fondeo",(4*72*0.21 + 72*0.35 + 2.0) if R4 else 55,16.1,0,1.4),   # R4: 4 x 72 m x 0,21 + 72 m x 0,35 + 2 kg [EST NV catalogo]
 ("bitas/cornamusas","fondeo",55,10.0,0,2.6),
 ("bitas abatibles","fondeo",6,10.5,0,2.6),
 ("C0 ancla+molinete","retiro",-150,19.3,0,2.8),
 ("C0 cadena 40 m","retiro",-150,18.4,0,2.0),
 ("C0 estachas","retiro",-50,16.1,0,1.4),
 ("balsa 12 pers.","salv",126,15.4,-1.95,3.0),
 ("cuna+rampa","salv",20,15.4,-1.95,2.9),
 ("escalas 2x3 m","salv",13 if R4 else 12,15.0,0,2.9),   # R4: 2 x 3,2 m, 11 peldanos, 6,5 kg c/u [EST]
 ("portillos con cadena/pestillo","salv",4,15.4,0,2.9),
 ("chalecos 17","salv",17,10.0,0,3.4),
 ("aros 4 + guindola","salv",18,8.0,0,3.2),
 ("pirotecnia","salv",6,12.0,0,3.6),
 ("EPIRB+SART+VHF+reflector","salv",8.4,11.0,0,4.2),
 ("botiquin/megafono/linternas/bichero","salv",12,11.0,0,3.4),
 ("dispositivo articulado de recuperacion (C0 lo tenia)","salv",45,6.2,0,3.1),
 ("C0 seguridad removible (140+17+10+8+30+45+25)","retiro",-275,16.0,0,3.011),
 ("CO2 2 cil. x (45+70)","inc",2*(45+70),4.7,-2.6,3.0),
 ("cofre CO2","inc",38,4.7,-2.6,3.2),
 ("tuberia/toberas/valvulas CO2","inc",30,7.5,0,2.0),
 ("aislacion A-60/A-30 (54 m2)","inc",385,7.6,0,1.9),
 ("extintores + manta","inc",77,8.0,0,3.0),
 ("deteccion + TV","inc",28,9.0,0,3.0),
 ("bombas+hidrantes","inc",85,7.5,0,1.4),
 ("mangueras","inc",25,9.0,0,2.8),
 ("equipos de bombero","inc",45,9.5,0,3.4),
 ("C0 contra incendio 0,25 t","retiro",-250,1.6,0,1.2),
 ("mastil Ø193,7x5 (+luces, cable)","mastil",30,8.3,0,7.34),
]
tot = {}
for n, rama, m, x, y, z in D: tot[rama] = tot.get(rama, 0) + m
Mn = sum(d[2] for d in D)/1000
L = []
def P(s=""): print(s); L.append(s)
P("== A7 C4-V00: suma de partidas C4 (reconstruida desde la tabla canonica) ==")
for k, v in tot.items(): P(f"  {k:8s} {v:8.1f} kg")
P(f"  TOTAL ramas con retiros: {Mn*1000:+.1f} kg  (canonico A4: +981 kg ; A3 +957 ; A4 v2 +1152)")
fo = tot["fondeo"] + sum(d[2] for d in D if d[0].startswith("C0 ") and d[1] == "retiro" and d[0] in ("C0 ancla+molinete","C0 cadena 40 m","C0 estachas"))
sa = tot["salv"] + [d[2] for d in D if d[0].startswith("C0 seguridad")][0]
inc = tot["inc"] - 250
P(f"  fondeo/amarre neto {fo:+.1f} (A4 +264) | salvamento neto {sa:+.1f} (A4 -7) | incendio neto {inc:+.1f} (A4 +693) | mastil/luces +30")
# --- items para el csv
rows = list(csv.DictReader(open(ITEMS))); conds = sorted({r["cond"] for r in rows}, key=lambda c: [r["cond"] for r in rows].index(c))
out = []
for r in rows:
    if r["item"] == "margen_15":
        m0 = float(r["masa_t"]); m1 = m0 - Mn
        # margen consumido en su propio centro (x 8,78; z 1,75): W igual
        r = dict(r); r["masa_t"] = f"{m1:.6f}"
    out.append(r)
for c in conds:
    for n, rama, m, x, y, z in D:
        out.append(dict(cond=c, item="C4: "+n, masa_t=f"{m/1000:.6f}", x=x, y=y, z=z, rho_iT_t_m=0.0))
with open(os.path.join(H, os.environ.get("C4_SAL", "salida"), "items_c4_a7.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["cond","item","masa_t","x","y","z","rho_iT_t_m"]); w.writeheader(); w.writerows(out)
# --- efecto en C1 (primer orden)
c1 = [r for r in rows if r["cond"] == "C1"]
W = sum(float(r["masa_t"]) for r in c1); LCG = sum(float(r["masa_t"])*float(r["x"]) for r in c1)/W
KG = sum(float(r["masa_t"])*float(r["z"]) for r in c1)/W; TCG = sum(float(r["masa_t"])*float(r["y"]) for r in c1)/W
dm = [d[2]/1000 for d in D]
mx = sum(m*d[3] for m, d in zip(dm, D)) - Mn*8.78; mz = sum(m*d[5] for m, d in zip(dm, D)) - Mn*1.75; my = sum(m*d[4] for m, d in zip(dm, D))
P(f"\nC1 v14: W {W:.4f} LCG {LCG:.4f} KG {KG:.4f} TCG {TCG:+.4f}")
P(f"Delta (margen absorbe, centro del margen x 8,78 z 1,75): dLCG {mx/W*100:+.2f} cm (A4 +3,52) ; dKG {mz/W*100:+.2f} cm (A4 +3,03) ; dTCG {my/W*100:+.2f} cm (A4 -2,85)")
P(f"Margen: 3,7315 t -> {3.7315-Mn:.4f} t ; quedan {3.7315-Mn:.3f} t ; rosca sin margen 24,877 t -> {(3.7315-Mn)/24.877*100:.2f} % ; consumo del margen {Mn/3.7315*100:.1f} %")
json.dump(dict(Mn=Mn, tot=tot), open(os.path.join(H, os.environ.get("C4_SAL", "salida"), "c4_00.json"), "w"))
open(os.path.join(H, os.environ.get("C4_SAL", "salida"), "c4_00_pesos.txt"), "w").write("\n".join(L))
