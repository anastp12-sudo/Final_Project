"""A3-134 (C1 ronda 3): aplica los cambios de arreglo MENORES ratificados por A4-101/A4-105 sobre el AG v13 (R1 hongos 0,45; R2 tomas de aire E3,
llenado/venteo de combustible, venteos TAD/TAN/TAG). NO toca salida_c04/arreglo_general.json (canon de C0): escribe salida_c1/arreglo_general_c1.json.
Corre desde calculos/agente3:  python3 c1_134_cambios_arreglo.py -> salida_c1/arreglo_general_c1.json, cambios_arreglo_c1.txt
Masas [EST] (orden de magnitud, +-50 %): chapa de Al 3 mm (2700 kg/m3). x desde Ppp (+proa), y + estribor, z desde linea base."""
import os, sys, json, math, csv, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
_c = Casco()
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
J = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json"), encoding="utf-8"))
K = copy.deepcopy(J); out = []
def P(s=""): print(s); out.append(s)
RHO, ESP = 2700.0, 0.003
zdeck = 2.45            # cubierta de trabajo en el tramo x 7,5-10 (z_cub(x) 2,45 en x 9,75; 2,55 en espejo)
# ---------- R1 hongos 0,30 -> 0,45
for h in K['alojamiento']['ventilacion']['hongos']: h['brazola_m'] = 0.45
m_R1 = 4 * math.pi * 0.125 * ESP * RHO * 0.15 / 1.0            # kg (ducto 125 mm, +0,15 m c/u)
# ---------- R2a tomas de aire de E3: 2 rejillas laterales de la casilla con CASING (trunk) exterior hasta E3
x0, x1, zr0, zr1 = 7.60, 8.40, 3.55, 4.35                     # rejilla bruta 0,80 x 0,80 m; area libre ~62 % [EST, louvre]
A_bruta = (x1 - x0) * (zr1 - zr0); A_libre = 0.62 * A_bruta
cas_x, cas_y0, cas_y1 = (x1 - x0), 1.60, 1.95                  # casing 0,80 (x) x 0,35 (y) por banda, faired sobre el costado de la casilla
per = 2 * (cas_x + (cas_y1 - cas_y0)); largo = (zr1 - zdeck) + 1.5   # de la rejilla a la cubierta + 1,5 m dentro de E3
m_casing = per * largo * ESP * RHO + 8.0                       # kg c/u (+ 8 kg rejilla/louvre)
pasillo = J['cubierta']['pasillos_laterales'][2]['ancho_libre_banda'] - (cas_y1 - cas_y0)
# velocidad por seccion del casing (0,80 x 0,35 = 0,28 m2) para 2,5-3,5 m3/s (calor, A4-101: ISO 8861 y ficha NV)
secc = cas_x * (cas_y1 - cas_y0)
# ---------- R2c llenado/venteo de combustible: |y| = 1,95 (A4-105 (3): <= 2,0 m de crujia), sobre el tanque (x 2,5-5,15; tapa z 1,857)
fill = [dict(id='TF_LLENADO_E', x=3.50, y=+1.95), dict(id='TF_LLENADO_B', x=3.50, y=-1.95)]
vent = [dict(id='TF_VENTEO_E', x=4.20, y=+1.95), dict(id='TF_VENTEO_B', x=4.20, y=-1.95)]
zc_fill = float(_c.zd(3.50)) + 0.45; zc_vent = float(_c.zd(4.20)) + 0.60                    # cubierta x ~3,5-4,2: ~2,50 m (z_cub 2,45 a 9,75 -> 2,55 espejo); cuello de ganso 0,60
m_fill = 12.0                                                    # kg (2 x 6, A4)
# ---------- R2d venteos TAD/TAN/TAG por hongos (tubos 40 mm, ~4 m)
m_vent = 3 * math.pi * 0.04 * 0.002 * RHO * 4.0
venteos = [dict(tanque='TAD', hongo='HONGO_E', diam_mm=40), dict(tanque='TAG', hongo='HONGO_E', diam_mm=40), dict(tanque='TAN', hongo='HONGO_B', diam_mm=40)]
K['c1_cambios'] = dict(
    descripcion='A3-134 (C1 ronda 3): cambios menores ratificados por A4-101/A4-105; el AG v13 de C0 (salida_c04) NO se modifica',
    hongos_brazola_m=0.45,
    tomas_aire_E3=[dict(id='E3_TOMA_E', banda=+1, x0=x0, x1=x1, y=+1.60, z0=zr0, z1=zr1, A_bruta_m2=round(A_bruta, 3), A_libre_m2=round(A_libre, 3),
                         casing=dict(x0=x0, x1=x1, y0=+cas_y0, y1=+cas_y1, z0=zdeck, z1=zr1, descarga='E3 (sobre motor E)'), masa_kg=round(m_casing, 1), cg=[8.0, +1.77, 3.25]),
                    dict(id='E3_TOMA_B', banda=-1, x0=x0, x1=x1, y=-1.60, z0=zr0, z1=zr1, A_bruta_m2=round(A_bruta, 3), A_libre_m2=round(A_libre, 3),
                         casing=dict(x0=x0, x1=x1, y0=-cas_y1, y1=-cas_y0, z0=zdeck, z1=zr1, descarga='E3 (sobre motor B)'), masa_kg=round(m_casing, 1), cg=[8.0, -1.77, 3.25])],
    llenado_combustible=[dict(f, z_base=round(float(_c.zd(3.50)), 3), brazola_m=0.45, z_inf=zc_fill, masa_kg=6.0, cg=[f['x'], f['y'], 2.7]) for f in fill],
    venteo_combustible=[dict(v, z_base=round(float(_c.zd(4.20)), 3), cuello_ganso_m=0.60, z_inf=zc_vent, masa_kg=0.0) for v in vent],
    venteos_tanques_agua=venteos, masa_venteos_agua_kg=round(m_vent, 1), cg_venteos=[11.8, 0.0, 3.5],
    pendientes_C5_o_fuera_de_alcance=['escape de gases (z_inf >= 1,5 m con antirretorno; silenciador: C5)', 'descargas sobre la flotacion', 'escoben de cadena', 'ventilacion E1/E2 (CO2 en E2)', 'ficha del motor: calor radiado/aire de combustion (A2) para fijar el area libre definitiva'],
    estado='propuesta; A4 ratifico R1/R2/R3 en A4-101/105 (con objecion de area de las tomas, atendida aqui); a ratificar por A4 la geometria definitiva')
