"""C0.2.9 Resistencia y potencia a V = 21 kn.
Metodo 1: Savitsky (1964) casco prismatico planeante con equilibrio de fuerzas y momentos (iteracion de trimado).
  Ecuaciones (Savitsky 1964, Marine Technology 1(1), ref. [bibliografica] F03; resumen verificado en core.ac.uk/download/196576513.pdf):
   Cv = V/sqrt(g b);  CL0 = tau^1.1 (0,012 lam^0,5 + 0,0055 lam^2,5/Cv^2);  CLb = CL0 - 0,0065 beta CL0^0,6;  N = 0,5 rho V^2 b^2 CLb
   lcp/(lam b) = 0,75 - 1/(5,21 Cv^2/lam^2 + 2,39);  Lk = lam b + b tan(beta)/(2 pi tan tau)
   V1 = V sqrt(1 - 0,012 tau^1.1 sqrt(lam)/cos(tau)) (velocidad media sobre el fondo; forma de uso comun [verificar coeficiente en la edicion original])
   Rf = 0,5 rho V1^2 S Cf, S = lam b^2/cos(beta), Cf ITTC-57 + CA 0,0004 (rugosidad ATTC, F03)
  Equilibrio en ejes del casco (x a proa desde el espejo, z sobre la quilla), incognitas tau, lam, T:
   Fx: T cos(eps) - Rf - Delta sin(tau) = 0 ; Fz: N + T sin(eps) - Delta cos(tau) = 0 ; M_cg = 0 (normal N en lcp, Rf en z=(b/4)tan(beta), T con brazo f)
  => R_casco = N sin(tau) + Rf cos(tau) = Delta tan(tau) + Rf/cos(tau) cuando eps=0.
Metodo 2 (contraste): regresion de la muestra P_inst = k (Delta V)^a (muestra.py).
Validez: Savitsky requiere Cv >~ 1,0-1,5 (aqui Cv ~1,6), tau < ~15 gr, lam < ~ 4-5. Se verifican y se informan.
"""
import numpy as np
from scipy.optimize import fsolve
from params import Diseno, RHO_SW, NU_SW, G, KN

V1_FORMA = "F05"   # 'F05' (default, corregido por pedido A3/F05) | 'simple' (version previa)

def cf_ittc57(Re):
    return 0.075 / (np.log10(Re) - 2) ** 2

def savitsky(d: Diseno, Delta_t: float, LCG_x: float, VCG_z: float, z_eje: float = 0.35, V_kn: float = None, verbose=False):
    """LCG_x desde el espejo [m]; VCG_z sobre linea base [m]; z_eje altura de la linea de eje sobre la quilla en la vertical del CG [m]."""
    V = (V_kn or d.V_kn) * KN
    b = d.b; beta = np.radians(d.beta); eps = np.radians(d.eps_eje)
    rho = RHO_SW * 1000  # kg/m3
    W = Delta_t * 1000 * G  # N
    Cv = V / np.sqrt(G * b)

    def modelo(x):
        tau_d, lam, Tn = x
        tau_d = abs(tau_d) + 1e-6; lam = abs(lam) + 1e-6; tau = np.radians(max(tau_d, 0.2))
        CL0 = tau_d ** 1.1 * (0.012 * lam ** 0.5 + 0.0055 * lam ** 2.5 / Cv ** 2)
        CLb = CL0 - 0.0065 * d.beta * CL0 ** 0.6
        N = 0.5 * rho * V ** 2 * b ** 2 * CLb
        lcp = lam * b * (0.75 - 1 / (5.21 * Cv ** 2 / lam ** 2 + 2.39))
        if V1_FORMA == "F05":   # Savitsky 1964 completo (F05 sec. 2, codigo openplaning): incluye /lam y termino de astilla muerta
            a0 = 0.012 * np.sqrt(lam) * tau_d ** 1.1
            V1 = V * np.sqrt(max(1 - (a0 - 0.0065 * d.beta * a0 ** 0.6) / (lam * np.cos(tau)), 0.3))
        else:                   # forma simplificada original de C0.2.9 (sobreestima la caida de velocidad: Rf ~9 % menor)
            V1 = V * np.sqrt(max(1 - 0.012 * tau_d ** 1.1 * np.sqrt(lam) / np.cos(tau), 0.3))
        Re = V1 * lam * b / NU_SW
        S = lam * b ** 2 / np.cos(beta)
        Rf = 0.5 * rho * V1 ** 2 * S * (cf_ittc57(Re) + 0.0004)
        zp = 0.25 * b * np.tan(beta)
        f = VCG_z - z_eje                       # brazo de empuje (positivo: linea de eje bajo el CG -> momento a proa-arriba)
        Fx = Tn * np.cos(eps) - Rf - W * np.sin(tau)
        Fz = N + Tn * np.sin(eps) - W * np.cos(tau)
        M = N * (lcp - LCG_x) - Rf * (VCG_z - zp) + Tn * f * np.cos(eps)
        return [Fx / W, Fz / W, M / (W * b)], dict(tau=tau_d, lam=lam, T=Tn, N=N, lcp=lcp, Rf=Rf, V1=V1, S=S, Cv=Cv, CL0=CL0)

    best = None
    for tau0 in (3, 5, 7, 9):
        for lam0 in (2.0, 3.0, 4.0):
            x0 = [tau0, lam0, 0.15 * W]
            sol, info, ier, msg = fsolve(lambda x: modelo(x)[0], x0, full_output=True)
            res = np.max(np.abs(modelo(sol)[0]))
            if ier == 1 and res < 1e-6 and 0.5 < sol[0] < 20 and 0.5 < sol[1] < 8 and sol[2] > 0:
                best = sol; break
        if best is not None: break
    if best is None:
        raise RuntimeError("Savitsky: sin convergencia")
    _, r = modelo(best)
    Lk = r["lam"] * b + b * np.tan(beta) / (2 * np.pi * np.tan(np.radians(r["tau"])))
    # resistencia: R_hidro = N sin(tau)+Rf cos(tau) ; el empuje T ya incluye componentes por eps
    tau = np.radians(r["tau"])
    R_casco = r["N"] * np.sin(tau) + r["Rf"] * np.cos(tau)       # [N]
    R_aire = 0.5 * 1.225 * V ** 2 * 0.8 * (0.9 * d.B * d.cabina_h * 2.0 + 0.5 * d.B * 1.0)  # Cd 0,8 x A frontal
    R_apend = d.apend_frac * R_casco
    R_tot = R_casco + R_apend + R_aire
    PE = R_tot * V / 1000   # kW
    out = dict(V_ms=V, Cv=Cv, tau=r["tau"], lam=r["lam"], Lk=Lk, Lk_Lw=Lk / d.Lw, lcp=r["lcp"], N_kN=r["N"] / 1e3,
               Rf_kN=r["Rf"] / 1e3, R_casco_kN=R_casco / 1e3, R_apend_kN=R_apend / 1e3, R_aire_kN=R_aire / 1e3, R_tot_kN=R_tot / 1e3,
               R_over_W=R_tot / W, LD=W / R_tot, PE_kW=PE, Fn_L=V / np.sqrt(G * d.Lw), Fn_vol=V / np.sqrt(G * (Delta_t / RHO_SW) ** (1 / 3)),
               Fn_B=Cv, V1=r["V1"], T_empuje_kN=r["T"] / 1e3,
               validez=dict(Cv_ok=Cv >= 1.0, tau_ok=r["tau"] < 15, lam_ok=r["lam"] < 5, Lk_ok=Lk < d.Lw))
    return out

