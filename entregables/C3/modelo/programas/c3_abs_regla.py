# -*- coding: utf-8 -*-
"""C3 (A4) - Biblioteca de la regla ABS 'Rules for Building and Classing High-Speed Craft' 2013, Part 3 (PDF texto: contexto/texto/ABS_HSC_estructura.txt).
Cada funcion cita parrafo (Part 3, Cap.-Sec.-Art) y pagina impresa de la regla.  Unidades: SI (kN/m2, N/mm2, mm, m, cm3).
LEGIBILIDAD: el texto extraido pierde las fracciones/raices de algunas formulas (se lo marca [LEIDA-RECONSTRUIDA]) y las FIGURAS (FD fig.3, Kv fig.4, FV fig.5) no
se extraen: donde el dato no es legible se usa la COTA CONSERVADORA (FD=FV=1,0 : son maximos de la regla) y se muestra la sensibilidad al PISO de la regla (Tabla 2 de 3-2-2).
Las propiedades 'soldadas' (sigma_y welded) son de la Part 2 Cap.5 (NO esta en el texto): se toman de F57 (UR W25 O/H111 = 5083; Tosun/RINA 6082-T6) [NV: Part 2].
Sin regresiones (regla R2>=0,8)."""
import math

# ---------------------------------------------------------------- materiales (F57; Part 2 Cap.5 no disponible)
E_AL = 69000.0          # N/mm2, 3-2-3/1.5.1(a) p.73 (texto de la regla)
RHO_PL = 2.66e-6        # kg/mm3 -> 2,66 t/m3 chapa (F58 / A4-145)
RHO_PF = 2.70e-6        # kg/mm3 perfil extruido
MAT = {
    # sy_u/su_u: no soldado (F57 UR W25); syw/suw: soldado (valor ABS Part 2 [NV]; F57: UR W25 O/H111 para 5083; Tosun 2013 para 6082-T6)
    '5083-H116': dict(sy_u=215.0, su_u=305.0, syw=125.0, suw=275.0, rho=RHO_PL),
    '6082-T6':   dict(sy_u=260.0, su_u=310.0, syw=115.0, suw=170.0, rho=RHO_PF),
}

# ---------------------------------------------------------------- 3-1-1 definiciones (p.4-6) y entradas de proyecto
IN = dict(
    L_load_line=19.5,     # m, Lw (flotacion de diseno), C0 v13
    L_rule=0.97*19.5,     # m, 3-1-1/3.1 p.4: L entre 96 % y 97 % de la eslora en la linea de carga (se toma el 97 %)
    LOA=21.0,
    B=6.0,                # m, 3-1-1/5 p.4 (manga de trazado maxima)
    Bw=5.266,             # m, manga maxima en flotacion (C0 v13)
    D=2.45,               # m, 3-1-1/7 p.5 (puntal en L/2)
    d=1.10,               # m, 3-1-1/9 p.5 calado de escantillonado = T_esc A4-143 (calado de plena carga real 0,977/1,014 m)
    Delta_t=34.4,         # t, 3-1-1/17.1: plena carga C1 v14 = 34,404 t (A4-179/181: motor real 1,10 + tunel 0,161 + helices 0,040 + margen 0,195 sobre 32,908 t de v13; antes 34,0 t)
    Cb=0.335,             # C0 v13 sobre Lw y bwl
    beta_cg=19.1,         # deg
    tau=3.89,             # deg trimado dinamico a 21 kn
    V_serv=21.0, V_max=22.24,  # kn (C2: Vmax libre calma 22,24 kn; 3-1-1/25 p.6 'speed' = velocidad de diseno a MCR)
)
LR = IN['L_rule']

# ---------------------------------------------------------------- 3-2-2 presiones (p.57-66)
N1, N2, N3 = 0.1, 0.0078, 9.8

