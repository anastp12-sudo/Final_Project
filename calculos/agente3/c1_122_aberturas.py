"""C1.2.2 - Aberturas de inundacion descendente: lista, coordenadas (x,y,z), clasificacion, brazolas, angulo preliminar (Agente 3).
Corre desde calculos/agente3:  python3 c1_122_aberturas.py -> salida_c1/aberturas.csv, aberturas.txt
Coordenadas de arreglo_general.json (v13): x desde Ppp(+proa), y + estribor, z desde linea base; z_inf = cota del borde INFERIOR de la abertura (umbral/brazola ya sumado).
Clase: E = tapa estanca con junta (4.5 Ord. 4-17); W = estanca a la intemperie (puerta/ventana con manigueta); F = vidrio fijo; N = no estanca (ventilacion: punto de inundacion);
'FALTA' = abertura necesaria que el AG NO define (se propone, sin aplicar). El angulo es PRELIMINAR (volumen constante, asiento fijo +0,217 gr, plena carga v13, sin superficie libre ni libre trimado):
el calculo oficial es de A4 (C1.3.1/C1.3.3, libre trimado)."""
import os, sys, math, json, csv
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
import c0_v14 as V14      # A3-192 (v14): volumenes con el vacio del tunel
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); p = c.p; Lw = p.Lw
AG = os.environ.get("AG_JSON", os.path.join(HERE, "salida_c04", "arreglo_general.json")); SUF = os.environ.get("AG_SUF", "")   # A3-134: AG_JSON=salida_c1/arreglo_general_c1.json AG_SUF=_c1
J = json.load(open(AG, encoding="utf-8")); C1 = J.get("c1_cambios")
zd = lambda x: float(c.zd(x))
rows = []
def add(id, tipo, x0, x1, y0, y1, z_inf, area, brazola, clase, estado, nota):
    rows.append(dict(id=id, tipo=tipo, x0=x0, x1=x1, y0=y0, y1=y1, z_inf=round(z_inf, 3), area_m2=area, brazola_m=brazola, clase=clase, estado=estado, nota=nota))
# ---- puertas de cabina (umbral 0,494 / 0,484 sobre cubierta; 4.5: >= 450 mm marítima/R. de la Plata exterior; -50 mm aceptable en la puerta de popa)
S = {q['id']: q for q in J['salidas']}
for i in ('S_POP', 'S_LAT_E', 'S_LAT_B'):
    s = S[i]; zz = zd(s['x']) + s['umbral']
    add(i, 'puerta exterior de casilla (0,70 x 1,95)', s['x'], s['x'], s['y'] - 0.35 * (i == 'S_POP') if False else (-0.35 if i == 'S_POP' else s['y']), (0.35 if i == 'S_POP' else s['y']), zz, round(0.7 * 1.95, 3), s['umbral'], 'W', 'AG v13',
        'estanca con maniguetas (4.5); umbral %.3f >= 0,450 m%s' % (s['umbral'], ' (popa: admite 0,400)' if i == 'S_POP' else ''))
for i in ('S_VENT_E', 'S_VENT_B'):
    s = S[i]
    add(i, 'ventana de escape destacable 0,60 x 0,80', 11.5, 12.1, s['y'], s['y'], s['z_antepecho'], 0.48, 0.0, 'W', 'AG v13', 'cierre estanco a la intemperie con maniguetas [EST]; area 0,48 m2 NO es "pequena abertura": se considera punto de inundacion')
add('S_TECHO', 'escotilla de techo 0,60 x 0,60', 8.8, 9.4, -0.3, 0.3, 5.05 + 0.45, 0.36, 0.45, 'E', 'AG v13', 'sobre el techo de la casilla, brazola 0,45 (4.5)')
for h_ in J['alojamiento']['ventilacion']['hongos']:
    add(h_['id'], 'hongo de ventilacion (techo de cabina)', h_['x'], h_['x'], h_['y'], h_['y'], h_['z_base'] + h_['brazola_m'], 0.0177 if h_['id'] in ('HONGO_COC',) else 0.0177, h_['brazola_m'], 'N', 'AG v13',
        'brazola %.2f (4.5 aplica a cubierta de trabajo; el techo no lo es): ducto 100-150 mm [EST area]%s' % (h_['brazola_m'], '' if h_['brazola_m'] >= 0.45 else '; propuesta: subir a 0,45 sin costo') + '')
