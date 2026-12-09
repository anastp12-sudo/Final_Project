#!/usr/bin/env python3
"""Genera entregables/C1/informe/informe_C1.md (cuadernillo de estabilidad) leyendo los CSV de calculos/ (no se transcriben cifras a mano
salvo las citadas de decisiones/fuentes). Luego: python3 genera_informe_c1.py"""
import os, sys, re, math, platform
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c1_datos as D
from c1_datos import fl, fmt as f

OUT = os.path.join(D.C1, 'informe', 'informe_C1.md')
# --- A4-118: tabla canonica (programa propio, malla fina), agua dulce, regla segura (todo desde calculos/agente4/c1_salida)
CAN = {r['id']: r for r in D.rd(os.path.join(D.S4, 'c1_a118_canonico.csv'))}
for _i, _r in D.RES.items():
    _c = CAN[_i]
    for _k, _kc in (('T', 'T'), ('Tpp', 'Tpp'), ('Tpr', 'Tpr'), ('asiento_cm', 'asiento_cm'), ('KMt', 'KMt'), ('GMs', 'GMs'), ('GMc', 'GMc')):
        _r[_k] = _c[_kc]
for _r in D.CRIT:
    if _r['K'] == 'K1' and _r['var'] == 'A':
        _r['obtenido'] = f"{float(CAN[_r['cond']]['GMc']):.3f} m"
T81 = D.rd(os.path.join(D.S4, 'c1_a118_tabla81_nueva.csv'))
TTRI = D.rd(os.path.join(D.S4, 'c1_a118_tabla_tripulacion.csv'))
def kgl(delta):
    return float(np.interp(delta, [fl(r['Delta_t']) for r in T81], [fl(r['KGlim_seguro']) for r in T81]))
def dulce_tabla():
    import re as _re
    filas = []
    for ln_ in open(os.path.join(D.S4, 'c1_a118.txt'), encoding='utf-8').read().split('\n'):
        m = _re.match(r'^(\S+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(.*?)\s+mar 8/8', ln_)
        if m and m.group(1) in CAN:
            rest = _re.sub(r'\s*/\s*', '/', m.group(7)).split()
            filas.append((m.group(1), m.group(2), m.group(3), m.group(4), m.group(6), rest))
    return filas

L = []
def w(s=''): L.append(s)
def tabla(titulo, head, rows, ident=None):
    w(f"TABLA{'#'+ident if ident else ''}|{titulo}")
    w('| ' + ' | '.join(head) + ' |'); w('|' + '|'.join(['---'] * len(head)) + '|')
    for r in rows: w('| ' + ' | '.join(str(x) for x in r) + ' |')
    w()
def fig(ruta, ancho, titulo): w(f"FIG|{ruta}|{ancho}|{titulo}"); w()
def eq(n, s): w(f"EQ|{n}|{s}")
def nota(s): w(f"NOTA|{s}")

ORD = ['C2', 'C3', 'C5', 'C6', 'C1', 'C4', 'C7', 'C8', 'E2-C1', 'E2-C5', 'E3-C5', 'E4-C5', 'H1-C5', 'I1', 'L0']
INFO = {  # id: (tipo, uso para la tripulacion)
 'C2': ('REGLAMENTARIA (a) [NV]', 'Zarpar del puerto con la tripulación y los 8 prácticos y los tanques llenos: compare su planilla con esta hoja.'),
 'C3': ('REGLAMENTARIA (c) [NV]', 'Salir a buscar a los prácticos (solo tripulación) con consumibles al 100 %.'),
 'C5': ('REGLAMENTARIA (b) [NV]; la de menor GM entre las operativas normales', 'Regreso con los 8 prácticos y 10 % de consumibles.'),
 'C6': ('REGLAMENTARIA (d) [NV]', 'Regreso sin prácticos y 10 % de consumibles.'),
 'C1': ('PROPIA: envolvente de desplazamiento máximo', 'Plena carga de diseño: mayor calado y menor francobordo posibles; no superar.'),
 'C4': ('PROPIA (Ord. 4-17 4.3.1.2: francobordo a media carga)', 'Condición intermedia de navegación.'),
 'C7': ('PROPIA: desplazamiento mínimo', 'Astillero, varada o sin combustible (rosca + 3 tripulantes + equipos).'),
 'C8': ('PROPIA: verificación de superficie libre (no operativa)', 'No se opera así: demuestra que la superficie libre de los tanques no cambia la conclusión.'),
 'E2-C1': ('PROPIA (Ord. 4-17 4.4)', 'Embarco por el costado: 4 prácticos esperando en el borde de proa (base plena carga).'),
 'E2-C5': ('PROPIA (Ord. 4-17 4.4)', 'Embarco por el costado: 4 prácticos esperando en el borde de proa (base llegada).'),
 'E3-C5': ('PROPIA: límite extremo, NO es una maniobra normal', 'Los 8 prácticos juntos en el borde de proa de una banda: muestra que aun así hay estabilidad de sobra.'),
 'E4-C5': ('PROPIA (Ord. 4-17 4.4.2.3)', 'Desembarco por la popa-costado con 4 prácticos en el borde de popa.'),
 'H1-C5': ('PROPIA (Ord. 4-17 6.1.1)', 'Recuperar a un hombre al agua con el brazo articulado (0,12 t izadas).'),
 'I1': ('PROHIBIDA: ejemplo de lo que NO hay que hacer', 'Consumir solo de un tanque de combustible (estribor 100 %, babor 10 %): muestra la escora permanente que se genera.'),
 'L0': ('REFERENCIA (no operativa)', 'Buque en rosca: punto de partida de todas las planillas.'),
}
NOMC = {'C2': 'salida de puerto con prácticos', 'C3': 'salida solo con tripulación', 'C5': 'llegada con prácticos (10 % de consumibles)', 'C6': 'llegada solo con tripulación',
 'C1': 'plena carga de diseño', 'C4': 'media carga', 'C7': 'ligera (rosca + tripulación)', 'C8': 'superficie libre máxima', 'E2-C1': 'embarco por el costado, 4 prácticos (sobre plena carga)',
 'E2-C5': 'embarco por el costado, 4 prácticos (sobre llegada)', 'E3-C5': 'embarco extremo, 8 prácticos juntos en el borde', 'E4-C5': 'desembarco por popa, 4 prácticos',
 'H1-C5': 'hombre al agua', 'I1': 'combustible desparejo (PROHIBIDA)', 'L0': 'buque en rosca (referencia)'}
KNOM = {'K1': 'GM corregida por superficie libre', 'K2': 'GZ a 30°', 'K3': 'Ángulo del GZ máximo', 'K4': 'Área bajo GZ de 0 a 30°', 'K5': 'Área bajo GZ de 30° a 40°', 'K6': 'Área bajo GZ de 0 a 40° (IS Code)',
 'K7': 'Criterio meteorológico', 'K8': 'Ángulo de inundación θf', 'K9': 'Escora estática por personas o izado'}
ROSCA = {r['item'] for r in D.ITEMS if r['cond'] == 'L0'}

def interp1(x, xs, ys):
    return float(np.interp(x, xs, ys))
def kmt_tabla(delta, lcg):
    # bilineal sobre calados_delta_lcg.csv (Delta, LCG)
    ds = sorted(set(fl(r['Delta_t']) for r in D.CAL)); ls = sorted(set(fl(r['LCG']) for r in D.CAL))
    def g(dd, ll, k):
        for r in D.CAL:
            if abs(fl(r['Delta_t']) - dd) < 1e-9 and abs(fl(r['LCG']) - ll) < 1e-9: return fl(r[k])
        return float('nan')
    out = {}
    for k in ('KMt', 'T_m', 'Tpp', 'Tpr', 'asiento_cm'):
        col = []
        for dd in ds:
            vl = [g(dd, ll, k) for ll in ls]; ok = [(a, b) for a, b in zip(ls, vl) if not math.isnan(b)]
            col.append(np.interp(lcg, [a for a, _ in ok], [b for _, b in ok]) if ok else float('nan'))
        ok = [(a, b) for a, b in zip(ds, col) if not math.isnan(b)]
        out[k] = float(np.interp(delta, [a for a, _ in ok], [b for _, b in ok]))
    return out

def crit_rows(cond):
    return [r for r in D.CRIT if r['cond'] == cond and r['var'] == 'A']
def theta(cond):
    th = {}
    for r in crit_rows(cond):
        if r['K'] == 'K8':
            m = re.search(r'thf ([\d.]+)', r['obtenido']); th['f'] = float(m.group(1)) if m else float('nan')
            m = re.search(r'borde cubierta ([\d.]+)', r['obtenido']); th['cub'] = float(m.group(1)) if m else float('nan')
        if r['K'] == 'K9':
            m = re.search(r'borde se sumerge a ([\d.]+)', r['obtenido']); th['cub'] = float(m.group(1)) if m else th.get('cub', float('nan'))
    if 'cub' not in th or math.isnan(th.get('cub', float('nan'))):
        for r in D.INUND:
            if r['cond'] == cond and r['id'].startswith('BORDE'): th['cub'] = fl(r['phi_inund'])
    return th

def hoja_pesos(cond):
    its = [r for r in D.ITEMS if r['cond'] == cond]
    ros = [r for r in its if r['item'] in ROSCA and not r['item'].startswith('TQ')]
    grp = {'A': [], 'B': [], 'C': []}
    for r in its:
        n = r['item']
        if n.startswith('-P') and 'no a bordo' in n: grp['A'].append(r)
        elif n.startswith('-P') and 'butaca' in n: grp['B'].append(r)
        elif n.startswith('+P'): grp['C'].append(r)
    gl = [r for g in grp.values() for r in g]
    otros = [r for r in its if r not in ros and r not in gl]
    def agg(rs):
        m = sum(fl(r['masa_t']) for r in rs)
        return m, sum(fl(r['masa_t']) * fl(r['x']) for r in rs) / m, sum(fl(r['masa_t']) * fl(r['y']) for r in rs) / m, sum(fl(r['masa_t']) * fl(r['z']) for r in rs) / m, sum(fl(r['rho_iT_t_m']) for r in rs)
    rows = []; tot = [0, 0, 0, 0, 0]
    m, x, y, z, s = agg(ros); rows.append(['Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %)', f(m), f(x), f(y, 3), f(z), '–'])
    TIT = {'A': 'Descuento: prácticos que no embarcan', 'B': 'Descuento: prácticos que dejan su butaca', 'C': 'Prácticos de pie en el borde'}
    for g, rs in grp.items():
        if rs:
            mg, xg_, yg_, zg_, _ = agg(rs)
            rows.append([f"{TIT[g]} ({len(rs)} × {f(abs(fl(rs[0]['masa_t'])), 3)} t)", f(mg), f(xg_), f(yg_), f(zg_), '–'])
    for r in otros:
        nm = r['item'].replace('TQ ', 'Tanque ').replace('_', ' ').replace(' [agregado v13]', '')
        nm = nm[0].upper() + nm[1:]
        rows.append([nm, f(fl(r['masa_t'])), f(fl(r['x'])), f(fl(r['y'])), f(fl(r['z'])), (f(fl(r['rho_iT_t_m'])) if fl(r['rho_iT_t_m']) else '–')])
    M = sum(fl(r['masa_t']) for r in its)
    xg = sum(fl(r['masa_t']) * fl(r['x']) for r in its) / M; yg = sum(fl(r['masa_t']) * fl(r['y']) for r in its) / M; zg = sum(fl(r['masa_t']) * fl(r['z']) for r in its) / M
    S = sum(fl(r['rho_iT_t_m']) for r in its)
    rows.append(['**TOTAL (Δ)**', f"**{f(M)}**", f"**{f(xg)}**", f"**{f(yg)}**", f"**{f(zg)}**", f"**{f(S)}**"])
    return rows, (M, xg, yg, zg, S), len(ros), m

# ------------------------------------------------------------------------------------------------ CARATULA
w("CARATULA|Universidad: [completar]|Cátedra y docentes: [completar]|Alumna: Ana [completar apellido]|Legajo: [completar]|Buque: lancha de prácticos de 21 m, puerto de asiento Bahía Blanca [completar nombre del buque, matrícula y señal distintiva]|Armador: [completar]|Astillero: [completar]|Año de construcción: [completar]|Versión del cuadernillo: 0 (proyecto sobre C0 v14; sin buque construido)|Fecha de emisión: 9 de diciembre de 2026|Etapa: C1 – Cuadernillo de Estabilidad|Herramientas: programas propios en Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación|Estado: borrador para revisión de la cátedra; no es documento oficial aprobado por la Prefectura")
w()
w("# Índice"); w("INDICE"); w()

# ------------------------------------------------------------------------------------------------ LEEME
w("# Cómo usar este cuadernillo (lea esto primero)")
w("Este cuadernillo es el manual de estabilidad de la lancha de prácticos. Está escrito para el Capitán y la tripulación: dice cuánta carga se puede llevar, dónde conviene ponerla, qué aberturas hay que cerrar y cuándo no se debe zarpar. Las secciones siguen el orden pedido por la consigna (a a m) y cada hoja de condición de carga se puede leer sola. Las secciones redactadas para la cátedra y no para la tripulación (1.5, 11, 12 y 13.3) llevan el rótulo “(para la cátedra)” en el índice.")
w("**Las seis reglas que hay que recordar** (cada una se explica y se justifica en la sección indicada):")
w("- **Cierre todo antes de zarpar.** Puertas y ventanas estancas, tapas de escotillas, tapa del llenado y del venteo del combustible y ventilaciones (sección 4 y 5). Nada de esto se moja hasta una escora de 72° o más, pero solo si está cerrado.")
w("- **Alterne los tanques de combustible.** Consumir de un solo lado deja una escora permanente de 3° con 90 % de diferencia; la diferencia entre bandas no debe pasar el 30 % de un tanque (sección 4.2).")
w("- **Embarco por el costado: máximo 4 prácticos esperando en una misma banda.** No junte a toda la gente en un borde (sección 4.3).")
w("- **Verifique cada carga nueva con la planilla** de la sección 6 (hay una planilla en blanco en el Anexo A y una tarjeta de bolsillo en el Anexo B): el GM corregido debe ser de **2,30 m o más**, **o** el KG virtual debe quedar al menos 0,10 m por debajo del KG límite seguro de la tabla 8.1; cualquiera de las dos condiciones basta. Valen para Δ de 26 a 35 t y LCG de 8,0 a 8,8 m. Si no cumple, no salga.")
w("- **No cargue más de 0,5 t en cubierta o en el techo** sin recalcular (sección 6.4).")
w("- **Desplazamiento máximo de servicio: 34,4 t** (calado medio 0,974 m). El francobordo en proa nunca debe ser menor que 1 692 mm (sección 3). En agua dulce (Río de la Plata) el mismo peso hace calar ≈ 1,1 cm más: Δ_dulce = 0,9756 × Δ_mar (sección 3.4).")
w("Importante: esta lancha tiene **estabilidad inicial muy alta** (GM de 2,4 a 2,9 m). No es un problema de seguridad contra el vuelco, pero significa balances rápidos (período de rolido de unos 4 s, referencia / orden de magnitud) y poco confort con mar de costado. El límite que realmente manda en este buque es el criterio meteorológico (viento y balance), no el GM inicial.")
w("**Estado del documento.** Es un cuadernillo de proyecto: el buque no está construido, el peso en rosca es el estimado de la etapa C0 (versión v14: motores D16 MH con reductor ZF 2050 A, ejes paralelos a crujía y túneles parciales de hélice en el casco) y la prueba de inclinación de la sección 11 es virtual. Lo que depende de datos o aprobaciones que todavía faltan está marcado **[NV]** (no verificado contra el texto original) o **[EST]** (estimado) y se reúne en la sección 13.")
w()

