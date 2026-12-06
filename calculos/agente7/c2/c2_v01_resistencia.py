"""C2-V01..V04 (Agente 7): resistencia al avance a 21 kn, independiente de A3/A4.
M1 Savitsky 1964 (acotado Lk<=Lw y libre) ; M2 Mercier-Savitsky 1973 (F22 Eq.18-20, Tabla 4 CSV F22). Geometria: c2_geom (mi motor sobre offsets).
Uso: python3 -I c2_v01_resistencia.py"""
import os, sys, csv, numpy as np
from scipy.optimize import brentq, fsolve
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_geom as CG
G0 = 9.80665; RHO = 1025.0; NU = 1.188e-6; RHOA = 1.225
def cf_ittc57(Re): return 0.075/(np.log10(Re)-2)**2
def cf_schoenherr(Re):
    cf = 0.004
    for _ in range(80): cf = (0.242/np.log10(Re*cf))**2
    return cf
def savitsky(V, Dl_kN, b, beta, Lw, xcg=None, c=None, f=None, bounded=True, CA=0.0004):
    D = Dl_kN*1e3; Cv = V/np.sqrt(G0*b); CLb = D/(0.5*RHO*V**2*b**2); tb = np.tan(np.radians(beta))
    def CL(tau, lam):
        CL0 = tau**1.1*(0.012*lam**0.5 + 0.0055*lam**2.5/Cv**2)
        return CL0 - 0.0065*beta*CL0**0.6
    def drag(tau, lam):
        Cp = 0.012*tau**1.1/(lam**0.5*np.cos(np.radians(tau)))
        V1 = V*np.sqrt(max(1-Cp, 1e-3)); Re = V1*lam*b/NU
        Df = (cf_ittc57(Re)+CA)*0.5*RHO*V1**2*lam*b**2/np.cos(np.radians(beta))
        return D*np.tan(np.radians(tau)) + Df/np.cos(np.radians(tau)), Df
    if bounded:
        lamf = lambda tau: (Lw - b/(2*np.pi)*tb/np.tan(np.radians(tau)))/b
        ts = np.linspace(0.5, 14.0, 2700); ok = [t for t in ts if lamf(t) > 0.5]
        f_ = lambda t: CL(t, lamf(t))-CLb; t0 = ok[0]; tau = None
        for t1 in ok[1:]:
            if f_(t0)*f_(t1) < 0: tau = brentq(f_, t0, t1); break
            t0 = t1
        if tau is None: return None
        lam = lamf(tau); R, Df = drag(tau, lam)
        return dict(tau=tau, lam=lam, R=R/1e3, Df=Df/1e3, Lk=Lw, Cv=Cv)
    def eqs(p):
        tau, lam = p; R, Df = drag(tau, lam)
        lp = lam*b*(0.75-1/(5.21*Cv**2/lam**2+2.39)); N = D*np.cos(np.radians(tau))   # Lm medido desde el espejo
        Tt = Df+D*np.sin(np.radians(tau))
        return [CL(tau, lam)-CLb, (lp-xcg) + (Tt*f - Df*c)/N]
    sol, info, ier, msg = fsolve(eqs, [4.0, 3.5], full_output=True)
    tau, lam = sol; R, Df = drag(tau, lam); Lk = lam*b + b/(2*np.pi)*tb/np.tan(np.radians(tau))
    return dict(tau=tau, lam=lam, R=R/1e3, Df=Df/1e3, Lk=Lk, Cv=Cv, ier=ier)
def tabla4(path):
    r = list(csv.DictReader(open(path))); Fn = np.array([float(x["Fn"]) for x in r])
    return Fn, {k: np.array([float(x[k]) for x in r]) for k in r[0] if k != "Fn"}
