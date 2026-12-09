"""[v14] Tanques y espacios tomados de calculos/agente3/c04_cierre_trim.cargar() (arreglo_general.json v14 + modulo de tanques de A4, 4 315 L, x 2,5-5,15 m);
escribe SOLO en entregables/C0/modelo/tanques (DXF 3D, tanques_maxsurf.csv, resumen, tablas de sondaje, espacios, pesos y condiciones de carga v14: casillaje 1,4 t, p_c 1,3, motor D16 MH + ZF 2050 A, tunel, fondeo movil a x 18,2, seguridad a x 16,0).
R-01 (parte A4): DXF 3D de tanques y espacios + CSV de definicion para Maxsurf Stability.  Agente 4.
Ejes (iguales a casco_3d.dxf de A3): x desde el espejo (Ppp=0) + a proa (Ppr=19,5), y + estribor, z desde linea base; unidades m.
Cada tanque/espacio = solido cerrado: secciones transversales (poligono casco ∩ caja, `Espacio._poly_caja`) como POLYLINE 3D cerradas
+ 3DFACE (tapas de extremos triangulados en abanico y tiras laterales).  Capa por tanque: TQ_<nombre>; espacios: ESP_<Ex>.
Ejecutar: python3 tanques_dxf_maxsurf.py   -> salida/tanques_espacios_3d.dxf, salida/tanques_maxsurf.csv"""
import os, sys, json, csv, shutil
sys.dont_write_bytecode = True
import numpy as np, ezdxf
H = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(H, "..", "..", ".."))
A3 = os.path.join(RAIZ, "calculos", "agente3"); A4 = os.path.join(RAIZ, "calculos", "agente4", "tanques")
for p in (A3, A4, os.path.join(RAIZ, "calculos", "agente4")): sys.path.insert(0, p)
import tanques as TQ
import c04_cierre_trim as T3
D3, TK, S3 = T3.cargar()
J = dict(tanques=[t.dict_def() for t in TK.values()], espacios=[s.dict_def() for s in S3])
OUT = os.path.join(H, "..", "modelo", "tanques"); os.makedirs(OUT, exist_ok=True)
PERM_ESP = {"E1": 0.95, "E2": 0.85, "E3": 0.85, "E4": 0.95, "E5": 0.60, "E6": 0.95}      # [EST] A4-14 / A4-15
PERM_VACIO = 0.95                                                                       # tanque vacio, inundacion [EST]
NSEC = 9
doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.M; msp = doc.modelspace()
doc.header["$INSUNITS"] = 6
col = {}; ci = [1]
def capa(n, color):
    if n not in doc.layers: doc.layers.add(n, color=color)
