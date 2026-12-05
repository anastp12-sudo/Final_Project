"""C0.4.2/C0.4.3  Propuesta de tanques y espacios del Agente 4 (para conciliar con el arreglo general de A3).
Se dimensiona UN lado (x) de cada tanque para dar el volumen geometrico requerido (V_req) dentro del casco A3.
Si existe calculos/agente3/salida_c04/arreglo_general.json se leen de alli los limites de los espacios que A3 reservo (ver `desde_arreglo_A3`).
"""
import os, json
import numpy as np
from scipy.optimize import brentq
from tanques import Espacio, desde_dict, casco

HERE = os.path.dirname(os.path.abspath(__file__))
RUTA_A3 = os.path.join(HERE, "..", "..", "agente3", "salida_c04", "arreglo_general.json")

# ---- Requisitos de volumen (ver decisiones_agente4.md A4-13) ---------------------------------------
RHO_GASOIL, RHO_ACEITE, RHO_AGUA = 0.85, 0.89, 1.000
LUTIL_COMB = 4150.0            # L aprovechables (A4-35/A4-37: 300 MN a 21 kn, 11,49 L/MN diseno, reserva >= 20 %; antes 4 083 L)
F_ESTR, LLEN, INUTIL = 0.97, 0.98, 0.015
# A4-44 (v8): geometria del tanque de combustible EDITABLE. y_int 1,95 -> 1,87 (A3-60: corredor a BAT 0,72 m) baja el tope de 1,949 a ~1,857 m
# => hueco tapa-viga >= 0,50 m (ABS/ISO 10088 [EST], hueco sobre tanque) con los mismos 4 150 L utiles.
TF_X1, TF_X2, TF_Y_INT = 2.5, 5.05, 1.87
V_GEOM_COMB = LUTIL_COMB / 1000 / (F_ESTR * (LLEN - INUTIL))        # m3 geometricos totales (ambos tanques)

def _dimensionar(nombre, eje, lim, V_geom_req, **kw):
    """Busca el limite 'eje' (x2, x1, z2 o y2) para obtener V_geom_req. kw = restantes limites de la caja."""
    def mk(v):
        k = dict(kw); k[eje] = v
        return Espacio(nombre, **k, n_x=31)
    f = lambda v: mk(v).V_geom - V_geom_req
    v = brentq(f, lim[0], lim[1], xtol=1e-4)
    return v

