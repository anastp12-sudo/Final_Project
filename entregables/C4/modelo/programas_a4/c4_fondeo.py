# -*- coding: utf-8 -*-
"""C4.1 (A4, debate C4-1 / C4.1.3, C4.1.5, C4.1.7): numeral de equipo ABS HSC 3-5-1/3.1, Tabla 1, opciones de fondeo, caja de cadenas, molinete, amarre/remolque, cargas de cubierta, pesos.
Fuentes: ABS HSC 2013 Part 3 Cap.5 Sec.1 (contexto/texto/ABS_HSC_estructura.txt l.9898-10760) = [V-local]; Ord. 7/94 (F63, V-web-parafraseo = NV); HSC cap.6 [V-local]; F64 catalogos [V-web].
Sin regresiones: todo es formula de regla/fisica o ficha de fabricante. Lo rotulado [NV]/[EST] es dato no verificado."""
import math
from c4_comun import *
o = Out('c4_fondeo.txt')
o('== C4.1 FONDEO Y AMARRE (A4) ==')
c = C.Casco()
# ---------- 1. EN ABS 3-5-1/3.1 ----------
o('\n-- 1. Numeral de equipo EN (ABS HSC 3-5-1/3.1, monocasco): EN = k D^(2/3) + m (B a + sum b h) + n A ; k=1, m=2, n=0,1 (SI) --')
def calc_EN(Delta=Delta_pc, Dl=Delta_rosca_con_margen, extra_A=2.0, H_techo=5.05, verbose=True):
    T_luz = c.calado_para_delta(Dl)                        # calado en rosca (sin asiento) [m]
    zWL = 0.974                                            # calado de verano medio v14 (T en Lw/2)
    a = c.zd(9.79) - T_luz                                 # francobordo en la flotacion en rosca, a media eslora L/2 [m] (3-5-1/3.1 'a')
    # area de perfil casco sobre la flotacion de verano, dentro de L (x 0..L_reglas), sheer real (ABS permite despreciar arrufo, aqui se incluye = conservador)
    n = 400; xs = [L_reglas*i/n for i in range(n+1)]
    h_casco = [max(float(c.zd(x)) - zWL, 0.0) for x in xs]
    A_casco = sum(0.5*(h_casco[i]+h_casco[i+1])*(xs[1]-xs[0]) for i in range(n))
    # casilla (cabina): x 7,5..13,26 (techo), y +-1,6 (b = 3,2 m > B/4 = 1,5 m: cuenta), altura desde cubierta (z 2,45 en crujia) a techo
    x0c, x1c = 7.5, 13.258
    A_cab = sum((H_techo - float(c.zd(x0c + (x1c-x0c)*(i+0.5)/100)))*(x1c-x0c)/100 for i in range(100))
    h1 = H_techo - float(c.zd(10.0)); b1 = 3.2
    A = A_casco + A_cab + extra_A
    EN = Delta**(2/3) + 2*(B*a + b1*h1) + 0.1*A
    if verbose:
        o(f'  Delta (plena carga, flotacion de verano) = {Delta:.3f} t -> Delta^(2/3) = {Delta**(2/3):.3f}')
        o(f'  T en rosca ({Dl} t, c/margen; casco.py sin asiento) = {T_luz:.3f} m ; francobordo a media eslora a = zd(L/2) - T_luz = {float(c.zd(9.79)):.3f} - {T_luz:.3f} = {a:.3f} m')
        o(f'  B a = {B*a:.3f} m2 ; casilla: b = {b1} m (> B/4 = {B/4}), h1 = {H_techo} - {float(c.zd(10.0)):.3f} = {h1:.3f} m -> b h = {b1*h1:.3f} m2')
        o(f'  A perfil: casco sobre WL 0,974 (x 0..{L_reglas}) = {A_casco:.2f} m2 ; casilla (x {x0c}..{x1c}) = {A_cab:.2f} m2 ; antenas/barandas/radar [EST] = {extra_A:.1f} m2  -> A = {A:.2f} m2')
        o(f'  EN = {Delta**(2/3):.3f} + 2 ({B*a:.3f} + {b1*h1:.3f}) + 0,1 x {A:.2f} = {EN:.2f}   (A/EN = {A/EN:.2f}; ABS 17: >0,9 -> +1 estacha)')
    return EN, A, a
