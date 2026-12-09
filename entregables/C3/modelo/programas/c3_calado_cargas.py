# -*- coding: utf-8 -*-
"""C3 (A4) - Calado de escantillonado (C3.2.2) y cargas de diseno independientes de la regla (C3.6.3 apoyo).
Reproducir: python3 -I c3_calado_cargas.py   (salida: c3_salida/c3_calado_cargas.txt)
Todo lo que dice [REF] es orden de magnitud / cota (no valor adoptado): regla R2<0,8 / error ~30 %.
No usa ninguna formula de regla de clasificacion (no legibles, F55)."""
import math, io, sys
out = io.StringIO()
def P(*a): print(*a, file=out); print(*a)
g = 9.81
# ---------- ENTRADAS (C0 v14 = valores_finales_C0.md / A4-179 + c1_salida/c1_condiciones_resumen.csv, seg 16,0; casco con tuneles) ----------
Lw, LOA, B, D = 19.5, 21.0, 6.0, 2.45          # m (A3-11/16/17)
b_ch = 5.15                                     # m, manga media de pantoque 0-0,6Lw (A3-19) [Savitsky]
Tm, Tpp, Tpr = 0.9738, 1.0234, 0.9242          # m, plena carga v14 C1 (T en Lw/2; popa; proa; asiento +9,9 cm)
Awp, TPC = 75.24, 0.7712                       # m2 ; t/cm (motor propio C1 v14, con vacio de tuneles)
Delta0 = 34.404                                 # t plena carga v14 (C1; ya incluye motor real +1,10, tunel +0,161, helices +0,040, margen +0,195)
T_LL, Delta_LL = 1.10, 44.09                    # m ; t  (C1, A4-113; provisional A3)
dM_real = (-0.1, 0.0, +0.14)                    # t, banda del motor real respecto del central v14 (A4-177: 3,95-4,20 t secos): sensibilidad
rho_s, rho_f = 1.025, 1.000
P('== 1. CALADO DE ESCANTILLONADO ==')
for dm in dM_real:
    P(f'  +{dm:.1f} t motor real -> dT = {dm/TPC:.2f} cm (TPC {TPC} t/cm)')
dT_real = 0.0                                   # v14: el motor real ya esta en Delta0 (v13 sumaba +1,1 t)
dT_fw = Delta0*(1/rho_f-1/rho_s)/Awp
P(f'  Agua dulce a igual Delta: dT = Delta0*(1/{rho_f}-1/{rho_s})/Awp = {dT_fw*100:.2f} cm')
T_mid_op = Tm+dT_real+dT_fw
T_pp_op  = Tpp+dT_real+dT_fw
P(f'  T operativo max (plena carga v14, agua dulce): medio {T_mid_op:.3f} m ; popa {T_pp_op:.3f} m')
P(f'  T_esc propuesto = T_LL provisional C1 = {T_LL:.2f} m -> reserva sobre el max operativo en popa {T_LL-T_pp_op:.3f} m (+{(T_LL-T_pp_op)/T_pp_op*100:.1f} %)')
FB_esc = D - T_LL
P(f'  5/03 7.1: FB >= D - T_esc = {D}-{T_LL} = {FB_esc:.3f} m ; FB real plena carga (medio) = {D-T_mid_op:.3f} m  -> margen {D-T_mid_op-FB_esc:.3f} m')
P(f'  Otros limites ya cerrados (A4-112/113, A3-141): T_est >= 1,40 ; T_cmp >= 1,10 ; Fb_geom 0,324 m -> T <= {D-0.3237:.3f} ; 4-17 4.3.1.2 proa -> T <= 1,394 (rige)')
P(f'  p hidrostatica en quilla a T_esc: mar {rho_s*1000*g*T_LL/1000:.2f} kPa ; dulce {rho_f*1000*g*T_LL/1000:.2f} kPa (dulce a igual T da MENOS presion: mar rige)')
P(f'  Delta a T_esc (C1) = {Delta_LL} t = {Delta_LL/Delta0:.2f} x plena carga: NO usar como masa de slamming (sobredimensiona ~{(Delta_LL/Delta0-1)*100:.0f} %); slamming con Delta plena carga v14.')
Delta_real = Delta0
Delta_kg = Delta_real*1000
# ---------- 2. ACELERACION VERTICAL [REF] ----------
P('\n== 2. ACELERACION VERTICAL EN CG (Savitsky-Brown 1976) [REF: orden de magnitud] ==')
P('  n_cg = 0,0104 (H1/3/b+0,084)(tau/4)(5/3-beta/30) (V_kn^2/L_ft)(L/b)/C_Delta ; imperial (ft, lb, kn)  [formula de fuentes/metodos_ampliacion.md; verificar con el original]')
ft, lb = 3.28084, 2.20462
def ncg(Hs, V, tau=3.99, beta=19.1, Dk=Delta_kg, L=Lw, b=b_ch):
    Lf, bf = L*ft, b*ft
    Cd = Dk*lb/(64.0*bf**3)
    return 0.0104*(Hs/b+0.084)*(tau/4)*(5/3-beta/30)*(V**2/Lf)*(Lf/bf)/Cd, Cd
P(f'  entradas: L {Lw} m, b {b_ch} m, tau 3,99 deg (v14), beta_CG 19,1 deg, Delta {Delta_real:.2f} t (v14 C1), w 64 lb/ft3')
P('  Hs [m]  H/b   V [kn]  n_cg [g]   n_cg proa [g] (n_bow = n_cg[1+3,8(L/b-2,25)/Vk_L])')
rows=[]
for V in (21.0, 14.0):
    for Hs in (0.5,1.0,2.0,3.0,4.0):
        n,Cd = ncg(Hs,V)
        VkL = V/math.sqrt(Lw*ft)
        nb = n*(1+3.8*(Lw/b_ch-2.25)/VkL)
        rows.append((V,Hs,n,nb))
        P(f'  {Hs:5.1f}  {Hs/b_ch:5.2f}  {V:5.1f}   {n:7.2f}    {nb:7.2f}')