# --- v14.1 (A4-185): n_cg segun el servicio.  Tabla 1 de 3-2-2 (p.59): h1/3 = 4 m (alta velocidad), 2,5 m (Coastal), 0,5 m (Riverine); nota 1: h1/3 no menor que L/12 [texto extraido: la marca (1) queda en la columna h1/3].
H13 = {'alta_velocidad': 4.0, 'costero': 2.5, 'fluvial_L12': None, 'fluvial_05': 0.5}
IN['V_m'] = 21.9      # kn, Vm de 3-2-2/Tabla 1 = Vmax de la lancha v14 (A4-176: 21,9 kn a MCR; la v13 era 22,24: IN['V_max'] se conserva para K3 y proa, cota conservadora)
IN['tau_ncg'] = 4.0   # grados: tau de 3-2-2/1.1 'no menor que 4 deg para L < 50 m' (calculado a 21 kn: 3,99)

def ncg_formula(h13, V=None, tau=None, beta=None, Bw=None, Delta_t=None):
    """3-2-2/1.1 p.58 [REC] (diseno temprano, promedio de 1/100 de las aceleraciones mayores en el LCG):
    n_cg = N2 (12 h1/3/Bw + 1) tau (50 - beta_cg) V^2 Bw^2 / Delta   [g]; Delta en kg, V en nudos, Bw en m, tau y beta en grados (SI de la regla: N2 = 0,0078)."""
    V = V or IN['V_m']; tau = tau or IN['tau_ncg']; beta = beta or IN['beta_cg']; Bw = Bw or IN['Bw']; D = (Delta_t or IN['Delta_t'])*1000.0
    return N2*(12.0*h13/Bw + 1.0)*tau*(50.0 - beta)*V**2*Bw**2/D

def h13_servicio(modo, L=None):
    L = L or LR
    if modo == 'fluvial_L12': return max(0.5, L/12.0)          # Riverine con la nota 1 (>= L/12)
    return H13[modo]

import os as _os
NCG_MODO = _os.environ.get('C3_NCG', 'costero')    # 'costero' (BASE v14.1) | 'minimo' (v14: 1,424 g) | 'fluvial_L12' | 'fluvial_05' | 'alta_velocidad'

def ncg_limites(L=LR, V=None, modo=None):
    """3-2-2/1.1 p.58: n_cg no menor que 1,0 g (L<24 m) ni 2,0 g (L<12 m), interpolado; no mayor que 1,39 + kn V/sqrt(L), kn = 0,256 (SI).
    Devuelve (n_base, n_tope).  n_base = max(minimo de la regla, min(formula del servicio, tope)); modo 'minimo' = v14 (el minimo).
    v14.1: BASE = servicio COSTERO (h1/3 2,5 m, Coastal Craft): 2,50 g (la lancha opera en el mar abierto proximo a la boya de practico)."""
    V = V or IN['V_m']; modo = modo or NCG_MODO
    nmin = 2.0 if L <= 12 else (1.0 if L >= 24 else 2.0 - (L-12.0)/12.0)
    nmax = 1.39 + 0.256*V/math.sqrt(L)
    if modo == 'minimo': return nmin, nmax
    nf = ncg_formula(h13_servicio(modo, L))
    return max(nmin, min(nf, nmax)), nmax

def FD_piso(s_mm):
    """3-2-2/Tabla 2 p.59 (L <= 24 m): FD minimo vs separacion s (interpolacion lineal)."""
    tab = [(250, 0.85), (500, 0.75), (750, 0.60), (1000, 0.50), (1250, 0.40)]
    if s_mm <= tab[0][0]: return tab[0][1]
    if s_mm >= tab[-1][0]: return tab[-1][1]
    for (a, fa), (b, fb) in zip(tab, tab[1:]):
        if a <= s_mm <= b: return fa + (fb-fa)*(s_mm-a)/(b-a)

def p_fondo_slam(ncg, FD=1.0, FV=1.0, Delta_t=IN['Delta_t'], Lw=IN['L_load_line'], Bw=IN['Bw']):
    """3-2-2/1.1.2 p.57 (L<61 m) [LEIDA-RECONSTRUIDA]: pbxx = N1 * Delta/(Lw*Bw) * (1+ncg) * FD * FV, Delta en kg, resultado kN/m2.
    (1.1.1 con ncg en LCG: FV=1.)"""
    return N1*Delta_t*1000.0/(Lw*Bw)*(1.0+ncg)*FD*FV