EN, A, a = calc_EN()
o('  Sensibilidad (EN): ')
for lab, kw in (('rosca sin margen 24,88 t', dict(Dl=24.88)), ('A extra 0', dict(extra_A=0.0)), ('A extra 6 m2', dict(extra_A=6.0)), ('Delta 32,9 (v13)', dict(Delta=32.908)), ('techo 5,6 (barandilla)', dict(H_techo=5.6))):
    e, A2, a2 = calc_EN(verbose=False, **kw); o(f'    {lab:28s}: EN = {e:.2f}')
T1 = [(30,'UA1',75,192.5,12.5),(40,'UA2',100,192.5,12.5),(50,'UA3',120,192.5,12.5),(60,'UA4',140,192.5,12.5),(70,'UA5',160,220,14),(80,'UA6',180,220,14)]
fila = [r for r in T1 if r[0] <= EN][-1]
o(f'  Tabla 1 (3-5-1) [V-local]: EN = {EN:.1f} -> numeral inferior (nota *: valores intermedios usan el numeral INFERIOR) = {fila[1]} (EN {fila[0]}): 2 anclas sin cepo de {fila[2]} kg, cadena {fila[3]} m total, Ø {fila[4]} mm grado 1 (grado 2 no figura para este numeral)')
o(f'  Banda: EN {min(calc_EN(verbose=False,**k)[0] for k in (dict(Dl=24.88),dict(extra_A=0.0),dict(Delta=32.908))):.1f}-{max(calc_EN(verbose=False,**k)[0] for k in (dict(extra_A=6.0),dict(H_techo=5.6))):.1f}: todo dentro de UA2-UA3 (EN 40-59) [estimo: EN > 50 -> UA3]. EN < 50 daria UA2 (2 x 100 kg, misma cadena 192,5 m).')
o('  Hallazgo A2/F63 verificado: Tabla 1 NO tiene filas para EN < 30 y da 192,5 m de cadena (Ø12,5 mm) ya desde EN 30 -> C0 (40 m [EST]) NO cumple la tabla literal.')
EN_t = fila[0]
# ---------- 1b. Ord. 7/94 (V-web, NV) ----------
o('\n-- 1b. Ord. 7/94 (F73, V-LOCAL: contexto/texto/OM_PNA_7-94.txt; analisis completo en c4_ord794.py) --')
Lm = 0.5*(LOA+Lw)
NE2 = 10.76*Lm*(B/2+D) + 5.38*A     # A en m2 [NV: unidades de A]
NE1 = Delta_pc**(2/3) + 2*B*((D-0.974+0.0) + 2.60) + 0.1*A  # FB = D - T ~ 1,48 ; sum Hi = 2,60 (casilla)  [NE1 solo servicio irrestricto]
o(f'  NE2 = 10,76 L (B/2 + D) + 5,38 A, L = (LOA+Lw)/2 = {Lm:.2f} m: = {10.76*Lm*(B/2+D):.0f} + {5.38*A:.0f} = {NE2:.0f}  [A en m2: supuesto NV]')
o(f'  NE1 = D^(2/3) + 2 B (FB + sum Hi) + 0,1 A = {Delta_pc**(2/3):.2f} + 2x{B}x({D-0.974:.2f}+2.60) + {0.1*A:.2f} = {NE1:.1f} (Tabla C1 NO disponible: NV)')
C4 = [(1000,50,37,110,11.2,65,46.8,19.9),(1200,65,48,130,11.2,65,55.8,21.9),(1600,90,68,170,12.5,75,70.7,25.9),(2000,125,95,190,14,80,84.7,29.9)]
def interp(k): 
    lo = [r for r in C4 if r[0] <= NE2][-1]; hi = [r for r in C4 if r[0] > NE2][0]; t = (NE2-lo[0])/(hi[0]-lo[0]); return lo[k]+t*(hi[k]-lo[k])
