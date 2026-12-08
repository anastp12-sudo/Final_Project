"""C0.4.6 (parte A3)  Cierre de trimado/KG/LCG con el arreglo general de A3 y el modulo de tanques de A4 (importado, NO editado).
Replica la logica de calculos/agente4/tanques/cierre_tanques.py (mismas condiciones y tanques) pero con los centros de masa del arreglo
revisado (arreglo_general.json -> centros_propuestos_t) y el casco con el LCB ajustado (casco_params.json).
Ejes: x desde el espejo (+proa), y + estribor, z desde linea base.  Reproducir: python3 c04_arreglo.py && python3 c04_cierre_trim.py
Salida: salida_c04/cierre_trim_c04.txt, condiciones_carga_c04_A3.csv, cierre_trim_c04.json
"""
import os, sys, json, csv
import numpy as np
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__))
A4 = os.path.join(HERE, "..", "agente4")
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(A4, "tanques")); sys.path.insert(0, A4)
import tanques as _TKM                         # noqa: E402  (A4, usa casco.py de A3)
import c0_v14 as V14                           # noqa: E402  A3-192 (v14): casco CON el vacio del tunel (CascoTunel); casco.py sin cambios
_TKM._CASCO = V14.CT                           # el modulo de tanques de A4 (solo lectura) toma el casco con tunel: geometria de tanques identica (el vacio solo existe a x < 3 m, a z < 0,77 m)
from tanques import casco                      # noqa: E402
import layout_A4 as LA                         # noqa: E402
LA.TF_X2 = 5.15; LA.LUTIL_COMB = 4315.0; LA.V_GEOM_COMB = LA.LUTIL_COMB / 1000 / (LA.F_ESTR * (LA.LLEN - LA.INUTIL))   # A3-83 (A4-53/59): tanque v9 4 315 L (x 2,5-5,15), mismo override que A4 (cierre_v9.py)
OUT = os.path.join(HERE, "salida_c04")
RHO = 1.025
c = casco(); Lw = c.p.Lw
LIQ = ['combustible (300 MN + 20 % reserva)', 'aceite lubricante de reserva', 'agua dulce', 'aguas residuales (tanque lleno)']
CONSUM = ["COMB_ES", "COMB_BR", "AGUA_DULCE", "ACEITE_LIMPIO"]
RESID = ["AGUAS_NEGRAS", "AGUAS_GRISES", "ACEITE_SUCIO", "SENTINAS_LODOS"]
ROSCA_KEYS = ['casco', 'superestructura', 'maquinaria_motores_y_reductores', 'maquinaria_lineas_helices_timones', 'sistemas_electricos',
              'sistemas_tuberias_y_fluidos', 'sistemas_gobierno_y_contra_incendio', 'sistemas_ventilacion_HVAC', 'habilitacion_butacas_y_acomodacion',
              'equipo_navegacion_comunicaciones', 'equipo_cubierta_fondeo_defensas', 'margen_de_diseno', 'alojamiento_cocina_toilette']
ROSCA_V10 = 28.609   # A3-192 (v14, A4-174/179 L0): rosca 27,112 + motor real 1,10 + tunel 0,161 + helices 0,040 + margen 15 % SUMA 0,195 = 28,609 t (nombre de variable historico). Antes A3-118 (v13): 27,112: rosca del cierre v13 de A4 (A4-94: 27,112 t, casillaje 1,4 t, margen 15 % SUMA). Antes 28.782 (v12).   # A3-100: rosca v11 de A4 (A4-72, cierre_v11: 28,694 + 0,089 t de los 15 ajustes de A3-98 con margen 15 % SUMA), casco 12,5 t (nombre de variable historico)
VIDRIO = ('parabrisas_vidrio_12+12', 0.30, 12.9, 0.0, 4.4, 0.0)
PERS = ["personas y equipaje (11)", "equipos de seguridad removibles"]
VIV = "viveres"