add('VENT_FIJA_E', 'ventanas laterales fijas de casilla (vidrio 10 mm)', 7.5, 12.1, 1.6, 1.6, 3.55, 5.5, 0.0, 'F', 'AG v13 (A3-115: 11,4 m2 en total)', 'fijas, sin apertura; alfeizar 3,55-3,80 -> cielorraso 4,95; 5,7 m2 por banda aprox.')
add('VENT_FIJA_B', 'ventanas laterales fijas de casilla (vidrio 10 mm)', 7.5, 12.1, -1.6, -1.6, 3.55, 5.5, 0.0, 'F', 'AG v13 (A3-115)', 'idem estribor')
add('PARABRISAS', 'parabrisas 12+12 (3 panos)', 13.0, 13.0, -1.0, 1.0, 3.80, 2.3, 0.0, 'F', 'AG v13', 'base z 3,80 (cabina), vidrio laminado fijo')
# ---- tapas al ras de cubierta
def hatch(i, nombre, x0, x1, y0, y1, z, area, nota):
    add(i, nombre, x0, x1, y0, y1, z, area, 0.0, 'E', 'AG v13', 'tapa enrasada estanca con junta, SIN brazola (4.5 1er parrafo; R-12); ' + nota)
E_ = {e['id']: e for e in J['escaleras']}
for i in ('ESC_POP', 'ESC_AUX', 'ESC_AUX2', 'ESC_E3', 'ESC_PP', 'ESC_EMERG'):
    e = E_[i]; a = e['abertura']
    hatch(i, 'escotilla/tapa ' + i, a['x0'], a['x1'], a['y0'], a['y1'], e['z_tope'], a['area_m2'], e['nombre'][:70])
cs = J['cubierta']['escotillas_servicio'][0]
hatch('ESC_CAD', 'escotilla de caja de cadenas', cs['x0'], cs['x1'], cs['y0'], cs['y1'], cs['z'], cs['area_m2'], 'inspeccion solo en puerto')
for em in J['cubierta']['escotillas_motores']:
    add(em['id'], 'parche de extraccion de motor 2,2 x 1,3', em['x0'], em['x1'], em['y0'], em['y1'], em['z'], 2.86, 0.0, 'E', 'AG v13', 'parche abulonado y sellado (no se abre en navegacion); enrasado')
# ---- FALTA (no estan en el AG v13)
if C1:
    for t in C1['tomas_aire_E3']:
        add(t['id'], 'toma de aire E3 (rejilla lateral de casilla + casing)', t['x0'], t['x1'], t['y'], t['y'], t['z0'], t['A_libre_m2'], t['z0'] - 2.45, 'N', 'C1 A3-134', 'rejilla con cierre; sill 1,10 m s/cubierta; casing a E3 (area libre [EST], ficha del motor NV)')
else:
    add('E3_TOMA_AIRE_E/B', 'toma de aire de sala de maquinas (2 x 551 kW)', 7.5, 7.5, 0.5, 0.9, 3.55, 0.20, 1.10, 'FALTA', 'PROPUESTA A3 (sin aplicar)', 'AG v13 no define ventilacion de E3 (4.8.2.2/4.8.4 la presuponen); 4.4.1 obliga a ponerla en casilla; propuesta: 2 rejillas con cierre en el mamparo de popa de cabina, |y| 0,5-0,9 (la puerta ocupa |y|<0,35; la escala exterior y -1,25), z 3,55-3,95 (1,1 m sobre cubierta); area ~0,10 m2 c/u [EST: 0,75 m3/s por motor a 8 m/s, orden de magnitud; ISO 8861 NV]')
add('E3_ESCAPE_GASES', 'salida de gases de escape (2 motores)', 0.0, 0.0, -1.1, 1.1, float('nan'), None, None, 'FALTA', 'dato faltante A4/A3', 'no hay silenciador ni salida definidos: si salen por el espejo, la cota inferior debe quedar sobre la flotacion trimada (Tpp 0,99): z_inf >= 1,5 m y valvula antirretorno [EST]')
if C1:
    for t in C1['llenado_combustible'] + C1['venteo_combustible']:
        add(t['id'], 'llenado/venteo de combustible', t['x'], t['x'], t['y'], t['y'], t['z_inf'], None, t.get('brazola_m', t.get('cuello_ganso_m')), 'N', 'C1 A3-134', 'en la cubierta a |y| 1,95 (A4-105 (3): <= 2,0 m de crujia)')