o(f'  Tabla C4 interpolada a NE2 {NE2:.0f} (2 anclas): articulada {interp(1):.0f} kg / APA {interp(2):.0f} kg ; cadena {interp(3):.0f} m (Ø 12,5 mm); cabos {interp(5):.0f} m; remolque BS {interp(6):.1f} kN; amarre BS {interp(7):.1f} kN  [V-local: Ord. 7/94 Tabla C4, texto completo subido por Ana; ver c4_ord794.py]')
o('  Lectura: Ord. 7/94 C4 da ancla APA ~61 kg (= la del C0), cadena ~156 m y 2 anclas; ABS Tabla 1 da 2 x 120 kg y 192,5 m. Ambas EXCEDEN el 40 m de C0 por 4-5x.')
# ---------- 2. Opciones ----------
o('\n-- 2. Opciones de equipo de fondeo (masas: cadena [EST] 0,0218 d2 kg/m stud-link, d en mm, orden de magnitud NV; ancla/molinete catalogo F64) --')
d = 12.5; mu = 3.7   # kg/m: Ord. 7/94 Tabla B2 'masa aprox. por metro' Ø12,5 con contrete [V-local] (antes 0,0218 d2 = 3,41 de memoria)
BS1 = d*d*(44-0.08*d)*g/1000     # kN, grado 1, formula ABS Part 2 2-2-2/Tabla 2 de MEMORIA [NV]; contraste Ord.7/94 B3 (F64): 11 mm = 47,7 kN -> x(12,5/11)^2 = 61,6 kN
BS1_B3 = 47.7*(12.5/11)**2
o(f'  Cadena Ø12,5 grado 1: masa lineal {mu:.2f} kg/m [Ord. 7/94 Tabla B2, V-local; A4 v1-v3 usaba 3,41 de memoria]; carga de rotura BS = d2 (44-0,08 d) g = {BS1:.1f} kN [formula de memoria, NV]; escalado de Ord. 7/94 B3 (47,7 kN a 11 mm) = {BS1_B3:.1f} kN. GRADO 1 = referencia; se ADOPTA GRADO 2 (7/94 2.2.3): BS 92 kN, Tabla B2 [V-local], para cargas de diseno (ver mas abajo).')
ancla_T1 = fila[2]
def opcion(nombre, n_anc, m_anc, L_cad, L_cab=0.0, d_cab=0, molinete=57.0):
    m_ch = L_cad*mu; m_rope = L_cab*0.28   # poliamida 3 cordones Ø22: 0,28 kg/m [EST]
    tot = n_anc*m_anc + m_ch + m_rope
    return dict(nombre=nombre, n=n_anc, ancla=m_anc, L_cad=L_cad, m_cad=m_ch, L_cab=L_cab, m_cab=m_rope, total_sin_molinete=tot, con_molinete=tot+molinete)
ops = [opcion('A  ABS Tabla 1 literal: 2 x 120 kg sin cepo + 192,5 m Ø12,5', 2, 120, 192.5),
       opcion('A2 ABS Tabla 1 con 2 HHP (-25 %): 2 x 90 kg + 192,5 m', 2, 90, 192.5),
       opcion('B1 PROPUESTA: 1 HHP 90 kg + cadena 96,25 m (mitad de la Tabla 1, ABS 3-5-1/5.1; HSC 6.1.1/6.2.1)', 1, 90, 96.25),
       opcion('B2 alterna liviana: 1 HHP 90 kg + 20 m cadena + 144 m poliamida (ABS 5.5: cabo >= 1,5 x 96,25 m)', 1, 90, 20.0, 144.4),
       opcion('C  C0 actual [EST]: 1 HHP 60 kg + 40 m', 1, 60, 40.0)]
for r in ops:
    o(f"  {r['nombre']}\n      ancla(s) {r['n']*r['ancla']:.0f} kg + cadena {r['m_cad']:.0f} kg ({r['L_cad']} m) + cabo {r['m_cab']:.0f} kg ({r['L_cab']} m) = {r['total_sin_molinete']:.0f} kg (+ molinete 57 kg = {r['con_molinete']:.0f} kg)")
