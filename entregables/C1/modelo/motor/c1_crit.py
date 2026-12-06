"""Criterios K1-K9 (A4-98) como funciones puras sobre una curva GZ(phi) (grados, GZ en m). Areas en m.rad. Ver c1_run.py.
K1 GM corregida >= 0,15 m | K2 GZ(30) >= 0,20 m | K3 angulo de GZmax >= 25 (1/16-IS; HSC 15) | K4 area 0-30 >= 0,055 (si GZmax<30: 0,055+0,001(30-thmax)) | K5 area 30-40 (o hasta thf) >= 0,03
K6 area 0-40 (o thf) >= 0,09 | K7 meteorologico (HSC A8 1.1 con balance 15 gr, P = 504 Pa) | K8 thf (aberturas no estancas) | K9 escora estatica <= 5 gr y borde de cubierta fuera del agua (criterio propio [EST A4])."""
import math
import numpy as np

def area(phi, gz, a, b):
    """Integral de GZ dphi (rad) entre a y b grados (interpolacion lineal en los extremos)."""
    if b <= a: return 0.0
    g = np.linspace(a, b, int(round((b-a)/0.25))+1); y = np.interp(g, phi, gz)
    return float(np.trapezoid(y, np.radians(g)))

def cruce_asc(phi, f, desde=0.0):
    """Primer angulo > desde en que f pasa de < 0 a >= 0 (interpolacion lineal)."""
    for i in range(1, len(phi)):
        if phi[i] > desde and f[i-1] < 0 <= f[i]:
            return phi[i-1] + (phi[i]-phi[i-1])*(-f[i-1])/(f[i]-f[i-1])
    return None

def cruce_desc(phi, f, desde=0.0):
    for i in range(1, len(phi)):
        if phi[i] > desde and f[i-1] > 0 >= f[i]:
            return phi[i-1] + (phi[i]-phi[i-1])*f[i-1]/(f[i-1]-f[i])
    return None

def gzmax(phi, gz, hasta=90.0):
    m = phi <= hasta + 1e-9; i = int(np.argmax(gz[m])); return float(phi[m][i]), float(gz[m][i])

def meteorologico(phi, gz, lw1, theta_f, theta_deck, phi1=15.0, tope=50.0):
    """K7. gz: GZ simetrico (impar) de 0 a 90 gr. lw2 = 1,5 lw1. phi0 = primer cruce con lw1; limite phi0 <= min(16, 0,8 theta_deck).
    Area a = int_{phi0-phi1}^{phic1} (lw2 - GZ) ; area b = int_{phic1}^{phi2} (GZ - lw2), phic1 = primer cruce de GZ con lw2, phi2 = min(tope, theta_f, segundo cruce)."""
    lw2 = 1.5*lw1
    p0 = cruce_asc(phi, gz - lw1)
    if p0 is None: return dict(lw1=lw1, lw2=lw2, phi0=None, ok=False, motivo="GZ no alcanza lw1")
    lim0 = min(16.0, 0.8*theta_deck)
    pc1 = cruce_asc(phi, gz - lw2, p0)
    if pc1 is None: return dict(lw1=lw1, lw2=lw2, phi0=p0, lim0=lim0, ok=False, motivo="GZ no alcanza lw2")
    pc2 = cruce_desc(phi, gz - lw2, pc1)
    phi2 = min(tope, theta_f if theta_f is not None else tope, pc2 if pc2 is not None else 1e9)
    tw = p0 - phi1
    # GZ impar en el lado de barlovento
    gg = np.concatenate([-gz[:0:-1], gz]); pp = np.concatenate([-phi[:0:-1], phi])
    a = float(np.trapezoid(lw2 - np.interp(np.linspace(tw, pc1, 2001), pp, gg), np.radians(np.linspace(tw, pc1, 2001))))
    b = float(np.trapezoid(np.interp(np.linspace(pc1, phi2, 2001), pp, gg) - lw2, np.radians(np.linspace(pc1, phi2, 2001))))
    return dict(lw1=lw1, lw2=lw2, phi0=p0, lim0=lim0, phi_c1=pc1, phi2=phi2, theta_w=tw, a=a, b=b, ok=(p0 <= lim0 and b >= a), ok_phi0=p0 <= lim0, ok_area=b >= a, motivo="")

def evaluar(phi, gz, GM, theta_f, theta_deck, wind=None, tcg=0.0):
    """Devuelve lista de (K, descripcion, exigido (str), obtenido (str), margen, cumple) y dict de valores."""
    R = []; v = {}
    R.append(("K1", "GM corregida por SL [HSC A8 1.6 V]", ">= 0,15 m", f"{GM:.3f} m", GM-0.15, GM >= 0.15)); v["GM"] = GM
    g30 = float(np.interp(30.0, phi, gz)); v["GZ30"] = g30
    R.append(("K2", "GZ a 30 gr [HSC A8 1.4 V]", ">= 0,20 m", f"{g30:.3f} m", g30-0.20, g30 >= 0.20))
    pm, gm_ = gzmax(phi, gz); v["phi_GZmax"], v["GZmax"] = pm, gm_
    R.append(("K3", "Angulo de GZmax [HSC A8 1.5 V]", ">= 15 gr (HSC A8 1.5; IS Code 2008: 25 gr, informativo)", f"{pm:.0f} gr (GZmax {gm_:.3f} m; IS 25 gr: {'cumple' if pm >= 25 else 'NO'})", pm-15.0, pm >= 15.0))
    th_lim = min(40.0, theta_f) if theta_f is not None else 40.0
    A30 = area(phi, gz, 0, 30); ex4 = 0.055 if pm >= 30 else 0.055 + 0.001*(30-pm)
    v["A0_30"] = A30; R.append(("K4", "Area GZ 0-30 gr [HSC A8 1.2 V]", f">= {ex4:.3f} m.rad", f"{A30:.4f} m.rad", A30-ex4, A30 >= ex4))
    A3040 = area(phi, gz, 30, th_lim); v["A30_40"] = A3040
    R.append(("K5", "Area GZ 30-40 gr [HSC A8 1.3 V]" + ("" if th_lim >= 40 else f" (hasta thf {th_lim:.1f})"), ">= 0,030 m.rad", f"{A3040:.4f} m.rad", A3040-0.03, A3040 >= 0.03))
    A040 = area(phi, gz, 0, th_lim); v["A0_40"] = A040
    R.append(("K6", "Area GZ 0-40 gr [IS Code 2008, NO HSC]" + ("" if th_lim >= 40 else f" (hasta thf {th_lim:.1f})"), ">= 0,090 m.rad", f"{A040:.4f} m.rad", A040-0.09, A040 >= 0.09))
    if wind is not None:
        w = meteorologico(phi, gz - abs(tcg)*np.cos(np.radians(phi)) + 0*phi, wind["lw1"], theta_f, theta_deck); v["K7"] = w
        if w.get("phi0") is None or "phi_c1" not in w:
            R.append(("K7", "Meteorologico", "b >= a; phi0 <= min(16, 0,8 thcub)", w.get("motivo", ""), -1, False))
        else:
            R.append(("K7", "Meteorologico [HSC A8 1.1 V; balance 15 gr; 504 Pa]", f"phi0 <= {w['lim0']:.1f} gr y b >= a", f"phi0 {w['phi0']:.1f} gr; a {w['a']:.4f}, b {w['b']:.4f} m.rad (b/a {w['b']/w['a']:.2f})", w["b"]-w["a"], w["ok"]))
    return R, v