def mercier(V, Dl_kN, vol, L, B, iE, AT_AX, T, CA=0.0004, tabla=None, half=0.5):
    Fn_all, K = tabla; FnV = V/np.sqrt(G0*vol**(1/3))
    FnV_c = min(max(FnV, 1.0), 2.0); co = {k: np.interp(FnV_c, Fn_all, v) for k, v in K.items()}
    X = vol**(1/3)/L; Z = vol/B**3; U = np.sqrt(2*iE); W = AT_AX
    RD = (co["A1"] + co["A2"]*X + co["A4"]*U + co["A5"]*W + co["A6"]*X*Z + co["A7"]*X*U + co["A8"]*X*W + co["A9"]*Z*U + co["A10"]*Z*W
          + co["A15"]*W**2 + co["A18"]*X*W**2 + co["A19"]*Z*X**2 + co["A24"]*U*W**2 + co["A27"]*W*U**2)
    # correccion Eq.19-20 : buque de referencia de 100 000 lb (444,97 kN) con X, Z del modelo
    S_ref = lambda vl, Lx, Bx, Tx: 2.262*np.sqrt(Lx/vl**(1/3))*(1+0.046*Bx/Tx+0.00287*(Bx/Tx)**2)*vl**(2/3)
    # Re de referencia: V_ref = FnV*sqrt(g*vol_ref^(1/3)); L_ref = vol_ref^(1/3)/X ; calado de ref con mismo B/T
    vref = 444.97e3/(1025*G0); Lr = vref**(1/3)/X; Vr = FnV*np.sqrt(G0*vref**(1/3))
    Cf_ref = cf_schoenherr(Vr*Lr/NU)
    S = S_ref(vol, L, B, T); Cf_s = cf_ittc57(V*L/NU)
    corr = (Cf_s - Cf_ref + CA)*half*(S/vol**(2/3))*FnV**2
    return dict(FnV=FnV, RD_eq18=RD, corr=corr, R=(RD+corr)*Dl_kN, R_eq18=RD*Dl_kN, X=X, Z=Z, U=U, W=W, S=S, Cf_ref=Cf_ref, Cf_s=Cf_s)