o('  Referencia C0: ancla+molinete 0,15 t + cadena 0,15 t = 0,30 t.')
# ---------- 2b. Poder de agarre (Apendice 3-5-A1, formula como impresa; unidades supuestas: A m2 frontal, Vw kn, Delta t, L m, Vc kn, Ap m2 -> kgf) [NV unidades] ----------
o('\n-- 2b. Poder de agarre requerido (ABS Ap. 3-5-A1: HP = 0,0195 A Vw2 + 0,114 D L Vc^1,825 + 7,74 Np Ap Vc2, [kgf?] NV) --')
Af = B*a + 3.2*2.60 + 3.0          # area frontal sobre la flotacion: casco B a + casilla b h + antenas [EST]
Vw, Vc, Np, Ap = 50.0, 3.0, 2, math.pi/4*1.0**2
HP = 0.0195*Af*Vw**2 + 0.114*Delta_pc*Lw*Vc**1.825 + 7.74*Np*Ap*Vc**2
o(f'  A frontal = B a + b h + 3 = {Af:.1f} m2 ; Vw = {Vw} kn, Vc = {Vc} kn, Np = {Np}, Ap = {Ap:.3f} m2')
o(f'  HP = {0.0195*Af*Vw**2:.0f} + {0.114*Delta_pc*Lw*Vc**1.825:.0f} + {7.74*Np*Ap*Vc**2:.0f} = {HP:.0f} kgf = {HP*g/1000:.1f} kN [unidades NV: orden de magnitud consistente con F_viento fisica]')
rho_a, Cd = 1.225, 1.2
F_w = 0.5*rho_a*(Vw*0.5144)**2*Cd*Af/1000
o(f'  Control fisico: F_viento a 50 kn = 0,5 rho V2 Cd A = 0,5 x {rho_a} x {Vw*0.5144:.1f}^2 x {Cd} x {Af:.1f} = {F_w:.1f} kN (+ corriente) vs HP {HP*g/1000:.1f} kN: mismo orden -> la formula impresa es plausible en kgf/SI')
for lam in (12, 15, 20, 30):
    o(f'    masa de ancla con factor de agarre {lam} (HP/masa, [NV: lo da el fabricante; HHP tipicos 15-30]) = {HP/lam:.0f} kg')
o('  => Ancla de 90 kg exige factor de agarre >= %.0f: HHP certificado (ABS 9.3: agarre >= 2x del sin cepo y reduccion 25 %% de 120 kg = 90 kg). [NV: certificado del fabricante]' % (HP/90))
# ---------- 3. Caja de cadenas ----------
o('\n-- 3. Caja de cadenas (volumen y peso) --')
def vol_cad(L, d=12.5): return 1.1*d*d*L/1e5   # m3, formula tipica de sociedades (DNV/LR) de MEMORIA [NV]
# volumenes geometricos del arreglo (casco.py): caja ancha x18,2-18,6 |y|<=0,5 ; nicho x18,6-19,0 |y|<=0,37 ; z 1,4..2,8
E1 = TQ.Espacio('caja', 18.2, 18.6, -0.5, 0.5, 1.4, 2.8, fluido='aire', rho=0.0012, f_estr=1.0, llenado_max=1.0, inutil_frac=0.0, tipo='local')
E2 = TQ.Espacio('nicho', 18.6, 19.0, -0.37, 0.37, 1.4, 2.8, fluido='aire', rho=0.0012, f_estr=1.0, llenado_max=1.0, inutil_frac=0.0, tipo='local')
V_caja = E1.props(2.8)['V'] + E2.props(2.8)['V']
o(f'  Volumen geometrico de la caja (arreglo A3: x 18,2-18,6 |y|<=0,5 + nicho x 18,6-19,0 |y|<=0,37, z 1,4-2,8, dentro del casco) = {float(V_caja):.3f} m3 ; (4 mm de chapa y refuerzos: x0,9 = {0.9*float(V_caja):.3f} m3)')
for r in ops[:4]:
    L = r['L_cad']; v = vol_cad(L)
    o(f"  {r['nombre'][:3]}: cadena {L} m -> V_est = 1,1 d2 L/1e5 = {v:.3f} m3 ; relleno de la caja {v/(0.9*float(V_caja))*100:.0f} % ; altura de pila sobre la huella del tramo ancho (0,4 x 0,9 m) ~ {v/(0.4*0.9):.2f} m (cota: la caja tiene 1,4 m)")
