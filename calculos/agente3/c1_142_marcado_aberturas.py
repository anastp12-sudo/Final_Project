"""A3-142 (C1 ronda 4): marcado del casco (marcas de calado HSC 2.7.8 / OM 29/71 Art. 8 [NV completo], marca de francobordo HSC 2.9 / 5/03 8.3-8.4,
nombre, matricula y puerto OM 29/71 Arts. 3-5, F44) y verificacion de aberturas contra HSC 2.2.7-2.2.11 (portillos fijos >= 1 m sobre la flotacion de proyecto).
Corre desde calculos/agente3 (despues de c1_141_francobordo.py y c1_115_marcas.py):  python3 c1_142_marcado_aberturas.py
Salida (salida_c1/): marcado_142.txt, marcado_142.json, aberturas_hsc_142.csv, esq_marcado_perfil.png, esq_marcado_popa.png
Ejes: x desde Ppp (+proa), y + estribor, z desde linea base."""
import os, sys, json, csv, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); p = c.p; Lw = p.Lw
FB = json.load(open(os.path.join(OUT, "francobordo_141.json")))
AB = list(csv.DictReader(open(os.path.join(OUT, "aberturas_c1.csv"), encoding="utf-8")))
out = []
def P(s=""):
    print(s); out.append(s)
def f(v):
    try: return float(v)
    except: return float('nan')
Tpp, Tpr = 0.989, 0.915                       # plena carga (flotacion de proyecto, A4 v13)
def Twl(x): return Tpp + (Tpr - Tpp) * x / Lw
sy = lambda x, z: float(np.atleast_1d(c.semimanga(x, z))[0])

# ---------------- 1. marcas de calado (HSC 2.7.8/2.7.9 + 29/71 Art. 8): lo ya adoptado en A3-123 + comprobacion de legibilidad
P("== 1. Marcas de calado: HSC 2.7.8 (escalas en proa y popa; indicador de calados si no se leen bien) y 29/71 Art. 8 [NV: Art. 8 incompleto, F33/F44] ==")
P("HSC 2.7.8: 'toda nave llevara escalas de calados marcadas claramente en la proa y en la popa'; si estan en lugar de lectura dificil, indicador de calados fiable. 2.7.9: precision demostrada a la Administracion antes de la prueba de estabilidad.")
P("Verificado (V, 29/71 via F33/F44 extracto web; el Art. 8 no esta completo): >= 50 GT; roda y codaste, ambas bandas; decimetros pares, cifra 1 dm y separacion 1 dm; borde inferior de la cifra = calado; desde la cara inferior de la quilla (apendices: linea tangente al punto mas bajo). [NV] resto del Art. 8.")
P("Posiciones adoptadas (A3-123, vigentes): POPA espejo |y| 0,90, x_a 0,00 (z 0,8-1,4: digitos 8,10,12,14); PROA costado x_f 16,00 (3,50 m a popa de Ppr; la roda arranca a z 0,98 > calados: no se puede leer en la roda).")
P("Legibilidad de la escala de proa a x 16: pantoque zc = %.3f m: el borde inferior de la cifra 8 (z 0,80) queda %.0f mm BAJO el pantoque (sobre el fondo, marginal: corrige A3-123 que decia 'ok'); la flotacion de plena carga en x 16 = %.3f m y el calado minimo operativo en proa (llegada, Tpr 0,961) da T(16) >= 0,94 m => la cifra 8 no se usa: PROPUESTA escala de proa 10-12-14 (la de popa 8-14 se mantiene; Tpp min 0,872)." % (float(c.zc(16.0)), (float(c.zc(16.0)) - 0.8) * 1000, Twl(16.0)))
P("Lectura con mar: oleaje y estela hacen dudosa la lectura a +/- 0,03-0,05 m [EST]: HSC 2.7.8 -> proponer indicador de calados (sensor de presion/ecosonda) como respaldo; no es obligatorio si la escala se lee facilmente.")

