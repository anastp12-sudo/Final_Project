"""C0.2.8 Peso en rosca por grupos (t) y posicion (LCG desde el espejo, VCG sobre linea de base).
Metodo: coeficientes por grupo (estilo Watson/Parsons, cap. 'Parametric design' [bibliografico, fuentes/metodos_proyecto.md sec. 3])
calibrados contra la muestra (F01 + base de Ana) -> 'ajuste propio'. No hay regresion publicada de lanchas de aluminio 15-22 m (F03).
Coeficientes marcados [EST] son estimaciones de ingeniero a validar con la muestra / proveedores.
"""
import numpy as np
from params import Diseno

# coeficiente de estructura (casco + cubierta) en t/m3 sobre el 'numero cubico' Lw*B*D
K_CASCO = {"aluminio": 0.050, "acero": 0.050 * 1.60, "prfv": 0.050 * 1.15}   # acero/Al = 1,6 [EST]; PRFV/Al = 1,15 [EST]
# superestructura: masa por m2 de superficie envolvente (kg/m2)
K_SUP = {"aluminio": 25.0, "acero": 40.0, "prfv": 22.0}                      # [EST]
KG_MOTOR_PESO = 1.95   # kg/kW motor seco (Scania DI13/DI16 1,94-1,96; fuentes/motores_preliminar.md)
KG_REDUCTOR = 0.45     # kg/kW inversor/reductor ZF 665 [EST]

def motores_kw_por_motor(P_MCR_total, n=2):
    return P_MCR_total / n

def grupos(d: Diseno, P_MCR_total: float):
    """Devuelve dict grupo -> (peso_t, x_frac_Lw, z_m_sobre_linea_base)."""
    n = d.n_motores
    Pm = P_MCR_total / n
    a_sup = d.cabina_L * (0.85 * d.B) + 2 * (d.cabina_L + 0.85 * d.B) * d.cabina_h
    G = {}
    # ---- casco (estructura, apendices fijos, quilla, mamparos) ----
    G["casco"] = (K_CASCO[d.material] * d.Lw * d.B * d.D, 0.46, 0.55 * d.D)
    # ---- superestructura (cabina y timonera) ----
    w_sup = a_sup * K_SUP[d.material] / 1000 * 1.35 + 0.25     # +35 % refuerzos/mamparos interiores, + 0,25 t timonera/mastil/radar
    G["superestructura"] = (w_sup, d.x_cabina, d.D + 0.5 * d.cabina_h + 0.15)
    # ---- maquinaria ----
    w_mot = n * Pm * KG_MOTOR_PESO / 1000
    w_red = n * Pm * KG_REDUCTOR / 1000
    w_eje = n * 0.30 * 7.0 / 1000 * 1.0                          # eje D~75 mm, 35 kg/m x 7 m x1 = ~0,25 t c/u [EST]
    w_hel = n * 0.14                                             # helice NiBrAl D~0,9 m [EST]
    w_tim = n * 0.12                                             # timon + mecha [EST]
    w_aux_m = 0.35                                               # escape, aislacion y soportes [EST]
    G["maquinaria_motores_y_reductores"] = (w_mot + w_red, d.x_motor, 0.35 * d.D + 0.30)
    G["maquinaria_lineas_helices_timones"] = (w_eje + w_hel + w_tim + w_aux_m, 0.10, 0.20 * d.D)
    # ---- sistemas ----
    G["sistemas_electricos"] = (0.30 + 4 * 0.065 + 0.15, 0.30, 0.45 * d.D)   # cables y tableros + 4 baterias 65 kg (Ord. 4.9.1) + alternadores
    G["sistemas_tuberias_y_fluidos"] = (0.40 + n * 0.06 * Pm / 1000, 0.30, 0.30 * d.D)  # sentina, combustible, refrigeracion + aceite y refrigerante en motores (0,06 kg/kW) [EST]
    G["sistemas_gobierno_y_contra_incendio"] = (0.25 + 0.25, 0.12, 0.35 * d.D)
    G["sistemas_ventilacion_HVAC"] = (0.35, d.x_cabina, d.D + 0.4)
    # ---- equipamiento y habilitacion ----
    n_but = 11
    G["habilitacion_butacas_y_acomodacion"] = (n_but * 0.025 + 1.2 * (d.cabina_L * 0.85 * d.B / 30) + 0.25, d.x_cabina, d.D + 0.55)
    G["equipo_navegacion_comunicaciones"] = (0.15, 0.62, d.D + 1.8)
    G["equipo_cubierta_fondeo_defensas"] = (0.30 + 0.35, 0.70, d.D + 0.25)
    sub = sum(v[0] for v in G.values())
    G["margen_de_diseno"] = (d.margen_rosca * sub, 0.45, 0.55 * d.D + 0.4)
    return G

def resumen(G):
    tot = sum(v[0] for v in G.values())
    lcg = sum(v[0] * v[1] for v in G.values()) / tot
    vcg = sum(v[0] * v[2] for v in G.values()) / tot
    return tot, lcg, vcg

if __name__ == "__main__":
    d = Diseno()
    for m in ("aluminio", "acero", "prfv"):
        G = grupos(Diseno(material=m), 900.0); t, l, v = resumen(G)
        print(m, round(t, 2), round(l, 3), round(v, 2), {k: round(x[0], 2) for k, x in G.items()})