if __name__ == "__main__":
    out = []
    P = lambda s="": (print(s), out.append(s))
    g = CG.geom(); Dl = 32.908*G0; vol = g["V"]; b_ch = g["bchine"]; bwl = g["bwl_max"]
    S = g["S"]; x = g["x"]; k = np.argmin(abs(x-8.193)); beta_cg = g["beta"][k]
    # iE: semiangulo de entrada (pendiente media de la flotacion a 1-4 m de la proa)
    bh = g["b_flot"]/2; xe = x[bh > 1e-3].max()
    iEs = [np.degrees(np.arctan2(bh[np.argmin(abs(x-(xe-d)))], d)) for d in (1, 2, 3, 4)]
    iE = float(np.mean(iEs)); AT = g["At"]/g["Am"]
    P(f"GEOMETRIA (mi motor, C1 plena W 32,908 t, LCG 8,193): T(Lw/2) {g['T']:.4f} m, asiento {g['th']:.3f} gr, V {vol:.3f} m3, Sw {g['Sw']:.1f} m2, bwl {bwl:.3f}, b_chine {b_ch:.3f}, Am {g['Am']:.3f}, At {g['At']:.3f}, At/Ax {AT:.3f}, iE {iE:.1f} gr (1-4 m: {', '.join(f'{v:.1f}' for v in iEs)}), beta(CG) {beta_cg:.1f} gr, beta(espejo) {g['beta'][np.argmin(abs(x))]:.1f}")
    V = 21*0.514444; Lw = 19.5; xcg = 8.193
    P("\n== M1 Savitsky 1964, 21 kn, C1 plena: R casco desnudo [kN] ==")
    for nom, b in (("b chine 5,450", b_ch), ("b flot 5,165", bwl)):
        for beta in (beta_cg, 19.0):
            r = savitsky(V, Dl, b, beta, Lw, bounded=True)
            P(f"  acotado Lk=Lw  {nom} beta {beta:.1f}: tau {r['tau']:.2f} gr  lam {r['lam']:.2f}  R {r['R']:.2f}  (Df {r['Df']:.2f})  Cv {r['Cv']:.2f}")
    for f in (0.5, 0.7, 1.0):
        r = savitsky(V, Dl, b_ch, beta_cg, Lw, xcg=xcg, c=1.73, f=f, bounded=False)
        P(f"  libre (fuerzas+momentos) f {f}: tau {r['tau']:.2f}  lam {r['lam']:.2f}  Lk/Lw {r['Lk']/Lw:.2f}  R {r['R']:.2f}  ier {r['ier']}")
    tab = tabla4(os.path.join(H, "..", "..", "..", "fuentes", "F22_Tabla4_Mercier_Savitsky.csv"))
    P("\n== M2 Mercier-Savitsky (F22 Eq.18-20), 21 kn ==")
    for nom, B in (("B = bwl 5,165", bwl), ("B = b chine 5,450", b_ch)):
        m = mercier(V, Dl, vol, Lw, B, iE, AT, g["T"], tabla=tab)
        P(f"  {nom}: Fn_vol {m['FnV']:.3f} X {m['X']:.4f} Z {m['Z']:.4f} U {m['U']:.3f} W {m['W']:.3f}  R/D eq18 {m['RD_eq18']:.4f}  R eq18 {m['R_eq18']:.2f}  corr {m['corr']/ (m['RD_eq18']+m['corr'])*100:+.1f} %  R {m['R']:.2f} kN (S {m['S']:.1f} m2, CF_ref {m['Cf_ref']:.5f}, CF_s {m['Cf_s']:.5f})")
    for CA in (0.0, 0.0004):
        m = mercier(V, Dl, vol, Lw, bwl, iE, AT, g["T"], CA=CA, tabla=tab); P(f"  CA {CA}: R {m['R']:.2f}")
    for h in (0.5, 1.0): 
        m = mercier(V, Dl, vol, Lw, bwl, iE, AT, g["T"], tabla=tab, half=h); P(f"  factor corr {h}: R {m['R']:.2f}")
    for ie in (10, 14, 17, 20):
        m = mercier(V, Dl, vol, Lw, bwl, ie, AT, g["T"], tabla=tab); P(f"  iE {ie}: R {m['R']:.2f}")
    for w in (0.3, 0.5, 0.627, 0.9):
        m = mercier(V, Dl, vol, Lw, bwl, iE, w, g["T"], tabla=tab); P(f"  At/Ax {w}: R {m['R']:.2f}")
    # curva
    P("\n== Curva R(V) casco desnudo [kN] ==  V kn | M1 acotado | M2 M-S")
    for vk in (14, 16, 18, 20, 21, 22, 24, 26):
        v = vk*0.514444; r1 = savitsky(v, Dl, b_ch, beta_cg, Lw); m = mercier(v, Dl, vol, Lw, bwl, iE, AT, g["T"], tabla=tab)
        P(f"  {vk:3d} | {r1['R'] if r1 else float('nan'):6.2f} | {m['R']:6.2f}  (Fn_vol {m['FnV']:.2f})")
    # total
    r1 = savitsky(V, Dl, b_ch, beta_cg, Lw); m = mercier(V, Dl, vol, Lw, bwl, iE, AT, g["T"], tabla=tab)
    air_A = 24.6; air = 0.5*RHOA*V**2*0.8*air_A/1e3
    P(f"\nAire (Cd 0,8, A frontal 0,9*B*2,0*2,0+0,5*B = 24,6 m2 del codigo de A4: no verificable sin AG): {air:.2f} kN ; con A 18 m2: {0.5*RHOA*V**2*0.8*18/1e3:.2f}")
    for nom, Rc in (("M1", r1["R"]), ("M2", m["R"])):
        P(f"R_total {nom}: casco {Rc:.2f} + 12 % {0.12*Rc:.2f} + aire {air:.2f} = {Rc*1.12+air:.2f} kN -> PE {(Rc*1.12+air)*V:.0f} kW")
    open(os.path.join(H, "salida", "c2_v01_resistencia.txt"), "w").write("\n".join(out)+"\n")
