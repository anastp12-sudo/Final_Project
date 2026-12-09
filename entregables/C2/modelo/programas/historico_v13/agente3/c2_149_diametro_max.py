"""A3-149 (C2.3.1 / R3): diametro maximo de helice alojable, sin tunel, 2 lineas de ejes inclinados (reductor angular).
Reproducir: python3 c2_149_diametro_max.py  -> salida_c2/diametro_max_149.txt / .json / .csv
Ejes: x desde el espejo (+proa), y + estribor, z desde la linea base (quilla). SI.  Casco: casco.py (A3).  Calados: C1 (A4, condiciones_motor.json).
Metodo: (1) huelgo punta-casco 3D = distancia minima del circulo de la helice (disco normal al eje) a la superficie del casco (malla 0,01 m);
validado contra A3-59 (hub z 0,152, D 0,90 -> 0,181 m = 0,201 D). (2) Para cada D se baja/sube el hub hasta huelgo = k D (k = 0,15 minimo, 0,20 recomendado: Gerr F19).
(3) cobertura = flotacion local en x_hub (Tm + (Lw/2 - x) tan(asiento)) - punta superior (vertical). (4) eps (3D) y psi = acos(cos(eps_xz + tau) cos(plan)), tau 3,89 gr (A4-95).
Sin regresiones (R2 n/a): geometria + aritmetica."""
import os, sys, json, math, numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x))
LW = 19.5; TAU = 3.89                       # grados (A4-95: trimado dinamico a 21 kn)
XH, YH = 1.30, 1.75                         # centro de helice C0 v13 (x, |y|)
XF, YF = 6.5, 1.10                          # brida del reductor (x, |y|), A3-59
ZF = 0.152 + (XF - XH) * math.tan(math.radians(7.85))   # z de la brida que da eps_xz 7,85 con hub 0,152 (A3-89: Z_CIG 1,249 - descenso 0,38 = 0,869)
LIM_TNAV = 1.40                             # calado navegacional maximo (A3-48: < 1,4 m, BWB)
# ------------------------------------------------------------------ malla del casco (fondo en V + costado) en la zona de popa
def malla(x0=-0.15, x1=4.2, dx=0.02, dy=0.02):
    P = []
    for x in np.arange(x0, x1 + 1e-9, dx):
        k, ch, hh = zk(x), zc(x), hc(x)
        for y in np.arange(0, hh + 1e-9, dy): P.append((x, y, k + (ch - k) * y / hh))          # fondo (recta quilla-pantoque)
        sec = c.seccion(x); (h1, z1) = sec[1]; (h2, z2) = sec[2]
        for z in np.arange(z1, z2, dy): P.append((x, h1 + (h2 - h1) * (z - z1) / (z2 - z1), z))  # costado
    return np.array(P)
M = malla(); TREE = cKDTree(M)
def zfondo(x, y): return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
def geom_eje(D, zhub, xh=XH, yh=YH, xf=XF, yf=YF, zf=ZF):
    d = np.array([xf - xh, yf - yh, zf - zhub]); L3 = np.linalg.norm(d); u = d / L3
    eps3 = math.degrees(math.asin(u[2])); epsxz = math.degrees(math.atan2(zf - zhub, xf - xh)); plan = math.degrees(math.atan2(abs(yf - yh), xf - xh))
    psi = math.degrees(math.acos(math.cos(math.radians(epsxz + TAU)) * math.cos(math.radians(plan))))
    return u, eps3, epsxz, plan, psi
def disco(D, zhub, xh=XH, yh=YH, n=180, **kw):
    u, *_ = geom_eje(D, zhub, xh, yh, **kw)
    e1 = np.cross(u, [0, 1, 0]); e1 /= np.linalg.norm(e1); e1 = e1 if e1[2] > 0 else -e1       # radio "hacia arriba" del disco
    e2 = np.cross(u, e1)
    ph = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.array([[xh, yh, zhub] + (D / 2) * (math.cos(p) * e1 + math.sin(p) * e2) for p in ph])
def huelgo3d(D, zhub, **kw):
    dd, _ = TREE.query(disco(D, zhub, **kw)); return float(dd.min())
def top_z(D, zhub, **kw): return float(disco(D, zhub, **kw)[:, 2].max())
from functools import lru_cache
@lru_cache(maxsize=None)
def _hub_cached(D, k, yh):
    return _hub_para_huelgo(D, k, yh=yh)
def hub_para_huelgo(D, k, **kw):
    return _hub_cached(round(float(D), 4), k, kw.get('yh', YH))
def _hub_para_huelgo(D, k, **kw):
    lo, hi = -0.6, 1.2                                       # huelgo crece al bajar el hub
    for _ in range(50):
        m = 0.5 * (lo + hi)
        if huelgo3d(D, m, **kw) >= k * D: lo = m
        else: hi = m
    return lo