def cargar(path=LA.RUTA_A3):
    D = json.load(open(path, encoding="utf-8"))
    T, S = LA.construir_A3(D)
    # A3-104: layout_A4.construir_A3 fija TAG a BABOR (signo -1 en su codigo, que A3 no edita). Con la cocina a estribor (A3-104) el TAG va a ESTRIBOR, x 11,2-12,0 (zona TAG de A3), junto a la pileta:
    # se reemplaza aqui (solo en el calculo de A3) con la misma convencion de A4 (largo 0,8 m, y 0,9-1,8, volumen 100 L utiles). A4 debe actualizar layout_A4.py (ver 'Para el Agente 4', A3-104).
    zg = {z["id"]: z for z in D["tanques"]}["TAG"]
    if zg["signo_banda"] > 0:
        old = [q for q in T if q.nombre == "AGUAS_GRISES"][0]
        z2 = LA._dimensionar("AGUAS_GRISES", "z2", (0.60, 1.30), 0.100 / (LA.F_ESTR * LA.LLEN), x1=zg["x0"], x2=zg["x0"] + 0.8, y1=0.90, y2=1.80, z1=0.0, fluido=old.fluido, rho=old.rho, material=old.material)
        T[T.index(old)] = LA.Espacio("AGUAS_GRISES", zg["x0"], zg["x0"] + 0.8, 0.90, 1.80, 0.0, z2, fluido=old.fluido, rho=old.rho, material=old.material, nota="A3-104: TAG a estribor junto a la pileta de la cocina (zona TAG x 11,2-12,2)")
    return D, {t.nombre: t for t in T}, S

def condicion(D, TK, nombre, fc, fr):
    cp = D["centros_propuestos_t"]
    items = [(k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0) for k in ROSCA_KEYS]
    # A3-88: margen de rosca en modo SUMA (A4-59/69): rosca total = 28,694 t (casco 12,5 t; 15 % sobre rosca sin margen incl. 14 items A3-41, electricidad y vidrio), margen en su centro (x 8,78; z 1,75)
    _snm = sum(i[1] for i in items if i[0] != 'margen_de_diseno') + VIDRIO[1]
    items = [(k, (ROSCA_V10 - _snm) if k == 'margen_de_diseno' else w, x_, y_, z_, f_) for (k, w, x_, y_, z_, f_) in items]
    for k in PERS: items.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0))
    items.append(VIDRIO)      # A3-83 (A4-55/59): parabrisas laminado 12+12 +0,30 t en (12,9; 0; 4,4); no esta en nuevos_items del arreglo (evita doble conteo con A4)
    items.append((VIV, cp[VIV]["peso_t"] * fc, cp[VIV]["x"], 0.0, cp[VIV]["z"], 0.0))
    for nm, f in [(n, fc) for n in CONSUM] + [(n, fr) for n in RESID]:
        cd = TK[nm].condicion(f); items.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    W = sum(i[1] for i in items)
    return dict(nombre=nombre, W=W, LCG=sum(i[1] * i[2] for i in items) / W, TCG=sum(i[1] * i[3] for i in items) / W,
                KG=sum(i[1] * i[4] for i in items) / W, FSM=sum(i[5] for i in items), items=items)

def equilibrio(W, lcg):
    V = W / RHO
    return V14.equilibrio(W, lcg, (0.97, 0.2))      # A3-192: hidrostatica con el vacio del tunel y n = 801 estaciones (n = 121 sobrestima el asiento 0,6 cm, A4-174); (T en Lw/2, asiento en grados)

CONDS = [("Plena carga de diseno (consumibles 100 %, residuos 100 %)", 1.0, 1.0), ("Salida (consumibles 100 %, residuos 0 %)", 1.0, 0.0),
         ("Media carga (consumibles 50 %, residuos 50 %)", 0.5, 0.5), ("Llegada operativa (combustible 25 % = reserva intacta, agua 50 %, residuos 100 %)", 0.25, 1.0),
         ("Llegada (consumibles 10 %, residuos 100 %)", 0.10, 1.0)]