def construir(x_er=6.6):
    """x_er: mamparo de proa de la sala de maquinas (m desde espejo). Cofferdam 0,6 m y luego tanques de combustible."""
    T, S = [], []
    xc1 = x_er + 0.6
    kf = dict(fluido="gasoil", rho=RHO_GASOIL, material="Al 5083-H116 integral (chapa del casco/mamparos)")
    # ---- combustible: dos tanques simetricos laterales a proa de la sala de maquinas, separados del casco lateral por un vacio (doble costado)
    x2 = _dimensionar("COMB_ES", "x2", (xc1 + 0.4, xc1 + 4.2), V_GEOM_COMB / 2, x1=xc1, y1=0.35, y2=1.90, z1=0.0, z2=1.30, **kf)
    for lado, (y1, y2) in {"ES": (0.35, 1.90), "BR": (-1.90, -0.35)}.items():
        T.append(Espacio(f"COMB_{lado}", xc1, x2, y1, y2, 0.0, 1.30, nota="tanque de combustible lateral; pasillo central de servicio |y|<0,35 m", **kf))
    xf = x2
    # ---- tanques pequenos independientes: apoyados sobre planchada (z1 = 0,50 m) y dimensionados en altura (z2)
    kw_ = dict(fluido="agua dulce", rho=RHO_AGUA, material="PE rotomoldeado grado alimentario (o inox 316L), independiente")
    xa1 = xf + 1.2
    z2 = _dimensionar("AGUA_DULCE", "z2", (0.6, 2.0), 0.200 / (F_ESTR * LLEN), x1=xa1, x2=xa1 + 0.9, y1=-0.40, y2=0.40, z1=0.50, **kw_)
    T.append(Espacio("AGUA_DULCE", xa1, xa1 + 0.9, -0.40, 0.40, 0.50, z2, **kw_, nota="a proa del cofferdam; bajo piso de cabina; 200 L utiles"))
    xs = xa1 + 0.9 + 0.1
    kw_ = dict(fluido="aguas negras", rho=1.010, material="PE rotomoldeado, independiente")
    z2 = _dimensionar("AGUAS_NEGRAS", "z2", (0.6, 2.0), 0.120 / (F_ESTR * LLEN), x1=xs, x2=xs + 0.9, y1=-1.40, y2=-0.60, z1=0.50, **kw_)
    T.append(Espacio("AGUAS_NEGRAS", xs, xs + 0.9, -1.40, -0.60, 0.50, z2, **kw_, nota="120 L; con bomba de descarga a tierra y a mar fuera de 12 MN"))
    kw_ = dict(fluido="aguas grises", rho=1.000, material="PE rotomoldeado, independiente")
    z2 = _dimensionar("AGUAS_GRISES", "z2", (0.6, 2.0), 0.100 / (F_ESTR * LLEN), x1=xs, x2=xs + 0.9, y1=0.60, y2=1.40, z1=0.50, **kw_)
    T.append(Espacio("AGUAS_GRISES", xs, xs + 0.9, 0.60, 1.40, 0.50, z2, **kw_, nota="100 L; lavabo y cocineta"))
    xn = xs + 0.9
    kw_ = dict(fluido="aceite lubricante limpio", rho=RHO_ACEITE, material="Al 5083 o PE, independiente")
    z2 = _dimensionar("ACEITE_LIMPIO", "z2", (0.95, 2.4), 0.120 / (F_ESTR * LLEN), x1=x_er - 1.0, x2=x_er - 0.1, y1=1.70, y2=2.50, z1=0.90, **kw_)
    T.append(Espacio("ACEITE_LIMPIO", x_er - 1.0, x_er - 0.1, 1.70, 2.50, 0.90, z2, **kw_, nota="reserva para 1 cambio completo de 2 motores (~90 L) + reposiciones"))
    kw_ = dict(fluido="aceite sucio", rho=0.90, material="Al 5083 o PE, independiente")
    T.append(Espacio("ACEITE_SUCIO", x_er - 1.0, x_er - 0.1, -2.50, -1.70, 0.90, z2, **kw_, nota="recoleccion de cambios de aceite; descarga a tierra"))
    kw_ = dict(fluido="sentinas y lodos", rho=0.95, material="Al 5083, integral")
    z2 = _dimensionar("SENTINAS_LODOS", "z2", (0.26, 1.0), 0.100 / (F_ESTR * LLEN), x1=x_er - 1.8, x2=x_er - 0.8, y1=-0.40, y2=0.40, z1=0.0, **kw_)
    T.append(Espacio("SENTINAS_LODOS", x_er - 1.8, x_er - 0.8, -0.40, 0.40, 0.0, z2, **kw_, nota="pozo de sentinas central de la sala de maquinas; con separador 15 ppm a especificar en C5"))
    # ---- espacios (compartimentos) propuestos por A4; limites a conciliar con los mamparos de A3
    zt = 3.5
    S.append(Espacio("PIQUE_POPA_SERVO", 0.0, 1.5, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="servos/timones, ejes salen; permeabilidad 0,95 (vacio)"))
    S.append(Espacio("SALA_MAQUINAS", 1.5, x_er, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="2 motores+reductores, baterias; permeabilidad 0,85"))
    S.append(Espacio("COFFERDAM_1", x_er, xc1, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="entre sala de maquinas y tanques de combustible"))
    S.append(Espacio("LOCAL_COMBUSTIBLE", xc1, xf, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="tanques ES/BR + vacios laterales (doble costado) + pasillo central"))
    S.append(Espacio("COFFERDAM_2", xf, xf + 0.6, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="entre combustible y agua dulce/sanitarios"))
    S.append(Espacio("LOCAL_AGUAS_SANIT", xf + 0.6, xn + 0.3, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="agua dulce y tanques sanitarios bajo piso de cabina"))
    S.append(Espacio("PANOL_PROA_CADENAS", xn + 0.3, 20.9, -4, 4, 0.0, zt, fluido="-", rho=0, tipo="espacio", nota="panoles y caja de cadenas; permeabilidad 0,60-0,95"))
    return T, S