# ------------------------------------------------------------------ calados de C1 (A4): Tm a Lw/2 y asiento (+ por popa)
cond = json.load(open(os.path.join(HERE, "..", "agente4", "c1_motor", "salida", "condiciones_motor.json")))
def zwl(cd, x=XH): return cd["Tm"] + (LW / 2 - x) * math.tan(math.radians(cd["thm"]))   # thm = asiento con el casco del motor (A4)
CON = {k: cond[k] for k in ("L0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "E3-C5", "E3-C1")}
zw = {k: zwl(v) for k, v in CON.items()}
peor = min(zw, key=zw.get); zw_min = zw[peor]
L = []
def P(s=""): print(s); L.append(s)
P("A3-149 | diametro maximo de helice alojable (C2.3.1). Hub x %.2f |y| %.2f; brida x %.2f |y| %.2f z %.3f; tau %.2f gr; Lw %.1f" % (XH, YH, XF, YF, ZF, TAU, LW))
# validacion contra A3-59
h0 = huelgo3d(0.90, 0.152); u0, e3, exz, pl, ps = geom_eje(0.90, 0.152)
P("Validacion A3-59/A4-95: hub z 0,152, D 0,90 -> huelgo 3D %.3f m = %.3f D (A3-59: 0,181 m = 0,201 D); eps 3D %.2f / x-z %.2f gr (7,79/7,85); plan %.2f (7,13); psi %.2f (13,83 con tau 4,10; 13,66 con 3,89 gr de A4-95)" % (h0, h0 / 0.9, e3, exz, pl, ps))
P("Fondo del casco en el hub: z = %.3f m (A4: 0,801); quilla en x_hub %.3f; flotacion local en x_hub por condicion (Tm + (Lw/2 - x) tan asiento):" % (zfondo(XH, YH), zk(XH)))
P("  " + "; ".join("%s %.3f" % (k, v) for k, v in zw.items()))
P("  PEOR CASO de inmersion: %s, flotacion local %.3f m (condiciones L0 y C1-C8 mas variantes E de C1; mejor %s %.3f)" % (peor, zw_min, max(zw, key=zw.get), max(zw.values())))
# ------------------------------------------------------------------ barrido de D
rows = []
for k in (0.15, 0.20):
    for D in np.arange(0.60, 1.151, 0.05):
        zh_ = hub_para_huelgo(D, k); u, e3, exz, pl, ps = geom_eje(D, zh_); top = top_z(D, zh_)
        cob_peor = zw_min - top; cob_c1 = zw["C1"] - top
        rows.append(dict(k=k, D=round(D, 3), zhub=zh_, tip_top=top, tip_bot=zh_ - D / 2, eps3=e3, epsxz=exz, psi=ps,
                         cob_c1=cob_c1, cobD_c1=cob_c1 / D, cob_peor=cob_peor, cobD_peor=cob_peor / D,
                         Tnav_c1=zw["C1"] - (zh_ - D / 2), Tnav_max=max(zw.values()) - (zh_ - D / 2), sep_tip=2 * YH - D, sepD=(2 * YH - D) / D))
for k in (0.15, 0.20):
    P("\nHub bajado/subido hasta huelgo punta-casco 3D = %.2f D (hub x %.2f |y| %.2f fijos; brida fija):" % (k, XH, YH))
    P("   D     hub z   tipSup   eps3  psi   | cob C1  /D    | cob peor /D    | Tnav C1 (max cond) | sep punta-punta /D")
    for r in rows:
        if r["k"] == k:
            P("%5.2f %7.3f %7.3f %6.2f %5.2f | %6.3f %5.2f | %6.3f %5.2f | %6.3f (%6.3f)    | %5.2f %4.2f" % (r["D"], r["zhub"], r["tip_top"], r["eps3"], r["psi"], r["cob_c1"], r["cobD_c1"], r["cob_peor"], r["cobD_peor"], r["Tnav_c1"], r["Tnav_max"], r["sep_tip"], r["sepD"]))
# D maximo por criterio: busqueda en D (paso 5 mm) con el hub libre en z. Para cada D: hub_hi = mas alto permitido por (huelgo >= k D) y (cobertura >= c D en la condicion indicada);
# hub_lo = mas bajo permitido por Tnav(C1) <= limite y eps3 <= 10 gr. Factible si hub_lo <= hub_hi. Se informa el D mayor factible, su hub z, eps, psi, cobertura.
EPS_MAX = 10.0
@lru_cache(maxsize=None)
def _hub_eps(D):
    lo, hi = -1.0, 1.0
    for _ in range(40):
        m = 0.5 * (lo + hi)
        if geom_eje(D, m)[1] <= EPS_MAX: hi = m
        else: lo = m
    return hi
def factible(D, k, c, cond_cob, Tlim):
    hub_hi = min(hub_para_huelgo(D, k), zw[cond_cob] - c * D - D / 2)
    hub_lo = zw["C1"] - Tlim + D / 2
    # eps3 <= EPS_MAX -> hub >= valor (bisecc.)
    hub_lo = max(hub_lo, _hub_eps(round(float(D), 4)))
    return hub_lo <= hub_hi + 1e-9, hub_hi, hub_lo
def Dmax(k, c, cond_cob, Tlim):
    best = None
    for D in np.arange(0.50, 1.30, 0.01):
        ok, hh, hl = factible(D, k, c, cond_cob, Tlim)
        if ok: best = (round(D, 3), hh, hl)
    return best
P("\nD maximo alojable (hub libre en z; huelgo punta-casco 3D >= k D; Tnav(C1) <= Tlim; eps3 <= 10 gr). cob = flotacion local - punta superior en la condicion indicada:")
P("  k     cob (condicion)           Tlim   | D max   hub z    eps3  psi  | cob/D en C1  en C7(peor)  Tnav C1")
res = {}
for k in (0.20,):
    for cv, cc in ((0.50, "C1"), (0.42, "C1"), (0.30, "C7"), (0.50, "C7")):
        for Tlim in (1.30, 1.40, 1.50):
            r = Dmax(k, cv, cc, Tlim)
            if r is None: P("  %.2f  %.2f D (%s)  %.2f | no factible en 0,50-1,30 m" % (k, cv, cc, Tlim)); res["k%.2f|c%.2f%s|T%.2f" % (k, cv, cc, Tlim)] = None; continue
            D, hh, hl = r; u, e3, exz, pl, ps = geom_eje(D, hh); top = top_z(D, hh)
            P("  %.2f  %.2f D (%-3s)             %.2f   | %.3f   %6.3f  %5.2f %5.2f | %.2f        %.2f        %.3f" % (k, cv, cc, Tlim, D, hh, e3, ps, (zw["C1"] - top) / D, (zw["C7"] - top) / D, zw["C1"] - (hh - D / 2)))
            res["k%.2f|c%.2f%s|T%.2f" % (k, cv, cc, Tlim)] = dict(D=D, hub=hh, eps3=e3, psi=ps)
Dsep = 2 * YH / 1.5; P("Entre helices (punta a punta >= 0,5 D, Gerr F19): 2 yh - D >= 0,5 D -> D <= %.2f m (no gobierna)" % Dsep)
# ------------------------------------------------------------------ estado adoptado (C0 v13): D 0,90, hub z 0,152
D0, Z0 = 0.90, 0.152
top0 = top_z(D0, Z0)
P("\nESTADO C0 v13 (D %.2f, hub z %.3f): punta sup. z %.3f, punta inf. z %.3f; cobertura vertical por condicion (m | /D):" % (D0, Z0, top0, Z0 - D0 / 2))
cob = {k: (v - top0, (v - top0) / D0) for k, v in zw.items()}
P("  " + "; ".join("%s %.3f|%.2f" % (k, a, b) for k, (a, b) in cob.items()))
P("  Tnav (flotacion - punta inferior) C1 %.3f, max %.3f m (limite 1,40)" % (zw["C1"] - (Z0 - D0 / 2), max(zw.values()) - (Z0 - D0 / 2)))
# alternativas: cambiar y del hub (1,60-1,90) y bajar el hub
P("\nSensibilidad al |y| del hub (D 0,90, huelgo 0,20 D recomendado): hub z, cobertura peor/C1, eps3, psi")
alt = []
for yh in (1.55, 1.65, 1.75, 1.85, 1.95):
    zh_ = hub_para_huelgo(0.90, 0.20, yh=yh); u, e3, exz, pl, ps = geom_eje(0.90, zh_, yh=yh); top = top_z(0.90, zh_, yh=yh)
    alt.append(dict(yh=yh, zhub=zh_, eps3=e3, psi=ps, cob_c1=zw["C1"] - top, cob_peor=zw_min - top)); P("  yh %.2f: hub z %.3f; cob C1 %.3f (%.2f D), peor %.3f (%.2f D); eps %.2f psi %.2f" % (yh, zh_, zw["C1"] - top, (zw["C1"] - top) / .9, zw_min - top, (zw_min - top) / .9, e3, ps))
# cobertura dinamica (orden de magnitud [EST]): a 21 kn el casco planea y el nivel de agua en la helice ~ la superficie del fondo (cola de gallo aparte)
cob_din = zfondo(XH, YH) - top0
P("\nCobertura DINAMICA (orden de magnitud, [EST], A4 verifica en C2.3.2): con el fondo mojado, el nivel de agua en la helice ~ el fondo -> cobertura ~ distancia vertical fondo - punta sup. = %.3f m = %.2f D; hub z 0,152 (en reposo el agua esta 0,86-0,98 m)" % (cob_din, cob_din / D0))
P("Regresiones usadas: ninguna (R2 n/a).")
json.dump(dict(rows=rows, zw=zw, peor=peor, zw_min=zw_min, Dmax=res, validacion=dict(huelgo=h0, eps3=e3), cob_estado=cob, alt=alt, cob_din=cob_din), open(os.path.join(OUT, "diametro_max_149.json"), "w"), indent=1)
open(os.path.join(OUT, "diametro_max_149.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
import csv
with open(os.path.join(OUT, "diametro_max_149.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow({a: (round(b, 4) if isinstance(b, float) else b) for a, b in r.items()}) for r in rows]