# ---------------- 2. marca de francobordo: posicion respecto del pantoque
P("\n== 2. Marca de francobordo (disco): donde cabe el anillo (Ø 300 mm) sobre el costado y no sobre el fondo ==")
P(f"Anillo radio 0,150 m centrado en la flotacion de plena carga T(x) = {Tpp} + ({Tpr}-{Tpp}) x/{Lw}; el borde inferior (T - 0,15) debe quedar sobre el pantoque zc(x):")
P("   x [m]   T(x)    borde inf anillo   pantoque zc   holgura [mm]")
xs_ok = []
for x in np.arange(6.0, 14.01, 0.5):
    t = Twl(x); zc = float(c.zc(x)); h = (t - 0.15 - zc) * 1000
    if h >= 0: xs_ok.append(x)
    P(f"   {x:5.2f}   {t:.3f}      {t-0.15:.3f}          {zc:.3f}       {h:+6.0f}")
x_clear = min(xs_ok) if xs_ok else float('nan')
x_lcf, x_c = FB['x_LCF'], FB['x_c']
P(f"=> El anillo queda libre del pantoque solo para x >= {x_clear:.1f} m. En el centro de flotacion (HSC 2.9: x = {x_lcf:.2f}) la flotacion esta a {1000*(Twl(x_lcf)-float(c.zc(x_lcf))):.0f} mm sobre el pantoque: el anillo caeria casi entero sobre el fondo en V; en el centro de L (5/03: x = {x_c:.2f}) hay {1000*(Twl(x_c)-0.15-float(c.zc(x_c))):+.0f} mm.")
P("PROPUESTA (A3-142.2): UNA marca de francobordo (anillo + linea 450 x 25) a cada banda en x = 10,36 m (centro de L, 5/03 8.3-8.4 y Anexo 1) con barra/linea de cubierta 300 x 25 en el mismo x; el anillo rozaria el pantoque (15 mm del trazo de 25 mm, tolerable; o subir 20 mm la linea de calado asignada = no). Justificar ante la Administracion el apartamiento de HSC 2.9.2.1 (abscisa del LCF 7,78 m): el 'centro de flotacion' de una lancha planeante con pantoque duro cae donde la flotacion toca el pantoque; con asiento/escora se reconoce el FB igual (T(x) conocido). [NV: aceptacion de Prefectura]. Alternativa literal HSC: anillo en x 7,78 con chapa de marca plana soldada de 0,50 x 0,60 m (no recomendada: deforma el pantoque).")
P("Datos: ver francobordo_141.txt (5): anillo z centro = %.3f m (plena carga en x_c); barra de cubierta borde sup. z = %.3f m; marca de Autoridad: <= 4 iniciales 115 x 75 mm sobre la linea horizontal (HSC 2.9.2.4; en 5/03 'R-A' 8.4.2)." % (FB['z_wl_centro'], FB['zd_centro']))