def p_fondo_hidro(L=LR, d=IN['d']):
    """3-2-2/1.1.3 p.57: pd = N3 (0,64 H + d); H = 0,0172 L + 3,653 m (p.58)."""
    H = 0.0172*L + 3.653
    return N3*(0.64*H + d), H

def Hs_costado(L=LR, d=IN['d'], D=IN['D']):
    """3-2-2/1.3 p.60-61: Hs = 0,083 L + d, no menor que D + 1,22 m para L < 30 m."""
    return max(0.083*L + d, D + 1.22)

def p_costado_hidro(y, L=LR, d=IN['d'], D=IN['D']):
    """3-2-2/1.3.2 p.60: ps = N3 (Hs - y), y sobre la linea base; minimo 0,05 N3 L (y <= L/15 o proa) / 0,033 N3 L (resto) p.61."""
    Hs = Hs_costado(L, d, D)
    pmin = (0.05 if y <= L/15.0 else 0.033)*N3*L
    return max(N3*(Hs - y), pmin)

def p_costado_slam(ncg, Kv=1.0, beta_sx=55.0, FD=1.0, Delta_t=IN['Delta_t'], Lw=IN['L_load_line'], Bw=IN['Bw'], beta_cg=IN['beta_cg']):
    """3-2-2/1.3.1 p.60 [LEIDA-RECONSTRUIDA]: psxx = N1*Delta/(Lw Bw)*(70-bsx)/(70-bcg)*(1+nxx)*FD ; nxx = ncg*Kv (fig.4 no legible: Kv<=2,0); bsx<=55 deg.
    Aplica por debajo de L/12 sobre la base y a proa de 0,125 L (p.61)."""
    bsx = min(beta_sx, 55.0)
    return N1*Delta_t*1000.0/(Lw*Bw)*(70.0-bsx)/(70.0-beta_cg)*(1.0+ncg*Kv)*FD

def p_proa_costado(alpha_deg, beta_deg, Fa=3.25, V=IN['V_max'], L=LR):
    """3-2-2/1.3.3 p.60: psf = 0,28 Fa CF N3 (0,22+0,15 tan a)(0,4 V sin b + 0,6 sqrt L)^2 ; L no menor que 30 m; CF=0,0125 L (L<80)."""
    Lx = max(L, 30.0); CF = 0.0125*Lx
    return 0.28*Fa*CF*N3*(0.22+0.15*math.tan(math.radians(alpha_deg)))*(0.4*V*math.sin(math.radians(beta_deg)) + 0.6*math.sqrt(Lx))**2

def p_cubierta(tipo, L=LR):
    """3-2-2/5 y Tabla 3 p.66 (kN/m2): 'expuesta' 0,20L+7,6 ; 'interior/casilla' 0,10L+6,1 ; 'alojamiento' 5,0."""
    return {'expuesta': 0.20*L+7.6, 'interior': 0.10*L+6.1, 'alojamiento': 5.0}[tipo]

def p_casilla(zona, L=LR):
    """3-2-2/7 y Tabla 4 p.66: valores para L <= 12,2 m y L > 30,5 m; INTERPOLACION lineal en L (la Tabla no la dice: supuesto [NV])."""
    T4 = {'frente_chapa': (24.1, 37.9), 'frente_refuerzo': (24.1, 24.1), 'lado_chapa': (10.3, 13.8), 'lado_refuerzo': (10.3, 10.3),
          'techo_proa': (6.9, 8.6), 'techo_popa': (3.4, 6.9)}
    a, b = T4[zona]; f = min(max((L-12.2)/(30.5-12.2), 0.0), 1.0)
    return a + f*(b-a)

def p_tanque(h_top, h_over, rho_g_liq=8.34, nxx=1.0, z_inf=0.2, z_tapa=1.857, z_vent=2.93, z_deck=2.46, L=LR):
    """3-2-2/9.1 p.64: pt = max(N3 h ; rho g (1+0,5 nxx) h2), rho g >= 10,05 kN/m3 (1,005 N/cm2-m); h = mayor de: (1) a 2/3 de (tapa->rebose) sobre la tapa;
    (2) 2/3 de la distancia a la cubierta principal; (3) sobre la tapa no menos de max(0,01 L+0,15 ; 0,46). Altura z_inf = borde inferior de la chapa / centro del area."""
    rg = max(rho_g_liq, 10.05)
    p1 = z_tapa + 2.0/3.0*(z_vent - z_tapa)
    p2 = z_inf + 2.0/3.0*(z_deck - z_inf)
    p3 = z_tapa + max(0.01*L+0.15, 0.46)
    h = max(p1, p2, p3) - z_inf
    h2 = z_tapa - z_inf
    return max(N3*h, rg*(1.0+0.5*nxx)*h2), h, h2

