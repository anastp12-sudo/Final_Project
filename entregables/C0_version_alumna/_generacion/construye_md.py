#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye entregables/C0_version_alumna/informe/informe_C0_alumna.md a partir de informe_C0.md (v13, solo lectura)."""
import re, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from sanea import limpia_codigos
from reglas_md import L

RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
SRC = os.path.join(RAIZ, 'entregables', 'C0', 'informe', 'informe_C0.md')
DST = os.path.join(RAIZ, 'entregables', 'C0_version_alumna', 'informe', 'informe_C0_alumna.md')

txt = open(SRC, encoding='utf-8').read()
faltan = []
for a, b in L:
    if a not in txt:
        faltan.append(a[:90])
    txt = txt.replace(a, b)
if faltan:
    print('REGLAS SIN COINCIDENCIA (%d):' % len(faltan))
    for f in faltan: print('  -', f)

from reglas_v14 import R14
for a, b in R14:
    txt = a.sub(b, txt)
lin = txt.split('\n')
def idx(prefijo):
    for i, l in enumerate(lin):
        if l.startswith(prefijo): return i
    raise KeyError(prefijo)
iRef, iA, iC, iD, iE, iF, iG = (idx(p) for p in ('# Referencias', '# Anexo A.', '# Anexo C.', '# Anexo D.', '# Anexo E.', '# Anexo F.', '# Anexo G.'))
cabeza = lin[:iRef]
anexoAB = lin[iA:iC]
anexoE = lin[iE:iF]
anexoG = lin[iG:]
refs = lin[iRef:iA]

# ------------------------------------------------------------------ referencias
def ref(n):
    for l in refs:
        if l.startswith('- [%d]' % n): return l
    raise KeyError(n)
def desde(l, marca, pref):
    i = l.index(marca); return pref + l[i:]
nr = ['# Referencias']
nr.append(ref(1)); nr.append(ref(2))
nr.append(desde(ref(3), 'BWB Pilot 20 WP:', '- [3] Fichas técnicas de fabricantes y datos de buques modelo (BWB, Damen, ZEYA, Holyhead) y consumos declarados de lanchas de prácticos. '))
nr.append(re.sub(r'^- \[4\] fuentes/\S+ \(F02\): ', '- [4] Perfil operacional local: ', ref(4)))
nr.append(re.sub(r'^- \[5\] fuentes/\S+ \(F03\): ', '- [5] Métodos de proyecto: ', ref(5)))
nr.append(re.sub(r'^- \[6\] fuentes/\S+ \(F04\): ', '- [6] Motores: ', ref(6)))
nr.append(re.sub(r'^- \[7\] fuentes/\S+ \(F05\): ', '- [7] Métodos de ampliación: ', ref(7)))
for n in (8, 9, 10):
    nr.append(re.sub(r' \(contexto/material_ana/[^)]*\)', '', ref(n)))
nr.append('- [11] Planilla de lanchas de prácticos de partida (Datos_Proyecto_Final.xlsx); no se usan las columnas de combustible ni de autonomía.')
nr.append('- [12] Programas de cálculo propios en Python (no se utilizaron Maxsurf ni AutoCAD): modelo del casco y tanques (`casco.py`, `c04_cierre_trim.py`), selección de modelos (`seleccion_modelos.py`), cierre v14 de pesos, potencia y combustible (`a4_174_pesos_condiciones_v14.py`), casco con túnel de hélice (`c0_v14.py`), circulación (`c06_circulacion.py`) y cifras de este informe (`calc_c0_v14.py`).')
nr.append('- [13] Salidas de los programas anteriores: `valores_finales_C0.md`, `a4_174.txt` y `verificaciones_c04.csv`; verificación independiente con un segundo cálculo.')
nr.append('- [14] Serie NTUA de doble pantoque: Grigoropoulos, G. y Loukakis, T., resistencia de la serie sistemática (1999, SNAME Trans. 110, 2002; olas regulares, 2010).')
nr.append('- [15] Normas usadas solo por analogía (extractos verificados): HSC Code 2000 cap. 4.7 (escape); SOLAS II-2/13; ISO 14122-3 (solo 600 ≤ g + 2h ≤ 660 mm verificado), ISO 9094 e ISO 15085 (parcial). Ordenanzas 3-19 y 3-02 de la PNA y Workboat Code: no pudieron leerse.')
nr.append('- [16] Túnel y huelgos de hélice: Blount, Design of Propeller Tunnels for High-Speed Craft (leído con figuras 1 y 3); Gerr, huelgos de hélice y túneles (texto no accesible: solo los huelgos de una captura, sin verificar el texto); huelgos de otros fabricantes (no verificados); Borda (1982, túnel de 40 % D, DTNSRDC) y Ellis y Alder (1977, túnel profundo, DTNSRDC), solo como cota cualitativa.')
nr.append('- [17] Auditoría de la regla R² ≥ 0,8: `c0_regresiones.json` y cierre v14 (`cierre_v14/`).')
nr.append('')
nr.append('')

