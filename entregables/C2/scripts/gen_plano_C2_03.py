#!/usr/bin/env python3
"""C2_03 Secciones transversales del TUNEL parcial (A3-192: `C2_03_tunel_secciones_v14.dxf`), A3 apaisado, 1:40, con cuadro de parametros."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from planos_comun import Hoja, importar, cuadro
RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..')); OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos')
SRC = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c2', 'C2_03_tunel_secciones_v14.dxf')
ESC = 40.0; e = ESC; h = Hoja(420, 297, ESC); h.marco()
importar(h, SRC, 62 * e, 190 * e, th_mm=1.7, keep_text=lambda t: len(t) < 90 and not t.startswith('SECCIONES') and not t.startswith('arco'))
h.T((15 * e, 285 * e), 'SECCIONES TRANSVERSALES DEL TÚNEL PARCIAL DE HÉLICE (vista hacia proa; y + a estribor; disco D 1,00 punteado)', 3.6, 'TEXTO', 'l')
h.T((15 * e, 278 * e), 'Círculo R_t 0,54 m (D_t 1,08) en (y ±1,10; z 0,230) recortado por el fondo en V: arco asimétrico, más alto del lado de crujía. x ≤ 1,85: sección plena; 1,85-2,99: rampa 12°.', 2.4)
filas = [('Parámetro', 'Valor', 'Fuente'),
 ('Tipo', 'túnel parcial en el casco, uno por hélice (2)', 'A3-188; Blount F17'),
 ('D_t (d/D 4 %) / huelgo nominal', '1,08 m / 0,040 m (tol. ±0,010 m)', 'A4-175'),
 ('Profundidad p', '15 % de D_t; cielo z 0,770 m (constante)', 'A4-172/175'),
 ('Techo en la entrada', 'α 12° (límite 15° para Fn_V ≤ 2,5; Fn_V 1,92)', 'A4-175; F17 2.1'),
 ('Longitud / rampa', '2,99 m / 1,14 m', 'A3-187; A4-175'),
 ('Vacío (2 túneles)', '0,429 m³; peso +0,161 t [EST ±30 %]', 'A3-188'),
 ('Salida', 'abierta en el espejo; aleta abatible [EST]', 'F17 2.3'),
 ('Cielo bajo la flotación', 'C1 0,246 m; C7 0,124 m (≥ 0,05 m)', 'A4-176')]
cuadro(h, 15, 125, [58, 112, 52], filas, rh=7.2, th=2.3)
h.T((280 * e, 118 * e), 'NOTAS', 3, 'TEXTO', 'l')
for k, t in enumerate(['1. Geometría de A3 (c2_192_esquemas_v14).', '2. El túnel no comunica con el interior:', '   no es abertura de inundación (C1).', '3. Cotas de plano en m; secciones a x = 0,05 / 0,50 / 1,30 /', '   1,85 / 2,30 / 2,70 m.', '4. Escantillones del túnel: C3 (techo 10 mm, A4-185).']):
    h.T((280 * e, (111 - 5.2 * k) * e), t, 2.4, 'TEXTO', 'l')
h.rotulo('SECCIONES DEL TUNEL DE HELICE', 'C2_03', '1:40 (A3)')
h.guardar(os.path.join(OUT, 'C2_03_tunel_secciones')); print('C2_03 OK')