o('  Lectura: 96 m caben con 5x de holgura de volumen; 192,5 m caben con 2,6x pero la pila (0,9 m en el tramo ancho) obliga a usar todo el nicho; la formula 1,1 d2 L/1e5 es de reglas de sociedades de memoria [NV].')
o('  Estibadura: la cadena cae por el tubo de cadena desde el molinete (x 19,0-19,6, z 3,0-3,4) al centro de la caja (x ~18,5): inclinacion de la caida; punta fija al casco con dispositivo de zafa rapida FUERA de la caja (Ord. 7/94 A 3.5) -> acceso por la escotilla ESC_CAD (x 18,35-18,95, 0,6 x 0,6 m) o por el pique (BH5 x 18,0 sin aberturas bajo cubierta: el cable de zafa va por el tubo).')
# ---------- 4. Molinete ----------
o('\n-- 4. Molinete (Ord. 7/94 B 3.1.4; ABS 3-5-1/11) --')
F_izado = 41.7*d*d/1000     # kN, grado 2: 41,7 Dc2 [N] (Ord. 7/94 B 3.1.4 [V-local])
o(f'  Fuerza de izado normativa (30 min a 9 m/min): 41,7 Dc2 (grado 2) = 41,7 x {d}^2 = {41.7*d*d:.0f} N = {F_izado:.2f} kN [Ord. 7/94 B 3.1.4, V-local]; potencia mecanica a 9 m/min = {F_izado*1e3*0.15:.0f} W > 1200 W x eta 0,55-0,70: VER c4_ord794.py (D)')
m_cadena_colgada = lambda prof: (prof*mu + 90.0)*g/1000
o(f'  Carga real de izado a 20 m de agua (cadena colgada + ancla 90 kg, sin arrastre): {m_cadena_colgada(20):.2f} kN ; a 30 m: {m_cadena_colgada(30):.2f} kN ; con ancla enterrada 3 x peso = ~{3*m_cadena_colgada(20):.1f} kN')
o('  Maxwell HWC3500 (F64): tiro maximo 1590 kgf = 15,6 kN, estatico 2200 kgf = 21,6 kN, 1200 W 12/24 V, 57 kg, L 515 x 549 x 316 mm, 10 m/min  -> cumple 6,06 kN con holgura 2,6x. Cabe en la caja 0,6 x 0,6 x 0,35 de A3 (MOLINETE x 19,0-19,6).')
o('  Corriente de molinete: 1200 W / 24 V = 50 A (intermitente, < 5 min por maniobra) -> a C5 (balance electrico).')
BS_G2 = 92.0   # kN, rotura grado 2 Ø12,5 (Ord. 7/94 Tabla B2 [V-local]; grado 1 = 66 kN); 7/94 2.2.3: grado 1 normalmente NO con APA -> se adopta GRADO 2
BS1 = BS_G2
P_ = BS1
o(f'  Cargas de soporte (ABS 11.3.1): estopor NO unido al molinete: 45 % de B.S. = {0.45*P_:.1f} kN sobre el molinete y 80 % de B.S. = {0.8*P_:.1f} kN sobre el estopor y su soporte (tensiones <= fluencia).')
# cargas de mar sobre el molinete (11.3.2): ancho de pantalla B_w 0,549, alto H 0,316, largo 0,515
Bw, Hw, Lwn = 0.549, 0.316, 0.515
f_ = min(1+Bw/Hw, 2.5)
Px = 200*Bw*Hw; Py = 150*f_*Lwn*Hw
o(f'  Cargas de mar (11.3.2a): Px = 200 kN/m2 x B x H = 200 x {Bw} x {Hw} = {Px:.1f} kN ; Py = 150 x f x L x H, f = min(1+B/H, 2,5) = {f_:.2f} -> {Py:.1f} kN')
M = 0.057   # t
h_eje = 0.20 # m eje sobre la base [EST]
xi, yi = 0.260/2, 0.308/2   # grupo de 4 pernos (patron 260 x 308 mm)
Ab = 84.3e-6    # M12 8.8, area resistente mm2 -> m2 ; probamos M16
for nm, Aperno, prueba in (('M12 8.8', 84.3, 600), ('M16 8.8', 157.0, 600)):
    Rx = Px*h_eje/(4*xi); Ry = Py*h_eje/(4*yi)
    Rs = M*g/4
    R = Rx + Ry - Rs
    Fx = (Px - 0.5*M*g)/4; Fy = (Py - 0.5*M*g)/4
    Fcor = math.hypot(Fx, Fy)
    carga_prueba = prueba*Aperno/1000
    o(f'  Pernos {nm}: R_tracc = Px h/(4 x) + Py h/(4 y) - Rs = {Rx:.1f}+{Ry:.1f}-{Rs:.2f} = {R:.1f} kN/perno ; prueba {carga_prueba:.1f} kN -> coef. {carga_prueba/R:.2f} (>= 2,0: {"OK" if carga_prueba/R>=2 else "NO"}) ; corte horizontal {Fcor:.1f} kN/perno (a calzas/topes)')