def p_estanco(z_inf, z_cub_mamp):
    """3-2-2/9.3 p.64: pw = N3 h, h = distancia desde el borde inferior de la chapa (o centro del area del refuerzo) hasta la cubierta de mamparos en crujia."""
    return N3*max(z_cub_mamp - z_inf, 0.0)

# ---------------------------------------------------------------- 3-2-3 chapas (p.70-75)
K_TAB = [(1.0, 0.308, 0.014), (1.1, 0.348, 0.017), (1.2, 0.383, 0.019), (1.3, 0.412, 0.021), (1.4, 0.436, 0.024), (1.5, 0.454, 0.024),
         (1.6, 0.468, 0.025), (1.7, 0.479, 0.026), (1.8, 0.487, 0.027), (1.9, 0.493, 0.027), (2.0, 0.497, 0.028)]
def k_aspect(l_over_s):
    """3-2-3/Tabla 1 p.71: k y k1 (interpolacion lineal; >2,0: 0,500/0,028)."""
    r = l_over_s
    if r >= 2.0: return 0.500, 0.028
    if r <= 1.0: return 0.308, 0.014
    for (a, ka, k1a), (b, kb, k1b) in zip(K_TAB, K_TAB[1:]):
        if a <= r <= b: f = (r-a)/(b-a); return ka+f*(kb-ka), k1a+f*(k1b-k1a)

def q_alu(mat):
    """3-2-3/1.3.3(a) p.72: qa = 115/sigma_ya, sigma_ya sin soldar, no mayor que 0,7 de la resistencia ultima soldada."""
    m = MAT[mat]; sya = min(m['sy_u'], 0.7*m['suw']); return 115.0/sya

def t_min_chapa(L, mat, tipo):
    """3-2-3/1.3.3 p.72-73 (aluminio): fondo 0,70 sqrt(L qa)+1,0 (>=4,0) ; costado 0,62 sqrt(L qa)+1,0 (>=3,5) ; cubierta resistente 0,62 sqrt(L qa)+1,0 (>=3,5)
    ; cubiertas inferiores / mamparos estancos / de tanque 0,52 sqrt(L qa)+1,0 (>=3,5) [LEIDA-RECONSTRUIDA: raiz sobre (L qa)]."""
    qa = q_alu(mat); r = math.sqrt(L*qa)
    c = {'fondo': (0.70, 1.0, 4.0), 'costado': (0.62, 1.0, 3.5), 'cubierta': (0.62, 1.0, 3.5), 'mamparo': (0.52, 1.0, 3.5)}[tipo]
    return max(c[0]*r + c[1], c[2])

def t_chapa(p, s_mm, l_mm, sigma_a, mat, tipo, L=LR):
    """3-2-3/1.3: t = max( s sqrt(k p / (1000 sigma_a)) [1.3.1] ; 0,012 s [1.3.2, aluminio] ; minimo 1.3.3 ) en mm. s lado menor, l lado mayor (mm)."""
    k, _ = k_aspect(l_mm/s_mm)
    t_p = s_mm*math.sqrt(k*p/(1000.0*sigma_a))
    t_s = 0.012*s_mm
    t_m = t_min_chapa(L, mat, tipo)
    return max(t_p, t_s, t_m), dict(t_presion=t_p, t_rigid=t_s, t_min=t_m, k=k)

# tension de diseno de chapa, Tabla 2 p.71 (fracciones de sigma_y SOLDADO para aluminio)
SIG_PL = {'fondo_slam': 0.90, 'fondo_slam_fuera04L': 1.00, 'fondo_hidro': 0.55, 'costado_slam': 0.90, 'costado_hidro': 0.55,
          'cubierta_resistente': 0.60, 'cubierta_otra': 0.60, 'mamparo_profundo': 0.60, 'mamparo_estanco': 0.95, 'casilla': 0.60}