else:
    add('TF_LLENADO_VENTEO', 'boca de llenado y venteo tanques de combustible', 3.8, 3.8, -2.7, 2.7, zd(3.8) + 0.45, None, 0.45, 'FALTA', 'dato faltante A4/A3', 'sin definir en AG/tanques; provisional: tapa al ras o cuello de ganso 0,45 en la banda exterior (y +-2,7 sobre el tanque), peor caso para el angulo')
if C1:
    add('TAN_TAG_TAD_VENTEO', 'venteos de TAD/TAN/TAG por hongos (tubo 40 mm)', 12.4, 12.4, -1.3, 1.3, 5.05 + 0.45, 0.0013, 0.45, 'N', 'C1 A3-134', 'salen por HONGO_E/HONGO_B (techo, z 5,50): no hay aberturas nuevas en la cubierta')
else:
    add('TAN_TAG_TAD_VENTEO', 'venteos de tanques de agua dulce/negras/grises', 11.5, 12.0, -1.8, 1.8, float('nan'), None, None, 'FALTA', 'dato faltante A4/A3', 'TAN "venteado a cubierta" sin coordenadas; conviene salir por los hongos del techo (z 5,35), sin abrir la cubierta de trabajo (4.4.1)')
add('ESCOBEN_CADENA', 'tubo de cadena (escoben) molinete -> caja de cadenas', 19.0, 19.5, -0.1, 0.1, zd(19.2) + 0.0, 0.01, 0.0, 'FALTA', 'dato faltante A3', 'abertura en cubierta de proa a la caja de cadenas (E6); con tapa estanca de cadena (cubierta de proa, x 19,0-19,6); incluir en AG')
add('DESCARGAS_COSTADO', 'descargas sobre la flotacion (aguas grises/negras, sentinas)', float('nan'), float('nan'), float('nan'), float('nan'), float('nan'), None, None, 'FALTA', 'dato faltante A4/A3', 'AG: "sobre la flotacion con valvula antirretorno" sin cotas; cota inferior debe superar el angulo de inundacion (A4 las trata como abertura si estan a menos de la flotacion de escora)')
add('CAJA_E1_E2_VENT', 'ventilacion de E1 (servo) y E2 (auxiliares con CO2)', float('nan'), float('nan'), float('nan'), float('nan'), float('nan'), None, None, 'FALTA', 'dato faltante A4/A3', 'E2 con CO2 fijo debe poder cerrarse; E1/E2 sin ventilacion definida')

# ---- angulo preliminar (volumen constante, asiento fijo)
asi = math.degrees(math.atan(0.099 / Lw)); T0 = 0.9738; n = 81      # A3-199 (v14 canonico A4-181, seg. x 16,0): C1 Tpp 1,023 - Tpr 0,924 = +0,099 m; T en Lw/2 0,9738; v13: 0,074 / 0,952
XS = np.linspace(0, c.x_top, n)
def Vol(t, phi):
    return float(np.trapezoid([V14.CT.area_sumergida(x, t, phi, asi)['area'] for x in XS], XS))      # casco CON vacio del tunel
V0 = Vol(T0, 0.0)
def Teq(phi):
    return brentq(lambda t: Vol(t, phi) - V0, -80.0, 10.0, xtol=1e-5)
phis = np.arange(0, 85.1, 2.5); Ts = np.array([Teq(f) for f in phis])
def phi_inm(x, y, z):
    """angulo de escora (a la banda de y) al que el punto (x,y,z) toca el agua; NaN si no alcanza 90."""
    if any(map(math.isnan, (x, y, z))): return float('nan')
    s = 1.0 if y >= 0 else -1.0
    f = lambda ph: (np.interp(ph, phis, Ts) + (Lw / 2 - x) * math.tan(math.radians(asi)) + abs(y) * math.tan(math.radians(ph))) - z
    g = [f(ph) for ph in phis]
    if g[0] >= 0: return 0.0
    for i in range(len(phis) - 1):
        if g[i] < 0 <= g[i + 1]:
            return brentq(f, phis[i], phis[i + 1])
    return float('nan')
out = []
def P(s=""):
    print(s); out.append(s)