o('  Las cargas de la cadena (45-80 % B.S.) son TRACCION en el plano de cubierta hacia proa: se reaccionan por el estopor/escobén y los topes (calzas) -> usar 4 x M16 8.8 (o A4-70) + 2 calzas de corte, y chapa insertada.')
# ---------- 5. Refuerzo de cubierta (para C3) ----------
o('\n-- 5. Refuerzo local de cubierta de proa (C4.1.7 -> C3) --')
t_cub, sigma_y, tau_adm = 5.0, 215.0, 0.60*125.0   # mm; N/mm2 (5083 H116 base, F57); HAZ 125 N/mm2 soldadura
F_est = 0.8*BS1*1e3   # N, 80 % B.S.
# estopor: fuerza horizontal 80 % B.S. sobre una base soldada de 150 mm largo x 2 cordones garganta 4 mm sobre chapa insertada 10 mm
Lw_ = 2*150.0; a_g = 4.0
tau_w = F_est/(Lw_*a_g*0.7071)   # garganta 0,7071*cateto
o(f'  Estopor: F = 0,8 B.S. = {F_est/1e3:.1f} kN sobre 2 cordones x 150 mm, garganta {a_g*0.7071:.2f} mm: tau = {tau_w:.0f} N/mm2 vs 0,6 x 125 (HAZ 5083, C3) = {tau_adm:.0f} -> {"CUMPLE" if tau_w<=tau_adm else "NO CUMPLE: aumentar cordon/longitud"}')
Lw2 = 2*250.0; a2 = 5.0*0.7071
tau_w2 = F_est/(Lw2*a2)
o(f'  Con base 250 mm y cateto 5 mm: tau = {tau_w2:.0f} N/mm2 -> {"CUMPLE" if tau_w2<=tau_adm else "NO"}')
o('  Propuesta para C3 (A4 editara los cuadros de C3 si A3 ratifica): chapa insertada de Al 5083 de 10 mm (0,9 x 0,9 m) bajo molinete+estopor+escobén en cubierta de proa (cubierta E6 5 mm -> 10 mm local), 2 baos reforzados T100x6+50x6 y puntal a la cuaderna #38 (x 19,0); masa +%.0f kg [EST]' % (0.9*0.9*0.010*2700 - 0.9*0.9*0.005*2700 + 2*0.9*(0.1*0.006+0.05*0.006)*2700 + 6.0))
# ---------- 6. Amarre y remolque ----------
o('\n-- 6. Amarre y remolque (Ord. 7/94 Tabla C4 [V-local]; ABS Tabla 2 solo desde EN 150 -> no aplica; HSC 6.1.3/6.1.4/6.3/6.4) --')
BS_tow = interp(6); BS_moor = interp(7)
o(f'  Remolque: BS >= {BS_tow:.1f} kN (Tabla C4 interpolada a NE2 {NE2:.0f}) ; estachas: BS >= {BS_moor:.1f} kN; ABS 17: A/EN = {A/EN:.2f} {"> 0,9: +1 estacha" if A/EN>0.9 else "<= 0,9"}')
# control fisico del remolque: resistencia a baja velocidad (REF: c2_resistencia.txt, M3 NTUA fuera de rango; M1/M2 no validos a V<12 kn) -> solo cota
R6 = 3.4
o(f'  Control fisico [REF/orden de magnitud]: R(6 kn) casco ~{R6} kN (c2_resistencia.txt M3 NTUA, fuera de rango) x factor dinamico 3-5 = {R6*3:.0f}-{R6*5:.0f} kN << {BS_tow:.0f} kN -> el valor normativo rige; HSC 6.3.3: velocidad maxima de remolque en el manual: 6 kn [propuesta].')
sw_tow = 1.2*1.6*BS_tow   # cabo de poliamida: BS >= k x 65 kN, k = 1,6 (7/94 4.1.2 a); bita dimensionada para el cabo adoptado
o(f'  Carga de diseno de la bita de remolque (HSC 6.1.4: margen >= 20 %): 1,2 x BS = {sw_tow:.1f} kN ; SWL marcada (ABS 19.5) <= 80 % = {0.8*sw_tow:.0f} kN')
sw_moor = 1.2*BS_moor
o(f'  Cornamusas: diseno 1,2 x {BS_moor:.1f} = {sw_moor:.1f} kN; SWL 80 % = {0.8*sw_moor:.0f} kN')
# bita de remolque: tubo Al 5083 H116 soldado, carga horizontal en la cabeza a h sobre cubierta
for Dt, tt in ((193.7, 10.0), (219.1, 10.0), (219.1, 12.5)):
    hh = 0.20
    Z = math.pi/32*(Dt**4-(Dt-2*tt)**4)/Dt     # mm3
    Mf = sw_tow*1e3*hh*1e3                       # N mm
    sig = Mf/Z
    o(f'  Bita de remolque tubo Ø{Dt}x{tt}: Z = {Z/1e3:.0f} cm3, M = {sw_tow:.1f} kN x {hh} m = {Mf/1e6:.1f} kN m -> sigma = {sig:.0f} N/mm2 vs 0,8 x 125 (HAZ 5083, soldadura de base) = 100 -> {"CUMPLE" if sig<=100 else "NO"}')