# ---------------- 3. nombre, matricula, puerto (OM 29/71 Arts. 3-5, F44)
LOA = p.LOA
P("\n== 3. Nombre, numero de matricula y puerto (OM 29/71 Arts. 3o-5o, imagen F44) ==")
P("Altura minima segun eslora E (Art. 5.2): >100 m 0,30/0,15; 50-100 m 0,20/0,10; 20-50 m 0,15/0,07; 10-20 m 0,10/0,05; <10 m 0,07/0,05 (letras/numeros). E no esta definida en la imagen:")
P(f"   E = LOA {LOA:.1f} m -> banda 20-50 m: letras >= 0,15 m, numeros >= 0,07 m.   E = L de francobordo {FB['L']:.2f} m / Lw {Lw} m -> banda 10-20 m: 0,10/0,05.")
P("   ADOPTADO: letras 0,15 m y numeros 0,07 m (cubre ambas lecturas de E). Puerto de matricula: la H no rige (Art. 5.2 ult. parr.), 'adecuada a la popa': 0,12 m [EST].")
P("   Color (5.1): blanco si el casco es oscuro, negro si es claro [color del casco: definir con el armador/C4]. Letras de imprenta mayuscula, inclinacion 90 o 75 gr, proporciones IRAM Oficial 4503-NIO [NV: no esta en fuentes].")
P("   Ubicacion (3o.2: numero en ambas aletas; 4o: puerto en la popa debajo del nombre; nombre: popa y ambas amuras segun el extracto web de Art. 2o [V-extracto, no en la imagen]):")
sc = 0.6  # ancho de letra / altura [EST]
def ancho(n, H): return n * H * (sc + 0.2)    # letra + espaciado
NOM = "NOMBRE"; N_L = len(NOM)
placas = []
# popa (espejo)
zd0 = float(c.zd(0.0)); cint0 = zd0 - 0.45
placas.append(dict(id="NOMBRE_POPA", texto="NOMBRE (n letras = %d, ancho ~ %.2f m)" % (N_L, ancho(N_L, 0.15)), vista="popa/espejo", x=0.0, y0=-ancho(N_L, 0.15) / 2, y1=ancho(N_L, 0.15) / 2, z0=1.88, z1=2.03, H=0.15))
placas.append(dict(id="PUERTO_POPA", texto="BAHIA BLANCA [EST; puerto a definir]", vista="popa/espejo", x=0.0, y0=-ancho(13, 0.12) / 2, y1=ancho(13, 0.12) / 2, z0=1.66, z1=1.78, H=0.12))
# aletas: numero de matricula (ej. 4 digitos) a cada banda, a popa del centro
nd = 5
for s, b in ((+1, "estribor"), (-1, "babor")):
    placas.append(dict(id="MATRICULA_" + b.upper(), texto="N° matricula (%d cifras, ancho ~ %.2f m)" % (nd, ancho(nd, 0.07)), vista="costado " + b, x0=1.2, x1=1.2 + ancho(nd, 0.07), z0=1.70, z1=1.77, H=0.07, banda=s))
    placas.append(dict(id="NOMBRE_AMURA_" + b.upper(), texto="NOMBRE", vista="costado " + b, x0=15.2, x1=15.2 + ancho(N_L, 0.15), z0=1.80, z1=1.95, H=0.15, banda=s))
for q in placas:
    if "x0" in q:
        xm = (q["x0"] + q["x1"]) / 2; zc_ = (q["z0"] + q["z1"]) / 2
        ang = math.degrees(math.atan((sy(xm + 0.1, zc_) - sy(xm - 0.1, zc_)) / 0.2))
        q["angulo_costado_gr"] = round(ang, 1); q["y_costado"] = round(sy(xm, zc_), 3)
        cint = float(c.zd(xm)) - 0.45
        q["huelgo_cinton_m"] = round(cint - q["z1"], 3); q["sobre_flotacion_m"] = round(q["z0"] - Twl(xm), 3)
        P(f"   {q['id']:22s} x {q['x0']:.2f}-{q['x1']:.2f}  z {q['z0']:.2f}-{q['z1']:.2f}  H {q['H']:.2f}  angulo del costado {q['angulo_costado_gr']:+.1f} gr  huelgo al cinton {q['huelgo_cinton_m']:.2f} m  sobre flotacion {q['sobre_flotacion_m']:.2f} m")
    else:
        P(f"   {q['id']:22s} espejo (x ~ 0)  y {q['y0']:+.2f}..{q['y1']:+.2f}  z {q['z0']:.2f}-{q['z1']:.2f}  H {q['H']:.2f}  (cinton del espejo desde z {cint0:.2f}: huelgo {cint0-q['z1']:.2f} m; escala de calados en |y| 0,90 z 0,8-1,5: sin superposicion)")
P("   Sin conflicto con: escalas de calado (|y| 0,90 en el espejo, z 0,8-1,5; x 16,0 z 0,8-1,5 en proa), anillo de francobordo (x 10,36, z 0,80-1,10), cinton (z desde cubierta-0,45), salida de gases (reservar |y| 1,2-2,0, z >= 1,5 del espejo: A3-125 FALTA). Ver croquis esq_marcado_perfil.png / esq_marcado_popa.png.")
P("   Si el nombre real tiene > 8 letras, en la amura hay espacio hasta x 17,8 (angulo del costado < 23 gr); la altura 0,15 no se reduce.")
P("   Nota: la imagen F44 no trae Art. 2o (nombre) ni Art. 8o: [NV] pedir 29/71 completa; el nombre/matricula/puerto no tienen efecto en pesos (pintura ~ 2 kg).")