json.dump(K, open(os.path.join(OUT, "arreglo_general_c1.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
P("A3-134 Cambios de arreglo C1 (menores, ratificados por A4-101/105) sobre AG v13 -> salida_c1/arreglo_general_c1.json")
P(f"R1 hongos: brazola 0,30 -> 0,45 m (x4): {m_R1:.1f} kg [EST] (A4: 1,9)")
P(f"R2a tomas de aire E3 (2): rejilla lateral x {x0}-{x1}, |y| 1,60, z {zr0}-{zr1}: bruta {A_bruta:.2f} m2, libre ~{A_libre:.2f} m2 (62 % [EST]) por banda; sill 1,10 m sobre cubierta (4.4.1: en casilla)")
P(f"   casing exterior {cas_x:.2f} x {cas_y1-cas_y0:.2f} m (y {cas_y0}-{cas_y1}) de cubierta a rejilla y {1.5} m dentro de E3: {m_casing:.1f} kg c/u [EST]; pasillo lateral queda {pasillo:.2f} m (>= 0,70 4.4.2.3; >= 0,90 HSC 4.7.13)")
P(f"   caudal por seccion del casing {secc:.2f} m2: 2,5-3,5 m3/s -> {2.5/secc:.1f}-{3.5/secc:.1f} m/s en el casing; rejilla libre: {2.5/A_libre:.1f}-{3.5/A_libre:.1f} m/s [EST; calor radiado A4-101: orden de magnitud; ISO 8861 y ficha NV]")
P(f"R2c llenado combustible 2 x (x 3,50; y +-1,95), brazola 0,45 (z_inf {zc_fill:.2f}); venteo 2 x (x 4,20; y +-1,95) cuello de ganso 0,60 (z_inf {zc_vent:.2f}): {m_fill:.0f} kg [EST]")
P(f"R2d venteos TAD/TAG -> HONGO_E, TAN -> HONGO_B (tubo 40 mm, ~4 m): {m_vent:.1f} kg [EST]")
items = [("R1 hongos", m_R1, 12.4, 5.2), ("R2a tomas E3 (2)", 2 * m_casing, 8.0, 3.25), ("R2c llenado/venteo", m_fill, 3.8, 2.7), ("R2d venteos agua", m_vent, 11.8, 3.5)]
tot = sum(i[1] for i in items); xg = sum(i[1] * i[2] for i in items) / tot; zg = sum(i[1] * i[3] for i in items) / tot
P(f"TOTAL {tot:.0f} kg = {tot/1000:.3f} t (CG x {xg:.2f}, z {zg:.2f}); declarado por A4: ~0,18 t -> {'dentro' if tot/1000 <= 0.18 else 'EXCEDE'}.  (el 'total 177 kg' de A4 suma R2a Y R2b: con R2a 79 kg; con R2b 120 kg)")
rows = list(csv.DictReader(open(os.path.join(HERE, "..", "agente4", "c1_salida", "c1_condiciones_resumen.csv"), encoding="utf-8")))
P("Efecto en condiciones (estatico: dKG = m (z - KG)/(W+m); dLCG = m (x - LCG)/(W+m); el margen de diseno de 2,862 t / rubro HVAC 0,35 t lo absorben; NO se modifica Delta canonico C0):")
P(f"{'cond':6s} {'W[t]':>7s} {'KG':>6s} {'LCG':>6s} {'dKG[mm]':>8s} {'dLCG[mm]':>9s} {'dGM[mm]':>8s} {'dT[cm]':>7s}")
for r in rows:
    if r['id'] in ('C1', 'C2', 'C5', 'C7', 'C8'):
        W, KG, LCG = float(r['W']), float(r['KG']), float(r['LCG']); m = tot / 1000
        dKG = m * (zg - KG) / (W + m); dL = m * (xg - LCG) / (W + m); dT = m / (1.025 * 75.0) * 100   # Awp ~ 75 m2 (implicita en A4-101: 0,177 t -> +0,23 cm) [orden de magnitud]
        P(f"{r['id']:6s} {W:7.3f} {KG:6.3f} {LCG:6.3f} {dKG*1000:8.1f} {dL*1000:9.1f} {-dKG*1000:8.1f} {dT:7.2f}")
P("Los GM de A4 (2,2-2,7 m) y K1-K9 no cambian (A4-101: efecto nulo). Hongos: el modelo 2D de circulacion (c06) los trata como obstaculo de radio 0,15 m en el techo: sin cambio. Casings: el pasillo lateral de 1,30 pasa a 0,95 m en x 7,60-8,40 (4.4.2.3 pide >= 0,70 m; no re-corri c06: pendiente de A5/A7 sobre el plano).")
open(os.path.join(OUT, "cambios_arreglo_c1.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