o(f'  Carga a la cubierta de la bita de remolque: H = {sw_tow:.0f} kN a 0,20 m -> momento al piso {sw_tow*0.2:.1f} kN m -> chapa insertada 10 mm y baos T100x6+50x6 (propuesta; elegir el primer diametro de las lineas anteriores que cumple).')
# pesos de amarre/remolque
n_estacha, L_estacha = 4, 72.0   # 7/94 Tabla C4 'longitud' 71,2 m (lectura literal, A4-217)
m_estachas = n_estacha*L_estacha*0.21     # poliamida 3 cordones Ø20: 0,21 kg/m [EST]
m_remolque = 72.0*0.35 + 2.0              # cabo de remolque poliamida Ø24 (BS >= 1,6 x 65 = 104 kN, 7/94 4.1.2 a) 72 m + guardacabo [EST 0,35 kg/m NV]
o(f'  Estachas: {n_estacha} x {L_estacha:.0f} m poliamida Ø20 mm (>= 20 mm, Ord. 7/94 B 4.1.4; BS ~ 70 kN >= {BS_moor:.1f}) = {m_estachas:.0f} kg ; cabo de remolque 72 m Ø24 = {m_remolque:.0f} kg [EST 0,21/0,35 kg/m NV catalogo]')
o('  Bitas/cornamusas (Ord. 7/94 B 4.1.5: >= 2 bitas a proa y 2 a popa): 4 cornamusas abatibles de Al (proa x 19,2 y +-0,9; popa x 0,7 y +-2,3), 2 cornamusas al traves (x 10,5, y +-2,9) y 1 bita de remolque proa (x 19,9 sobre crujia, delante del molinete) + 1 bita de popa de remolque (x 0,5 crujia) = 8 piezas [A3 ubica]. Masas [EST]: 4,5 kg cornamusa abatible x 6 + 14 kg bita x 2 = 55 kg.')
o('  4.4.2.1 (cubierta sin obstaculos): las cornamusas de las areas de embarco (x 0-7 y 13,5-20) deben ser ABATIBLES o empotradas en el trancanil/cinton (altura < 25 mm plegadas); la bita de remolque y el molinete son excepcion (proa x > 19,0, fuera del area de pasillo y puestos de embarco).')
# ---------- 7. Pesos y centros -> C0/C1 ----------
o('\n-- 7. Pesos y centros (C4.1.5): B1 propuesta vs C0 --')
mol = 57.0; estop = 8.0; esco = 12.0; boza = 3.0
it_new = [('ancla HHP 90 kg', 0.090, 19.55, 3.05), ('molinete HWC3500', 0.057, 19.30, 3.20), ('estopor+escobén+boza', 0.023, 19.8, 3.00),
          ('cadena 96,25 m', 96.25*mu/1000, 18.5, 1.80), ('estachas+remolque', (m_estachas+m_remolque)/1000, 16.1, 1.4), ('cornamusas+bitas', 0.055, 10.0, 2.6)]