# ---------------------------------------------------------------- 3-2-4 refuerzos (p.88-99)
SIG_ST = {'fondo_long_slam': 0.65, 'fondo_long_mar': 0.50, 'costado_long_slam': 0.60, 'costado_long_mar': 0.50, 'cubierta_long_res': 0.33,
          'cubierta_long_otra': 0.40, 'fondo_trans_slam': 0.80, 'fondo_trans_mar': 0.60, 'costado_trans_slam': 0.80, 'costado_trans_mar': 0.60,
          'cubierta_trans': 0.75, 'mamparo_estanco': 0.85, 'mamparo_tanque': 0.60, 'casilla': 0.70}
def SM_req(p, s_m, l_m, sigma_a):
    """3-2-4/1.3.1 p.88: SM = 83,3 p s l^2 / sigma_a  [cm3] (p kN/m2, s y l en m, sigma_a N/mm2)."""
    return 83.3*p*s_m*l_m**2/sigma_a
def I_req(p, s_m, l_m, K4, E=E_AL):
    """3-2-4/1.3.2 p.90: I = 260 p s l^3 /(K4 E) [cm4] para almas transversales/palmejares/vagras; K4 aluminio: casco 0,0021 ; cubierta 0,0018."""
    return 260.0*p*s_m*l_m**3/(K4*E)
def t_alma_corte(p, s_m, l_m, dw_mm, tau_a):
    """3-2-4/1.9.1 p.95: t = 1000 p s l /(2 dw tau_a) [mm]; tau_a = 0,5 tau_yw (fondo primario 0,75 tau_yw); tau_yw = sigma_yw/sqrt(3)."""
    return 1000.0*p*s_m*l_m/(2.0*dw_mm*tau_a)
def esbeltez_alma(mat, zona_slam):
    """3-2-4/1.9.1 p.95: dw/tw <= 1,54 sqrt(E/tau_y) en general ; 1,15 sqrt(E/tau_y) en zona de slamming; tau_y = sigma_y(no soldado)/sqrt(3)."""
    tau_y = MAT[mat]['sy_u']/math.sqrt(3.0)
    return (1.15 if zona_slam else 1.54)*math.sqrt(E_AL/tau_y)
def lim_proporciones(tipo, mat, sigma_a):
    """3-2-4/1.5.6 p.93: dw/tw <= c sqrt(E/sy) C2; c = 0,5 planchuela / 1,5 T-angulo-armada / 0,85 bulbo / 0,5 ala saliente; C2 = 1 si sa > 0,8 sy; =0,8 sy/sa si sa < 0,8 sy (sa >= 0,55 sy)."""
    sy = MAT[mat]['sy_u']
    sa = max(sigma_a, 0.55*sy)
    C2 = 1.0 if sa > 0.8*sy else 0.8*sy/sa
    c = {'FB': 0.5, 'T': 1.5, 'L': 1.5, 'bulbo': 0.85, 'ala': 0.5}[tipo]
    return c*math.sqrt(E_AL/sy)*C2

# ---------------------------------------------------------------- 3-1-2/7.3 ancho colaborante (p.18)
def w_eff(t_mm, s_mm, primario=False, l_mm=None):
    """3-1-2/7.3.2 p.18: otros miembros w = min(s ; 60 t) (aluminio) ; 7.3.1 primarios: min(s ; 0,33 l ; 750 mm)."""
    if primario: return min(s_mm, 0.33*l_mm, 750.0)
    return min(s_mm, 60.0*t_mm)

# ---------------------------------------------------------------- 3-2-1 viga casco (p.45-50)
def Q_alu(mat):
    """3-2-1/1.1.1 p.46: Q = 0,9 + q5 (q5 = 115/sigma_y no soldado <= 0,7 su soldado), no menor que Qo = 635/(sy+su soldado)."""
    m = MAT[mat]; sy = min(m['sy_u'], 0.7*m['suw']); q5 = 115.0/sy
    return max(0.9+q5, 635.0/(sy+m['suw']))