PERM = {"E1": 0.95, "E2": 0.85, "E3": 0.85, "E4": 0.95, "E5": 0.60, "E6": 0.95}   # [EST] practica SOLAS II-1/HSC: maquinas 0,85; vacios/acomodacion 0,95; pañoles 0,60 (no verificado en fuentes/)

def construir_A3(D, f_central=0.0):
    # A4-76 (v12): banda (signo_banda) y x de TAD/TAN/TAG se toman de la zona de A3 (antes TAG fijo a babor); con el JSON v11 da el mismo resultado que antes.
    """Tanques de A4 colocados en las ZONAS reservadas por A3 (arreglo_general.json) con las conciliaciones indicadas:
       combustible: zona TF_E/TF_B (x 2,5-5,4; y 1,95-3,2; z <=1,85) -> se acorta a x 2,5-5,0 (cofferdam 0,5 m al mamparo BH2 x=5,5) y se dimensiona la altura;
       aceite limpio/sucio: cajas en E2 a babor/estribor entre generador/tablero y baterias (zona TAC de A3 se solapa con el grupo electrogeno);
       sentinas/lodos: pozo central de la sala de maquinas a proa de los motores; agua dulce y sanitarios: zonas TAD/TAN/TAG de E4 bajo el piso z=0,7."""
    zonas = {z["id"]: z for z in D["tanques"]}
    T, S = [], []
    kf = dict(fluido="gasoil", rho=RHO_GASOIL, material="Al 5083-H116 integral (chapa del casco/mamparos)")
    zf = zonas["TF_E"]; x1f, x2f = TF_X1, TF_X2
    z2 = _dimensionar("COMB_ES", "z2", (0.95, 2.2), V_GEOM_COMB * (1 - f_central) / 2, x1=x1f, x2=x2f, y1=TF_Y_INT, y2=zf["y_exterior_max"], z1=0.0, **kf)
    T.append(Espacio("COMB_ES", x1f, x2f, TF_Y_INT, zf["y_exterior_max"], 0.0, z2, **kf, nota="zona TF_E de A3 recortada a x 2,5-5,0 (cofferdam al BH2); lateral contra el costado"))
    T.append(Espacio("COMB_BR", x1f, x2f, -zf["y_exterior_max"], -TF_Y_INT, 0.0, z2, **kf, nota="zona TF_B de A3"))
    if f_central > 0:      # OPCION B (a debatir con A3): tanque central de combustible bajo el piso del pasillo de la sala de maquinas (|y|<0,9; z<0,65)
        xc1 = 6.0
        xc2 = _dimensionar("COMB_CEN", "x2", (xc1 + 0.3, 10.0), V_GEOM_COMB * f_central, x1=xc1, y1=-0.9, y2=0.9, z1=0.0, z2=0.65, **kf)
        T.append(Espacio("COMB_CEN", xc1, xc2, -0.9, 0.9, 0.0, 0.65, **kf, nota="opcion B: bajo el piso del pasillo central de E3; alimenta a ambos motores; sin bilge bajo el pasillo"))
    # aceite en E2 (cajas sobre el piso z=0,9)
    kw_ = dict(fluido="aceite lubricante limpio", rho=RHO_ACEITE, material="Al 5083 o PE, independiente (caja sobre piso de E2)")
    Vo = 0.120 / (F_ESTR * LLEN)
    z2 = _dimensionar("ACEITE_LIMPIO", "z2", (0.95, 2.0), Vo, x1=3.55, x2=4.15, y1=-1.20, y2=-0.40, z1=0.90, **kw_)
    T.append(Espacio("ACEITE_LIMPIO", 3.55, 4.15, -1.20, -0.40, 0.90, z2, **kw_, nota="babor E2; reserva para 1 cambio completo de 2 motores (~90 L)"))
    kw_ = dict(fluido="aceite sucio", rho=0.90, material="Al 5083 o PE, independiente (caja sobre piso de E2)")
    T.append(Espacio("ACEITE_SUCIO", 3.55, 4.15, 0.40, 1.20, 0.90, z2, **kw_, nota="estribor E2; recoleccion de cambios, descarga a tierra"))
    # sentinas y lodos en el pozo central de E3
    kw_ = dict(fluido="sentinas y lodos", rho=0.95, material="Al 5083, integral (pozo central)")
    z2 = _dimensionar("SENTINAS_LODOS", "z2", (0.12, 0.69), 0.100 / (F_ESTR * LLEN), x1=8.8, x2=9.4, y1=-0.40, y2=0.40, z1=0.0, **kw_)
    T.append(Espacio("SENTINAS_LODOS", 8.8, 9.4, -0.40, 0.40, 0.0, z2, **kw_, nota="a proa de los motores, bajo piso z=0,7; con separador 15 ppm (C5)"))
    # E4: agua dulce (ES), aguas negras (BR), grises (BR)
    zd, zn, zg = zonas["TAD"], zonas["TAN"], zonas["TAG"]
    # tanques independientes de E4: x-longitud 0,8 m, y 0,9-1,8 m, base en el casco (V del fondo), se dimensiona la altura z2 (sobresale del piso z=0,7)
    for nom, fl, rho, mat, Vn, zz, xi, sg, nota in [
        ("AGUA_DULCE", "agua dulce", RHO_AGUA, "PE rotomoldeado grado alimentario (o inox 316L), independiente", 0.200, zd, zd["x0"], zd["signo_banda"], "zona TAD (A3 pedia 150 L; A4 propone 200 L utiles)"),
        ("AGUAS_NEGRAS", "aguas negras", 1.010, "PE rotomoldeado, independiente", 0.120, zn, zn["x0"], zn["signo_banda"], "zona TAN; 120 L; descarga a tierra / a mar fuera de 12 MN con bomba"),
        ("AGUAS_GRISES", "aguas grises", 1.000, "PE rotomoldeado, independiente", 0.100, zg, zg["x0"], zg["signo_banda"], "zona TAG (volumen definido por A4: 100 L); lavabo")]:
        y1, y2 = (0.90, 1.80) if sg > 0 else (-1.80, -0.90)
        z2 = _dimensionar(nom, "z2", (0.60, 1.30), Vn / (F_ESTR * LLEN), x1=xi, x2=xi + 0.8, y1=y1, y2=y2, z1=0.0, fluido=fl, rho=rho, material=mat)
        T.append(Espacio(nom, xi, xi + 0.8, y1, y2, 0.0, z2, fluido=fl, rho=rho, material=mat, nota=nota))
    for e in D["espacios"]:
        S.append(Espacio(f"{e['id']}_{e['nombre'][:28]}", e["x0"], e["x1"], -4, 4, 0.0, 3.5, fluido="-", rho=0, tipo="espacio", nota=f"A3 {e['id']}; permeabilidad [EST] {PERM.get(e['id'], 0.95)}"))
    return T, S

def desde_arreglo_A3(path=RUTA_A3):
    """Si existe el arreglo general de A3 devuelve (tanques A4 en sus zonas, espacios, D)."""
    if not os.path.exists(path):
        return None
    D = json.load(open(path, encoding="utf-8"))
    T, S = construir_A3(D)
    return T, S, D

if __name__ == "__main__":
    T, S = construir()
    for t in T: print(f"{t.nombre:16s} x {t.x1:6.2f}-{t.x2:6.2f} y {t.y1:5.2f}..{t.y2:5.2f} z {t.z1:4.2f}-{t.z2:4.2f}  V_geom {t.V_geom*1000:8.1f} L  neto {t.V_neto*1000:8.1f}  util {t.V_util*1000:8.1f}")