# ------------------------------------------------------------------ anexo C (reproduccion)
anexoC = '''# Anexo C. Reproducción de los cálculos y del informe
Los cálculos se realizaron con programas propios en Python (no se utilizaron Maxsurf ni AutoCAD). Cálculo del casco (v13 sin cambio en v14; astilla de proa P1 y p_c 1,3 en `casco_params.json`): `python3 c03_genera.py` (**no correr `c03_ajuste.py`**: tiene p_c = 1,6 fijo y pisaría `casco_params.json`); arreglo, trimado y valores finales, en este orden: `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c06_circulacion.py && python3 c04_valores_finales.py` (evacuación: `c04_evacuacion.py`, llamado por `c04_arreglo.py`).

Selección de modelos: `python3 seleccion_modelos.py`. Contraste NTUA: `c0_ntua_contraste.py`, `c0_ntua_aceleracion.py`, `c0_ntua_variantes.py`. Casco de referencia de partida: `c08_iges.py`, `c08_casco_ana.py`, `c08_analisis.py`, `c08_variante_proa.py` (salida en `salida_c08/`).

Cierre v14 de pesos, potencia y combustible: `python3 -I a4_174_pesos_condiciones_v14.py`, luego `a4_175_helice_tunel_v14.py`, `a4_176_gz_v14.py` y `a4_177_complementos_v14.py` (salida en `salida/`; los cierres v11 a v13 quedan como historia). Geometría del túnel: `c0_v14.py` y `c2_187_tunel_geom.py`. Cifras de este informe recalculadas: `python3 calc_c0_v14.py` (resistencia, NTUA, Mercier–Savitsky, consumo) y `python3 figuras_c0.py` (figuras v14 de calado, coeficientes, curva R–PE y perfil de misión).

IGES del casco v14 (con el vacío del túnel): `python3 casco/genera_iges_casco.py`; DXF 3D de tanques: `python3 tanques_dxf_c0.py`; actualización del paquete del modelo: `python3 actualiza_modelo_c0.py`. Planos: `python3 planos_lineas.py && python3 planos_arreglo.py && python3 planos_secciones.py && python3 planos_circulacion.py` (DXF, PDF y PNG a 220 dpi, más recortes en `planos/vistas/`).

Informe: `python3 genera_informe_c0.py` (genera el .docx desde el .md). Paquete del modelo para Maxsurf: carpeta `modelo/` (ver `LEEME.md`).
'''.split('\n')

# ------------------------------------------------------------------ anexo D (verificacion normativa, ex E)
anexoE[0] = '# Anexo D. Verificación normativa del arreglo (tabla completa)'
t = '\n'.join(anexoE)
t = t.replace('Tabla completa de `calculos/agente3/salida_c04/verificaciones_c04.csv` (copia en `modelo/arreglo/`)', 'Tabla completa de `verificaciones_c04.csv` (copia en `modelo/arreglo/`)')
t = t.replace('incluidas las filas de circulación CIRC y las correcciones A3-100 y A3-118/119 (142 verificaciones: 129 cumplen, 12 con “falta dato” y 1 no cumple; A3-120).',
              'incluidas las filas de circulación CIRC (142 verificaciones: 129 cumplen, 12 con “falta dato” y 1 no cumple).')
t = t.replace('Por pedido de A7 (C0-CL28) se actualizó el texto de la fila 49', 'Se actualizó el texto de la fila 49')
t = t.replace('la etiqueta fija del script la corrige A3)', 'la etiqueta fija del programa debe corregirse)')
anexoE = t.split('\n')

# ------------------------------------------------------------------ anexo E (evolucion, ex G)
anexoG[0] = '# Anexo E. Evolución del diseño: valores de versiones previas del cálculo'
t = '\n'.join(anexoG)
t = t.replace('Los valores de esta tabla **no están vigentes**: corresponden a cierres anteriores y se conservan para trazabilidad de la evolución del proyecto.',
              'Los valores de esta tabla **no están vigentes**: corresponden a cierres anteriores del cálculo y se conservan para trazabilidad de la evolución del proyecto, que avanzó por iteraciones entre el arreglo y las formas, por un lado, y los pesos, la potencia y los tanques, por otro (en v10 se incorporó el escantillonado del casco de aluminio; en v11, la prueba de circulación; en v12, la habilitación bajo cubierta; en v13, el casillaje de 1,4 t, el fondeo a x 16,0 y p_c 1,3; en v14, el túnel parcial de hélice, los ejes paralelos y el motor real, Anexo F).')