it_old = [('C0 ancla+molinete', -0.15, 19.3, 2.8), ('C0 cadena 40 m', -0.15, 18.4, 2.0), ('C0 estachas+defensas portatiles (se mantiene defensas 0,05)', -0.05, 16.1, 1.4)]
mn = sum(i[1] for i in it_new); mo = sum(i[1] for i in it_old)
o(f'  Nuevo (B1): ' + '; '.join(f'{i[0]} {i[1]*1000:.0f} kg' for i in it_new) + f' = {mn*1000:.0f} kg ; C0 retirado {mo*1000:.0f} kg -> neto {1000*(mn+mo):+.0f} kg')
r = efecto_pesos(it_new+it_old)
o(f'  Efecto (neto absorbido por el margen de 3,73 t, Delta fijo): dLCG {r["dLCG"]*100:+.1f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.1f} cm por proa (C1 asiento +9,9 cm por popa -> {9.9-r["dtrim_cm_proa"]:+.1f} cm por popa)')
r2 = efecto_pesos(it_new+it_old, absorbe_en_margen=False)
o(f'  Sin margen (Delta crece): dDelta {r2["dDelta"]*1000:+.0f} kg, dT {r2["T_cm"]:+.2f} cm, dLCG {r2["dLCG"]*100:+.1f} cm, dKG {r2["dKG"]*100:+.2f} cm')
# opcion B2 y A
for nm, ch, cab in (('B2 (20 m cadena + 144 m poliamida)', 20.0*mu/1000, 144.4*0.28/1000), ('A literal 2 x 120 + 192,5 m', 192.5*mu/1000 + 0.12 + 0.0, 0.0)):
    its = [('anc', 0.090 if nm.startswith('B2') else 0.240, 19.55, 3.05), ('mol', 0.057, 19.3, 3.2), ('est', 0.023, 19.8, 3.0), ('cad', ch, 18.5, 1.8), ('cab', cab, 18.5, 1.8), ('amarre', (m_estachas+m_remolque)/1000+0.055, 14.0, 1.8)] + it_old
    rr = efecto_pesos(its)
    o(f'  {nm}: neto {rr["masa_t"]*1000:+.0f} kg; dLCG {rr["dLCG"]*100:+.1f} cm; dKG {rr["dKG"]*100:+.2f} cm; asiento {rr["dtrim_cm_proa"]:+.1f} cm por proa')
import json
json.dump(dict(items=it_new, EN=EN, A=A), open(os.path.join(SAL,'c4_fondeo.json'),'w'))
o.close()