# ------------------------------------------------------------------------------------------------ SIMBOLOGIA
w("# Cuadro de simbología, unidades y rótulos")
w("Sistema Internacional. Los ángulos están en grados, los pesos en toneladas (1 t = 9,807 kN), las longitudes en metros salvo que se indique. Convención de signos: **escora positiva a estribor; asiento positivo por popa**. Todas las posiciones se miden desde la perpendicular de popa (Ppp, x = 0, coincide con el espejo a la altura de la flotación; cuaderna 0), positivas hacia proa; y positiva a estribor; z desde la línea base (cara superior de la quilla en su punto más bajo; z = 0).")
tabla('Simbología', ['Símbolo', 'Significado', 'Unidad'], [
 ['LOA / Lw', 'Eslora total (21,00) / eslora en la flotación (19,50, Ppp a Ppr)', 'm'],
 ['Ppp / Ppr', 'Perpendicular de popa (x = 0) / de proa (x = 19,500)', 'm'],
 ['L, D_FB', 'Eslora y puntal de francobordo (OM 5/03): 19,913 m y 2,461 m', 'm'],
 ['FWA, línea D', 'Corrimiento por agua dulce (11 mm) y la línea “D” de la marca de francobordo', 'mm'],
 ['B / D_tr', 'Manga máxima 6,00 m / puntal de trazado mínimo 2,45 m', 'm'],
 ['Túnel de hélice', 'Vacío parcial del casco sobre cada hélice (d/D 4 %, p 15 %, rampa 12°): no tiene agua en su interior a efectos de flotabilidad; ver 1.1 y 1.3', '–'],
 ['T, Tpp, Tpr', 'Calado medio (en Lw/2), en Ppp y en Ppr', 'm'],
 ['d_a, d_f', 'Calados leídos en las marcas de popa (x = 0) y de proa (x = 16,00)', 'm'],
 ['t', 'Asiento = Tpp − Tpr (positivo por popa)', 'm'],
 ['Δ', 'Desplazamiento (peso total del buque en la condición)', 't'],
 ['∇', 'Volumen sumergido (Δ/ρ)', 'm³'],
 ['ρ', 'Densidad del agua: 1,025 (mar) / 1,000 (dulce)', 't/m³'],
 ['LCG, TCG, KG', 'Centro de gravedad: longitudinal desde Ppp, transversal (+ estribor), vertical desde línea base', 'm'],
 ['LCB, KB, LCF', 'Centro de carena (long., vert.) y centro de flotación (long.)', 'm'],
 ['KMt, KML', 'Altura del metacentro transversal / longitudinal sobre la línea base', 'm'],
 ['GMs, GMc', 'Altura metacéntrica sólida (KMt − KG) / corregida por superficie libre (KMt − KGv): valor canónico del cuadernillo, con el KMt del programa propio', 'm'],
 ['GM(GZ)', 'GM por pendiente de la curva GZ (ajuste 1–3°): difiere hasta ±1 % del canónico; solo de control', 'm'],
 ['ρ·iT', 'Momento de superficie libre de un tanque (densidad × inercia de su superficie libre)', 't·m'],
 ['KGv', 'KG virtual = KG + Σ(ρ·iT)/Δ (corrección por superficie libre)', 'm'],
 ['GZ, KN', 'Brazo adrizante; KN = brazo respecto del punto K (curvas cruzadas); GZ = KN − KGv·sen φ − TCG·cos φ', 'm'],
 ['φ, θ', 'Ángulo de escora', '°'],
 ['θ borde, θf', 'Ángulo al que se sumerge el borde de cubierta / ángulo de inundación (abertura no estanca más baja)', '°'],
 ['TPC, MTC', 'Toneladas por cm de inmersión / momento para variar el asiento 1 cm', 't/cm; t·m/cm'],
 ['Awp', 'Área de la flotación', 'm²'],
 ['K1 a K9', 'Criterios de estabilidad verificados (sección 6.1)', '–'],
 ['Hs', 'Altura significativa de ola', 'm'],
 ['[NV]', 'No verificado: depende de un texto o aprobación que no se pudo leer o confirmar', '–'],
 ['[EST]', 'Estimado: supuesto de proyecto sin fuente o ficha que lo respalde', '–'],
 ['Referencia / orden de magnitud', 'Resultado con ~30 % de error o regresión con R² < 0,8: solo orienta, no es dato de diseño', '–'],
], 'simb')
w("**Regla sobre regresiones (alumna, 2026-12-05).** Ninguna cifra de este cuadernillo sale de una regresión: todas provienen de la geometría del casco (integración numérica), de aritmética de pesos o de fórmulas normativas. La única recta ajustada es la de la prueba de inclinación (sección 11; n = 9, φ de 0 a 3,5°, R² = 0,999987), que es el procedimiento de la Ordenanza 2/16 y no un dato de diseño.")
w()

# ------------------------------------------------------------------------------------------------ RESUMEN
w("# Resumen ejecutivo")
w("Se verifica la estabilidad intacta de una lancha de prácticos de 21 m (8 prácticos + 3 tripulantes, 21 kn, 300 MN) en 18 condiciones de carga, con libre trimado, y se calculan francobordo, marcas de calado, ángulos de inundación, curvas cruzadas, KG límite, una prueba de inclinación virtual y, de forma voluntaria, la estabilidad con avería. **Maxsurf Stability no estuvo disponible**: todos los cálculos se hicieron con un programa propio en Python (sección 1.5), validado contra casos analíticos y contra un segundo programa independiente.")
tabla('Resultados principales', ['Tema', 'Resultado', 'Sección'], [
 ['Desplazamiento de plena carga (C1)', f"Δ = {f(fl(D.RES['C1']['W']))} t; T medio {f(fl(D.RES['C1']['T']))} m; KG {f(fl(D.RES['C1']['KG']))} m; LCG {f(fl(D.RES['C1']['LCG']))} m", '7'],
 ['Criterios de estabilidad K1 a K9', '**Cumplen en las 18 condiciones** (variante A, casco hasta la cubierta); 0 incumplimientos en 144 verificaciones (K1–K6 y K8 en las 18 condiciones = 126; K7 en las 9 condiciones de desplazamiento; K9 en las 9 con personas movidas, izado o combustible desparejo); también en agua dulce', '6, 7'],
 ['GM corregido', f"mínimo operativo {f(min(fl(r['obtenido'].split()[0]) for r in D.CRIT if r['K']=='K1' and r['var']=='A' and r['cond'] not in ('I1','L0')))} m (E3-C5, límite extremo); C5 (llegada) 2,506 m (KMt propio − KGv); exigido 0,15 m", '7'],
 ['Regla operativa de la tripulación', 'GMc ≥ 2,30 m **o** KGv ≤ KG límite seguro(Δ) − 0,10 m (Δ 26–35 t, LCG 8,0–8,8 m)', '6.2, 8'],
 ['KG límite seguro (criterio meteorológico K7)', 'de 2,45 m (26 t) a 2,59 m (35 t), el menor sobre LCG 8,0–8,8 m y ρ 1,000–1,025; KG virtual operativo máximo 1,826 m', '8'],
 ['Agua dulce (ρ 1,000)', 'Δ_dulce = 0,9756 Δ_mar; calado +1,1 cm; línea “D” a 11 mm; K1–K9 cumplen (144/144)', '3.4, 6.5'],
 ['Ángulos de inundación', 'borde de cubierta 31,6–33,1°; abertura no estanca más baja (llenado de combustible, asiento libre) 74,4–84,9°', '5'],
 ['Francobordo mínimo OM 5/03', 'Fb geométrico 323,6 mm; rige Ord. 4-17 4.3.1.2: 1 692,5 mm en Ppr; real 2 126 mm en plena carga (1,26×)', '3'],
 ['Avería (HSC 2.6 / 2.15, voluntaria)', 'cumple con margen en 36 casos de servicio; Hs post-avería declarado: 1,5 m (cálculo 1,61–1,68 m; limitación operativa, ver sección 12)', '12'],
 ['Prueba de inclinación (virtual, OM 2/16)', 'KG de rosca recuperado 1,767 m vs 1,765 m (C0 v14); σ(KG) 0,025 m', '11'],
], 'clave')
w("**Lo que falta** (detallado en la sección 13): el texto completo de la Ordenanza 29/71, la aprobación de la Prefectura del criterio alternativo de estabilidad (Ord. 1/16, Agregado 2, 1.2.2, eslora < 24 m) y del apartamiento de la marca de francobordo, los datos de identificación del buque, la prueba de inclinación real y la corrida final en Maxsurf Stability.")
w()

# ------------------------------------------------------------------------------------------------ 0 Hoja de cambios
w("# 0. Carátula y registro de cambios")
w("La carátula identifica el documento y el buque. La tabla siguiente registra los cambios introducidos en el buque que den origen a una versión revisada del cuadernillo (consigna 6a). Toda modificación de pesos, de la posición de tanques o aberturas, o del casco obliga a recalcular las hojas afectadas y a emitir una versión nueva.")
tabla('Registro de cambios del cuadernillo', ['Versión', 'Fecha', 'Cambio introducido en el buque o en el cálculo', 'Hojas afectadas', 'Aprobó'],
      [['0', '2026-12-09', 'Emisión de proyecto sobre C0 v14: motores D16 MH con reductor ZF 2050 A (+1,10 t), ejes paralelos a crujía, túneles parciales de hélice (vacío de 0,429 m³), hélices Ø 1,00 m; Δ de plena carga 34,404 t (la emisión del 2026-12-06 sobre C0 v13, Δ 32,908 t, queda reemplazada; Anexo C)', 'Todas', '[completar]'],
       ['1', '[completar]', 'Peso en rosca y centro de gravedad según la prueba de inclinación real', '7, 8, 11', '[completar]'],
       ['2', '[completar]', '[completar]', '[completar]', '[completar]']], 'cambios')

# ------------------------------------------------------------------------------------------------ 1 Datos generales
w("# 1. Datos generales del buque (consigna 6b)")
w("## 1.1 Identificación y servicio")
tabla('Identificación del buque', ['Dato', 'Valor'], [
 ['Nombre / matrícula / señal distintiva', '[completar]'], ['Tipo y servicio', 'Lancha de prácticos (traslado de prácticos y personal calificado; Ordenanza 4-17 DPSN PNA)'],
 ['Navegación', 'Marítima, costera: Bahía Blanca y Río de la Plata (exterior). Zona y clase: [completar según la Prefectura]'], ['Puerto de asiento', 'Bahía Blanca (opera también en el Río de la Plata)'],
 ['Armador / astillero / año / lugar de construcción', '[completar]'], ['Material del casco', 'Aluminio; casco de pantoques duros (fondo en V, rocker), cubierta principal continua sin borda; casilla de timonera'],
 ['Capacidad', '8 prácticos + 3 tripulantes = 11 personas (95 kg por práctico con equipo; 85 kg por tripulante [EST])'],
 ['Velocidad y autonomía', '21 kn de servicio; 300 MN de autonomía (4 315 L útiles de combustible; 367 MN calculadas, 306 MN con reserva de 20 %, referencia / orden de magnitud: banda 363–381 MN)'], ['Propulsión', '2 motores D16 MH (551 kW c/u a 1 900 rpm [NV: rating]; MCR requerida 1 118 kW), reductor ZF 2050 A, **ejes paralelos a crujía** (y = ±1,10 m), 2 hélices de 5 palas Ø 1,00 m de paso fijo (Ae/A0 0,90; P/D 1,076; 770 rpm) en **túneles parciales** del casco (d/D 4 %, rampa 12°); decisión de Ana, A4-175 y A3-192'],
 ['Normativa de referencia', 'Ord. 4-17 PNA; Ord. 1/16 (estabilidad), 2/16 (rosca/inclinación), 5/03 (francobordo), 29/71 (marcas); HSC Code 2000 (Anexo 8, monocasco) como criterio alternativo'],
], 'ident')
w("## 1.2 Dimensiones principales")
tabla('Dimensiones principales (C0, versión v14)', ['Magnitud', 'Valor', 'Observación'], [
 ['Eslora total LOA', '21,00 m', ''], ['Eslora en la flotación Lw', '19,50 m', 'Ppp x = 0,000; Ppr x = 19,500'], ['Manga máxima B', '6,00 m', ''],
 ['Puntal de trazado D_tr', '2,45 m (mínimo, en x = 9,75 m); cubierta en el costado 2,455 m', 'z de cubierta 2,55 m en el espejo, 3,05 m en Ppr'],
 ['Calado medio de plena carga', '0,974 m (Tpp 1,023; Tpr 0,924)', 'asiento 9,9 cm por popa (programa propio, valor canónico; A3 obtiene 10,0 cm con su cadena de arreglo; A4-181)'],
 ['Desplazamiento de plena carga', '34,404 t (∇ = 33,565 m³)', 'ρ = 1,025 t/m³; casco con el vacío de los túneles'], ['Desplazamiento en rosca (estimado)', '28,609 t; LCG 8,580 m; KG 1,765 m', 'incluye margen de diseño del 15 % (3,73 t) [EST]'],
], 'dim')
w("## 1.3 Apéndices, espesor de casco y volúmenes incluidos en los cálculos")
ap = D.rd(os.path.join(D.S3, 'apendices.csv'))
rows = []
for r in ap:
    if fl(r['cantidad']) > 0:
        nm_ = r['nombre'].strip('"'); y_ = fl(r['y'])
        if 'Helice' in nm_: nm_ = 'Hélice 5 palas Ø 1,00 m, paso fijo (el volumen del archivo de A3 es el de Ø 0,90 m: [EST], efecto < 0,01 m³)'
        if 'Timon' in nm_: nm_ = 'Timón compensado (x de mecha 0,40)'; y_ = 1.10
        if 'Soporte' in nm_: nm_ = 'Arbotante / botella de eje (x 1,875)'
        rows.append([nm_.replace('Eje de cola expuesto D 90 mm (x 1.3-3.66)', 'Eje de cola expuesto Ø 105 mm (x 1,3–3,66)'), r['cantidad'], f(fl(r['volumen_unit_m3']), 4), f(fl(r['volumen_total_m3']), 4), f"{f(fl(r['x']))} / ±{f(y_)} / {f(fl(r['z']))}"])
tot = sum(fl(r['volumen_total_m3']) for r in ap)
rows.append(['**Total apéndices**', '', '', f"**{f(tot, 4)}**", ''])
tabla('Apéndices (volumen y centro de volumen; todos [EST ±50 %], C2 fija su geometría)', ['Apéndice', 'Cant.', 'V unit. [m³]', 'V total [m³]', 'x / y / z del centro [m]'], rows, 'apend')
w("No hay quillas de alivio ni spray rails (pantoque duro sin quilla de balance); el cintón y las defensas están a nivel de cubierta, sobre la flotación y no estancos: no se incluyen en los brazos adrizantes. El **espesor del forro** considerado es de 6 mm [EST] (volumen 0,49 m³, +1,46 % de ∇). Los cálculos usan el casco **moldeado** (sin forro ni apéndices): incluir forro y apéndices baja el calado entre 0,81 y 0,84 cm y cambia KN en 0,21 % o menos (efecto favorable, no incluido en el GZ). **Túneles de hélice:** son un vacío del casco (0,429 m³ los dos, d/D 4 %, p 15 %, rampa 12°, largo 2,99 m): el programa propio los resta de la geometría sumergida (hidrostáticas, KN, GZ) y los compartimentos de avería E1 y E2 se calculan sin ese volumen (permeables −0,34 y −0,072 m³; A4-177, A3-195). El cielo del túnel (z 0,770 m) queda 0,124 m bajo la flotación de la condición más liviana (C7): el túnel está siempre inundado y no abre al interior del casco (no es una abertura de inundación). Para calados menores de 0,77 m las tablas 9.1 (filas T 0,80 m y menores) incluyen el túnel como aire: aproximado y fuera del rango de servicio (todas las condiciones tienen T ≥ 0,88 m; A3-196). Las tablas hidrostáticas dan una columna aparte con ese Δ corregido [EST].")
w("El volumen de flotabilidad considerado para los brazos adrizantes es el del **casco hasta la cubierta** (variante A, rige). La casilla (44,0 m³) se incluyó solo como variante informativa B: ambas coinciden hasta una escora de unos 70°, porque la casilla (semiancho 1,6 m) recién se sumerge a esa escora; la variante A es la cota inferior.")
w("## 1.4 Nomenclatura y referencias")
w("Referencias de los centros de gravedad: **Ppp** (longitudinal, positivo a proa), **línea base** (vertical) y **crujía** (transversal, positivo a estribor). La Ppp coincide con la cuaderna 0 del arreglo general; las cuadernas están cada 0,5 m (cuaderna n en x = 0,5 n). El centro de flotación y de carena se miden desde Ppp. Escora positiva a estribor, asiento positivo por popa (en las hojas de condición un asiento negativo significa que la lancha está **aproada**, es decir, más sumergida por proa).")
w("## 1.5 Declaración de método y software de cálculo (para la cátedra)")
w("**Maxsurf Stability no estuvo disponible para este trabajo.** La consigna pide ese programa; en su lugar se usó un **programa propio escrito en Python**, que reproduce el procedimiento esencial: lee la geometría del casco (offsets), calcula para cada calado, asiento y escora el volumen sumergido y sus centros por integración numérica, y resuelve el **libre trimado** (el buque se acomoda a calado y asiento de equilibrio en cada escora). Cálculo de GZ = KN − KGv·sen φ − TCG·cos φ con la superficie libre de los tanques como KG virtual. Aberturas de inundación cargadas con sus coordenadas. Resultados reproducibles con los scripts de `entregables/C1/modelo/`.")
tabla('Software y validación', ['Concepto', 'Detalle'], [
 ['Herramientas utilizadas', 'Programas propios en Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación'],
 ['Programa', f"Programa propio `motor.py` (Python {platform.python_version()}, numpy {np.__version__}); versión de proyecto C1, 2026-12-06"],
 ['Método', 'Hidrostática por recorte del casco con el plano de flotación inclinado y trimado (Sutherland–Hodgman) e integración de Simpson sobre 1 601 secciones; libre trimado por Newton (calado y asiento) a cada escora; ángulo de asiento acotado a ±5° solo a escoras mayores de 70° (no entra en ningún criterio)'],
 ['Validación (casos analíticos)', 'Caja 10 × 4 × 3 m: GZ contra la fórmula de costados verticales, diferencia ≤ 5·10⁻¹⁴ m (φ ≤ 25°); cuña: KN contra el triángulo sumergido, ≤ 2·10⁻¹² m; trimado libre de caja idéntico al analítico; simetría KN(+20°) = −KN(−20°)'],
 ['Validación (contra C0)', 'Hidrostáticas contra el casco de C0: V ≤ 0,03 %, KMt ≤ 0,12 %; 18 condiciones dentro de ±0,5 % en T, KMt y GM (el asiento difiere ≈ 0,6 cm por la malla de 121 estaciones del cálculo de C0)'],
 ['Verificación independiente', 'Un segundo programa (distinto código y geometría) reprodujo hidrostáticas (≤ 0,45 %), KN y GZ (≤ 0,005 m; KN ≤ 0,2 %), criterios K1–K9 (≤ 0,7 %) y KG límite (≤ 0,010 m)'],
 ['Limitaciones', 'Casco moldeado; sin ensayos de apéndices; cálculo de avería sin etapas intermedias de inundación (sección 12); la corrida final en Maxsurf Stability debe hacerla la alumna con los offsets del modelo (`entregables/C1/modelo/LEEME_Maxsurf.md`)'],
], 'soft')
w("## 1.6 Conversión de unidades")
tabla('Factores de conversión', ['Para convertir', 'Multiplicar por', 'Para obtener'], [
 ['metros (m)', '3,2808', 'pies (ft)'], ['toneladas (t)', '9,80665', 'kilonewton (kN)'], ['toneladas (t)', '1 000', 'kilogramos (kg)'], ['toneladas (t)', '0,98421', 'toneladas largas (LT)'],
 ['nudos (kn)', '0,5144', 'metros por segundo (m/s)'], ['millas náuticas (MN)', '1,852', 'kilómetros (km)'], ['metros cúbicos (m³)', '1 000', 'litros (L)'], ['grados (°)', '0,017453', 'radianes (rad)'],
 ['t/m³ (agua de mar 1,025)', '1,000 en agua dulce', 'diferencia de densidad: +2,5 %'], ['Pascal (Pa)', '0,10197', 'kgf/m²'],
], 'conv')