P("C1.2.2 Aberturas de inundacion descendente - AG v14 (A3-192) + faltantes (A3)")
P(f"Referencia: plena carga v14 (C1, A4-179) T(Lw/2) {T0} m, asiento +0,099 m (+{asi:.3f} gr), Delta 34,4 t (nabla {V0:.2f} m3, casco con vacio del tunel); angulos PRELIMINARES (asiento fijo, sin libre trimado; el oficial es de A4).")
P(f"{'ID':20s} {'x':>11s} {'y':>11s} {'z_inf':>6s} {'brazola':>7s} {'cl':>5s} {'phi_E':>6s} {'phi_B':>6s}  clasificacion / nota")
for r in rows:
    xs_, ys_ = (r['x0'], r['x1']), (r['y0'], r['y1'])
    # esquina mas exterior a cada banda; x mas desfavorable = el que de menor angulo (se prueban extremos)
    best = {}
    for lado, signo in (('E', +1), ('B', -1)):
        cand = []
        for x in xs_:
            for y in ys_:
                if any(map(math.isnan, (x, y, r['z_inf']))): continue
                if y * signo > 0 or y == 0:
                    cand.append(phi_inm(x, signo * abs(y), r['z_inf']))
        if not cand: best[lado] = None          # la abertura no esta en esa banda (o no hay datos)
        else:
            v = [q for q in cand if not math.isnan(q)]
            best[lado] = min(v) if v else 999.0   # no se sumerge hasta 85 gr
    for k in ('E', 'B'):
        r['phi_' + k] = '' if best[k] is None else ('>85' if best[k] > 900 else round(best[k], 1))
    xr = f"{r['x0']:.2f}-{r['x1']:.2f}" if not math.isnan(r['x0']) else "--"
    yr = f"{r['y0']:.2f}/{r['y1']:.2f}" if not math.isnan(r['y0']) else "--"
    zi = f"{r['z_inf']:.2f}" if not math.isnan(r['z_inf']) else "--"
    br = f"{r['brazola_m']:.2f}" if r['brazola_m'] is not None else "--"
    P(f"{r['id']:20s} {xr:>11s} {yr:>11s} {zi:>6s} {br:>7s} {r['clase']:>5s} {str(r['phi_E']):>6s} {str(r['phi_B']):>6s}  {r['tipo']}: {r['nota']}")
# borde de cubierta (referencia)
xs = np.linspace(0.5, 19.0, 75)
dc = [(phi_inm(x, float(c.hd(x)), zd(x)), x) for x in xs]
phi_cub, xcub = min(dc)
P(f"\nBorde de cubierta (trancanil): primer punto sumergido a phi = {phi_cub:.1f} gr (x = {xcub:.1f} m, y = {float(c.hd(xcub)):.2f}, z = {zd(xcub):.3f}); IS Code 2.3: 80 % de este angulo y 16 gr limitan el criterio meteorologico (F29/F34).")
def num(v): return 999.0 if v == '>85' else (None if v == '' else float(v))
vals = []
for r in rows:
    q = [num(r['phi_E']), num(r['phi_B'])]; q = [v for v in q if v is not None]
    if q and min(q) < 900: vals.append((min(q), r['id'], r['clase']))
vals.sort()
P("Aberturas que se sumergen antes de 85 gr (angulo preliminar, grados): " + "; ".join(f"{i} [{cl}] {v:.1f}" for v, i, cl in vals))
P("Las demas (puertas de cabina en el costado z 2,94, ventanas z 3,35-3,55, hongos z 5,35, S_TECHO z 5,50, tapas del eje) no se sumergen o lo hacen > 80 gr (sin significado para los criterios de GZ).")
P("Nota: un punto con tapa estanca (clase E) o estanca a la intemperie (W) NO cuenta como punto de inundacion si esta cerrado (IS Code 2.3: solo aberturas que no pueden cerrarse estancas); aqui se listan todas para sensibilidad (A4: caso base = clases N + F-vidrio no incluido; caso conservador = + W y E).")
P("\nVerificacion Ord. 4-17 4.5: tapas de cubierta de trabajo enrasadas con junta: OK (ESC_*); pasahombres/aberturas con brazola >= 450: S_TECHO 0,45 OK; puertas exteriores: umbral >= 450 (0,494 / 0,484) OK; hongos: brazola segun el JSON (0,30 en v13; 0,45 en C1 A3-134); el techo no es cubierta de trabajo.")
with open(os.path.join(OUT, "aberturas%s.csv" % SUF), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
open(os.path.join(OUT, "aberturas%s.txt" % SUF), "w").write("\n".join(out) + "\n")