t = t.replace('menos las 2 filas nuevas de A3-119.', 'menos las 2 filas nuevas incorporadas en v13.')
anexoG = t.split('\n')

nuevo = cabeza + nr + anexoAB + anexoC + [''] + anexoE + [''] + anexoG
txt = '\n'.join(nuevo)

# ------------------------------------------------------------------ generico
def generico(l):
    # rutas de programas propios: sin directorios internos
    l = re.sub(r'calculos/agente[34]/', '', l)
    l = re.sub(r'entregables/C0/scripts/', '', l)
    # figuras y vistas: planos en la carpeta de la version
    l = l.replace('entregables/C0/planos/', 'entregables/C0_version_alumna/planos/')
    l = l.replace('entregables/C0_version_alumna/planos/', 'planos/')
    l = l.replace('entregables/C0/informe/figuras/', 'entregables/C0_version_alumna/informe/figuras/') if False else l
    l = re.sub(r'Gerr F19 via A4-40; figura leida por A4,', 'Gerr [16] via figura,', l)
    l = re.sub(r'\(A4 observo solape[^)]*\)', '(se observo un solape TAC-GEN; GEN eliminado: sin grupo electrogeno)', l)
    l = l.replace('Las auditorías citan valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42) de una versión previa de la muestra;', 'Versiones previas de la muestra dieron valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42);')
    l = l.replace('criterio de la alumna', 'criterio de proyecto').replace('planilla de la alumna', 'planilla de partida')
    l = l.replace('F11 HSC', 'HSC').replace(' (R-12)', '')
    l = limpia_codigos(l)
    return l
out = []
for l in txt.split('\n'):
    if l.startswith('FIG') or l.startswith('VISTA') or l.startswith('PLANOS'):
        l = l.replace('entregables/C0/planos/', 'entregables/C0_version_alumna/planos/')
        l = re.sub(r'calculos/agente[34]/(?=[^|]*\|)', 'calculos/agente3/', l, count=0) if False else l
        # solo se limpia la parte del titulo (ultimo campo), no la ruta
        partes = l.split('|')
        partes[-1] = generico(partes[-1])
        l = '|'.join(partes)
    else:
        l = generico(l)
    out.append(l)
# celdas vacias: columna Origen -> 'Cálculo propio'; resto -> '–'
res = []
hdr = None
for l in out:
    if l.startswith('|'):
        celdas = l.strip().strip('|').split('|')
        if hdr is None:
            hdr = [c.strip() for c in celdas]
            res.append(l); continue
        if all(re.fullmatch(r'-+', c.strip()) for c in celdas):
            res.append(l); continue
        nc = []
        for k, c in enumerate(celdas):
            c2 = re.sub(r'^[\s;,]+|[\s;,]+$', '', c)
            c2 = re.sub(r'^\(\s*\)$', '', c2)
            if c2 == '':
                c2 = 'Cálculo propio' if (k < len(hdr) and hdr[k] == 'Origen') else '–'
            nc.append(' ' + c2 + ' ')
        res.append('|' + '|'.join(nc) + '|')
    else:
        hdr = None
        res.append(l)
out = res
G='entregables/C0_version_alumna/_generacion/figuras/'
txt = '\n'.join(out).replace('entregables/C0/informe/figuras/', G).replace('calculos/agente3/reg_', G+'reg_').replace('calculos/agente3/salida_c08/comparacion_cascos_c08.png', 'entregables/C0_version_alumna/_generacion/figuras/comparacion_cascos_c08.png').replace('No hay C_R de la serie para nuestro punto', 'No hay C_R de la serie para el punto de diseño')
txt = txt.replace('Los planos se producen en DXF (ezdxf) con exportación a PDF y PNG de alta resolución (220 dpi).', 'Los planos se producen en DXF (ezdxf) con exportación a PDF y PNG de alta resolución (220 dpi).\n\n**Herramientas utilizadas.** Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación.', 1)  # herramientas (pedido de la alumna)
for a, b in R14:
    txt = a.sub(b, txt)
open(DST, 'w', encoding='utf-8').write(txt)
print('escrito', DST, len(out), 'lineas')