def evaluar(D, TK, verbose=True):
    res = []
    for nm, fc, fr in CONDS:
        cd = condicion(D, TK, nm, fc, fr)
        T, th = equilibrio(cd["W"], cd["LCG"]); h = V14.hid(T, th); h0 = V14.hid(T, 0.0)
        gm = h["KMt"] - cd["KG"]; gmc = gm - cd["FSM"] / cd["W"]
        cd.update(T=T, th=th, Tpp=T + (Lw / 2) * np.tan(np.radians(th)), Tpr=T - (Lw / 2) * np.tan(np.radians(th)), LCB0=h0["LCB"], dif=cd["LCG"] - h0["LCB"],
                  trim_cm=cd["W"] * (cd["LCG"] - h0["LCB"]) / h0["MTC"], KMt=h["KMt"], GM=gm, GMc=gmc, MTC=h0["MTC"])
        res.append(cd)
        if verbose:
            print(f"{nm[:46]:46s} W {cd['W']:7.3f} LCG {cd['LCG']:6.3f} ({cd['LCG']/Lw:.4f} Lw) KG {cd['KG']:.3f} LCB {cd['LCB0']:.3f} dif {cd['dif']:+.3f} m = {100*cd['dif']/Lw:+.2f} % Lw  asiento {cd['trim_cm']:+.1f} cm (+proa)  T {T:.3f}  GM {gmc:.2f}")
    return res

if __name__ == "__main__":
    D, TK, S = cargar()
    L = []
    def P(*a):
        s = " ".join(str(x) for x in a); print(s); L.append(s)
    h = V14.hid(0.98, 0.0)
    h["LCB_Lw"] = h["LCB"] / Lw; h["Delta"] = h["V"] * RHO
    P(f"Casco CON tunel (A3-192, v14): casco_params.json + vacio del tunel; LCB(T 0,98) = {h['LCB']:.3f} m = {h['LCB_Lw']:.4f} Lw; Delta {h['Delta']:.3f} t; KMt {h['KMt']:.3f} m; MTC {h['MTC']:.3f} t m/cm")
    P(f"Tanques de A4 (layout_A4.construir_A3) sobre zonas de {os.path.relpath(LA.RUTA_A3, HERE)}")
    cp = D["centros_propuestos_t"]; ros = [(k, cp[k]['peso_t'], cp[k]['x'], cp[k]['z']) for k in ROSCA_KEYS]
    Wr = sum(r[1] for r in ros); P(f"Rosca (sin vidrio 12+12: +0,30 t en x 12,9 z 4,4, sumado en las condiciones) {Wr:.3f} t: LCG {sum(r[1]*r[2] for r in ros)/Wr:.3f} m ({sum(r[1]*r[2] for r in ros)/Wr/Lw:.4f} Lw), KG {sum(r[1]*r[3] for r in ros)/Wr:.3f} m")
    res = evaluar(D, TK)
    with open(os.path.join(OUT, "condiciones_carga_c04_A3.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["condicion", "Delta_t", "LCG_m", "LCG_sobre_Lw", "KG_m", "T_m", "asiento_cm_(+proa)", "Tpp_m", "Tpr_m", "LCB_m", "LCG-LCB_m", "LCG-LCB_%Lw", "KMt_m", "GM_solido_m", "GM_corr_SL_m"])
        for r in res: w.writerow([r["nombre"], f"{r['W']:.3f}", f"{r['LCG']:.3f}", f"{r['LCG']/Lw:.4f}", f"{r['KG']:.3f}", f"{r['T']:.3f}", f"{r['trim_cm']:.1f}", f"{r['Tpp']:.3f}", f"{r['Tpr']:.3f}", f"{r['LCB0']:.3f}", f"{r['dif']:.3f}", f"{100*r['dif']/Lw:.2f}", f"{r['KMt']:.3f}", f"{r['GM']:.3f}", f"{r['GMc']:.3f}"])
    with open(os.path.join(OUT, "tanques_c04_A3.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["tanque", "fluido", "x1", "x2", "y1", "y2", "z1", "z2_tope", "V_geom_L", "V_neto98_L", "V_util_L", "masa98_t", "LCG_m", "TCG_m", "VCG_m"])
        for n, t in TK.items():
            cd = t.condicion(1.0)
            w.writerow([n, t.fluido, t.x1, t.x2, t.y1, t.y2, t.z1, round(t.zmax, 3), round(t.V_geom * 1000, 1), round(t.V_neto * 1000, 1), round(t.V_util * 1000, 1), round(cd["masa"], 3), round(cd["LCG"], 3), round(cd["TCG"], 3), round(cd["VCG"], 3)])
    json.dump([{k: v for k, v in r.items() if k != "items"} for r in res], open(os.path.join(OUT, "cierre_trim_c04.json"), "w"), indent=1, default=float)
    open(os.path.join(OUT, "cierre_trim_c04.txt"), "w").write("\n".join(L) + "\n")
