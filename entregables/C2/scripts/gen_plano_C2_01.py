#!/usr/bin/env python3
"""C2_01 Esquema dimensional del alojamiento de la helice CON TUNEL (perfil de popa y vista de popa). Geometria: A3 (A3-192, `calculos/agente3/salida_c2/C2_01_helice_tunel_v14.dxf`,
generado por `c2_192_esquemas_v14.py`), copiada a la hoja con capas normalizadas; cuadro de cotas con valores de A3/A4. A2 apaisado, 1:25."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from planos_comun import Hoja, importar, cuadro
RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..')); OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos'); os.makedirs(OUT, exist_ok=True)
SRC = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c2', 'C2_01_helice_tunel_v14.dxf')
ESC = 25.0; e = ESC; h = Hoja(594, 420, ESC); h.marco()
x0, y0, x1, y1 = importar(h, SRC, 45 * e, 205 * e, th_mm=2.5)
h.T((30 * e, 392 * e), 'VISTA DE PERFIL (x-z, a la izquierda; arbotante, eje, hélice D 1,00 y túnel) Y VISTA DESDE POPA (y-z, derecha; sección x = 1,30 m)', 4.0, 'TEXTO', 'l')
h.T((30 * e, 384 * e), 'x desde el espejo (+ proa), y + a estribor, z desde la línea base; cotas en m. Flotaciones C1 plena y C7 ligera (peor inmersión). Túnel parcial d/D 4 %, p 15 %, α 12°.', 2.6)
xb = 50 * e; yb = 205 * e - 700.0 - 8.0 * e
h.PL([(xb, yb), (xb + 1000, yb)], 'COTAS'); h.L((xb, yb - 40), (xb, yb + 40), 'COTAS'); h.L((xb + 1000, yb - 40), (xb + 1000, yb + 40), 'COTAS'); h.T((xb + 1100, yb), '1 m (escala gráfica)', 2.4, 'COTAS')
filas = [('N°', 'Cota', 'Valor', 'Estado / fuente'),
 ('1', 'Hélice: D / Z / A_E/A_0 / P/D / rpm', '1,00 m / 5 / 0,90 / 1,076 / 770 rpm (i 2,467)', 'A4-175 [referencia / orden de magnitud]'),
 ('2', 'Centro de la hélice (x; y; z)', '(1,30; ±1,10; 0,230) m', 'A3-187/192; ejes paralelos a crujía'),
 ('3', 'Túnel: D_t / d/D / huelgo punta-techo', '1,08 m / 4 % / 0,040 (medido 0,042) m; tol. ±0,010', 'A4-175, A3-192; Blount F17'),
 ('4', 'Cielo del túnel (z) y bajo la flotación', 'z 0,770; C1: 0,246 m; C7: 0,124 m (≥ 0,05)', 'A4-176; A3-192'),
 ('5', 'Túnel: sección plena / rampa / largo', 'x 0-1,85 / 12° (1,14 m) / 2,99 m; vacío 0,429 m³ (2)', 'A3-187/188; A4-175'),
 ('6', 'Inclinación del eje ε / ψ total / τ', '7,33° / 11,32° / 3,99°; motor 2,67° proa abajo', 'A4-175 (límite ZF 10°; ψ ≤ 15° [NV])'),
 ('7', 'Punta baja bajo la línea base', '0,27 m', 'A3-192'),
 ('8', 'Punta - quilla / punta - punta / entre ejes', '0,601 m / 1,20 m = 1,20 D / 2,20 m', 'A3-192 (≥ 0,5 D, Gerr F19)'),
 ('9', 'Pala - timón (mecha en x 0,40)', '0,89 m = 0,89 D', 'A3-187 (≥ 0,15 D)'),
 ('10', 'Arbotante (x) / salida del eje (x; z) / tramo expuesto', '1,875 m / (3,66; 0,533) / 2,38 m', 'A3-190/192; A4-175'),
 ('11', 'Calado de navegación C1', '1,282 m', 'A4-176'),
 ('12', 'Ejes portahélice / intermedio', '105 / 85 mm [NV]', 'a confirmar con la clase (C3)')]
cuadro(h, 20, 168, [8, 92, 112, 88], filas, rh=7.6, th=2.5)
h.T((345 * e, 160 * e), 'NOTAS', 3, 'TEXTO', 'l')
for k, t in enumerate(['1. Geometría de A3 (c2_192_esquemas_v14) con los valores de cierre', '   de A4-174...188; hubo ratificación entre A3 y A4.', '2. Maza 162 mm [EST]; arbotante, timón y limera: propuesta [EST].',
                       '3. El túnel va inundado: no es abertura de inundación', '   (cielo bajo la flotación, no comunica con el casco).', '4. Opciones descartadas (sin túnel, toe-out): ver Anexo H del informe.']):
    h.T((345 * e, (152 - 5.2 * k) * e), t, 2.4, 'TEXTO', 'l')
h.rotulo('ESQUEMA DIMENSIONAL DE LA HELICE CON TUNEL', 'C2_01', '1:25 (A2)')
h.guardar(os.path.join(OUT, 'C2_01_esquema_dimensional_helice')); print('C2_01 OK', x0, x1, y0, y1)