# ------------------------------------------------------------------------------------------------ 2 AG y tanques
w("# 2. Arreglo general y tanques (consignas 6c y 6d)")
w("## 2.1 Arreglo general a la escala del cuadernillo")
w("Los planos del cuadernillo están en `entregables/C1/planos/` (DXF para AutoCAD y PDF vectorial en hoja A3 a escala 1:75). El plano 2 muestra el perfil y la planta de cubierta con escala gráfica, cotas de x y cuadernas, niveles de piso, una figura humana de 1,75 m, los tanques numerados (T1 a T8) y las aberturas de inundación numeradas, con su tabla de referencia. Es un plano de estabilidad (tanques y aberturas), no el arreglo general con espacios (alojamiento, puertas, escaleras): ese es el arreglo general de C0 (cuatro vistas, a 1:50, `entregables/C0/planos/`, versión v14), al que remite este cuadernillo; el plano 2 muestra además la traza de los túneles de hélice y de los ejes paralelos (y = ±1,10 m). En el PDF del informe cada plano ocupa una hoja A3 y se imprime a tamaño real (sin reducción).")
w("A3APAISADO")
w("VISTA3|entregables/C1/planos/C1_02_aberturas_tanques.png|Plano 2: perfil y planta de cubierta con tanques y aberturas de inundación. Hoja A3 a escala 1:75, tamaño real (vectorial: .pdf y .dxf).")
w()
w("VERTICAL")
w("## 2.2 Tanques: listado y capacidades")
w("Los tanques están numerados de popa a proa, empezando por el combustible. El volumen útil es el que se debe usar para cargar; el volumen bruto es el geométrico. Los tanques de combustible son dos tanques laterales integrales (uno por banda) de 2 157,5 L útiles cada uno (4 315 L en total).")
ut = {'TF_E': '2 157,5', 'TF_B': '2 157,5', 'TAD': '200', 'TAG': '100', 'TAN': '120', 'TAC_L': '120', 'TAC_S': 's/d', 'TSL': 's/d'}
rows = [[t['Nro'], t['id'], t['tipo'], t['banda'], f"{f(fl(t['x0']), 2)}–{f(fl(t['x1']), 2)}", f(fl(t['V_bruto_L']), 0).replace(',', ' ') if False else f"{int(fl(t['V_bruto_L']))}", ut[t['id']], f"{f(fl(t['cx']))} / {f(fl(t['cy']))} / {f(fl(t['cz']))}"] for t in D.TANQ]
tabla('Listado de tanques (número, tipo, volumen y centro de volumen)', ['Nº', 'Id', 'Tipo', 'Banda', 'x [m]', 'V bruto [L]', 'V útil [L]', 'Centro x / y / z [m]'], rows, 'tanques')
nota("En las hojas de condición el 100 % de un tanque de combustible es su volumen neto de 2 191 L (1,862 t con 0,85 t/m³); el volumen útil de 2 157,5 L es ese neto menos 1,5 % inutilizable. s/d: sin dato de volumen útil (tanques de aceite sucio y de sentinas/lodos). Los llenados de la superficie libre se calculan con la forma real del tanque dentro del casco.")
w("Tanques en perfil y planta: ver plano 2 (figura 2.1). Los tanques de agua dulce, grises y negras están en la sala de alojamiento (bajo el piso, x 10,3–12,2 m); los de combustible a ambos lados de la bodega auxiliar (x 2,5–5,15 m); el aceite al lado de ellos (x 3,55–4,15 m).")

# ------------------------------------------------------------------------------------------------ 3 Francobordo y marcas
w("# 3. Francobordo y marcas (consigna 6e)")
w("## 3.1 Francobordo mínimo reglamentario (OM 5/03, Apéndice I)")
w("El texto de la Ordenanza 5/03 (Apéndice I) se leyó sobre el PDF original. Aplica porque la eslora es de 18 m o más; la lancha **no está exenta de la Sección 7** aunque la Sección 4.2 la exima de marcas por no llevar carga ni pasajeros; la 4.4.2 deja el francobordo de las naves de gran velocidad a criterio de la Prefectura **[NV]**: por eso se verifica el valor geométrico (conservador) y se pintan las marcas. Parámetros:")
tabla('Parámetros de francobordo (OM 5/03, secciones 5.3 a 5.8)', ['Parámetro', 'Valor', 'Cómo se obtiene'], [
 ['Eslora de francobordo L', '**19,913 m**', 'mayor de (a) 0,96 de la eslora a 0,85 D = 0,96 × 20,390 = 19,574 m y (b) roda–eje de mecha = 20,313 − 0,400 = 19,913 m (5.3; sin cambio en v14: el casco exterior no cambia)'],
 ['Puntal de francobordo D_FB', '**2,461 m**', 'cubierta en el costado a mitad de L (2,455 m) + 6 mm de trancanil [EST] (5.7–5.8; la quilla no es plana: ±10 mm de D = ±1,3 mm de Fb)'],
 ['Perpendicular de proa / de popa / centro de L', 'x = 20,313 / 0,400 / 10,356 m', '5.4 y 5.5: centro de L a 53,1 % de Lw'],
 ['Cubierta de francobordo', 'Cubierta principal continua (sin borda; regala 0,10 m)', ''],
], 'fbpar')
eq(3.1, "Fb_{geom} = D_{FB} · L / (11,247 · L − 72,556) · 10^{3} = 2,461 · 19,913 / (11,247 · 19,913 − 72,556) · 10^{3} = 49,006 / 151,405 · 10^{3} = **323,6 mm**   (Ap. I 2.3, L < 24 m)")
eq(3.2, "H_{B} = 0,09 · L · (1 + L / (−270)) = 0,09 · 19,913 · (1 − 0,0737) = **1,660 m**   (altura mínima de proa, Ap. I 2.4.2)")
eq(3.3, "Fb_{4-17} = 75 · Lw + 230 = 75 · 19,50 + 230 = **1 692,5 mm** en Ppr   (Ord. 4-17 4.3.1.2, navegación costera)")
w("El Apéndice I no trae tabla ni correcciones para L < 24 m: el resultado es la fórmula (323,6 mm, sensibilidad 320–327 mm). Rige la Ordenanza 4-17: **1 692,5 mm es 5,2 veces el valor de la 5/03**.")
w("**Media carga y parámetros de forma (Ord. 4-17 4.3.1).** La 4.3.1.2 fija el francobordo mínimo en Ppr *a media carga*; la condición de media carga es C4 (2 108 mm en Ppr). Por prudencia se verifica en todas las condiciones (tabla {@fbreal}). La 4.3.1.1 pide Lw/∇^{1/3} > 4,2: 19,50 / 3,226 = 6,04 (cumple; ∇ = 33,565 m³). La 4.3.1.3 pide 3 < Lw/b < 5, con b = manga en flotación = 5,23 m a T = 0,974 m (5,31 m con el asiento de plena carga): Lw/b = 3,73 (3,67); cumple.")
rows = []
for c, tppr, nm in (('C1', 'Plena carga', 0), ('C2', 'Salida', 0), ('C4', 'Media carga', 0), ('C5', 'Llegada 10 %', 0), ('C7', 'Ligera', 0)):
    r = D.RES[c]; tpr = fl(r['Tpr']); fb = 3050 - tpr * 1000
    rows.append([c, tppr, f(fl(r['T'])), f(tpr), f(fb, 0).replace(',', ''), f"{fb/1692.5:.2f}".replace('.', ',') + '×'])
tabla('Francobordo real en Ppr (cubierta en Ppr z = 3,050 m) contra el mínimo de la 4-17 (1 692,5 mm)', ['Cond.', 'Descripción', 'T medio [m]', 'Tpr [m]', 'Fb en Ppr [mm]', 'Relación'], rows, 'fbreal')
nota("Tpr de la tabla canónica del programa propio (C1 v14, A4-181; A3 obtiene 0,927 m). Altura de proa 2.4.2 real en plena carga: 2,312 m = 1,39 × H_B. Fb real en el centro (x 10,36): 1 490 mm = 4,6 × Fb_geom.")
w("**Calado máximo de francobordo.** La Sección 7.1 establece que el calado de francobordo es el menor de varios límites. Los valores numéricos son:")
fig('entregables/C1/informe/figuras/calados_limites.png', 14.5, 'Límites de calado: estabilidad y compartimentado no limitan; limita la regla de proa de la Ord. 4-17 (1,357 m a asiento 0; 1,407 m con el asiento de plena carga).')
w("- Regla de proa Ord. 4-17: **1,357 m a asiento 0** (1,407 m con 9,9 cm de asiento por popa; con asiento por proa baja más).")
w("- Estabilidad: ninguna condición limita el calado hasta 1,40 m (Δ ≈ 69 t; el KG límite sigue en 2,69 m o más); compartimentado: cumple hasta el calado de 1,10 m probado (se usó Δ = 44,09 t de la versión anterior de la corrida, algo mayor que los 43,6 t que da la tabla 9.1 con el túnel: conservador; A4-183).")
w("- Plena carga C1: **0,974 m**: margen de 0,383 m (asiento 0) respecto de la regla de proa. Propuesta: asignar como calado de francobordo el de proyecto de plena carga **T_LL = 0,970 m medido en x = 10,36 m** (calado de C1 en el centro de L: 1,023 − 0,099 × 10,356/19,5 = 0,970 m; A3, francobordo_141), que da un francobordo asignado de **1 490 mm**, y declarar que no se debe superar. El calado medio de C1 (0,974 m) se mide en Lw/2 = 9,75 m y es otra cosa; el embarco (E2-C1, E3-C1: 0,977–0,979 m) es una situación transitoria de maniobra, sin carga adicional. En las marcas, T_LL en C1 corresponde a d_a = 1,023 m y d_f = 0,942 m (lancha en el asiento libre de C1); con asiento 0 se lee 0,970 m en ambas. **Pendiente de A3 (A3-207): revalidar la línea FB con T = 0,974 m**; la cifra 0,970 m sale del cálculo directo con el Tpp/Tpr de A4. Asignar el francobordo mínimo geométrico pondría el disco a 2,14 m de la base, casi a nivel de cubierta, lo que no tiene sentido para una lancha de planeo.")
w("## 3.2 Marca de francobordo")
w("Se propone **una marca a cada banda en x = 10,356 m** (centro de L, OM 5/03 8.3–8.4 y Anexo 1): disco de Ø 300 mm con trazo de 25 mm, cortado por una línea horizontal de 450 × 25 mm con su borde superior por el centro del disco, que va a **z = 0,970 m** (T_LL); línea de cubierta de 300 × 25 mm con su borde superior en z = 2,455 m (cubierta en el costado), pintada sobre el cintón; las líneas de carga de 230 × 25 mm a 350 mm del centro del disco (Anexo 1). El cintón (de cubierta −0,45 m a +0,05 m) no interfiere con el disco.")
w("**Apartamiento a gestionar.** El HSC 2.9 (anillo en la abscisa del centro de flotación, x = 7,78 m) caería donde la flotación toca el pantoque (18 mm sobre él): el anillo quedaría 108 mm por debajo del pantoque, sobre el fondo en V. En x = 10,36 m el borde inferior del anillo queda 5 mm sobre el pantoque: sin conflicto. Se pide a la Prefectura el apartamiento del HSC 2.9.2.1 **[NV: aprobación de la Prefectura]**; si exigiera ambas marcas, serían dos juegos separados 2,64 m.")
w("**Línea de agua dulce “D”.** La lancha navega en el Río de la Plata (agua dulce o salobre): la marca lleva la línea “D” (OM 5/03 6.2 y 8.5.5), con su borde superior **11 mm por encima** del borde superior de la línea FB (z = 0,981 m); el cálculo está en la sección 3.4 y el dibujo, en el detalle A del plano 1.")
w("## 3.3 Marcas de calado y fórmulas de transposición (Ord. 29/71)")
w("Las marcas de calado se pintan a cada banda, con cifras de 0,10 m de alto (el borde inferior de la cifra marca el calado, en decímetros) y se leen desde la línea base. **No se propone marca al centro**: la Ordenanza 29/71 no la pide “si corresponde” y no sería legible (a x 9,75 m el pantoque está a z = 0,842 m y la flotación, a 0,97 m, cae sobre el fondo en V). La ubicación definitiva y el tamaño de las letras dependen del **texto completo de la 29/71 [NV]**, que no se pudo obtener (se usó lo verificado de los arts. 3–5 y 8 según F33/F44).")
tabla('Marcas de calado: posición de cada cifra', ['Marca', 'Cifra (dm)', 'Calado [m]', 'x desde Ppp [m]', '|y| [m]', 'Distancia a Ppr [m]'], [
 ['Popa (espejo, inclinado 4°)', '8, 10, 12, 14', '0,8 a 1,4', '0,00 (±0,03)', '0,90', '19,50'],
 ['Proa (costado)', '10, 12, 14', '1,0 a 1,4', '16,00', 'sobre el costado: 1,14 / 1,30 / 1,45 (cifras 10 / 12 / 14)', '3,50'],
], 'marcas')
nota("En x = 16,00 m el pantoque está a z = 0,816 m: la cifra 8 de proa quedaría bajo el pantoque y no se usa. La marca de proa está retrasada respecto de Ppr (3,5 m) porque la flotación queda por debajo de la raíz de la roda. Las hélices (Ø 1,00 m, centro a z 0,230 m) tienen su punta inferior a z = −0,27 m, **0,26 m bajo la línea base** (dentro del túnel parcial): el calado a punta de hélice es la lectura + 0,27 m (calado navegacional de plena carga ≈ 1,28 m con el asiento de C1; A4-176). En proa, la flotación de plena carga a x = 16 m (0,942 m) queda **bajo la cifra 10** (z 1,00 m): para C1 la lectura de proa se estima entre el pantoque y esa cifra; se recomienda el indicador de calados del HSC 2.7.8 como respaldo [EST].")
w("**Nombre, matrícula y puerto** (29/71 arts. 3–5, E = LOA = 21 m, tramo de 20 a 50 m): letras de 0,15 m y números de 0,07 m, color a definir (blanco sobre fondo oscuro o negro sobre claro). Nombre en el espejo (z 1,88–2,03 m, centrado) y en ambas amuras (x 15,2–15,9 m, z 1,80–1,95 m); puerto debajo del nombre en el espejo (0,12 m [EST]); matrícula en ambas aletas (x 1,2–1,5 m, z 1,70–1,77 m). IRAM 4503 y los arts. 2 y 8 completos **[NV]**.")
w("A3APAISADO")
w("VISTA3|entregables/C1/planos/C1_01_marcado_francobordo.png|Plano 1: perfil con marcas de calado, marca de francobordo con línea D, letras y transposición. Hoja A3 a escala 1:75, tamaño real (vectorial: .pdf y .dxf).")
w()
w("VERTICAL")
w("**Transposición de calados.** Sean d_a la lectura en la marca de popa (x = 0) y d_f la lectura en la marca de proa (x = 16,00 m), ambas desde la línea base, promediadas entre bandas:")
eq(3.4, "Tpp = d_a ;   Tpr = d_a + (Lw / 16,00) · (d_f − d_a) = d_a + 1,21875 · (d_f − d_a) ;   T = (Tpp + Tpr) / 2 ;   t = Tpp − Tpr")
eq(3.5, "d_f = Tpp − (16,00 / Lw) · t = Tpp − 0,82051 · t     (inversa: de las perpendiculares a la marca de proa)")
eq(3.6, "Δ = Δ_{tab}(T) + 100 · t · TPC · (Lw/2 − LCF) / Lw     (t en m, TPC en t/cm, LCF en m desde Ppp; primera corrección de asiento)")
w("La extrapolación a Ppr amplifica 1,22 veces el error de lectura de proa. El rocker de la quilla (0,342 m en el espejo) no cambia las fórmulas, porque las escalas se leen desde la línea base y no desde la quilla local; la inclinación del espejo agrega ≤ 0,03 m en x y es despreciable. Con escora, **lea ambas bandas y promedie**. Las marcas solo sirven con la lancha parada o a menos de 3 kn: en planeo no son legibles. Para entrar a las tablas con un desplazamiento exacto es mejor la **tabla Δ–LCG de la sección 9.2** que la corrección de primer orden (esta última reproduce Δ con −0,05 % en C1 y −0,10 % en C5).")
rr = D.RES['C1']
w(f"**Comprobación (plena carga C1):** Tpp = 1,023 m y Tpr = 0,924 m dan d_f = 1,023 − 0,82051 × (+0,099) = 0,942 m; con d_a = 1,023 y d_f = 0,942 se recupera Tpr = 1,023 + 1,21875 × (0,942 − 1,023) = 0,924 m.")
w("## 3.4 Navegación en agua dulce (Río de la Plata)")
w("Con la misma carga (mismo Δ y mismo LCG), en agua dulce (ρ = 1,000 t/m³) el volumen sumergido es 2,5 % mayor que en agua de mar (ρ = 1,025 t/m³) y el calado medio aumenta ≈ 1,1 cm. Todas las tablas del cuadernillo están en agua de mar; para agua dulce se aplican las reglas siguientes. Los valores salen del programa propio (A4-118, `calculos/agente4/c1_salida/c1_a118.txt`).")
tpc1 = 0.771; fwa = fl(D.RES['C1']['W']) / (40 * tpc1) * 10
eq(3.7, f"FWA = Δ / (40 · TPC) = {f(fl(D.RES['C1']['W']))} / (40 · {f(tpc1)}) = {f(fwa / 10, 2)} cm = **{f(fwa, 0)} mm**   (OM 5/03 6.2; Δ y TPC de C1 en agua de mar, a T_LL)")
eq(3.8, "Δ_{dulce} = Δ_{mar} · (1,000 / 1,025) = 0,9756 · Δ_{mar}   (mismo volumen sumergido)")
w("Control físico: con el mismo Δ de 34,404 t en agua dulce el calado medio sube de 0,974 a 0,985 m (+1,16 cm), coincidente con el FWA de 11 mm (11,2 mm calculados). A la línea “D” (T_LL + 11 mm) se carga, por lo tanto, **el mismo Δ de servicio de 34,4 t**: no hay pérdida de carga útil en agua dulce.")
dl_ = dulce_tabla()
rows = []
for cid, tm, td, dt, tprd, rest in dl_:
    ast = rest[0].split('/'); fb = rest[1].split('/'); kmt = rest[2].split('/'); gm = rest[3].split('/'); th = rest[4].split('/')
    rows.append([cid, tm.replace('.', ','), td.replace('.', ','), dt.replace('.', ','), tprd.replace('.', ','), f"{fb[0]} / {fb[1]}", f"{gm[0].replace('.', ',')} / {gm[1].replace('.', ',')}", f"{th[0].replace('.', ',')} / {th[1].replace('.', ',')}"])
