# -*- coding: utf-8 -*-
"""C3.6.3 (A4, tarea 2) Cargas de diseno segun ABS HSC 2013 Part 3 Cap.2 Sec.2 (3-2-2) para la lancha 21 m.  Entradas: C0 v13 / C2 / A4-143 (T_esc 1,10 m ; Delta slamming 34,4 t v14).
Reproducir: python3 -I c3_abs_cargas.py  -> c3_salida/c3_abs_cargas.txt, c3_abs_presiones.csv
Todo valor lleva parrafo y pagina de la regla (ver c3_abs_regla.py). [REC] = formula reconstruida del texto; [FIG] = figura no legible -> cota conservadora."""
import os, sys, io, csv, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c3_abs_regla as R
OUT = os.path.join(HERE, 'c3_salida'); os.makedirs(OUT, exist_ok=True)
buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); print(s, file=buf)
I = R.IN; L = R.LR
P('== ABS HSC 2013 Part 3 - CARGAS DE DISENO (3-2-2) ==')
P(f"Entradas: L (3-1-1/3.1 p.4: 97 % de Lw {I['L_load_line']}) = {L:.2f} m ; Lw {I['L_load_line']} m ; Bw {I['Bw']} m ; B {I['B']} m ; D {I['D']} m ; d = T_esc {I['d']} m (3-1-1/9 p.5; A4-143) ;")
P(f"         Delta {I['Delta_t']} t (3-1-1/17.1; plena carga C1 v14 (A4-179), NO 44,09 t) ; beta_CG {I['beta_cg']} deg ; V_serv {I['V_serv']} kn ; V_max {I['V_max']} kn (C2: Vmax libre calma 22,24 kn; 3-1-1/25 p.6 'velocidad de diseno')")
nbase, nmax = R.ncg_limites(); nmin = R.ncg_limites(modo='minimo')[0]
P(f"\n1) Aceleracion vertical n_cg (3-2-2/1.1 p.58): formula de diseno temprano [REC] n_cg = N2 (12 h1/3/Bw + 1) tau (50 - beta_cg) Vm^2 Bw^2/Delta con h1/3 de la Tabla 1 (p.59): Coastal 2,5 m, Riverine 0,5 m (nota 1: >= L/12 = {L/12:.2f} m), alta velocidad 4 m; tau {I['tau_ncg']} deg; beta_cg {I['beta_cg']} deg; Vm {I['V_m']} kn; Bw {I['Bw']} m; Delta {I['Delta_t']*1000:.0f} kg")
for m in ('fluvial_05', 'fluvial_L12', 'costero', 'alta_velocidad'):
    P(f"   servicio {m:15s}: h1/3 {R.h13_servicio(m):.2f} m -> formula {R.ncg_formula(R.h13_servicio(m)):.3f} g -> n_cg = {R.ncg_limites(modo=m)[0]:.3f} g (limites: minimo {nmin:.3f} g [L {L:.2f} m < 24 m, interpolado 2,0 g a 12 m -> 1,0 g a 24 m]; tope 1,39 + 0,256 Vm/sqrt(L) = {nmax:.3f} g)")
