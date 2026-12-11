# -*- coding: utf-8 -*-
"""C5 ronda 3 (A4, Ana: "opcion mas convencional, sin complicaciones"): escape humedo con silenciador waterlift y acceso en E2.
Geometria con el modelo de A3 (agente3/c5_modelo.py, SOLO LECTURA). Sin regresiones (R2 n/a). [EST] salvo lo leido del modelo."""
import sys, os, math
sys.dont_write_bytecode = True
from c5_comun import *
H3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente3'); sys.path.insert(0, H3)
import c5_modelo as M
o = Out('c5_r3_01_escape_acceso.txt')
o('== C5 ronda 3 (A4): escape humedo convencional (waterlift) y acceso en E2 ==')
# --- 1. dimensionado del silenciador waterlift
m_gas = 0.936; Tg = 90+273.15; rho = 101325/(287*Tg); Q = m_gas/rho*1.10
o(f'  Gas por motor {m_gas} kg/s (c5_r2_03) a 90 C tras el mezclador: {Q:.2f} m3/s.')
V_wl = 0.100   # m3 de cuerpo por linea [EST: practica de silenciadores waterlift de 200-250 mm ~ 0,08-0,15 m3; ficha NV]
D_wl, L_wl = 0.42, 0.80
Vc = math.pi/4*D_wl**2*L_wl
A_s = math.pi*D_wl*L_wl + 2*math.pi/4*D_wl**2
m_shell = A_s*0.003*7900*1.2      # inox 3 mm +20 % bridas/deflectores
m_agua = 0.40*Vc*1025
o(f'  Waterlift por linea: cuerpo {D_wl*1000:.0f} x {L_wl*1000:.0f} mm = {Vc*1000:.0f} L; chapa inox 3 mm (+20 %) {m_shell:.0f} kg; agua retenida 40 % = {m_agua:.0f} kg -> {m_shell+m_agua:.0f} kg/linea ; 2 lineas {2*(m_shell+m_agua):.0f} kg [EST +-35 %].')
v_in = Q/area(0.254); q = 0.5*rho*v_in**2
o(f'  Perdida del silenciador ~ K 3 x q (q {q:.0f} Pa en DN250) = {3*q/1e3:.1f} kPa a plena carga [EST +-40 %]. Contrapresion a plena carga: tubo y accesorios 1,8-2,1 kPa (A3-243/A4-240) + silenciador {3*q/1e3:.1f} = {1.8+3*q/1e3:.1f}-{2.1+3*q/1e3:.1f} kPa (< 10 kPa tipico [NV]).')
rho_a = 1025.0
o(f'  A ralenti (CORRECCION C5-61): la friccion con 1/10 del caudal es despreciable; manda la columna de agua del riser (0,95 m): {rho_a*g*0.95*0.5/1e3:.1f} kPa al 50 % de llenado (supuesto) y cota fisica {rho_a*g*0.95/1e3:.1f} kPa con el riser lleno -> RANGO 4,8 a 9,5 kPa (A3-243 tiene razon; el 6,7 de A4-240 sumaba una friccion inexistente). El limite tipico 10 kPa [NV] no deja margen demostrado a ralenti: se confirma con la guia del D16 (pedido A2); el waterlift ayuda porque vacia la columna al parar y evita el reflujo.')
# --- 2. ruta alternativa: |y| 1,00, z 2,05 (sobre BAT y TAB, FUERA del pasillo BAT-TF)
o('\n-- 2. Ruta del escape: se baja a |y| 1,00 (sobre BAT/TAB) para liberar el pasillo BAT-TF; silenciador en E1 --')
for k in ('BA3', 'BAT3'): M.COMP.pop(k, None)
PI = {k: v for k, v in M.PIPES.items() if not k.startswith(('I_BA3', 'B_O3', 'E_ESC'))}
PI_sin = {k: v for k, v in PI.items() if k not in ('L_X', 'F_X_S', 'F_X_B')}
def ruta(y, z, s=1, OD=0.30):
    pts = [(6.50, s*y, z+0.0685), (0.85, s*y, z+0.0685-0.0685*0.87), (M.ESC_XR, s*y, z), (M.ESC_XR, s*y, 2.90), (0.02, s*y, 2.90), (0.02, s*y, 2.72)]
    return dict(serv='ESC', fun='escape', DN=250, OD=OD, mat='', pts=pts, flujo='')