def solido(E, layer, color, nsec=NSEC):
    capa(layer, color)
    xs = np.linspace(E.x1, E.x2, nsec)
    P = [E._poly_caja(x) for x in xs]; P = [np.asarray(p) for p in P]
    # remuestrear a un mismo numero de vertices (por longitud de arco) para tender las tiras
    def remu(p, m=24):
        q = np.vstack([p, p[:1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        t = np.linspace(0, d[-1], m, endpoint=False)
        return np.c_[np.interp(t, d, q[:, 0]), np.interp(t, d, q[:, 1])]
    S = [remu(p) for p in P]
    xyz = lambda x, yz: (float(x), float(yz[0]), float(yz[1]))
    for x, s in zip(xs, S):
        msp.add_polyline3d([xyz(x, v) for v in s], close=True, dxfattribs={"layer": layer})
    for i in range(len(xs) - 1):
        for k in range(len(S[i])):
            a, b = S[i][k], S[i][(k + 1) % len(S[i])]; c, d = S[i + 1][(k + 1) % len(S[i])], S[i + 1][k]
            msp.add_3dface([xyz(xs[i], a), xyz(xs[i], b), xyz(xs[i + 1], c), xyz(xs[i + 1], d)], dxfattribs={"layer": layer})
    for x, s in ((xs[0], S[0]), (xs[-1], S[-1])):
        cen = s.mean(axis=0)
        for k in range(len(s)):
            a, b = s[k], s[(k + 1) % len(s)]
            msp.add_3dface([xyz(x, cen), xyz(x, a), xyz(x, b), xyz(x, b)], dxfattribs={"layer": layer})
    return S
rows = []; colors = {"gasoil": 30, "agua dulce": 5, "aguas": 8}
for d in J["tanques"]:
    E = TQ.desde_dict(d); lay = "TQ_" + d["nombre"]
    cc = 30 if "gasoil" in d["fluido"] else 5 if "agua dulce" in d["fluido"] else 6 if "aceite" in d["fluido"] else 8
    solido(E, lay, cc)
    cen = ((E.x1 + E.x2) / 2, (E.y1 + E.y2) / 2, (E.z1 + E.zmax) / 2)
    msp.add_text(f"{d['nombre']} {d['fluido']} SG {d['rho']}", dxfattribs={"layer": lay, "height": 0.12, "insert": (cen[0], cen[1], E.zmax + 0.05)})
    pr = E.condicion(1.0) if hasattr(E, "condicion") else {}
    rows.append(dict(nombre=d["nombre"], tipo="tanque", fluido=d["fluido"], densidad_t_m3=d["rho"],
        x_popa_m=d["x1"], x_proa_m=d["x2"], y_babor_m=d["y1"], y_estribor_m=d["y2"], z_fondo_m=d["z1"], z_tope_m=round(d["z2"], 4),
        recortado_por_casco="si (fondo/costado = forro del casco; espejo)", V_geom_m3=round(E.V_geom / 1000 if E.V_geom > 100 else E.V_geom, 4),
        permeabilidad_tanque_Maxsurf=d["f_estr"], llenado_max=d["llenado_max"], perm_inundacion_vacio=PERM_VACIO, perm_inundacion_lleno=0.0,
        capa_dxf=lay, material=d["material"], nota=d.get("nota", "")))
for d in J["espacios"]:
    E = TQ.desde_dict(d); k = d["nombre"].split("_")[0]; lay = "ESP_" + k
    solido(E, lay, 3, nsec=7)
    rows.append(dict(nombre=d["nombre"], tipo="espacio", fluido="aire/equipos", densidad_t_m3=0, x_popa_m=d["x1"], x_proa_m=d["x2"],
        y_babor_m=d["y1"], y_estribor_m=d["y2"], z_fondo_m=d["z1"], z_tope_m=d["z2"], recortado_por_casco="si (forro, cubierta z<=3,5 m)",
        V_geom_m3=round(E.V_geom, 4), permeabilidad_tanque_Maxsurf=PERM_ESP[k], llenado_max="", perm_inundacion_vacio=PERM_ESP[k],
        perm_inundacion_lleno="", capa_dxf=lay, material="", nota="espacio estanco entre mamparos; permeabilidad [EST]"))
capa("REF_EJES", 7)
for (a, b) in (((0, 0, 0), (19.5, 0, 0)), ((0, -3, 0), (0, 3, 0)), ((19.5, -3, 0), (19.5, 3, 0)), ((0, 0, 0), (0, 0, 3.5))):
    msp.add_line(a, b, dxfattribs={"layer": "REF_EJES"})
msp.add_text("Ppp x=0", dxfattribs={"layer": "REF_EJES", "height": 0.2, "insert": (0, -3.2, 0)})
msp.add_text("Ppr x=19.5", dxfattribs={"layer": "REF_EJES", "height": 0.2, "insert": (19.5, -3.2, 0)})
doc.saveas(os.path.join(OUT, "tanques_espacios_3d.dxf"))
with open(os.path.join(OUT, "tanques_maxsurf.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# verificacion
d2 = ezdxf.readfile(os.path.join(OUT, "tanques_espacios_3d.dxf"))
from collections import Counter
cnt = Counter((e.dxf.layer, e.dxftype()) for e in d2.modelspace())
print("capas:", sorted({l for l, _ in cnt}))
print("entidades:", sum(cnt.values()), "3DFACE:", sum(v for (l, t), v in cnt.items() if t == "3DFACE"), "POLYLINE:", sum(v for (l, t), v in cnt.items() if t == "POLYLINE"))
for r in rows: print(f"{r['nombre']:34s} V_geom {r['V_geom_m3']} perm {r['permeabilidad_tanque_Maxsurf']}")

# ---- tablas de sondaje, resumen, espacios, pesos/centros y condiciones de carga (v14)
for t in TK.values():
    tb = t.tabla(21)
    with open(os.path.join(OUT, f"tabla_{t.nombre}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(tb[0].keys())); w.writeheader()
        for r in tb: w.writerow({k: f"{v:.5f}" for k, v in r.items()})
fil = []
for t in TK.values():
    c98 = t.condicion(1.0); pr = t.props(t.nivel_para_volumen(t.V_geom * 0.5))
    fil.append(dict(tanque=t.nombre, fluido=t.fluido, rho=t.rho, x1=t.x1, x2=t.x2, y1=t.y1, y2=t.y2, z1=t.z1, z2=t.zmax, V_geom_L=t.V_geom * 1000, V_neto98_L=t.V_neto * 1000,
                    V_util_L=t.V_util * 1000, masa98_t=c98["masa"], LCG_m=c98["LCG"], TCG_m=c98["TCG"], VCG_m=c98["VCG"], I_T_50pct_m4=pr["I_T"], material=t.material))
with open(os.path.join(OUT, "resumen_tanques.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(fil[0].keys())); w.writeheader()
    for r in fil: w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
esp = []
for s_ in S3:
    p = s_.props(s_.zmax + 1); esp.append(dict(espacio=s_.nombre, x1=s_.x1, x2=s_.x2, V_m3=p["V"], LCG_m=p["LCG"], VCG_m=p["VCG"], nota=s_.nota))
with open(os.path.join(OUT, "espacios_A4.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(esp[0].keys())); w.writeheader()
    for r in esp: w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
with open(os.path.join(OUT, "tabla_pesos_centros_c04.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["condicion", "item", "peso_t", "LCG_m", "TCG_m", "VCG_m"])
    for nm, fc, fr in (("Plena carga (consumibles y residuos 100 %)", 1.0, 1.0), ("Salida (residuos 0 %)", 1.0, 0.0), ("Llegada (10 % consumibles)", 0.10, 1.0)):
        r = T3.condicion(D3, TK, nm, fc, fr)
        for it in r["items"]: w.writerow([nm, it[0], f"{it[1]:.3f}", f"{it[2]:.3f}", f"{it[3]:.3f}", f"{it[4]:.3f}"])
        w.writerow([nm, "TOTAL (Delta)", f"{r['W']:.3f}", f"{r['LCG']:.3f}", f"{r['TCG']:.3f}", f"{r['KG']:.3f}"])
# condiciones de carga vigentes: escenario V14C (A4-179/181) de calculos/agente4/cierre_v14/salida/condiciones_v14.csv
with open(os.path.join(RAIZ, "calculos", "agente4", "cierre_v14", "salida", "condiciones_v14.csv"), encoding="utf-8") as fi, open(os.path.join(OUT, "condiciones_carga_c04.csv"), "w", newline="", encoding="utf-8") as fo:
    rd = csv.reader(fi); hd = next(rd); w = csv.writer(fo); w.writerow(hd[1:])
    for r in rd:
        if r[0] == "V14C": w.writerow(r[1:])
print("v14: tablas, resumen, espacios, pesos y condiciones escritos en", OUT)