def SM_viga(L, B, Cb, V, mat):
    """3-2-1/1.1.1 p.45-46: SM = C1 C2 L^2 B (Cb+0,7) K3 C Q [cm2-m] ; C1 = 0,044 L+3,75 (L<90 m); C2 = 0,01 ; Cb >= 0,45 (L<35 m); C = 0,90 aluminio;
    K3 = 0,70 + 0,30 V/(2,36 sqrt(L)) en [1,0 ; 1,30] [LEIDA-RECONSTRUIDA: 1,30 = 2,36/sqrt(3,281) coincide con la version US]."""
    C1 = 0.044*L + 3.75; C2 = 0.01; Cbx = max(Cb, 0.45)
    K3 = min(max(0.70 + 0.30*V/(2.36*math.sqrt(L)), 1.0), 1.30)
    Q = Q_alu(mat)
    return C1*C2*L**2*B*(Cbx+0.7)*K3*0.90*Q, dict(C1=C1, Cb=Cbx, K3=K3, Q=Q)
def I_viga(L, SM, mat, K=13.33):
    """3-2-1/1.5 p.49-50, Tabla 2: I = (L/K) SM/(Q C) [cm2-m2], K = 13,33 aluminio (L<61 m, restringida o ilimitada)  [LEIDA-RECONSTRUIDA]."""
    return L/K*SM/(Q_alu(mat)*0.90)

# ---------------------------------------------------------------- propiedades de seccion (mm -> cm3)
def seccion(perfil, t_p, w_mm):
    """Seccion compuesta perfil + chapa de ancho colaborante w_mm y espesor t_p (mm). perfil = dict(tipo,H,tw,bf,tf) (H altura total desde la chapa).
    Devuelve A [cm2], y_NA desde la cara de la chapa, I [cm4], SM_ala (borde libre), SM_chapa, area de alma [mm2], masa de perfil [kg/m]."""
    parts = []  # (area mm2, yc mm desde cara exterior de la chapa hacia el borde libre, i_propia mm4)
    parts.append((w_mm*t_p, -t_p/2.0, w_mm*t_p**3/12.0))
    tp = perfil['tipo']; H = perfil['H']; tw = perfil['tw']
    if tp == 'FB':
        parts.append((H*tw, H/2.0, tw*H**3/12.0))
    elif tp == 'T':
        bf, tf = perfil['bf'], perfil['tf']; hw = H - tf
        parts.append((hw*tw, hw/2.0, tw*hw**3/12.0)); parts.append((bf*tf, hw+tf/2.0, bf*tf**3/12.0))
    elif tp == 'L':
        bf = perfil['bf']; hw = H - tw       # angulo: ala horizontal de espesor tw
        parts.append((hw*tw, hw/2.0, tw*hw**3/12.0)); parts.append((bf*tw, hw+tw/2.0, bf*tw**3/12.0))
    A = sum(a for a, _, _ in parts); yb = sum(a*y for a, y, _ in parts)/A
    I = sum(i + a*(y-yb)**2 for a, y, i in parts)
    y_chapa = yb + t_p; y_ala = H - yb
    As = sum(a for a, _, _ in parts[1:])
    masa = As*1e-6*2700.0   # kg/m (area mm2 -> m2 * 2700 kg/m3)
    return dict(A_cm2=A/100.0, yNA=yb, I_cm4=I/1e4, SM_ala=I/y_ala/1e3, SM_chapa=I/y_chapa/1e3, Aw_mm2=(H-(perfil.get('tf', perfil['tw']) if tp != 'FB' else 0))*tw, masa_kgm=masa)

if __name__ == '__main__':
    nmin, nmax = ncg_limites()
    print('n_cg min/max', nmin, nmax)
    print('p_fondo_slam(nmin)', p_fondo_slam(nmin))
    print('t_min fondo 5083', t_min_chapa(LR, '5083-H116', 'fondo'), 'Q5083', Q_alu('5083-H116'), 'Q6082', Q_alu('6082-T6'))
    print('SM_viga', SM_viga(LR, IN['B'], IN['Cb'], IN['V_max'], '6082-T6'))
