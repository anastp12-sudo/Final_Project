#!/usr/bin/env python3
"""C2_02 Linea de ejes paralela con TUNEL en la sala de maquinas (planta y perfil longitudinal en y +1,10), con escala humana y niveles de piso.
Geometria: A3 (A3-192, `calculos/agente3/salida_c2/C2_02_linea_ejes_tunel_v14.dxf`). A3 apaisado, 1:50. El arreglo general completo (cuatro vistas) es el plano de C0."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from planos_comun import Hoja, importar, cuadro, persona
RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..')); OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos')
SRC = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c2', 'C2_02_linea_ejes_tunel_v14.dxf')
ESC = 50.0; e = ESC; h = Hoja(420, 297, ESC); h.marco()
ox, oy = 20 * e, 200 * e
importar(h, SRC, ox, oy, th_mm=2.4, keep_text=lambda t: len(t) < 40 and not t.startswith(('brida z', 'eje hub-brida')))
# rótulos reubicados para que no se superpongan con otros textos ni con cotas
h.T((ox + 6500, oy - 6800), 'brida z 0.899 (+0.030 m)', 2.4, 'TEXTO', 'l')
h.T((ox + 3900, oy - 2250), 'eje hub-brida (planta) 5,20 m', 2.4, 'TEXTO', 'l')
# escala humana: persona sobre el piso E2 (z 0,90) de la sala de maquinas, en el perfil (cero de z en y = -7000)
persona(h, ox + 4200.0, oy - 7000.0 + 900.0)
# niveles de piso rotulados
for z, t in ((1000, 'E1 +1,00'), (900, 'E2 +0,90')):
    h.L((ox + 8300, oy - 7000 + z), (ox + 9500, oy - 7000 + z), 'NIVELES'); h.T((ox + 9550, oy - 7000 + z + (110 if z == 1000 else -230)), t, 2.4, 'NIVELES', 'l')
h.T((15 * e, 285 * e), 'LÍNEA DE EJES PARALELA A CRUJÍA CON TÚNEL: PLANTA (arriba) Y PERFIL EN y +1,10 (abajo, desplazado -7,0 m)', 3.6, 'TEXTO', 'l')
h.T((15 * e, 278 * e), 'x desde el espejo (+ proa); en planta y + a estribor; en perfil z desde la línea base. Mamparos BH0 (espejo), BH1 #4 (x 2,0), BH2 #11 (x 5,5). Cotas en m.', 2.4)
filas = [('Dato', 'Valor'),
 ('Motor / reductor (2 líneas)', 'D16 MH 551 kW + ZF 2050 A, 10°, i 2,467'),
 ('Motor y reductor: elevación', '+0,03 m (brida z 0,899); motor 2,67° proa abajo'),
 ('Ejes', 'paralelos a crujía, y ±1,10; sin toe-out'),
 ('Brida ZF (x; z)', '(6,50; 0,899) m'),
 ('Prensaestopa BH2 (x 5,5)', 'z 0,770 m'),
 ('Salida del eje por el casco', 'x 3,66; z 0,533; expuesto 2,38 m'),
 ('Arbotante', 'x 1,875 m sobre el techo del túnel'),
 ('Túnel (2)', '2,99 m; plena hasta x 1,85; cielo z 0,770'),
 ('Ejes: portahélice / intermedio', '105 / 85 mm [NV]'),
 ('Niveles de piso (C0)', 'E1 +1,00; E2 +0,90; E3 +0,70 m'),
 ('Izado', 'cáncamo ≥ 2,5 t (A4-164)')]
cuadro(h, 262, 262, [50, 88], filas, rh=7.2, th=2.3)
h.T((262 * e, 170 * e), 'NOTAS', 3, 'TEXTO', 'l')
for k, t in enumerate(['1. Geometría de A3 (c2_192_esquemas_v14); valores de A4-174...188.', '2. Motores sin mover (y ±1,10; cárter 0,30 m de C0 [NV: ancho real', '   del cárter D16 MH pendiente]).', '3. El arreglo general completo (cuatro vistas) es el plano de C0 v14.',
                       '4. Persona de 1,75 m como escala humana.']):
    h.T((262 * e, (163 - 5.2 * k) * e), t, 2.3, 'TEXTO', 'l')
h.rotulo('LINEA DE EJES CON TUNEL - SALA DE MAQUINAS', 'C2_02', '1:50 (A3)')
h.guardar(os.path.join(OUT, 'C2_02_linea_ejes_sala_maquinas')); print('C2_02 OK')