def savitsky_acotado(d: Diseno, Delta_t, LCG_x, VCG_z, **kw):
    """Savitsky con tope fisico Lk <= Lw. Si el equilibrio da Lk > Lw (casco no prismatico/semiplaneo: el modelo sobreestima la
    eslora mojada), se evalua la resistencia en el LCG que da Lk = Lw (trimado mayor => R mayor): resultado conservador."""
    from scipy.optimize import brentq
    s = savitsky(d, Delta_t, LCG_x, VCG_z, **kw)
    s["acotado"] = False; s["LCG_equiv_m"] = LCG_x
    if s["Lk_Lw"] <= 1.0:
        return s
    f = lambda x: savitsky(d, Delta_t, x, VCG_z, **kw)["Lk_Lw"] - 1.0
    x = brentq(f, 0.25 * d.Lw, LCG_x, xtol=1e-3)
    s2 = savitsky(d, Delta_t, x, VCG_z, **kw)
    s2["acotado"] = True; s2["LCG_equiv_m"] = x; s2["Lk_Lw_libre"] = s["Lk_Lw"]; s2["R_tot_libre_kN"] = s["R_tot_kN"]; s2["tau_libre"] = s["tau"]
    return s2

def potencia_freno(d: Diseno, PE_kW: float):
    etaD = d.eta_o * d.eta_H * d.eta_R
    PD = PE_kW / etaD
    PB = PD / (d.eta_S * d.eta_G)
    return dict(etaD=etaD, eta_total=etaD * d.eta_S * d.eta_G, PD_kW=PD, PB_calma_kW=PB,
                PB_servicio_kW=PB * (1 + d.margen_servicio),
                MCR_min_Ord411_kW=PB / 0.90,                       # 4.11: 21 kn a 90 % MCR, carga completa, mar calmo
                MCR_adoptada_kW=PB * (1 + d.margen_servicio) / 0.90)

def cavitacion_keller(d: Diseno, T_empuje_kN, D_hel=0.85, Z=5, h_eje=0.95):
    """Ae/A0 min (Keller) por helice. T por helice. p0 - pv con inmersion h_eje [m] de la linea de ejes."""
    T = T_empuje_kN * 1000 / d.n_motores
    p0 = 101325 + RHO_SW * 1000 * G * h_eje - 1700
    k = 0.10  # monohelice 0,2 ; bihelice 0,1
    return (1.3 + 0.3 * Z) * T / (D_hel ** 2 * p0) + k

def contraste_regresion(Delta_t, V_kn):
    from muestra import regresion_potencia
    r = regresion_potencia()
    return r["k"] * (Delta_t * V_kn) ** r["a"], r

def barrido_lcg(d, Delta_t, VCG, lcgs):
    return [(x, savitsky(d, Delta_t, x * d.Lw, VCG)["R_tot_kN"]) for x in lcgs]

if __name__ == "__main__":
    d = Diseno()
    s = savitsky(d, 30.0, 0.42 * d.Lw, 1.75)
    for k, v in s.items(): print(k, v)
    print(potencia_freno(d, s["PE_kW"]))
    print(contraste_regresion(30, 21)[0])