# ---------------- 4. portillos fijos >= 1 m sobre la flotacion de proyecto (HSC 2.2.7.6)
P("\n== 4. HSC 2.2.7.6: portillos fijos con borde inferior >= 1 m sobre la flotacion de proyecto (HSC 1.4.21: peso operacional maximo) ==")
rows = []
def cota_req(x): return Twl(x) + 1.0
P(f"Flotacion de proyecto = plena carga (Tpp {Tpp}, Tpr {Tpr}); requerida z_inf >= T(x) + 1,000 m; los 'portillos fijos' del arreglo: vidrios fijos laterales (VENT_FIJA), parabrisas; ventanas de escape S_VENT (no fijas, tambien se verifican). Casco bajo cubierta: SIN portillos (E1-E6 sin ventanas; E4 alojamiento ventila por hongos).")
P(f"{'ID':14s} {'tipo':8s} {'x_med':>6s} {'z_inf':>6s} {'T(x)':>6s} {'req':>6s} {'margen':>7s}  verificacion")
for r in AB:
    if r['id'] in ('VENT_FIJA_E', 'VENT_FIJA_B', 'S_VENT_E', 'S_VENT_B', 'PARABRISAS'):
        x0, x1, z = f(r['x0']), f(r['x1']), f(r['z_inf'])
        # el punto mas bajo de flotacion se da en el extremo mas a popa (T crece hacia popa): verificar en el extremo de popa
        xm = min(x0, x1)
        req = cota_req(xm)
        ok = z >= req
        tipo = 'fijo' if r['clase'] == 'F' else 'abrible'
        rows.append(dict(id=r['id'], tipo=tipo, x=xm, z_inf=z, T=Twl(xm), requerido=req, margen=z - req, cumple=ok))
        P(f"{r['id']:14s} {tipo:8s} {xm:6.2f} {z:6.3f} {Twl(xm):6.3f} {req:6.3f} {z-req:+7.3f}  {'CUMPLE (2.2.7.6)' if ok else 'NO CUMPLE'}")
P("Ademas: (a) 2.2.7.4 ventanas hacia proa o que puedan sumergirse en fases de inundacion: con tapas ciegas si el Permiso lo exige: las ventanas laterales/parabrisas se mojan a 80-85 gr (> 52 gr de A4-110; no se sumergen en averia: flotacion final < z 1,0 m salvo hipotesis de A4) -> no requeridas; [NV Permiso de explotacion]. (b) 5/03 Ap. I 1.4.6 (referencia, rada < 18 m): ventanas al costado >= 500 mm sobre la flotacion: cumple (>= 2,4 m); ventanas frontales <= 500 x 710 mm con espesor segun area: el parabrisas es de 3 panos 12+12 mm laminado (A3-115): [NV] verificar tamano de pano (area > 0,45 m2 exige >= 6-12 mm: ok).")