tabla('Misma carga en agua de mar y en agua dulce (mar / dulce): calados, francobordo en Ppr, GM corregido y ángulo de inundación', ['Cond.', 'T mar [m]', 'T dulce [m]', 'ΔT [cm]', 'Tpr dulce [m]', 'Fb Ppr [mm]', 'GMc [m]', 'θf [°]'], rows, 'dulce')
w("En agua dulce el francobordo en Ppr baja 13–15 mm (mínimo 2 070 mm en C5 y 2 038 mm en E3-C5, límite extremo, contra 1 692,5 mm exigidos), el KMt sube 0,007–0,016 m (el GM mejora), las áreas de GZ y el margen del criterio meteorológico bajan muy poco y el ángulo de inundación baja ≈ 1° (mínimo 73,4° en C1). **Los 144 criterios se verifican también en agua dulce: 0 incumplimientos.**")
w("**Regla para el Capitán en agua dulce.** (1) Lea los calados como siempre (las marcas no cambian). (2) El desplazamiento real es Δ_dulce = 0,9756 × Δ de la tabla de mar (ecuación 3.8). (3) Para saber cuánto calará una carga conocida, entre a las tablas con Δ × 1,025 (equivale a sumar ≈ 1,1 cm al calado de mar). (4) La planilla (sección 6) se hace igual, con el KMt de la tabla de mar entrando con Δ × 1,025: el KMt real en agua dulce es 0,007–0,016 m mayor, de modo que la regla queda del lado seguro. (5) El francobordo en proa baja ≈ 1,1 cm; la línea “D” indica el límite de carga.")
w()

# ------------------------------------------------------------------------------------------------ 4 Instrucciones
w("# 4. Instrucciones al Capitán para evitar la zozobra (consigna 6f)")
w("Esta sección reúne las medidas especiales. Todas las cifras salen de los cálculos de las secciones 5 a 8; las reglas simples (2,30 m, 0,10 m, 0,5 t, 30 %) son resúmenes prácticos de proyecto **[EST]**, que deberán ser revisados por la cátedra y la Prefectura.")
w("## 4.1 Antes de zarpar")
w("- Cierre y trinque **puertas y ventanas estancas** (S_LAT, S_VENT: se mojan a 80° o más), las **tapas de escotillas** de la cubierta y la **tapa del llenado y del venteo del combustible**. Ninguna abertura estanca se moja antes de 70° de escora; el borde de cubierta toca el agua a 32–33°.")
w("- Verifique con la planilla de la sección 6 el desplazamiento, el KG virtual y los calados. Compare el calado de proa con el límite de francobordo (sección 3).")
w("- Estibe y trinque todo equipo suelto, especialmente en cubierta y en el techo. No cargue más de **0,5 t** en cubierta o techo sin recalcular.")
w("## 4.2 Combustible: alternar los tanques")
w("Consumir de un solo tanque desparejo la lancha: con el estribor al 100 % y el babor al 10 % la escora permanente es de **2,7°** (condición I1, **prohibida**). La escora crece de forma casi lineal: unos 3,3° por cada 100 % de diferencia entre tanques. Para quedarse en 1° o menos, la diferencia de llenado entre bandas no debe pasar **30 %** de un tanque; para 0,5° o menos, 15 %. Alterne el consumo (cambie de tanque con frecuencia) y verifique el nivel de ambos con la sonda.")
w("Los demás tanques (agua dulce, grises, negras, aceite, sentinas) son pequeños: con todos en su llenado más desfavorable a la vez, la pérdida de GM por superficie libre es de apenas 0,017 m (0,6 % del GM); en la llegada, 0,006 m (datos de A4: sin cambio con v14). **La superficie libre no es el problema de esta lancha**, pero la corrección se hace igual en la planilla.")
w("## 4.3 Embarco y desembarco de prácticos")
fig('entregables/C1/informe/figuras/embarco.png', 12.5, 'Escora estática por prácticos esperando en el borde de proa de una banda (base llegada, C5). Cada tramo se verifica contra el límite propio K9 = 5°.')
w("- **Máximo 4 prácticos esperando en el borde de una misma banda**: escora 0,7° (E2-C5; 0,63° en E2-C1). El caso extremo de 8 prácticos juntos en el borde da 1,3° y **no es una maniobra normal**; las 11 personas juntas en un borde dan 1,8°, aceptable pero no deseable (referencia 10°, [NV]).")
w("- Repártalos entre bandas y entre proa y popa; no concentre la gente en un solo borde ni sobre el techo.")
w("- Desembarco por la popa-costado: máximo 4 en el borde de popa (0,74°).")
w("- Recuperación de un hombre al agua con el brazo articulado: máximo 0,12 t izadas, escora de 0,34° como máximo (adoptado ≤ 0,5°). **No se iza ningún otro peso con el brazo** (la lancha no tiene pescante ni grúa).")
w("## 4.4 En navegación: mar y velocidad")
w("- La estabilidad estática es muy grande (GZ máximo de 0,90 a 0,95 m a 45–46°), pero el HSC 2.1.5 advierte, para las lanchas planeadoras, de **choque del pantoque (chine tripping), porpoising y pérdida de estabilidad transversal con la velocidad**. No hay ensayos ni criterio normativo cuantitativo en las fuentes (F36): **reduzca la velocidad con mar de aleta o de cuarta y evite giros cerrados a régimen de planeo** [EST, criterio cualitativo hasta que C2 o los ensayos lo cuantifiquen].")
w("- Un giro a 21 kn con un radio de 3 a 5 esloras (58–98 m) escora la lancha unos 7° a 4° (referencia / orden de magnitud, circular estacionario, ángulo chico).")
w("- **Engelamiento: no aplica** en la zona (Bahía Blanca, ≈ 38,7° S, y Río de la Plata) [NV: no hay climatología en las fuentes]. El cuadernillo declara: **no apto para zonas con engelamiento**.")
w("## 4.5 Si hay avería o inundación")
w("- Cierre las aberturas y los pasamuros; use las bombas de sentina.")
w("- Con avería de costado o de fondo en uno o dos compartimentos contiguos, la lancha mantiene estabilidad y flotabilidad (sección 12). Después de una avería, **limite el estado de mar a Hs ≤ 1,5 m y vuelva a puerto a velocidad reducida**: es el valor declarado (el cálculo da 1,61–1,68 m en el peor caso; sección 12). Es una limitación operativa de la lancha averiada, no un requisito de diseño; con olas mayores se aplica el criterio del Capitán.")
w("- La salida de gases debe tener su boca por encima de la cubierta de popa (z ≥ 2,55 m) con cuello de ganso y válvula antirretorno; si no, una avería de popa inundaría los motores por el escape.")
w()

# ------------------------------------------------------------------------------------------------ 5 Inundacion
w("# 5. Ángulos de inundación (consigna 6g)")
w("El **ángulo de inundación** de una abertura es la escora a la que su borde inferior toca el agua (con libre trimado, a volumen y LCG constantes). Se calculó para 26 aberturas en las 18 condiciones; la tabla da el mínimo y el máximo entre las 17 condiciones de operación (todas menos la rosca). La abertura que determina cada ángulo es la de la primera columna.")
def num(v):
    try: return float(v)
    except Exception: return 91.0 if '>' in v else None
ids = []
for r in D.INUND:
    if r['id'] not in ids: ids.append(r['id'])
NOMB = {'BORDE_CUBIERTA (trancanil)': ('Borde de cubierta (trancanil)', 'no es abertura; entra en K7'), 'ESC_MOT_E': ('Tapa del hueco de motor E (enrasada, sellada)', 'E'), 'ESC_MOT_B': ('Tapa del hueco de motor B (enrasada, sellada)', 'E'),
 'TF_LLENADO_E': ('Llenado de combustible E (x 3,50; y 1,95; z 2,935)', 'N'), 'TF_LLENADO_B': ('Llenado de combustible B', 'N'), 'TF_VENTEO_E': ('Venteo de combustible E (x 4,20; y 1,95; z 3,077)', 'N'), 'TF_VENTEO_B': ('Venteo de combustible B', 'N'),
 'S_LAT_E': ('Puerta lateral de casilla E (x 10,55; z 2,942)', 'W'), 'S_LAT_B': ('Puerta lateral de casilla B', 'W'), 'S_VENT_E': ('Ventana de escape E (z 3,35)', 'W'), 'S_VENT_B': ('Ventana de escape B', 'W'),
 'VENT_FIJA_E': ('Ventana fija E (z 3,55)', 'F'), 'VENT_FIJA_B': ('Ventana fija B', 'F'), 'E3_TOMA_E': ('Toma de aire de sala de máquinas E (casilla, z 3,55)', 'N'), 'E3_TOMA_B': ('Toma de aire de sala de máquinas B', 'N')}
rows = []; oper = [c for c in sorted(set(r['cond'] for r in D.INUND)) if c != 'L0']
for i in ids:
    v = [num(r['phi_inund']) for r in D.INUND if r['id'] == i and r['cond'] in oper]
    if None in v or not v: continue
    nm = NOMB.get(i, (i, ''))[0]; cl = [r['clase'] for r in D.INUND if r['id'] == i][0]
    mn, mx = min(v), max(v)
    rows.append([nm if i in NOMB else i.replace('_', ' '), cl if cl != '-' else '–', (f(mn, 1) if mn < 91 else '> 90'), (f(mx, 1) if mx < 91 else '> 90')])
rows.sort(key=lambda r: (fl(r[2].replace(',', '.')) if r[2] != '> 90' else 99))
tabla('Ángulos de inundación por abertura: mínimo y máximo entre las 17 condiciones de operación [°]', ['Abertura', 'Clase', 'Mín. [°]', 'Máx. [°]'], rows, 'inund')
nota("Clase: E = tapa estanca con junta; W = puerta/ventana estanca a la intemperie; F = vidrio fijo; N = no estanca (ventilación, llenado). ESCOBEN_CADENA y la salida de gases (z 1,5 m, solo propuesta) están marcadas “por definir”: la salida de gases debe subirse a z ≥ 2,55 m (sección 4.5). Todos los valores salen del programa propio con libre trimado (el buque se acomoda a su asiento de equilibrio en cada escora: 74,4° para el llenado en C1). Con el asiento fijo de la condición adrizada el llenado daría ≈ 69°: es una cota inferior que no se usa, pero se informa porque sería menor que los 70° de la 5/03 1.4.4.")
w("**Lectura práctica.** El **borde de cubierta toca el agua a 31,6–33,1°**: es el primer límite que ve el Capitán. La abertura **no estanca más baja es el llenado y venteo de combustible: 74,4° o más** (θf de la hoja de cada condición); la regla de la Ord. 5/03 1.4.4 (ventilaciones no sumergidas por debajo de 70°) se cumple con 4,4° de margen **con asiento libre** (la lectura física); con el asiento fijo de la condición adrizada daría ≈ 69° (el asiento por popa de v14 es mayor que el de v13: el margen bajó 2°). **Recomendación opcional:** si la Prefectura leyera la regla con asiento fijo, bastaría elevar la boca de llenado al menos 0,10 m (z ≥ 3,035 m), a decidir con el proyectista del arreglo. Las puertas y ventanas estancas están a 78° o más, los hongos de ventilación a 89,5° o más, y la puerta de popa, las escotillas de escape y el parabrisas a más de 90°. El hueco del motor (tapa enrasada y abulonada, que no se abre en la mar) es la abertura más baja de cualquier clase: 70,3° (C1). **El túnel de hélice no es una abertura de inundación**: su cielo (z 0,770 m) está bajo la flotación y no comunica con el interior del casco; la salida del eje atraviesa el casco por un pasacasco con prensaestopas (x 3,66 m, z 0,53 m).")
w("El ángulo de inundación θf **no limita ninguna área** de las curvas de brazos adrizantes (θf ≫ 40°) y se informa en cada hoja de condición. La posición de las aberturas y su marcado en el arreglo están en el plano 2 (sección 2).")
w()