P(f'  C_Delta = {Cd:.4f}; Cv(A4)=1,52 (< 2: FUERA del rango de planeo de SB, Cv 2-6) y H1/3/b hasta {4/b_ch:.2f}: FUERA/limite del rango ensayado [NV]')
P('  => R2/n/rango: SB es empirica de ensayos de planeo; no informa R2; incertidumbre >= 30 % y fuera de rango => solo ORDEN DE MAGNITUD / COTA.')
P('  Cota independiente (criterio 4-17 4.3.3.2, RMS vert. <= 0,275 g en puesto de mando):')
for k,name in ((2.0,'significativa 1/3'),(2.54,'media del 1/10 mayor'),(3.72,'maximo de 1000 ciclos, sqrt(2 ln 1000)')):
    P(f'    factor Rayleigh {k:.2f} ({name}) x 0,275 g = {k*0.275:.2f} g  (si el RMS en CG fuese 0,275 g; RMS en CG < RMS en proa/puesto: cota SUPERIOR de intencion, [REF])')
P('  Rango de trabajo [REF]: n_cg 0,5-1,0 g (Hs 2-4 m a 21 kn); la regla fija el valor de diseno (ISO/ABS dan n_cg propio): NO adoptar el de SB.')
# ---------- 3. PRESIONES ----------
P('\n== 3. PRESIONES FISICAS (cota, no de regla) ==')
rho = rho_s*1000
P(f'  3.1 Hidrostatica: p = rho g (T_esc - z): quilla {rho*g*T_LL/1e3:.1f} kPa ; pantoque z=0,35 m {rho*g*(T_LL-0.35)/1e3:.1f} kPa ; linea de flotacion 0')
Tp=6.0; w=2*math.pi/Tp; k=w**2/g
for Hs in (2.0,4.0):
    a=Hs/2; pq=rho*g*(T_LL+a*math.exp(-k*T_LL))/1e3
    P(f'  3.2 Hidrostatica + ola (cresta, lineal, Tp {Tp:.0f} s, k {k:.3f}/m, Hs {Hs} m): quilla {pq:.1f} kPa ; costado en flotacion {rho*g*a/1e3:.1f} kPa [REF: Airy sobre-estima crestas altas; Tp<6 s en ~50 % perfil operacional]')
P('  3.3 Impacto de fondo (cuasi-estatico, equilibrio): p_med = n_cg g Delta / A_imp ; A_imp = f * b * Lw')
for n in (0.5,1.0,1.5):
    for f in (0.25,0.5):
        A=f*b_ch*Lw
        P(f'     n {n:.1f} g, f {f:.2f} (A {A:.0f} m2): p_med = {n*g*Delta_kg/A/1e3:.1f} kPa')
P('  3.4 Impacto local (cuna, Wagner): p_max = 0,5 rho v_n^2 [1+pi^2/(4 tan^2 beta)], v_n = v_z cos(beta)  [REF: picos muy locales; la regla los reparte con factor de area]')
for beta in (19.1,30.0):
    for vz in (2.0,3.0,4.0):
        vn=vz*math.cos(math.radians(beta)); cp=1+math.pi**2/(4*math.tan(math.radians(beta))**2)
        P(f'     beta {beta:4.1f} v_z {vz:.0f} m/s: Cp {cp:5.1f}  p_max = {0.5*rho*vn**2*cp/1e3:6.0f} kPa')
P('  3.5 Cubierta: personas 95 kg x 4 pers/m2 (aglomeracion; criterio tipico de pasaje [NV en fuentes]) = '
  f'{95*4*g/1e3:.2f} kPa estatica ; x(1+n_vert 0,5-1,0) = {95*4*g*1.5/1e3:.1f}-{95*4*g*2.0/1e3:.1f} kPa')
for h in (0.5,1.0):
    P(f'     agua en cubierta (embarco) h {h} m: {rho*g*h/1e3:.1f} kPa  [REF; altura sin fuente: FB real {D-T_mid_op:.2f} m; Hs 4 m]')
P('  3.6 Tanque de combustible (2 x 2157 L = 4 315 L utiles; rho 0,85 t/m3; z_tapa 1,857; venteo propuesto z 2,93 m, A4-104):')
rf=850.0
for hv in (1.857, 2.93):
    p0=rf*g*hv/1e3
    P(f'     cabeza h = {hv:.3f} m: estatica {p0:.1f} kPa ; con a_v 0,5 g {p0*1.5:.1f} ; con a_v 1,0 g {p0*2:.1f} kPa  (+ presion de prueba/sobrellenado: la fija la regla [NV])')
P(f'     masa de fuel = 4 315 L x 0,85 = {4.315*0.85:.2f} t ; por tanque {2.1575*0.85:.2f} t')
P('  3.7 Mamparos (estatica por inundacion hasta cubierta de mamparos, rho 1,025):')
for z0 in (0.0,0.5):
    for hd in (2.45, 2.9):
        P(f'     BH, base z {z0:.1f} m, cubierta z {hd:.2f} m: p_pie = {rho*g*(hd-z0)/1e3:.1f} kPa ; media {rho*g*(hd-z0)/2e3:.1f} kPa')
P('     (mamparo de tanque: cabeza de 3.6 rige sobre inundacion en BH2/BH3 si el tanque lleno sube a z 2,93)')
open('c3_salida/c3_calado_cargas.txt','w').write(out.getvalue())