# ---------------- 5. demas aberturas contra HSC 2.2.7-2.2.11
P("\n== 5. Resto de aberturas contra HSC 2.2.7-2.2.11 y 4-17 4.4.1/4.5 ==")
chk = [
 ("2.2.7.3 / 2.2.8.3.4", "umbrales de puertas S_POP, S_LAT_E/B", "0,484-0,494 m (4-17 4.5: >= 0,450)", ">= 100 mm (sobre plano de referencia) / 250 mm (otros); reducible L <= 30 m", "CUMPLE (x1,9 el de 250)"),
 ("2.2.7.1/.2", "puertas y ventanas estancas a la intemperie, prueba con manguera", "clase W (puerta con maniguetas; ventana S_VENT 0,60 x 0,80)", "estanca a la intemperie; ensayo con manguera (5/03 5.19: lanza 16 mm, 200 kPa, 2,5-3 m)", "CUMPLE por diseno; ENSAYO en C4/obra [NV]"),
 ("2.2.7.6", "portillos fijos >= 1 m sobre la flotacion de proyecto", "z_inf >= 3,35 (min), requerido <= 1,96", ">= T + 1,0 m", "CUMPLE (margen >= 1,39 m; tabla 4)"),
 ("2.2.8.1.1", "escotillas ESC_* (tapas al ras, sin brazola)", "brazola 0 (4-17 4.5 1er parr.: al ras con junta)", ">= 250 mm en cubierta expuesta sobre/en el plano de referencia; reducible L <= 30 m 'lo maximo compatible' (.1) o suprimible si la Administracion lo acepta (.2); 2.2.8.3.1-.2: registros a ras con tapas abulonadas y cerradas en la mar y barandillas portatiles", "OBSERVACION: cumplir por .2/2.2.8.3.2 (tapas abulonadas/trincadas en la mar, juntas); justificar: tripulacion circula por la cubierta (tropiezo). Ninguna se abre en navegacion salvo emergencia [NV acepta Prefectura]"),
 ("2.2.8.1 / 4-17 4.5", "S_TECHO 0,6 x 0,6", "brazola 0,45", ">= 100 mm (techo)", "CUMPLE"),
 ("2.2.8.4.1 / 2.2.8.4.4", "tomas de aire de E3 (casing 0,80 x 0,35, rejilla a 1,10 m sobre cubierta, lateral)", "1,10 m sobre cubierta; mira al traves", "ventiladores de espacios bajo el plano de referencia: brazola >= 380 mm 'otros lugares'; no necesitan cierre si > 1 m sobre cubierta salvo hacia proa; orientadas a popa o al traves", "CUMPLE (1,10 > 1,0 m; orientacion al traves); se mantiene el cierre por 4-17/E3 CO2"),
 ("2.2.8.4.1", "hongos HONGO_E/B/COC/WC (techo)", "brazola 0,45 (techo, sobre plano de referencia)", ">= 100 mm", "CUMPLE"),
 ("2.2.10.2", "llenado/venteo de combustible (x 3,5/4,2; |y| 1,95)", "brazola 0,45 / cuello de ganso 0,60 sobre cubierta; cubierta a %.2f m sobre la flotacion (> 0,05 L = %.2f m)" % (float(c.zd(3.8)) - Twl(3.8), 0.05 * Lw), ">= 150 mm (cubierta a mas de 0,05 L sobre la flotacion), 300 mm si menos", "CUMPLE (>= 3,9x); 2.2.10.4: cierre automatico estanco en cada venteo [propuesta: valvula de flotador con cuello de ganso; NV catalogo]"),
 ("2.2.10.3", "venteos de TAD/TAN/TAG por hongos del techo", "salen a z >= 5,5", ">= 0,02 L (0,39 m) sobre cualquier flotacion a 15 gr de escora", "CUMPLE"),
 ("2.2.9.1", "descargas por el forro (grises/negras/sentinas)", "FALTA cota (A3-125 (6))", "con valvula automatica de retencion + cierre directo desde sobre el plano de referencia; si la distancia vertical desde la flotacion al extremo interior supera 0,01 L (0,195 m): 2 valvulas automaticas; 0,02 L (0,39 m): 1 valvula automatica sin cierre directo", "PROPUESTA: salida unica por banda en el costado a x 11,5, boca a z 1,70 (0,76 m sobre la flotacion de plena carga = 0,039 L > 0,02 L) con 1 valvula antirretorno de bronce/ductil (2.2.9.5) + valvula de cierre accesible; bombeo (no por gravedad). A4/C5 confirman"),
 ("2.2.9.3", "tomas de mar de E3 (refrigeracion)", "no definidas (C5)", "mandos accesibles con indicador de posicion; sala con dotacion", "[NV C5]; A3 pide cota: tomas en el fondo, valvulas de cierre a mano desde E3"),
 ("2.2.11", "portas de desagüe", "sin amurada ni pozos (4-17 4.4.1: sin borda; regala 0,10 m; barandas abiertas)", "area A = 0,7 + 0,035 l por pozo (l <= 20 m)", "NO APLICA (no hay pozos); si C3/C4 agregan regala > 0,10 m, calcular"),
 ("5/03 Ap. I 1.4.4-1.4.5 (ref.)", "ventilaciones no sumergidas a escora < 70 gr; venteos con cuello de cisne >= 450 mm", "llenado 69,0/70,9 gr (A3-134, preliminar)", "aberturas no se sumergen antes de 70 gr (rada < 18 m, solo referencia)", "NO CUMPLE por ~1 gr si se aplicara (llenado E 69,0 gr < 70; solo referencia: 1.4 es para L < 18 m y esta lancha tiene 19,6 m): acercar el llenado a crujia (|y| 1,95 -> 1,5) o subir la brazola sube el angulo; A4 lo calcula con el motor (A3-140)"),
]
for ref, cosa, valor, req, v in chk:
    P(f" [{ref}] {cosa}\n     valor: {valor}\n     requisito: {req}\n     => {v}")