# ------------------------------------------------------------------------------------------------ 6 Criterios y calculo
w("# 6. Criterios de estabilidad e instrucciones de cálculo (consigna 6h)")
w("## 6.1 Criterios que se verifican")
w("La lancha es **de gran velocidad por definición del HSC** (V ≥ 3,7·∇^{0,1667}: con ∇ = 33,6 m³ el umbral es 6,65 m/s = 12,9 kn y la lancha navega a 21 kn = 1,63 veces el umbral). Para una eslora menor de 24 m, la Ordenanza 1/16 (Agregado 2, 1.2.2) admite **criterios alternativos con aprobación de la Prefectura**; se adoptan los del HSC Code 2000 (Anexo 8, monocasco), completados con criterios del IS Code 2008 y propios. La Ordenanza 4-17 y la OM 3/79 no traen criterios numéricos de estabilidad.")
tabla('Criterios de estabilidad K1 a K9', ['Nº', 'Criterio', 'Exigido', 'Fuente y estado'], [
 ['K1', 'GM inicial corregida por superficie libre', '≥ 0,15 m', 'HSC Anexo 8 1.6 [verificado]'],
 ['K2', 'GZ a 30° de escora', '≥ 0,20 m', 'HSC Anexo 8 1.4 [verificado]'],
 ['K3', 'Ángulo del GZ máximo', '≥ 15°', 'HSC Anexo 8 1.5 [verificado]; el IS Code pide 25° (informativo, también se cumple)'],
 ['K4', 'Área bajo GZ de 0 a 30°', '≥ 0,055 m·rad', 'HSC Anexo 8 1.2 [verificado]'],
 ['K5', 'Área bajo GZ de 30° a 40° (o hasta θf)', '≥ 0,030 m·rad', 'HSC Anexo 8 1.3 [verificado]'],
 ['K6', 'Área bajo GZ de 0 a 40°', '≥ 0,090 m·rad', 'IS Code 2008 2.2.1.1 (no es HSC); se mantiene por ser más estricto [NV texto 1/16]'],
 ['K7', 'Criterio meteorológico (viento + balance)', 'φ0 ≤ 16° (o 80 % del ángulo del borde de cubierta) y área b ≥ área a; P = 504 Pa; balance 15°', 'HSC Anexo 8 1.1 [verificado]; φ1 = 15° sin ensayos; el IS 2.3 con tablas queda fuera de rango (B/d = 6,30 > 3,5)'],
 ['K8', 'Ángulo de inundación θf', '≥ 40° (margen propio)', 'Margen propio: el HSC solo usa θf para acotar las áreas; no existe un mínimo normativo'],
 ['K9', 'Escora estática por personas o izado', '≤ 5° y borde de cubierta fuera del agua', '**Criterio propio [EST]**, sin fuente normativa'],
], 'crit')
w("**Presión de viento:** P = 504 Pa (equivale a 26,1 m/s). Con 13,8 m/s (Beaufort 6, [NV]) sería 141 Pa, 3,6 veces menos severo; se adopta el más severo. **Área lateral** para el viento: unos 48–50 m² (casco 33,5 m² + casilla 13,9 m² + mástil 1,0 m²), con su centroide a 2,46 m sobre la línea base, es decir **1,51 m sobre la flotación** de C1; el brazo del viento se mide hasta T/2 (centro de la obra viva) y vale 1,98–1,99 m: no confundir con la altura sobre la flotación. **Balance:** 15° (HSC Anexo 8 1.1, sin ensayos de apéndices). **Los 8 prácticos se consideran pasajeros como supuesto conservador**, aunque la Ord. 4-17 2.3–2.4 dice que no lo son: el criterio de aglomeración con las 11 personas en un borde da 1,53° (plena) y 1,83° (llegada), frente a una referencia de 10° [NV].")
w("## 6.2 Cómo se calcula una condición de carga (planilla paso a paso)")
w("1. **Armar la planilla.** Anote cada ítem con su peso y su posición: x (desde el espejo), y (+ estribor) y z (desde la quilla). Parta del buque en rosca (**28,609 t**; x 8,580 m; z 1,765 m); agregue las personas (95 kg por práctico, 85 kg por tripulante), cada tanque con su porcentaje de llenado (peso = volumen × densidad; combustible 0,85 t/m³ [EST]), equipos y cargas.")
eq(6.1, "Δ = Σ w_{i} ;   LCG = Σ(w_{i} · x_{i}) / Δ ;   KG = Σ(w_{i} · z_{i}) / Δ ;   TCG = Σ(w_{i} · y_{i}) / Δ")
w("2. **Corrección por superficie libre.** Para cada tanque con llenado menor de 98 % sume su ρ·iT (en la hoja de cada condición; máximo 0,19 t·m para un tanque de combustible) y divida por Δ. Todos los tanques en su llenado más desfavorable a la vez suman 0,017 m.")
eq(6.2, "KGv = KG + Σ(ρ·iT) / Δ")
w("3. **Entrar a la tabla de la sección 9.2** con Δ y LCG: obtiene el calado medio, Tpp, Tpr, el asiento y el KMt (esta tabla ya incluye el libre trimado).")
eq(6.3, "GMc = KMt − KGv")
w("4. **Comparar con los límites.** Basta que se cumpla **una** de estas dos condiciones: (a) **GMc ≥ 2,30 m**; o (b) **KGv ≤ KGv máx(Δ)** de la tabla 8.1 (= KG límite seguro − 0,10 m). Valen solo para **Δ entre 26 y 35 t y LCG entre 8,0 y 8,8 m** (las condiciones operativas están dentro: Δ 29,1–34,4 t, LCG 8,14–8,79 m); fuera de ese rango no se pueden usar. Con ellas se cubren los mínimos legales: GM ≥ 0,15 m, GZ(30°) ≥ 0,20 m, área 0–30° ≥ 0,055 m·rad, GZ máximo a 15° o más, y el criterio meteorológico. **Desplazamiento máximo de servicio 34,4 t.**")
w("*Por qué 2,30 m (y no 2,15 m ni 1,95 m).* El GM mínimo que exige el criterio meteorológico depende del KMt, que varía con Δ y LCG (hasta 4,776 m en la tabla 9.2). En toda la rejilla Δ 26–35 t × LCG 8,0–8,8 m, con ρ 1,025 y 1,000, el máximo GM mínimo es 2,144 m (Δ 35 t, LCG 8,0 m, mar); más 0,10 m de resguardo da 2,244 m. Con el KMt de cada nodo, el requerido con resguardo es **2,240 m en agua de mar y 2,254 m en agua dulce** (Δ 34 t, LCG 8,0 m; la verificación independiente de A7 obtiene 2,257 y 2,272 m): la cifra de 2,25 m no tiene holgura en agua dulce (resguardo real 0,096 m). Se adopta por eso **2,30 m** (A4-187, ratificado en A3-207): cuesta nada, porque el GMc operativo mínimo es 2,43–2,50 m, y cubre los 2,272 m con +0,03 m. Las reglas anteriores no eran seguras para los desplazamientos de v14: GMc ≥ 1,95 m fallaba en 30 de los 50 nodos de la tabla 9.2 (ej.: Δ 35 t / LCG 8,0 m admitía KGv = 2,826 m, mayor que el KG límite menos 0,10 m = 2,532 m) y GMc ≥ 2,15 m (versión v13, para Δ ≤ 34 t) no cubre Δ 34,4 t en agua dulce. La condición (a) es suficiente pero no necesaria: con el LCG real, la condición (b) suele ser menos restrictiva (tabla 8.1, columnas de GMc mínimo por LCG; el mayor GMc mínimo de la columna LCG 8,0 m es 2,288 m, también ≤ 2,30 m).")
w("5. **Francobordo.** Calcule el francobordo en proa = 3,050 − Tpr (m). Debe ser **≥ 1,6925 m** (Ord. 4-17 4.3.1.2).")
w("6. **Escora estática:** la escora (°) ≈ 57,3 · TCG / GMc. No debería pasar de 1°; si pasa, corrija pesos o tanques.")
w("7. **Si no cumple, no salga:** baje pesos altos, pase combustible o agua a tanques bajos, saque carga de cubierta, reduzca personas en cubierta.")
w("8. **Regla del peso agregado:** cada 0,1 t en el techo (z 5,5 m) sube el KG 0,011 m. El margen operativo (≥ 0,5 m) tolera mucho más, pero **no cargue más de 0,5 t en cubierta o techo sin recalcular** [EST].")
w("## 6.3 Ejemplo 1: planilla de la llegada (condición C5), resuelto")
r5 = D.RES['C5']
w(f"Δ = {f(fl(r5['W']))} t; KG = {f(fl(r5['KG']))} m; corrección por superficie libre = +{f(fl(r5['dGM_FS']))} m ⇒ KGv = {f(fl(r5['KG']) + fl(r5['dGM_FS']))} m; KMt (con asiento) = {f(fl(r5['KMt']))} m ⇒ **GMc = KMt − KGv = {f(fl(r5['KMt']) - (fl(r5['KG']) + fl(r5['dGM_FS'])))} m ≥ 2,30 m: cumple** (la hoja 7.4 y la tabla 7.1 dan el mismo valor; el GM por pendiente de la curva GZ da {f(fl(CAN['C5']['GM_pendiente_GZ']))} m, dentro de ±1 %). KG límite seguro a 30,7 t: {f(kgl(fl(r5['W'])))} m ⇒ KGv máximo operativo {f(kgl(fl(r5['W'])) - 0.10)} m; margen {f(kgl(fl(r5['W'])) - 0.10 - (fl(r5['KG']) + fl(r5['dGM_FS'])))} m. Escora estática +0,05°. Calados Tpp {f(fl(r5['Tpp']))} / Tpr {f(fl(r5['Tpr']))} m ⇒ francobordo en proa {f(3050 - fl(r5['Tpr'])*1000, 0)} mm ≥ 1 692 mm. (Las hojas detalladas están en la sección 7.)")
w("## 6.4 Ejemplo 2: una carga que no está en el cuadernillo")
# carga extra de 0,40 t en cubierta de proa sobre C5
m0, x0, k0, kv0 = fl(r5['W']), fl(r5['LCG']), fl(r5['KG']), fl(r5['dGM_FS'])
mx, xx, zx = 0.40, 15.0, 2.9
m1 = m0 + mx; x1 = (m0 * x0 + mx * xx) / m1; k1 = (m0 * k0 + mx * zx) / m1; kv1 = k1 + kv0 * m0 / m1
ti = kmt_tabla(m1, x1); gm1 = ti['KMt'] - kv1; lim = kgl(m1)
fb1 = 3050 - ti['Tpr'] * 1000
w(f"Se quiere llevar, además de la llegada con 8 prácticos (C5), **{f(mx, 2)} t de equipo** estibado en la cubierta de proa (x = {f(xx, 1)} m; y = 0; z = {f(zx, 1)} m). Es una carga **[EST, ejemplo ilustrativo]**.")
tabla('Ejemplo 2: planilla de la carga agregada sobre C5', ['Paso', 'Cálculo', 'Resultado'], [
 ['Δ', f"{f(m0)} + {f(mx, 2)}", f"{f(m1)} t"],
 ['LCG', f"({f(m0)} × {f(x0)} + {f(mx, 2)} × {f(xx, 1)}) / {f(m1)}", f"{f(x1)} m"],
 ['KG', f"({f(m0)} × {f(k0)} + {f(mx, 2)} × {f(zx, 1)}) / {f(m1)}", f"{f(k1)} m"],
 ['KGv (con superficie libre de C5)', f"{f(k1)} + {f(kv0)} × {f(m0)} / {f(m1)}", f"{f(kv1)} m"],
 ['Tabla 9.2 con Δ y LCG', 'interpolación en Δ y LCG', f"KMt {f(ti['KMt'])} m; T {f(ti['T_m'])} m; Tpp {f(ti['Tpp'])} m; Tpr {f(ti['Tpr'])} m"],
 ['GMc = KMt − KGv', f"{f(ti['KMt'])} − {f(kv1)}", f"**{f(gm1)} m** (≥ 2,30 m: {'cumple' if gm1 >= 2.30 else 'NO cumple'})"],
 ['KG límite seguro (tabla 8.1)', f"interpolación a {f(m1, 1)} t", f"{f(lim)} m; KGv máx = KG límite − 0,10 = {f(lim - 0.10)} m; KGv = {f(kv1)} m: {'cumple' if kv1 <= lim - 0.10 else 'NO cumple'}"],
 ['Francobordo en proa', f"3,050 − {f(ti['Tpr'])}", f"{f(fb1, 0)} mm ≥ 1 692,5 mm: {'cumple' if fb1 >= 1692.5 else 'NO cumple'}"],
], 'ej2')
w(f"Conclusión del ejemplo: la carga **se puede llevar** (cumple las dos condiciones, (a) y (b)), porque el GM sigue en {f(gm1, 2)} m y el KG sube solo {f((kv1 - (k0 + kv0)) * 1000, 0)} mm. Este mismo método se aplica a cualquier carga o cambio de tanques.")
w("## 6.5 Ejemplo 3: lectura de calados y desplazamiento")
da, df = 0.900, 0.950
tpp = da; tpr = da + 1.21875 * (df - da); tm = (tpp + tpr) / 2; t_ = tpp - tpr
r0 = [r for r in D.HID if abs(fl(r['asiento_deg'])) < 1e-9]
Tt = [fl(r['T_m']) for r in r0]
def _cub(ys):
    i0 = min(max(int(np.searchsorted(Tt, tm)) - 2, 0), len(Tt) - 4)
    return float(np.polyval(np.polyfit(Tt[i0:i0 + 4], ys[i0:i0 + 4], 3), tm))   # interpolacion cubica local (4 puntos)
dl = _cub([fl(r['Delta_mar_t']) for r in r0]); tpc = _cub([fl(r['TPC']) for r in r0]); lcf = _cub([fl(r['LCF']) for r in r0])
dcor = 100 * t_ * tpc * (19.5 / 2 - lcf) / 19.5
w(f"Se leen d_a = {f(da)} m en la marca de popa y d_f = {f(df)} m en la de proa, con agua de mar. Entonces Tpp = {f(tpp)} m; Tpr = {f(da)} + 1,21875 × ({f(df)} − {f(da)}) = {f(tpr)} m; T = {f(tm)} m; asiento t = {f(t_)} m (**{f(abs(t_)*100, 1)} cm por proa**). De la tabla 9.1 a T = {f(tm)} m: Δ_tab = {f(dl)} t; TPC = {f(tpc)} t/cm; LCF = {f(lcf)} m. Corrección de asiento: 100 × ({f(t_)}) × {f(tpc)} × (9,75 − {f(lcf)}) / 19,50 = {f(dcor)} t ⇒ **Δ = {f(dl + dcor)} t**. Compare ese Δ con el de su planilla: la diferencia debe ser de 0,3 t o menos; si es mayor, hay un error de pesos o de lectura.")
w(f"**El mismo ejemplo en agua dulce (Río de la Plata, ρ = 1,000).** Las lecturas de las marcas son las mismas (d_a = {f(da)} m; d_f = {f(df)} m), por lo tanto Tpp, Tpr, T y asiento son los de arriba. Pero la tabla 9.1 está en agua de mar: los {f(dl + dcor)} t son el desplazamiento que tendría la lancha *si el agua fuera de mar*. En agua dulce el mismo volumen sumergido pesa menos: Δ_dulce = {f(dl + dcor)} × 0,9756 = **{f(0.9756 * (dl + dcor))} t** ({f(0.9756 * (dl + dcor) - (dl + dcor))} t). Al revés: para conocer el calado con una carga de {f(0.9756 * (dl + dcor))} t en agua dulce se entra a la tabla con {f(0.9756 * (dl + dcor))} × 1,025 = {f(dl + dcor)} t, es decir, la lancha cala ≈ 1,1 cm más que en agua de mar con ese mismo peso. Sección 3.4.")
w()

# ------------------------------------------------------------------------------------------------ 7 Hojas de condicion
w("# 7. Condiciones de carga y verificación de criterios (consigna 6i)")
w("## 7.1 Índice de condiciones y uso")
w("Se calcularon 18 condiciones de carga, todas con libre trimado y superficie libre. Las **reglamentarias** son las cuatro condiciones mínimas por analogía con los buques de pasaje (salida y llegada, con y sin prácticos) **[NV: la Ord. 1/16 Ag. 1 3.4.1 no se pudo leer; no hay una condición específica para lanchas de prácticos]**; las **propias** cubren el desplazamiento máximo y mínimo, el embarco, el hombre al agua y la superficie libre máxima. No se calcula condición especificada con asiento fijo: todas las hojas usan el asiento de equilibrio. No se incluye engelamiento (sección 4.4); el agua embarcada en cubierta no se modela (cubierta sin borda, regala de 0,10 m: el agua drena por el costado); no hay absorción de agua (casco, estructura y cubierta de aluminio).")
rows = []
for c in ['L0', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'E1-C1', 'E2-C1', 'E3-C1', 'E1-C5', 'E2-C5', 'E3-C5', 'E4-C5', 'H1-C5', 'I1']:
    r = D.RES[c]; k1 = [fl(x['obtenido'].split()[0]) for x in crit_rows(c) if x['K'] == 'K1'][0]
    ok = all(x['cumple'] == 'SI' for x in crit_rows(c)); 
    rows.append([c, f(fl(r['W']), 2), f(fl(r['KG']) + fl(r['dGM_FS'])), f(k1), f(fl(r['escora_deg']), 2), f(fl(r['T'])), f"{fl(r['asiento_cm']):+.1f}".replace('.', ','), ('K1–K8' if c in ('L0','C1','C2','C3','C4','C5','C6','C7','C8') else 'K1–K6, K8, K9') + (' cumple' if ok else ' NO'), 'hoja 7.' + str(ORD.index(c) + 2) if c in ORD else 'solo tabla'])