P(f"   => n_cg DE DISENO (BASE v14.1, modo '{R.NCG_MODO}') = {nbase:.3f} g (servicio COSTERO: la lancha opera en el mar abierto proximo a la boya de practico); v14 usaba el minimo {nmin:.3f} g (solo valido para Riverine); tope {nmax:.2f} g")
res = {}
for nombre, ncg in (('base', nbase), ('tope', nmax)):
    P(f"\n--- Caso n_cg {nombre} = {ncg:.3f} g ---")
    pfs = R.p_fondo_slam(ncg)
    P(f"2) Fondo, slamming 3-2-2/1.1.2 p.57 [REC]: pbxx = N1 Delta/(Lw Bw) (1+ncg) FD FV = 0,1*{I['Delta_t']*1000:.0f}/({I['L_load_line']}*{I['Bw']}) * {1+ncg:.3f} * FD*FV = {pfs:.1f} kN/m2 con FD=FV=1,0 [FIG: fig.3 y fig.5 no legibles; 1,0 es el maximo]")
    for s in (300, 450, 500, 1000):
        P(f"     piso de FD (Tabla 2 p.59, L<=24 m) a s = {s} mm: {R.FD_piso(s):.2f} -> pbxx(FD piso, FV=1) = {R.p_fondo_slam(ncg, FD=R.FD_piso(s)):.1f} kN/m2")
    pd, H = R.p_fondo_hidro()
    P(f"   Fondo, hidrostatica 3-2-2/1.1.3 p.57: H = 0,0172 L + 3,653 = {H:.3f} m ; pd = N3 (0,64 H + d) = 9,8*(0,64*{H:.3f} + {I['d']}) = {pd:.1f} kN/m2")
    Hs = R.Hs_costado()
    P(f"   Costado: Hs = max(0,083 L + d ; D + 1,22) = max({0.083*L+I['d']:.2f} ; {I['D']+1.22:.2f}) = {Hs:.2f} m (3-2-2/1.3 p.61)")
    for y in (0.7, 1.0, 1.5, 2.45):
        P(f"     ps(y={y} m) = N3 (Hs - y) = {R.p_costado_hidro(y):.1f} kN/m2 (min {0.05*R.N3*L:.1f} bajo L/15={L/15:.2f} m ; {0.033*R.N3*L:.1f} resto)")
    for Kv in (1.0, 2.0):
        P(f"     costado slamming 3-2-2/1.3.1 p.60 [REC] (bsx 55 deg, nxx = ncg Kv, Kv {Kv} [FIG fig.4: 0,8 a 2,0], FD 1): {R.p_costado_slam(ncg, Kv):.1f} kN/m2  (solo bajo L/12 = {L/12:.2f} m sobre la base y a proa de 0,125 L)")
    psf = R.p_proa_costado(37.0, 19.6)
    P(f"     costado proa 3-2-2/1.3.3 p.60: alpha 37 deg (casco.py x 16-18), beta 19,6 deg (entrada de la flotacion x 17-18), L>=30 m: psf(chapa Fa 3,25) = {psf:.1f} ; (refuerzo Fa 1,0) = {psf/3.25:.1f} kN/m2")
    P(f"3) Cubierta Tabla 3 p.66: expuesta 0,20L+7,6 = {R.p_cubierta('expuesta'):.2f} ; interior/casilla 0,10L+6,1 = {R.p_cubierta('interior'):.2f} ; alojamiento 5,0 kN/m2 ; sala de maquinas rho h (1+0,5 nxx) (rho>=7,04 kN/m3)")
    P(f"4) Casilla Tabla 4 p.66 (interpolada en L={L:.1f} m entre 12,2 y 30,5 m [NV]): frente chapa {R.p_casilla('frente_chapa'):.1f} ; frente refuerzo {R.p_casilla('frente_refuerzo'):.1f} ; lados chapa {R.p_casilla('lado_chapa'):.1f} / refuerzo {R.p_casilla('lado_refuerzo'):.1f} ; techo proa {R.p_casilla('techo_proa'):.1f} ; techo popa {R.p_casilla('techo_popa'):.1f} kN/m2")
    pt0, h0, h20 = R.p_tanque(0, 0, nxx=ncg*1.0, z_inf=0.2)
    pt1, h1, h21 = R.p_tanque(0, 0, nxx=ncg*1.0, z_inf=1.0)
    P(f"5) Tanque combustible (z 0-1,857; tapa 1,857; venteo 2,93 [A4-104]; cubierta 2,46), 3-2-2/9.1 p.64: borde inferior z 0,2: h {h0:.2f} m, h2 {h20:.2f} m -> pt = max(N3 h = {R.N3*h0:.1f} ; rho g(1+0,5 nxx)h2, rho g>=10,05 = {10.05*(1+0.5*ncg)*h20:.1f}) = {pt0:.1f} kN/m2 ;  z 1,0: pt = {pt1:.1f} kN/m2")
    P(f"6) Mamparo estanco 3-2-2/9.3 p.64: pw = N3 h ; BH3 (x 10, cubierta de mamparos z 2,45 en crujia): pie z 0,05 -> {R.p_estanco(0.05,2.45):.1f} ; BH5 colision (x 18, z 2,87 crujia; fondo z 0,48): {R.p_estanco(0.48,2.87):.1f} kN/m2 (en el pie)")
    res[nombre] = dict(ncg=ncg, p_fondo_slam=pfs)
P(f"\n7) Fuerza de izado (A3-173): 2,5 t por cancamo = {2.5*9.81:.1f} kN: carga concentrada 3-2-2 Tabla 3 'equipment foundations W(1+0,5 nxx)' = {2.5*9.81*(1+0.5*nbase):.1f} kN (base) / {2.5*9.81*(1+0.5*nmax):.1f} kN (tope) [factor dinamico de izado: lo fija A3/C4; ver impactos]")
P(f"   Reaccion de motor+reductor por linea (A3-177: 1,974-2,100 t, 19,4-20,6 kN) x (1+0,5 nxx) = {20.6*(1+0.5*nbase):.1f} kN (base) / {20.6*(1+0.5*nmax):.1f} kN (techo) [3-2-2 Tabla 3; C3.8.1 completa]")
open(os.path.join(OUT, 'c3_abs_cargas.txt'), 'w').write(buf.getvalue())