with open(os.path.join(OUT, "aberturas_hsc_142.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["ref", "abertura", "valor_arreglo", "requisito", "veredicto"])
    for r in chk: w.writerow(r)
    for r in rows: w.writerow(["2.2.7.6", r['id'], f"z_inf {r['z_inf']:.3f} m (T {r['T']:.3f})", f">= {r['requerido']:.3f}", "CUMPLE" if r['cumple'] else "NO CUMPLE"])

# ---------------- 6. C0: hace falta incluir el marcado?
P("\n== 6. Revision de C0 (arreglo general, plano de lineas): ¿debe incluir el marcado? ==")
P("La consigna C0 (contexto/texto/C0_Proyecto_Basico.txt) NO pide marcas ni francobordo: lo pide C1 (puntos 1 y 2; hoja e). Los entregables C0 (C0_arreglo_general, C0_plano_lineas) no las traen.")
P("PROPUESTA (no edito entregables): (i) NO reabrir C0 (es documento cerrado y el marcado no cambia pesos ni formas); (ii) la hoja C1.e del cuadernillo (A5) incluye esq_marcado_perfil.png y esq_marcado_popa.png; (iii) OPCIONAL para el AG de C0 en una futura revision: agregar al perfil las escalas de calado (popa |y| 0,90 y proa x 16,0), la marca de francobordo (x 10,36) y el nombre/matricula/puerto; (iv) en el plano de lineas: indicar la linea de flotacion de proyecto y las posiciones x de las marcas (16,0 y 0,0) en la vista de perfil, y la cubierta de francobordo. Ninguno exige modificar el casco: el unico cruce es el pantoque en x 7-10 (aviso: el anillo cae bajo el pantoque en x < 10,5 m).")

# ---------------- figuras
def hull_profile(ax):
    xk = np.linspace(0.0, 19.54, 200); xs = np.linspace(0.0, 20.3, 200)
    ax.plot(xk, [float(c.zk(x)) for x in xk], 'k', lw=1.3)
    zz = np.linspace(0.98, 3.2, 40); ax.plot([float(c.x_stem(z)) for z in zz], zz, 'k', lw=1.3)
    zt = np.linspace(float(c.zk(0)), 2.55, 20); ax.plot([float(c.x_transom(z)) for z in zt], zt, 'k', lw=1.3)
    ax.plot(xs, [float(c.zd(x)) for x in xs], 'k', lw=1.3)
    xx = np.linspace(0, 19.4, 200); ax.plot(xx, [float(c.zc(x)) for x in xx], color='gray', lw=0.9, ls='--'); ax.text(3.0, 1.12, 'pantoque (zc)', fontsize=6, color='gray')
    ax.plot([0, Lw], [Tpp, Tpr], 'b', lw=1.0, label='flotacion de proyecto (plena carga)')
    ax.axhline(0, color='gray', lw=0.5, ls=':'); ax.text(-0.7, 0.04, 'LB z=0', fontsize=6)
    # cinton
    xc = np.linspace(0, 20.3, 100); ax.fill_between(xc, [float(c.zd(x)) - 0.45 for x in xc], [float(c.zd(x)) + 0.05 for x in xc], color='tan', alpha=0.4, label='cinton (z cub - 0,45 / + 0,05)')
    ax.add_patch(Rectangle((7.5, 2.95), 5.5, 2.1, fill=False, ec='dimgray', ls='--')); ax.text(8.0, 4.7, 'CASILLA', fontsize=7, color='dimgray')
fig, ax = plt.subplots(figsize=(15, 6.4)); hull_profile(ax)
# escalas
for xs_, nm in ((16.0, 'PROA x 16,00'), (0.0, 'POPA (espejo) |y| 0,90')):
    for d in (0.8, 1.0, 1.2, 1.4):
        ax.add_patch(Rectangle((xs_ - 0.05, d), 0.10, 0.10, fc='g', alpha=0.55)); ax.text(xs_ + 0.12, d + 0.02, str(int(round(d * 10))), fontsize=6, color='g')
    ax.text(xs_ - 1.6 if xs_ else 0.35, 0.25 if xs_ else 0.25, nm + '\nescala 8-14 dm\n(cifra 0,10; sep. 0,10)', fontsize=6, color='g', ha='left')
# francobordo
xd, zdk, zwl = FB['x_c'], FB['zd_centro'], FB['z_wl_centro']
ax.add_patch(Circle((xd, zwl), 0.15, fill=False, ec='darkorange', lw=1.6)); ax.plot([xd - 0.225, xd + 0.225], [zwl, zwl], 'darkorange', lw=1.6)
ax.plot([xd - 0.15, xd + 0.15], [zdk, zdk], 'darkorange', lw=3)
ax.annotate(f"marca de francobordo x = {xd:.2f} (5/03 8.3-8.4; propuesta unica)\nanillo Ø300x25 + linea 450x25, centro z = {zwl:.3f}\nroza el pantoque ({1000*(float(c.zc(xd))-(zwl-0.15)):.0f} mm)", (xd, zwl), (xd - 1.5, 0.05), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=6.5, color='darkorange')
ax.annotate('linea de cubierta 300x25 (borde sup. = cubierta en el costado)', (xd, zdk), (xd + 0.4, zdk + 0.9), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=6.5, color='darkorange')
xa = FB['x_LCF']; za = FB['z_wl_LCF']
ax.add_patch(Circle((xa, za), 0.15, fill=False, ec='red', lw=1.0, ls=':')); ax.annotate(f"HSC 2.9 literal (LCF x {xa:.2f}):\nanillo sobre el fondo en V - no recomendado", (xa, za), (xa - 3.0, 0.2), arrowprops=dict(arrowstyle='->', lw=0.5, color='red'), fontsize=6, color='red')
# letras
for q in placas:
    if "x0" in q and q.get('banda') == 1:
        col = 'navy' if q['id'].startswith('NOMBRE') else 'purple'
        ax.add_patch(Rectangle((q['x0'], q['z0']), q['x1'] - q['x0'], q['z1'] - q['z0'], fc=col, alpha=0.6))
        ax.text((q['x0'] + q['x1']) / 2, q['z1'] + (0.06 if q['id'].startswith('NOMBRE') else -0.2), ('NOMBRE H 0,15 (amura, ambas bandas)' if q['id'].startswith('NOMBRE') else 'N° MATRICULA H 0,07 (aletas, ambas bandas)'), fontsize=6, color=col, ha='center')
ax.add_patch(Rectangle((-0.05, 1.66), 0.1, 0.37, fc='navy', alpha=0.6)); ax.text(-1.1, 3.0, 'espejo: NOMBRE H 0,15\n+ PUERTO (0,12) debajo', fontsize=6, color='navy')
ax.text(0.0, 5.3, 'Ppp', color='r', fontsize=8); ax.text(Lw, 5.3, 'Ppr', color='r', fontsize=8)
ax.set_xlim(-1.2, 21.5); ax.set_ylim(-0.8, 5.6); ax.set_aspect('equal'); ax.grid(alpha=0.2); ax.legend(fontsize=7, loc='upper right')
ax.set_xlabel('x desde Ppp [m]'); ax.set_ylabel('z desde linea base [m]')
ax.set_title('C1.1.5 PERFIL de marcado: escalas de calado (HSC 2.7.8, 29/71 Art. 8 [NV]), marca de francobordo (HSC 2.9 / 5/03), nombre-matricula-puerto (29/71 Arts. 3-5; F44). Esc. 1:50 [A5]')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_marcado_perfil.png"), dpi=140); plt.close(fig)

# vista de popa (espejo)
S = c.seccion(0.0); kp, ch, dk = S[0], S[1], S[2]
fig, ax = plt.subplots(figsize=(9, 6.5))
pts = [(-dk[0], dk[1]), (-ch[0], ch[1]), (0, kp[1]), (ch[0], ch[1]), (dk[0], dk[1])]
ax.plot([q[0] for q in pts], [q[1] for q in pts], 'k', lw=1.4); ax.plot([-dk[0], dk[0]], [dk[1], dk[1]], 'k', lw=1.4)
ax.axhline(Tpp, color='b', lw=1.0, label=f'flotacion de proyecto en Ppp (T {Tpp})')
ax.axhline(0, color='gray', lw=0.5, ls=':')
ax.fill_between([-dk[0], dk[0]], cint0, zd0 + 0.05, color='tan', alpha=0.4, label='cinton (z cub-0,45 / +0,05)')
for s in (-1, 1):
    for d in (0.8, 1.0, 1.2, 1.4):
        ax.add_patch(Rectangle((s * 0.90 - 0.035, d), 0.07, 0.10, fc='g', alpha=0.6)); ax.text(s * 0.90 + 0.06, d + 0.02, str(int(round(d * 10))), fontsize=6, color='g')
    ax.text(s * 1.25, 1.0, 'escala\n8-14', fontsize=6, color='g', ha='center')
for q in placas:
    if q['id'] == 'NOMBRE_POPA':
        ax.add_patch(Rectangle((q['y0'], q['z0']), q['y1'] - q['y0'], q['z1'] - q['z0'], fc='navy', alpha=0.6)); ax.text(0, q['z1'] + 0.04, 'NOMBRE (H 0,15 m, IRAM 4503)', fontsize=7, ha='center', color='navy')
    if q['id'] == 'PUERTO_POPA':
        ax.add_patch(Rectangle((q['y0'], q['z0']), q['y1'] - q['y0'], q['z1'] - q['z0'], fc='purple', alpha=0.6)); ax.text(0, q['z0'] - 0.12, 'PUERTO DE MATRICULA (debajo del nombre; H ~0,12 m [EST])', fontsize=7, ha='center', color='purple')
for s in (-1, 1):
    ax.add_patch(Rectangle((s * 1.6 - 0.35, 1.5), 0.7, 0.4, fill=False, ec='red', ls=':')); 
ax.text(0, 0.55, 'salidas de gases de escape: reservar |y| 1,25-1,95, z >= 1,5 (A3-125, [NV])', fontsize=6, color='red', ha='center')
ax.text(-2.9, 3.15, 'VISTA DE POPA (espejo, inclinado 4 gr).\nMATRICULA en ambas aletas (costados, x 1,2-1,95; ver perfil).\nNombre/puerto: ancho de letras [EST]: 0,12 m/letra.', fontsize=7, va='top')
ax.set_xlim(-3.1, 3.1); ax.set_ylim(-0.3, 3.2); ax.set_aspect('equal'); ax.grid(alpha=0.2); ax.legend(fontsize=7, loc='lower right')
ax.set_xlabel('y [m] (+ estribor)'); ax.set_ylabel('z desde linea base [m]'); ax.set_title('C1.1.5 POPA: nombre, puerto y escala de calados. Esc. 1:20 [A5]')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_marcado_popa.png"), dpi=140); plt.close(fig)

res = dict(placas=placas, aberturas_portillos=rows, x_anillo_libre_pantoque=x_clear, letras=dict(eslora_LOA=LOA, letras_m=0.15, numeros_m=0.07, puerto_m=0.12))
json.dump(res, open(os.path.join(OUT, "marcado_142.json"), "w"), indent=1, default=float)
open(os.path.join(OUT, "marcado_142.txt"), "w").write("\n".join(out) + "\n")