tabla('Condiciones de carga calculadas', ['Cond.', 'Δ [t]', 'KGv [m]', 'GMc [m]', 'Escora [°]', 'T [m]', 'Asiento [cm]', 'K1–K9', 'Dónde'], rows, 'indice')
nota("Asiento positivo por popa. GMc = KMt − KGv del programa propio con libre trimado y malla fina (valor canónico; T, Tpp, Tpr y asiento son los mismos). Las condiciones E1-C1, E3-C1 y E1-C5 se calcularon pero no tienen hoja propia: son variantes del embarco con 1 o 8 prácticos sobre C1 o C5 y quedan cubiertas por E2-C1, E2-C5 y E3-C5.")
for k, c in enumerate(ORD):
    r = D.RES[c]; tipo, uso = INFO[c]
    w("PAGEBREAK")
    w(f"## 7.{k+2} Condición {c}: {NOMC[c]}")
    w(f"**Tipo:** {tipo}. **Uso:** {uso}")
    rows, (M, xg, yg, zg, S), nros, mros = hoja_pesos(c)
    assert abs(M - fl(r['W'])) < 5e-3, (c, M, r['W'])
    tabla(f"Condición {c}: detalle de pesos y centros de gravedad", ['Ítem', 'Peso [t]', 'x [m]', 'y [m]', 'z [m]', 'ρ·iT [t·m]'], rows)
    th = theta(c); cr = {x['K']: x for x in crit_rows(c)}
    gmc = fl(cr['K1']['obtenido'].split()[0]); kv = fl(r['KG']) + fl(r['dGM_FS'])
    tpr = fl(r['Tpr']); fb = 3050 - tpr * 1000
    tabla(f"Condición {c}: parámetros hidrostáticos", ['Parámetro', 'Valor', 'Parámetro', 'Valor'], [
      ['Desplazamiento Δ', f"{f(M)} t", 'Calado medio T', f"{f(fl(r['T']))} m"],
      ['LCG (x)', f"{f(xg)} m", 'Calado en Ppp / Ppr', f"{f(fl(r['Tpp']))} / {f(tpr)} m"],
      ['TCG (y)', f"{f(yg, 4)} m", 'Asiento (+ popa)', f"{fl(r['asiento_cm']):+.1f} cm".replace('.', ',')],
      ['KG (sólido)', f"{f(zg)} m", 'KMt (con asiento)', f"{f(fl(r['KMt']))} m"],
      ['Corrección por superficie libre', f"{f(fl(r['dGM_FS']), 4)} m", 'GM sólido', f"{f(fl(r['GMs']))} m"],
      ['KG virtual (KGv)', f"{f(kv)} m", 'GM corregido GMc = KMt − KGv', f"{f(gmc)} m"],
      ['Escora estática', f"{f(fl(r['escora_deg']), 2)}°", 'Francobordo en Ppr', f"{f(fb, 0)} mm (≥ 1 692,5)"],
      ['θ borde de cubierta', f"{f(th.get('cub', float('nan')), 1)}°", 'θf (abertura no estanca más baja)', f"{f(th.get('f', float('nan')), 1)}°"],
      ['GM por pendiente de GZ (control)', f"{f(fl(CAN[c]['GM_pendiente_GZ']))} m", 'Diferencia con GMc', f"{f(100 * (fl(CAN[c]['GM_pendiente_GZ']) / gmc - 1), 2)} % (límite ±1 %)"],
    ])
    nota(f"GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. {'Sin superficie libre, GM sólido y corregido coinciden.' if abs(fl(r['dGM_FS'])) < 5e-5 else ''}")
    rows = []
    for K in ['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'K8', 'K9']:
        if K not in cr: continue
        x = cr[K]; ex = x['exigido'].replace('.', ',').replace('>= ', '≥ ').replace('<= ', '≤ ')
        ob = x['obtenido'].replace('.', ',').replace(' gr', '°').replace('; IS 25°: cumple', '').replace(' m,rad', ' m·rad').replace('m,rad', 'm·rad')
        if K == 'K8': ob = f"θf {f(th.get('f', float('nan')), 1)}°; borde de cubierta {f(th.get('cub', float('nan')), 1)}°"
        if K == 'K3': ex = '≥ 15° (HSC; IS 25° informativo)'
        if K == 'K8': ex = '≥ 40° (margen propio)'
        if K == 'K9': ex = '≤ 5° y borde sin sumergir (criterio propio)'
        if K == 'K7': ex = 'φ0 ≤ 16° y b ≥ a'; ob = ob.replace('phi0', 'φ0')
        ex = ex.replace('m,rad', 'm·rad').replace('m.rad', 'm·rad').replace('gr', '°').replace('phi0', 'φ0')
        rows.append([K, KNOM[K], ex, ob, 'SÍ' if x['cumple'] == 'SI' else 'NO'])
    tabla(f"Condición {c}: verificación de los criterios (valor exigido y valor obtenido)", ['Nº', 'Criterio', 'Exigido', 'Obtenido', 'Cumple'], rows)
    fig(f'entregables/C1/informe/figuras/gz_{c}.png', 13.5, f"Condición {c}: curva de brazos adrizantes (variante A, libre trimado, KG virtual).")
    if c == 'I1':
        w("**Esta condición está prohibida.** Aunque cumple todos los criterios (escora de 3,0° ≤ 5°), una lancha con 3° de escora permanente por combustible desparejo es una condición operativa mal gestionada: consumo alternado obligatorio (sección 4.2).")
    if c == 'L0':
        w("La rosca incluye el margen de diseño de 15 % (3,73 t en la condición L0 de C0 v14) como si fuera peso real; en el buque real, el peso medido en la prueba de inclinación lo reemplaza.")
w("## 7.17 Síntesis de las curvas de brazos adrizantes")
fig('entregables/C1/informe/figuras/gz_todas.png', 14.5, 'Curvas GZ de las condiciones reglamentarias y críticas: todas superan por mucho el mínimo de 0,20 m a 30°.')
rows = []
def _peor(K, fn, pat, dec, unid, mx=False):
    best = None
    for r_ in D.CRIT:
        if r_['K'] != K or r_['var'] != 'A' or r_['cond'] == 'L0': continue
        m_ = re.search(pat, r_['obtenido'])
        if not m_: continue
        v_ = float(m_.group(1))
        if best is None or (v_ > best[0] if mx else v_ < best[0]): best = (v_, r_['cond'])
    return f"{f(best[0], dec)}{unid} ({best[1]})"
for K in ['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K8', 'K9']:
    pk = {'K1': (r'^([\d.]+)', 3, ' m', False), 'K2': (r'^([\d.]+)', 3, ' m', False), 'K3': (r'^([\d.]+)', 0, '°', False), 'K4': (r'^([\d.]+)', 4, ' m·rad', False),
          'K5': (r'^([\d.]+)', 4, ' m·rad', False), 'K6': (r'^([\d.]+)', 4, ' m·rad', False), 'K8': (r'thf ([\d.]+)', 1, '°', False), 'K9': (r'^([\d.]+)', 2, '°', True)}[K]
    rows.append([K, _peor(K, None, pk[0], pk[1], pk[2], pk[3]), {'K1': '0,15 m', 'K2': '0,20 m', 'K3': '15°', 'K4': '0,055', 'K5': '0,030', 'K6': '0,090', 'K8': '40°', 'K9': '5°'}[K]])
_b = [(fl(re.search(r'b/a ([\d.]+)', r_['obtenido']).group(1)), r_['cond'], fl(re.search(r'phi0 ([\d.]+)', r_['obtenido']).group(1))) for r_ in D.CRIT if r_['K'] == 'K7' and r_['var'] == 'A' and 'b/a' in r_['obtenido'] and r_['cond'] != 'L0']
rows.append(['K7', f"b/a ≥ {f(min(_b)[0], 2)} ({min(_b)[1]}); φ0 ≤ {f(max(x[2] for x in _b), 1)}° (operativas)", 'b/a ≥ 1; φ0 ≤ 16°'])
tabla('Márgenes mínimos entre las 17 condiciones de operación (variante A)', ['Criterio', 'Peor valor obtenido', 'Exigido'], rows, 'margenes')
w("**Sensibilidad del criterio meteorológico (K7), rotulada como tal, no como margen normativo.** El balance φ1 = 15° es el del HSC sin ensayos. La relación b/a vale 1 recién con φ1 = 33,8° (C1), 31,5° (C5) y 31,1° (C7): la verificación resiste un balance más de dos veces mayor (b/a 3,63 / 3,25 / 3,18 con 15°; A4, c1_tablas). La sensibilidad a la presión de viento (v13: el margen equivalía a unas dos veces la presión adoptada) no se recalculó con v14; la tendencia es la misma porque GZ y KMt mejoraron (+0,01…+0,02 m).")
w()

# ------------------------------------------------------------------------------------------------ 8 KG limite
w("# 8. Curva de KG límite y regla operativa (consigna 6j)")
w("El **KG límite** es el mayor KG virtual con el que se cumplen todos los criterios para cada desplazamiento (se resolvió por bisección con el programa propio, en cada nodo de la tabla 9.2). **Manda siempre el criterio meteorológico K7**; los demás criterios (K1 a K6) permiten un KG de 2,88 m o más. El KG límite baja a medida que el LCG se corre a proa del LCB (−0,05 m por cada 0,4 m) y en agua dulce (−0,004 m): por eso la tabla 8.1 da el **KG límite seguro**, el menor de la rejilla LCG 8,0–8,8 m y ρ 1,000–1,025, independiente del LCG y de la densidad. La tabla se extendió a **Δ de 26 a 35 t** (v14: C1 = 34,4 t quedaba fuera de la tabla anterior, que llegaba a 34 t). El KGv de la condición debe quedar **0,10 m por debajo** del límite seguro (resguardo).")
fig('entregables/C1/informe/figuras/kg_limite.png', 14.5, 'KG límite seguro y KG virtual operativo máximo en función del desplazamiento (Δ 26–35 t de uso; 24 y 36 t informativos). La zona celeste es la permitida; el resguardo operativo es 0,10 m.')
rows = []
tri = {fl(r['Delta_t']): r for r in TTRI}
for r in T81:
    dl = fl(r['Delta_t']); tr_ = tri.get(dl)
    g = [f(fl(tr_['GMc_min_LCG' + l]), 3) for l in ('8.0', '8.2', '8.4', '8.6', '8.8')] if tr_ else ['–'] * 5
    rows.append([f(dl, 0) + ('' if tr_ else ' (inf.)'), f(fl(r['KGlim_8_1_vigente'])), f(fl(r['KGlim_seguro'])), '**' + f(fl(r['KGv_max_operativo'])) + '**'] + g)
tabla('KG límite seguro, KGv máximo operativo y GMc mínimo según el LCG (cumplir una de las dos condiciones: KGv ≤ KGv máx, o GMc ≥ 2,30 m)', ['Δ [t]', 'KG límite anterior (LCG = LCB) [m]', 'KG límite seguro [m]', 'KGv máx operativo = límite − 0,10 [m]', 'GMc mín. LCG 8,0', 'LCG 8,2', 'LCG 8,4', 'LCG 8,6', 'LCG 8,8'], rows, 'kglim')
nota("Rango de uso de la regla: Δ de 26 a 35 t y LCG de 8,0 a 8,8 m (24 y 36 t son informativos; más allá de 36 t el KMt baja porque el pantoque se sumerge). KGv máx = KG límite seguro − 0,10 m. Las columnas de GMc mínimo son KMt (tabla 9.2) − KGv máx para cada LCG de la planilla: la regla (a) GMc ≥ 2,30 m es la más exigente de todas (cubre cualquier LCG del rango y agua dulce); si el LCG de la planilla es más a popa, el GMc mínimo de esta tabla es menor y también es válido. Valores de 40 a 69 t, solo informativos, están en `modelo/datos/kg_critico.csv`.")
margen_min = min(kgl(fl(CAN[c]['Delta_t'])) - 0.10 - fl(CAN[c]['KGv']) for c in CAN if c not in ('L0', 'E3-C5', 'E2-C5'))
w(f"**Margen:** el KG virtual operativo máximo de las condiciones operativas es 1,826 m (H1-C5); el KGv máximo operativo a 29 t es {f(kgl(29.0) - 0.10)} m: el KG puede subir ≈ {f(margen_min, 2)} m (≈ 30 %) antes de incumplir la regla (margen mínimo {f(margen_min)} m entre las condiciones operativas; con la regla de GMc ≥ 2,30 m, margen de 0,18 m en C7 y de 0,21 m en C5). Con una incertidumbre del peso en rosca de +0,20 m en KG (banda de C0) se mantiene GM ≥ 2,2 m. Las condiciones del cuadernillo cumplen las dos condiciones: GMc de 2,432 m (E3-C5, no operativa) a 2,927 m (C3), todas ≥ 2,30 m.")
w()

# ------------------------------------------------------------------------------------------------ 9 Hidrostaticas
w("# 9. Curvas hidrostáticas y tablas de valores (consigna 6k)")
w("## 9.1 Hidrostáticas a asiento 0")
fig('entregables/C1/informe/figuras/hidrostaticas.png', 15.0, 'Curvas hidrostáticas del casco moldeado a asiento 0 (programa propio).')
rows = []
for r in D.HID:
    if abs(fl(r['asiento_deg'])) < 1e-9:
        rows.append([f(fl(r['T_m']), 2), f(fl(r['Delta_mar_t']), 2), f(fl(r['Delta_mar_con_forro_ap_t']), 2), f(fl(r['LCB'])), f(fl(r['KB'])), f(fl(r['Awp']), 2), f(fl(r['LCF'])), f(fl(r['KMt'])), f(fl(r['KMl']), 1), f(fl(r['TPC'])), f(fl(r['MTC']))])
tabla('Tabla de hidrostáticas, asiento 0, agua de mar (ρ = 1,025 t/m³)', ['T [m]', 'Δ [t]', 'Δ con forro y ap. [t] [EST]', 'LCB [m]', 'KB [m]', 'Awp [m²]', 'LCF [m]', 'KMt [m]', 'KML [m]', 'TPC [t/cm]', 'MTC [t·m/cm]'], rows, 'hidro')
nota("Para agua dulce (ρ = 1,000), el mismo volumen pesa 0,9756 Δ (sección 3.4). El KMt máximo (4,52 m en la tabla de arriba) ocurre cerca de T = 1,05 m, cuando el pantoque se sumerge. La tabla completa con asientos de −0,5° a +0,5° está en `modelo/datos/hidrostaticas_motor.csv`. **Las hidrostáticas incluyen el vacío de los túneles** (0,429 m³); para T < 0,77 m el cielo del túnel asoma de la flotación y las filas de T = 0,80 m y menores son aproximadas (fuera del rango de servicio). Las posiciones LCB y LCF se miden desde Ppp.")
w("## 9.2 Calados con libre trimado en función de Δ y LCG")
w("Esta es la tabla que se usa en la planilla (sección 6.2): dado el desplazamiento y la posición longitudinal del centro de gravedad, da el calado medio, los calados en las perpendiculares, el asiento y el KMt, ya con el libre trimado.")
rows = [[f(fl(r['Delta_t']), 0), f(fl(r['LCG']), 1), f(fl(r['T_m'])), f(fl(r['Tpp'])), f(fl(r['Tpr'])), f"{fl(r['asiento_cm']):+.1f}".replace('.', ','), f(fl(r['KMt']))] for r in D.CAL]
tabla('Calados, asiento y KMt con libre trimado (Δ y LCG)', ['Δ [t]', 'LCG [m]', 'T medio [m]', 'Tpp [m]', 'Tpr [m]', 'Asiento [cm] (+ popa)', 'KMt [m]'], rows, 'calados')
w()

# ------------------------------------------------------------------------------------------------ 10 KN
w("# 10. Curvas cruzadas (consigna 6l)")
w("Las curvas cruzadas dan **KN** (el brazo de la fuerza de flotación respecto del punto K de la quilla) para cada desplazamiento y ángulo de escora, con libre trimado y LCG igual al LCB adrizado con asiento 0. **GZ = KN − KGv · sen φ − TCG · cos φ.** Para las condiciones de carga de la sección 7 se usó el GZ directo con el LCG exacto de cada condición, no esta tabla: KN a 30° y 40° varía unos 0,05 y 0,06 m (3 %) entre LCG de 8,0 y 9,2 m.")
fig('entregables/C1/informe/figuras/kn_cruzadas.png', 14.5, 'Curvas cruzadas KN(φ) para desplazamientos de 24 a 69 t.')
phis = [5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90]
rows = []
for dl in [24, 26, 28, 30, 32, 34, 36, 40, 45, 50, 55, 60, 69]:
    rr = {fl(r['phi']): fl(r['KN']) for r in D.KN if fl(r['Delta_t']) == dl}
    lc = [fl(r['LCG']) for r in D.KN if fl(r['Delta_t']) == dl][0]
    rows.append([f(dl, 0), f(lc)] + [f(rr[float(p)]) if float(p) in rr else '–' for p in phis])
tabla('Curvas cruzadas KN [m]: desplazamiento y ángulo de escora', ['Δ [t]', 'LCG [m]'] + [f'{p}°' for p in phis], rows, 'kn')
nota("Ejemplo: con Δ = 30 t (LCG 8,511 m), KN a 30° = 1,648 m y a 40° = 2,068 m (a 90° la escora supera el ángulo de cubierta: valores solo para integrar). La tabla completa a 2,5° está en `modelo/datos/kn_cruzadas.csv`.")
w()

# ------------------------------------------------------------------------------------------------ 11 Inclinacion
w("# 11. Informe de la prueba de inclinación (virtual) (consigna 6m) (para la cátedra)")
w("**Esta prueba es virtual.** No hay buque construido: se reproducen los pasos de la Ordenanza 2/16 (que se leyó completa) tomando como “buque real” la condición en rosca de C0 v14 (28,609 t; LCG 8,580 m; KG 1,765 m), simulando las lecturas de los péndulos con el programa propio y recuperando el KG con el procedimiento de una prueba real. Los errores de los instrumentos son supuestos [EST]. La prueba es **obligatoria** para este buque (numeral cúbico ≈ 293–309 m³ > 50 m³ [EST, sin recalcular para v14: el casco exterior no cambia]; 2/16 2.1.1); la excepción de buque gemelo (2.1.2) no aplica a una primera unidad.")
w("## 11.1 Datos generales (modelo de informe, Ord. 2/16)")
tabla('Información general', ['Dato', 'Valor'], [['Nombre / matrícula / tipo', '[completar] / lancha de prácticos'], ['Lugar y fecha de la prueba', '[completar] (prueba virtual)'], ['Condiciones de tiempo, mar y viento', 'calma (se asume cumplida la hidrometeorología, consigna 4a); en la prueba real se registran viento (dirección e intensidad), mar y corriente'],
  ['Peso específico del agua', '1,025 t/m³ (a medir con densímetro en el lugar)'], ['Profesional responsable / inspector', '[completar]'], ['Dimensiones', 'Lt 21,00 m; Lpp 19,50 m; B 6,00 m; D 2,45 m; asiento de proyecto +0,099 m (por popa, plena carga)']], 'inc1')
w("## 11.2 Condición de la prueba")
w("La condición de prueba es la rosca más los ítems siguientes. Todos los tanques están vacíos y las sentinas secas (se supone toda la rosca instalada; faltantes = 0). La rosca de C0 incluye el margen de 15 % como si fuera un peso real: en una prueba real el peso medido lo reemplaza.")
rows = [['Rosca (buque en prueba)', '28,609', '8,580', '0,000', '1,765'],
        ['3 tripulantes sentados en butacas', '0,255', '11,16', '−1,15 a +1,18', '3,75'],
        ['3 técnicos de pie en cabina, fuera del hueco ESC_SM', '0,255', '8,60 / 9,80 / 11,00', '+0,6 / −0,6 / 0', '3,85'],
        ['Instrumentos, plomadas, tubo en U', '0,050', '9,50', '0,00', '3,00'],
        ['4 pesos de prueba de 0,687 t (certificados)', '2,748', '3,00 (w1, w3) / 14,30 (w2, w4)', 'ver 11.4', '2,79 / 2,92'],
        ['**Condición de prueba**', '**31,917**', '**8,618**', '**−0,002**', '**1,893**']]
tabla('Condición de la prueba: pesos y centros (peso de prueba en posición inicial)', ['Ítem', 'Peso [t]', 'x [m]', 'y [m]', 'z [m]'], rows, 'inc2')
tabla('Hidrostática de la condición de prueba', ['Parámetro', 'Valor'], [
 ['Δ / calado medio', '31,917 t / 0,956 m (a Lw/2)'], ['Asiento', '−5,4 cm (por proa)'], ['KMt / GM', '4,357 m / 2,464 m'],
 ['Calados que se leerían en las marcas', 'popa (x 0,0) **0,929 m**; proa (x 16,0) **0,973 m**; Tpp 0,929; Tpr 0,983 m'],
 ['Pesos sobrantes a retirar (sin pesos de prueba)', '0,560 t = 1,96 % de la rosca; pesos de prueba 2,748 t = 8,6 % de Δ'],
], 'inc3')
w("## 11.3 Péndulos")
tabla('Péndulos (Ord. 2/16: 3 recomendados, mínimo 2; deflexión de 15 cm o más a cada lado)', ['Péndulo', 'Largo [m]', 'Ubicación', 'Observación'], [
 ['P1', '4,60', 'cabina (a definir con el arreglo)', 'verificar la altura libre entre piso de cabina y techo: **pendiente**'], ['P2', '3,90', 'cabina (a definir)', 'ídem'], ['P3', '3,00', 'cabina; mínimo recomendado de la 2/16', 'deflexión de 16 cm a 3,1°'], ['Tubo en U', '2,80', 'control', 'no cuenta como péndulo']], 'pend')
w("El largo mínimo para 15 cm a 3,1° de escora es de 2,79 m. Con solo 2 péndulos de 2,45 m o más la prueba es válida; con 3 de 3 m o más, mejor. Los técnicos se ubican fuera del hueco de la escalera ESC_SM (|y| < 0,35 m, x 6,5–9,0 m) para dejar pasar los péndulos.")
w("## 11.4 Pesos de prueba y secuencia de los 8 movimientos")
w("La secuencia de la 2/16 (figura A1-4.3.2-1) lleva los momentos escorantes a las fracciones 0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 del máximo a una y otra banda. Con 4 pesos de 0,687 t (w1 y w3 en x = 3,00 m, a popa; w2 y w4 en x = 14,30 m, a proa; posiciones iniciales y = −1,0, −2,0, +2,0, +1,0 m, suma 0) los movimientos son: (1) w1 de −1 a +1 m; (2) w2 de −2 a +2; (3) w1 de +1 a −1; (4) w2 de +2 a −2; (5) w3 de +2 a −2; (6) w4 de +1 a −1; (7) w3 de −2 a +2; (8) w4 de −1 a +1. Los pesos quedan a 2,0 m o menos de la crujía (la cubierta tiene 2,95–3,0 m de ancho útil). Momento máximo: 0,687 × 6 = 4,12 t·m.")
rows = []
for r in D.INC:
    rows.append([r['estado'], f(fl(r['sum_y_m']), 1), f(fl(r['phi_gr']), 2), f(fl(r['P1_cm']), 1), f(fl(r['P2_cm']), 1), f(fl(r['P3_cm']), 1), f(fl(r['U_cm']), 1)])
tabla('Elongaciones esperadas de los péndulos en los 9 estados (0 a 8) [cm]', ['Estado (movimiento)', 'Σ y [m]', 'Escora φ [°]', 'P1 (4,6 m)', 'P2 (3,9 m)', 'P3 (3,0 m)', 'Tubo U (2,8 m)'], rows, 'elong')
fig('entregables/C1/informe/figuras/inclinacion_recta.png', 11.5, 'Momento escorante vs tan φ: la recta del procedimiento de la 2/16 (R² = 0,999976, n = 9, φ de 0 a 3,1°; no es una regresión de diseño). Desvío máximo 0,41 % ≪ ±4 %.')
w("**Chequeo contra la Ord. 2/16:** escora inicial −0,04° (≤ 0,5°, cumple); escora de 0,96–1,04° (1/3) a 3,00–3,08° (máximo) por banda, dentro de 1–4° (cumple); deflexión ≥ 15 cm en los tres péndulos (mínimo 16,2 cm en P3); 8 movimientos con la secuencia normalizada; recta dentro de ±4 % (desvío máximo 0,41 %); pesos y personas se restan para llegar a la rosca. La IACS Rec. 31 solo se usó como referencia (GM de prueba 2,46 m ≥ 0,20 m; asiento 5,4 cm).")
w("## 11.5 Cálculo del KG y de la rosca")
eq(11.1, "GM = W · y · cos φ / (Δ · tan φ) ,   KG = KM − GM")
w("La fórmula lineal de la prueba (tan φ = M / (Δ·GM)) **sobrestima el KG en 24,1 mm** porque el KM crece con la escora (efecto de la escora finita; con costados verticales sería solo 5,4 mm). **Debe corregirse en el informe real**: restar 24,1 mm (usando el KN de Maxsurf o del programa propio) o calcular KG = (KN(φ) − TCG · cos φ) / sen φ para cada estado. Resultado de la inversión de la prueba virtual:")
tabla('Resultado de la prueba virtual y comparación con C0', ['Magnitud', 'Prueba virtual', 'C0 v14 (estimado)', 'Diferencia'], [
 ['Δ en rosca', '28,609 t', '28,609 t', '0'], ['LCG en rosca', '8,580 m', '8,580 m', '0'], ['KG de prueba (sin corrección de escora finita)', '1,917 m (verdadero 1,893)', '–', '+24,1 mm'],
 ['KG en rosca, sin corregir', '1,792 m', '1,765 m', '+26,9 mm'], ['**KG en rosca, corregido**', '**1,767 m**', '1,765 m', '**+2,8 mm**']], 'inc5')
w("**Precisión (Monte Carlo, N = 20 000, semilla 20261206; errores de instrumentos [EST], sin ficha):** σ(GM) = 0,018 m (0,72 %); σ(KG de rosca) = 0,025 m (IC95 ±0,049 m; 1,4 %); σ(LCG de rosca) = 0,013 m (±0,025 m); σ(Δ de rosca) = 0,190 t (±0,37 t; 0,67 %). Dominan el Δ leído de los calados y la sustracción de los pesos de prueba (2,75 t con z de 2,8–2,9 m), no los péndulos. **La prueba, así diseñada, recupera KG y LCG de rosca con ±5 cm y ±3 cm (IC95), bien dentro del margen de C0 (+0,20 m en KG).** En una prueba real el resultado reemplaza al de C0 y las condiciones del cuadernillo se recalculan.")
w("**Pendientes:** el modelo de informe completo (firmas de la Prefectura, hojas de péndulos, francobordos medidos) **[NV]**, la altura libre para colgar los péndulos de 4,6 y 3,9 m, y el estado de los tanques si no se pudiera vaciar el combustible (cambia la superficie libre).")
w()

# ------------------------------------------------------------------------------------------------ 12 Averia
w("# 12. Estabilidad con avería y compartimentado (HSC 2.6 y 2.15; verificación voluntaria) (para la cátedra)")
w("**¿Se exige?** Por el texto leído del HSC Code, la avería **no es obligatoria** para esta lancha: el Código se aplica a viajes internacionales y a naves de carga de 500 GT o más (esta lancha tiene unos 44–55 GT [NV: fórmula del Convenio de Arqueo]); además tiene 11 personas (≤ 12 pasajeros). Es exigible solo si la Prefectura o la Ord. 1/16 3.5.1 equiparan la lancha a una nave HSC **[NV]**. Por prudencia y a pedido de la cátedra se **verifica de forma voluntaria** y los resultados se rotulan “cumple (voluntario)”.")
w("**Hipótesis (HSC 2.6.7 a 2.6.10).** Con ∇ = 33,565 m³ (∇^{1/3} = 3,226 m): avería lateral de longitud 2,419 m, penetración 0,645 m y altura total, en cualquier punto del perímetro; proa y popa según 2.6.8; fondo con desgarro de 10,73 m desde proa o 3,85 m en cualquier lugar, penetración 0,129 m y ancho 0,323 m. Permeabilidades (2.6.2): máquinas 0,85; alojamiento 0,95; provisiones 0,60; espacio perdido 0,95; tanques 0,95 por (1 − llenado). Mamparos estancos BH1 a BH5 (x = 2,0; 5,5; 10,0; 14,0; 18,0 m): seis compartimentos E1 a E6. Los túneles de hélice no se inundan en el cálculo de permeables (se restan del volumen de E1 y E2); un compartimento tocado se inunda entero (conservador); un mamparo dentro de la extensión se considera dañado. **12 grupos posibles de compartimentos inundados** (E1, E1+E2, E2, E2+E3, E3, E3+E4, E4, E4+E5, E5, E5+E6, E6 y E4+E5+E6 por la avería de fondo).")
av = [r for r in D.AVE if r['cond'] in ('C1', 'C5', 'C7') and r['caso'] in 'E1 E1+E2 E2 E2+E3 E3 E3+E4 E4 E4+E5 E5 E5+E6 E6 E4+E5+E6'.split()]
tl = [r for r in D.AVE if r['cond'] == 'TLL' and r['caso'] in 'E1 E1+E2 E2 E2+E3 E3 E3+E4 E4 E4+E5 E5 E5+E6 E6 E4+E5+E6'.split()]
def agg(rs, k, fn): return fn(fl(r[k]) for r in rs)
tabla('Resultados de la avería: valores extremos de los 36 casos de servicio (C1, C5, C7 × 12 grupos) y del calado de 1,10 m', ['Magnitud', 'Exigido', 'C1, C5, C7 (36 casos)', 'T = 1,10 m (12 casos)'], [
 ['Inclinación total máxima (escora + asiento), HSC 2.15', '≤ 15° (20° transitorio)', f"{f(agg(av, 'inclinacion_total_deg', max), 1)}°", f"{f(agg(tl, 'inclinacion_total_deg', max), 1)}°"],
 ['Gama de estabilidad residual (Anexo 8 sec. 2)', '≥ 15° desde el equilibrio', f"{f(agg(av, 'rango_deg', min), 1)}° (mínimo)", f"{f(agg(tl, 'rango_deg', min), 1)}°"],
 ['Área bajo GZ residual', '≥ 0,015 m·rad', f"{f(agg(av, 'area_m_rad', min), 3)} m·rad (mín.)", f"{f(agg(tl, 'area_m_rad', min), 3)}"],
 ['GZ residual máximo', '≥ M/Δ + 0,04 m: 0,110–0,123 m', f"{f(agg(av, 'GZmax_res_m', min), 3)} m (mín.)", f"{f(agg(tl, 'GZmax_res_m', min), 3)} m"],
 ['Francobordo positivo en el borde (2.6.12.3)', '> 0', f"{f(agg(av, 'fb_borde_m', min), 2)} m (mín.)", f"{f(agg(tl, 'fb_borde_m', min), 2)} m"],
 ['Escora de equilibrio máxima', '–', f"{f(agg(av, 'escora_eq_deg', max), 2)}°", '–'],
], 'averia')
w("**Todos los casos cumplen (2.15 y Anexo 8 sec. 2).** Las escoras son casi nulas porque los compartimentos se inundan completos y simétricos (la escora es solo la del TCG). El peor caso es C5 con E4+E5+E6 (asiento 4,6° por proa) y C1 con E1+E2 (3,9° por popa, gama 42,0°, limitada por la inundación progresiva por la abertura más baja de la popa). **A T = 1,10 m (Δ ≈ 44 t) también cumple**: el compartimentado no limita el calado de francobordo.")
w("**Hs post-avería (HSC 2.6.12.1: la flotación final debe quedar a 50 % de Hs por debajo de cualquier abertura por la que pueda entrar agua).** Con Hs = 4 m (Ord. 4-17 4.3.2; 50 % = 2,0 m) **no cumple, y no puede cumplir**: con la cubierta a 2,45–2,55 m y la lancha intacta a 0,97 m de calado, el franco libre ya es de 1,5 m, menor que 2,0 m. La regla del HSC está pensada para el Hs de la limitación operativa de la nave. Se calcula entonces el **Hs máximo admisible después de la avería**, igual a dos veces el margen mínimo flotación–abertura:")
tabla('Hs admisible después de la avería (limitación operativa; F62 como referencia)', ['Cálculo', 'Hs admisible', 'Hipótesis'], [
 ['Peor caso, aberturas no estancas y a la intemperie (C5 + E4+E5+E6; abertura que manda: ESC_PP, z 2,686 m)', '1,68 m', 'margen mínimo flotación–abertura 0,84 m; Hs = 2 × margen'],
 ['Peor caso incluyendo escotillas estancas (misma condición)', '1,61 m', 'margen 0,803 m (c1_hs_postaveria, A4-182)'],
 ['**Valor declarado en este cuadernillo**', '**1,5 m**', 'redondeo hacia abajo de 1,61 m; limitación operativa, no requisito de diseño'],
], 'hs')
w("**Decisión sobre el valor declarado (A4-182, ratificada por A3-198).** En v13 se declaraba 1,4 m (rango 1,4–1,7 m, con un desacuerdo abierto entre dos cálculos); con v14 hay un único cálculo (el de A4, que A3 reproduce con una diferencia de 0,07 m en el margen, del lado seguro para A4) y se declara **Hs ≤ 1,5 m**: redondeo hacia abajo del menor valor calculado (1,61 m). Como referencia de la mar de la zona, la carta H-5099 aportada por Ana (F62; lectura visual de imagen, fuente, período y percentil **[NV]**) da bandas de Hs de 1,0–1,5 m en el Río de la Plata y ≈ 1,0–1,25 m frente a Bahía Blanca: **referencia / orden de magnitud**, sin percentil ni período. Quiere decir que la lancha averiada puede volver a puerto con las olas corrientes de la zona, pero sin holgura estadística: con Hs mayor se aplica el criterio del Capitán. La instrucción es **Hs ≤ 1,5 m y vuelta a puerto a velocidad reducida** después de una avería. **Palanca (no aplicada, decide Ana):** para Hs = 2,0 m habría que subir la cota inferior de ESC_PP 0,20 m, ESC_CAD 0,18 m, ESCOBEN_CADENA 0,16 m y ESC_EMERG 0,14 m (cálculo de A4; el de A3 da 0,13 / 0,09 / 0,07 / 0,08 m).")
w("**Qué falta [NV]:** (1) etapas intermedias de inundación (Anexo 8 2.2: GZ máx ≥ 0,05 m y gama ≥ 7°) requieren tiempos y aberturas de comunicación: se evaluará en C2/C3 o en Maxsurf; (2) la altura de la zona vulnerable del fondo (figura HSC 2.6.8.1) no está en el texto, por lo que se tomó toda la altura (conservador); (3) la salida de gases (z ≥ 2,55 m con cuello de ganso) es propuesta y su masa (0,20–0,30 t [EST]) no está en la rosca de C0: queda dentro del margen del 15 %; (4) el cálculo de avería no se validó contra otro programa distinto; hubo una validación cruzada con un segundo cálculo propio de A3 (margen de aberturas 0,873 m contra 0,803 m de A4 en el peor caso; se adopta el de A4); (5) los 2 × 13 casos de avería de v14 los corre el motor de A4; la verificación independiente de A7 está pendiente (A4-184); (6) la corrida del calado de 1,10 m usa Δ = 44,09 t de la versión anterior (A4-183, pendiente menor).")
w()

# ------------------------------------------------------------------------------------------------ 13 Supuestos y pendientes
w("# 13. Supuestos, datos no verificados y pendientes de la alumna")
w("## 13.1 Qué falta para cerrar el cuadernillo")
tabla('Pendientes de la alumna / cátedra / Prefectura', ['Nº', 'Pendiente', 'Efecto si cambia'], [
 ['1', '**Texto completo de la Ordenanza 29/71** (arts. 2 y 8, definición de E, IRAM 4503): tamaño, color y ubicación definitiva de las marcas de calado y del nombre', 'solo el marcado; no cambia ninguna cifra de estabilidad'],
 ['2', '**Aprobación de la Prefectura del criterio alternativo de estabilidad** (Ord. 1/16 Ag. 2 1.2.2, eslora < 24 m): K1–K9 como están rotulados (K6 es del IS Code, K8 y K9 son propios)', 'si exigiera el IS 2.3 con tablas, está fuera de rango de validez'],
 ['3', '**Aprobación del apartamiento de la marca de francobordo** (HSC 2.9.2.1 y 5/03 4.4.2): marca única en x = 10,36 m; calado de asignación 0,970 m', 'posición del disco'],
 ['4', 'Condiciones de carga mínimas de la Ord. 1/16 Ag. 1 3.4.1 (texto original) y 1/16 3.3.3 (pasaje, aglomeración)', 'podría pedir una condición adicional'],
 ['5', '¿Se exige la avería (HSC 2.6/2.15; 1/16 3.5.1)? Hs post-avería declarado 1,5 m (confirmar con la cátedra; percentil y período de la carta H-5099 [NV])', 'instrucción 4.5'],
 ['6', 'Datos de identificación del buque, armador, astillero, año, señal distintiva, clase', 'carátula'],
 ['7', 'Prueba de inclinación **real** con el peso en rosca medido; recalcular las 18 condiciones. Masas reales del D16 MH + ZF 2050 A (pesos secos [NV]) y de túnel/hélices ([EST ±30 %])', 'toda la sección 7'],
 ['8', 'Corrida final en Maxsurf Stability con los offsets del modelo (`entregables/C1/modelo/`)', 'contrastar ±1 % en hidrostáticas, ±0,01 m en GZ'],
 ['9', 'Climatología de Bahía Blanca (engelamiento) y definición de Beaufort 6 para el viento', 'solo textos'],
 ['11', 'Revalidación de la línea FB/“D” con T = 0,974 m y verificación independiente (A7) de las averías y de los valores canónicos de v14', 'z de la marca de francobordo (0,970 m)'],
 ['10', 'Ficha de los motores (calor radiado, aire de combustión) para dimensionar las tomas de aire de la sala de máquinas y el silenciador/escape', 'pesos menores (≈ 0,2 t, absorbidos por el margen de 15 %)'],
], 'pend13')
w("## 13.2 Lista de supuestos [EST] y datos [NV]")
w("- **Personas:** 95 kg por práctico con equipo y 85 kg por tripulante [EST]; sentados con el centro de gravedad a 0,80 m sobre el piso de cabina; de pie en cubierta a 0,90 m [EST].")
w("- **Peso en rosca y su centro** (28,609 t; KG 1,765 m): estimado de C0 v14, con margen del 15 %; los pesos de casco (12,5 t en C0; el casco estructural calculado en C3 da menos, A4-186: no se modificó el peso de C0), espesores y varios ítems son [NV]. Motor D16 MH + ZF 2050 A (4,06 t) con pesos secos [NV]; túnel (0,161 t) y hélices (0,040 t) [EST ±30 %]. Sensibilidad (C5): KG +0,05 / +0,10 / +0,20 m da GM 2,456 / 2,406 / 2,306 m (aún ≥ 2,30 m).")
w("- **K9 (5°)** es un criterio propio. **K8 (40°)** es un margen propio. **K6** es del IS Code y no del HSC.")
w("- **Balance φ1 = 15°** (HSC sin ensayos); **presión de viento 504 Pa**; **área de viento** de 48–50 m².")
w("- **Condiciones reglamentarias** C2, C3, C5, C6: por analogía con buques de pasaje [NV: 1/16 Ag. 1 3.4.1].")
w("- **Hongos** de ventilación con brazola de 0,45 m, tomas de aire de sala de máquinas en la casilla (z 3,55 m), llenado y venteo del combustible en x 3,50 y 4,20 m con z 2,935 y 3,077 m: son cambios de arreglo de C1 respecto del AG de C0 (aplicados en el arreglo de C1).")
w("- **Apéndices** [EST ±50 %]; **forro** 6 mm [EST].")
w("- **Errores de instrumentos** de la prueba de inclinación [EST].")
w("- **Combustible** 0,85 t/m³ [EST].")
w("## 13.3 Trazabilidad de las cifras (para la cátedra)")
tabla('Origen de las cifras del cuadernillo', ['Tema', 'Origen en el repositorio'], [
 ['Condiciones de carga e ítems de peso', '`calculos/agente4/c1_salida/c1_condiciones_items.csv`, `c1_condiciones_resumen.csv` (decisiones A4-99, A4-108)'],
 ['Hidrostáticas, GZ, KN, KG límite, inundación, criterios', '`calculos/agente4/c1_motor/salida/` (A4-102 a A4-104, A4-112, A4-181 y A4-182 para v14); `c1_v14_antes_ahora.md`'],
 ['Francobordo, marcas, aberturas, tanques', '`calculos/agente3/salida_c1/` (A3-121 a A3-125, A3-141, A3-142, A3-195, A3-198); fuentes F32, F33, F40'],
 ['Arreglo v14: túnel, ejes paralelos, motor D16 MH', '`equipo/registro_cambios_v14.md`; `calculos/agente3/c0_v14.py`; A3-192 a A3-199; A4-174 a A4-178'],
 ['Mar de referencia (Hs de la zona)', 'fuente F62 (carta H-5099 de Ana; lectura visual, [NV]); A4-182'],
 ['Avería', '`calculos/agente4/c1_motor/salida/averia_casos.csv`, `hs_postaveria.txt` (A4-113, A4-182; A3-143, A3-198); fuente F43'],
 ['Prueba de inclinación', '`calculos/agente4/c1_salida/c1_inclinacion.txt` (A4-115; A3-131, A3-148); fuente F41'],
 ['Verificación independiente', '`equipo/verificaciones_agente7.md` (C1-V01 a V40)'],
 ['Regla operativa, agua dulce, GM canónico, centroide del viento', '`calculos/agente4/c1_salida/c1_a118*` (A4-118, A4-187; GMc ≥ 2,30 m según A4-187/A3-207): `c1_a118_canonico.csv`, `c1_a118_agua_dulce_K1_K9.csv`, `c1_a118_kglim_rejilla.csv`, `c1_a118_tabla81_nueva.csv`, `c1_a118_tabla_tripulacion.csv`'],
 ['Modelo de cuadernillo', 'fuente F39 (estructura de cuadernillo de referencia)'],
], 'traza')
w("Las citas “A3-xx”, “A4-xx” y “C1-Vxx” son las decisiones y verificaciones del equipo de proyecto, registradas en `equipo/`.")

w()
w("PAGEBREAK")
w("# Anexo A. Planilla en blanco de control de carga")
w("Fotocopie esta hoja y complétela antes de cada salida (sección 6.2). Parta del buque en rosca (28,609 t; x 8,580 m; y 0,000 m; z 1,765 m). Para agua dulce, ver sección 3.4.")
filas = [[f"{n}", '', '', '', '', '', '', '', ''] for n in range(1, 17)]
tabla('Planilla de pesos y centros de gravedad', ['Ítem', 'Peso w [t]', 'x [m]', 'y [m]', 'z [m]', 'w·x', 'w·y', 'w·z', 'ρ·iT [t·m]'], [['Buque en rosca', '28,609', '8,580', '0,000', '1,765', '245,5', '0,0', '50,5', '–']] + [[f"Ítem {n}", '', '', '', '', '', '', '', ''] for n in range(1, 11)] + [['**TOTAL**', 'Δ = Σw', '', '', '', 'Σw·x', 'Σw·y', 'Σw·z', 'Σρ·iT']], 'planilla')
tabla('Cálculo y verificación', ['Paso', 'Fórmula', 'Resultado', 'Límite'], [
 ['LCG', 'Σ(w·x) / Δ', '', '8,0 a 8,8 m'], ['TCG', 'Σ(w·y) / Δ', '', '≈ 0 (escora ≤ 1°)'], ['KG', 'Σ(w·z) / Δ', '', ''],
 ['KGv', 'KG + Σ(ρ·iT) / Δ', '', '≤ KGv máx(Δ) [tabla 8.1]'],
 ['Δ', 'Σw (agua dulce: × 1,025 para entrar a las tablas)', '', '26 a 35 t; ≤ 34,4 t'],
 ['KMt, T, Tpr', 'tabla 9.2 con Δ y LCG', '', ''],
 ['GMc', 'KMt − KGv', '', '≥ 2,30 m (o KGv ≤ KGv máx)'],
 ['Escora (°)', '57,3 · TCG / GMc', '', '≤ 1°'],
 ['Francobordo en proa', '3,050 − Tpr [m]', '', '≥ 1,6925 m'],
 ['Decisión', '¿Cumple? SÍ / NO', '', 'Si NO, no zarpar'],
 ['Fecha / hora / Capitán', '', '', '']], 'planilla2')
w()
w("PAGEBREAK")
w("# Anexo B. Tarjeta de bolsillo: límites y reglas")
w("Recorte o fotocopie esta tarjeta. Es un resumen de las secciones 3, 4, 6 y 8; ante cualquier duda vale el cuadernillo.")
tabla('Límites de servicio', ['Concepto', 'Límite'], [
 ['Desplazamiento máximo de servicio', '34,4 t (calado medio 0,974 m; marca de francobordo)'],
 ['Rango de validez de la regla', 'Δ 26–35 t; LCG 8,0–8,8 m'],
 ['Estabilidad (basta una)', 'GMc = KMt − KGv ≥ **2,30 m**, o KGv ≤ KGv máx(Δ) de la tabla de abajo'],
 ['Francobordo en proa', '≥ 1 692,5 mm (= 3,050 − Tpr ≥ 1,6925 m); a plena carga 2 126 mm'],
 ['Escora estática', '≤ 1° (corregir pesos o tanques)'],
 ['Combustible', 'alternar tanques; diferencia entre bandas ≤ 30 % de un tanque (3,3° por cada 100 %)'],
 ['Embarco por el costado', 'máximo 4 prácticos esperando en una misma banda'],
 ['Cargas en cubierta o techo', 'máximo 0,5 t sin recalcular (0,1 t en el techo = +0,011 m de KG)'],
 ['Agua dulce', 'Δ_dulce = 0,9756 Δ_mar; cala ≈ 1,1 cm más; línea “D” 11 mm sobre FB'],
 ['Zarpar', 'puertas, ventanas, escotillas, llenado y venteo de combustible cerrados'],
 ['Después de una avería', 'Hs ≤ 1,5 m y vuelta a puerto a velocidad reducida'],
 ['No apto', 'zonas con engelamiento; velocidad reducida con mar de aleta o de cuarta y en giros cerrados']], 'tarjeta1')
tabla('KGv máximo operativo según el desplazamiento (y GMc mínimo según el LCG)', ['Δ [t]', 'KGv máx [m]', 'GMc mín LCG 8,0', 'LCG 8,2', 'LCG 8,4', 'LCG 8,6', 'LCG 8,8'],
      [[f(fl(r['Delta_t']), 0), f(fl(r['KGv_max_operativo'])), f(fl(r['GMc_min_LCG8.0'])), f(fl(r['GMc_min_LCG8.2'])), f(fl(r['GMc_min_LCG8.4'])), f(fl(r['GMc_min_LCG8.6'])), f(fl(r['GMc_min_LCG8.8']))] for r in TTRI], 'tarjeta2')
# ---- Anexo C: antes / ahora (historico v13 -> v14), desde c1_v14_antes_ahora.md
w()
w("PAGEBREAK")
w("# Anexo C. Cambios de la versión anterior (C0 v13) a v14 (histórico)")
w("Este anexo es **histórico**: las cifras “v13” corresponden a la emisión del 2026-12-06 sobre C0 v13 (sin túnel; ejes con apertura hacia afuera, hélices Ø 0,90 m, motor de clase menor) y **no están vigentes**. Se conservan para que la cátedra vea qué cambió y cuánto (fuente: `calculos/agente4/c1_salida/c1_v14_antes_ahora.md`, A4-181 y A4-182). Origen del cambio: decisión de Ana de adoptar ejes paralelos a crujía con túnel parcial en el casco (A4-174 a A4-180, A3-187 a A3-199): el túnel permite hélices de Ø 1,00 m con ε = 7,33° y ψ = 11,32° de inclinación del eje (límite del reductor ZF 10° y ≤ 15° [NV]); el motor D16 MH con reductor ZF 2050 A reemplaza a la clase menor de C0 (+1,10 t).")
_ah = open(os.path.join(D.S4, 'c1_v14_antes_ahora.md'), encoding='utf-8').read().split('\n')
_rows = []
for ln_ in _ah:
    m_ = re.match(r'^\| (L0|C1|C2|C5|C7|E3-C5) \| ([\d.]+) -> \*\*([\d.]+)\*\* \| ([\d.]+) -> ([\d.]+) \| ([\d.]+) -> ([\d.]+) \| ([\d.]+) -> ([\d.]+) \| ([+-]?[\d.]+) -> ([+-]?[\d.]+) \|.*?\| ([\d.]+) -> ([\d.]+) \| ([\d.]+) -> \*\*([\d.]+)\*\*', ln_)
    if m_:
        g = m_.groups(); c_ = lambda s: s.replace('.', ',')
        _rows.append([g[0], f"{c_(g[1])} → **{c_(g[2])}**", f"{c_(g[3])} → {c_(g[4])}", f"{c_(g[5])} → {c_(g[6])}", f"{c_(g[7])} → {c_(g[8])}", f"{c_(g[9])} → {c_(g[10])}", f"{c_(g[11])} → {c_(g[12])}", f"{c_(g[13])} → **{c_(g[14])}**"])
assert len(_rows) == 6, len(_rows)
tabla('Condiciones principales: versión anterior (v13, histórica) → v14 vigente', ['Cond.', 'Δ [t]', 'LCG [m]', 'KG [m]', 'T [m]', 'Asiento [cm]', 'KMt [m]', 'GMc [m]'], _rows, 'antesahora')
tabla('Otros cambios de v13 (histórica) a v14', ['Tema', 'v13 (histórico, no vigente)', 'v14 (vigente)'], [
 ['Regla operativa de GM', 'GMc ≥ 2,15 m; tablas 8.1 y 9.2 de 26 a 34 t', '**GMc ≥ 2,30 m** (agua dulce exige 2,254–2,272 m); tablas a 35 t'],
 ['Δ máximo de servicio / calado', '32,9 t / 0,952 m', '34,4 t / 0,974 m'],
 ['Línea de francobordo (T_LL en x 10,36 m)', '0,950 m (FB asignado 1 511 mm)', '0,970 m (FB asignado 1 490 mm); línea “D” a +11 mm'],
 ['Borde de cubierta / llenado de combustible (C1)', '32,3° / 76,4°', '31,7° / 74,4°'],
 ['Fb en Ppr (C1)', '2 132 mm', '2 126 mm'],
 ['Hs post-avería', 'declarado 1,4 m (rango 1,4–1,7 m)', 'declarado 1,5 m (cálculo 1,61–1,68 m)'],
 ['Prueba de inclinación virtual: Δ / GM', '30,420 t / 2,268 m', '31,917 t / 2,464 m'],
 ['KG límite seguro a 34 t', '2,575 m', '2,576 m (K7 rige; a 35 t: 2,588 m)'],
], 'otros')
open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('md OK', len(L), 'lineas')