for y, z, PIx, nota in ((1.40, 1.95, PI, 'ruta A3 (pasillo)'), (1.00, 2.05, PI, 'bajada'), (1.00, 2.00, PI, 'bajada'), (1.00, 2.00, PI_sin, 'bajada con L_X/F_X reencaminadas por debajo (z <= 1,70)')):
    for s_ in (1, -1):
        P = ruta(y, z, s_); Ph = dict(P); Ph['pts'] = P['pts'][:3]
        hits, cielo, casco = M.verificar('ESC', Ph)
        gap = 9.0; who = None; Sh = M.muestrear(Ph['pts'], 0.04)
        for kk, Q_ in PIx.items():
            for p in Sh:
                for qq in M.muestrear(Q_['pts'], 0.04):
                    d = math.dist(p, qq) - 0.15 - Q_['OD']/2
                    if d < gap: gap, who = d, kk
        # y de la generatriz: ancho ocupado en el pasillo BAT-TF (|y| 1,15-1,87)
        yo = (y-0.15, y+0.15)
        inv = max(0.0, min(yo[1], 1.87) - max(yo[0], 1.15))
        o(f'  [{nota}] |y| {y:.2f} z {z:.2f} {"E" if s_>0 else "B"}: equipos {dict((a, round(b, 3)) for a, b in hits.items()) or "ninguno"}; cielo {cielo:.3f}; casco {casco:.2f}; tuberias {gap:.3f} ({who}); ocupa {inv*100:.0f} cm del pasillo BAT-TF (0,72 m)')
# --- 3. silenciador en E1
o('\n-- 3. Silenciador waterlift en E1 (x 0,40-1,20, |y| 1,00 +-0,21, z 1,70-2,12) --')
for s_ in (1, -1):
    cx, cy, cz = 0.80, s_*1.00, 1.91
    b = (cx-L_wl/2, cx+L_wl/2, cy-D_wl/2, cy+D_wl/2, cz-D_wl/2, cz+D_wl/2)
    lib = {k: M.box_dist((0, 0, 0), (0, 0, 0, 0, 0, 0)) for k in []}
    res = []
    for k, bb in M.OBS.items():
        dx = max(bb[0]-b[1], b[0]-bb[1], 0); dy = max(bb[2]-b[3], b[2]-bb[3], 0); dz = max(bb[4]-b[5], b[4]-bb[5], 0)
        d = math.sqrt(dx*dx+dy*dy+dz*dz)
        if d < 0.15: res.append((k, round(d, 3)))
    ciel = M.z_bajo_cubierta(cx) - b[5]
    o(f'  {"E" if s_>0 else "B"}: cielo local {M.z_bajo_cubierta(cx):.2f}, holgura al cielo {ciel:.3f} m; cajas a < 0,15 m: {res or "ninguna"}')
# --- 4. acceso
o('\n-- 4. Acceso en E2 bajo/junto al escape --')
o('  Con el tubo a |y| 1,00 z 2,05 (generatriz inferior z 1,90, 0,10 m sobre TAB tope 1,80 y 0,50 m sobre BAT tope 1,40), el pasillo BAT-TF (|y| 1,15-1,87; 0,72 m) queda LIBRE hasta el cielo: los puntos de trabajo (3,8; +-1,55) de las bocas de hombre de TF y los prefiltros (|y| 1,93-2,27) no quedan bajo el tubo. La altura util de E2 vuelve a la de siempre (piso 0,90 a cielo ~2,2-2,4 = 1,3-1,5 m), sin el "a gatas" de 0,90 m. El escape pasa sobre la baranda de baterias y el TAB (a 0,10 m: aislacion y escudo termico en el tramo, practica).')
o.close()
