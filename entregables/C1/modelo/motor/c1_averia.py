"""C1.1.6 (A4-113): estabilidad con averia (HSC 2000 cap. 2: 2.6 y 2.15 [naves de carga]; Anexo 8 sec. 2) con el motor propio (motor.py), metodo de FLOTABILIDAD PERDIDA.
Hipotesis (HSC 2.6.7-2.6.10, 2.6.2; F43/contexto/texto/Codigo_NGV_2000_HSC.txt): nabla = volumen de proyecto (C1) -> nabla^(1/3); longitud lateral = min(0,75 n13; 3+0,225 n13; 11 m); penetracion 0,2 n13; altura total;
proa: zona de longitud 2.6.7.1 desde la roda; popa: zona a popa de un plano a 0,2 n13 del extremo popel; fondo (2.6.9/2.6.10) verificado aparte (cota de penetracion).
Compartimentos = los espacios E1..E6 entre los mamparos BH0..BH5 de C0 (arreglo_general_c1.json), sin subdivision longitudinal (salvo tanques de combustible de E2); un compartimento tocado se inunda entero
(un mamparo dentro de la extension se considera dañado: se inundan los dos contiguos). Permeabilidades 2.6.2: maquinas 0,85; alojamiento 0,95; provisiones 0,60; espacios perdidos 0,95; tanques 0 (lleno) / 0,95 (vacio) segun llenado.
Metodo: V_flotante = V_casco(plano) - sum(mu_i V_i(plano)); equilibrio libre de asiento (V = V0, LCB = LCG) a cada escora; GZ = KN - KGv sin(phi) - TCG cos(phi) (G de la condicion sana). Se usa el mismo G (KG virtual de la condicion) y la misma masa.
Reproducir: cd calculos/agente4/c1_motor && python3 -I c1_averia.py  -> salida/averia_casos.csv, averia_gz.csv, averia.txt
"""
import os, sys, csv, math, io, contextlib
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, ".."))
import motor as MO, c1_geom as G, c1_crit as K
OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
RHO = 1.025
RES = os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")

class Comp(MO.Forma):
    """Compartimento = seccion del casco entre xa y xb (opcional recorte y>=ymin, z<=zmax), con peso mu (negativo = flotabilidad perdida)."""
    def __init__(self, F, xa, xb, mu, ymin=None, zmax=None, step=0.05, lado=+1):
        n = max(2, int(round((xb-xa)/step))); n += n % 2
        self.x = np.linspace(xa, xb, n+1); c = F.c; P = np.zeros((n+1, 6, 2))
        for i, xx in enumerate(self.x):
            s = c.seccion(float(xx)); P[i] = [s[0], s[1], s[2], s[3], (-s[2][0], s[2][1]), (-s[1][0], s[1][1])]
        valid = np.ones((n+1, 6), bool); self.mu = mu; self._F = F
        if ymin is not None:                                    # conserva y >= ymin  (-y <= -ymin)
            P, valid = MO.clip(P, valid, -1.0, 0.0, -ymin)
        if zmax is not None:                                    # conserva z <= zmax
            P, valid = MO.clip(P, valid, 0.0, 1.0, zmax)
        self.polys = P; self.valid = valid
    def zcut(self, x): return self._F.zcut(x)

class MotorAv(MO.Motor):
    def _una(self, F, T, th, phi):
        a, b, dfun = self.plano(T, th, phi); x = F.x; P = F.polys; N, k, _ = P.shape
        valid = getattr(F, "valid", None)
        valid = np.ones((N, k), bool) if valid is None else valid
        Q, v = MO.clip(P, valid, a, b, dfun(x))
        zc = F.zcut(x)
        if zc is not None: Q, v = MO.clip(Q, v, 0.0, -1.0, -zc)
        A, My, Mz = MO.momentos(Q, v)
        return x, A, My, Mz
    def vol(self, T, th, phi=0.0):
        V = Mx = My_ = Mz_ = 0.0
        for F in self.F:
            w = getattr(F, "mu", F.signo)
            x, A, My, Mz = self._una(F, T, th, phi)
            V += w*MO._simpson(A, x); Mx += w*MO._simpson(A*x, x); My_ += w*MO._simpson(My, x); Mz_ += w*MO._simpson(Mz, x)
        return V, Mx/V, My_/V, Mz_/V
    def agua(self, T, th, phi, x, y):
        """z de la flotacion en (x, y)."""
        a, b, dfun = self.plano(T, th, phi); return (dfun(x) - a*y)/b

# ---------------- espacios (arreglo_general_c1.json; mamparos BH1..BH5 de C0) ----------------
ESP = [("E1", None, 2.0, 0.85, "local de servomotor/timones (maquinaria)"), ("E2", 2.0, 5.5, 0.85, "auxiliares + tanques de combustible"), ("E3", 5.5, 10.0, 0.85, "sala de maquinas"),
       ("E4", 10.0, 14.0, 0.95, "alojamiento, cocina, toilette"), ("E5", 14.0, 18.0, 0.60, "panol de proa (provisiones)"), ("E6", 18.0, None, 0.95, "pique de proa y caja de cadenas (perdido)")]
TANQUE = dict(x0=2.5, x1=5.15, y_int=1.87, z1=1.857)      # TF_E/TF_B (A3-134 tanques_listado.csv)
GRUPOS = [("E4", "E5", "E6"), ("E1",), ("E1", "E2"), ("E2",), ("E2", "E3"), ("E3",), ("E3", "E4"), ("E4",), ("E4", "E5"), ("E5",), ("E5", "E6"), ("E6",)]

def crear(F, grupo, fill_tf, solo_tanque_estribor=False, franja=None):
    """Lista de formas: casco + flotabilidad perdida de los compartimentos del grupo."""
    formas = [F]
    if solo_tanque_estribor:
        mu = 0.95*(1-fill_tf)
        if mu > 0: formas.append(Comp(F, TANQUE["x0"], TANQUE["x1"], -mu, ymin=TANQUE["y_int"], zmax=TANQUE["z1"]))
        return formas
    for nm, xa, xb, mu, _ in ESP:
        if nm not in grupo: continue
        xa_ = F.x[0] if xa is None else xa; xb_ = F.x[-1] if xb is None else xb
        formas.append(Comp(F, float(xa_), float(xb_), -mu, ymin=franja))
        if F.vacios:      # A4-181 (v14): el vacio del tunel dentro del compartimento NO se inunda (HSC 2.6.2 permeabilidad sobre el volumen interior): se devuelve mu*V_vacio
            for v in F.vacios:
                if float(xa_) < v.x[-1] and float(xb_) > v.x[0]:
                    vc = MO.VacioTunel(F._ct, v.lado, x_ini=float(xa_), x_end=min(float(xb_), 3.2), ymin=franja); vc.mu = +mu; formas.append(vc)
        if nm == "E2" and franja is not None:
            formas.append(Comp(F, TANQUE["x0"], TANQUE["x1"], +(0.85 - 0.95*(1-fill_tf)), ymin=franja, zmax=TANQUE["z1"]))
        elif nm == "E2":      # los tanques de combustible no se inundan si estan llenos: corrijo mu (0,85 -> 0,95(1-fill)) en su volumen
            dmu = (0.85 - 0.95*(1-fill_tf))
            for s in (+1,):
                formas.append(Comp(F, TANQUE["x0"], TANQUE["x1"], +dmu, ymin=TANQUE["y_int"], zmax=TANQUE["z1"]))
            # tanque de babor: simetrico (y <= -y_int) -> se obtiene como region |y|>=y_int espejando: aqui lo hacemos con un segundo Comp espejado
            C2 = Comp(F, TANQUE["x0"], TANQUE["x1"], +dmu, ymin=TANQUE["y_int"], zmax=TANQUE["z1"]); C2.polys = C2.polys*np.array([-1.0, 1.0])[None, None, :]; C2.polys = C2.polys[:, ::-1, :]; C2.valid = C2.valid[:, ::-1]
            formas.append(C2)
    return formas

def curva(M, V0, LCG, KGv, TCG, phis, guess=(0.95, 0.0), thmax=25.0):
    out = []; g = guess
    for ph in phis:
        e = M.equilibrio(V0, LCG, ph, g, thmax=thmax); g = (e["T"], e["th"]); r = math.radians(ph)
        KN = e["TCB"]*math.cos(r) + e["VCB"]*math.sin(r)
        out.append(dict(phi=ph, T=e["T"], th=e["th"], KN=KN, GZ=KN - KGv*math.sin(r) - TCG*math.cos(r), acot=e["acotado"], errV=e["err_V"], errL=e["err_LCB"]))
    return out

def hundido(M, V0):
    """Flotabilidad de reserva: volumen neto maximo (casco a la cubierta) menos V0."""
    return M.vol(2.0, 0.0, 0.0)[0] - V0

# ---------------- datos y criterios ----------------
NABLA = float([r for r in csv.DictReader(open(RES)) if r["id"] == "C1"][0]["W"])/RHO     # A4-181: Delta de C1 v14 (antes 32,908 t fijo)
                     # volumen de proyecto (C1 = plena carga = peso operacional maximo, HSC 1.4.21)
N13 = NABLA**(1/3)
L_LAT = min(0.75*N13, 3.0 + 0.225*N13, 11.0); P_LAT = 0.2*N13; D_POP = 0.2*N13
PHI_DOWN = None
VW = 26.1; PD = 120.0*(VW/26.0)**2 ; HS_OPER = 4.0     # P = 504 Pa en intacto (K7) <-> Vw 26,1 m/s; avería: 120 (Vw/26)^2 (Anexo 8 2.1.4.3); Hs 4 m (Ord. 4-17 4.3.2, perfil_operacional_local.md)

def momentos_personas():
    """Aglomeracion de las 11 personas en una banda (A4-107, supuesto 'practicos = pasajeros'; mismas posiciones que c1_cond_final.py B), momento escorante en t.m (y>0 estribor)."""
    with contextlib.redirect_stdout(io.StringIO()):
        sys.path.insert(0, os.path.join(H, ".."))
        import c1_condiciones as CC
    pts = CC.B_PROA[:8] + CC.B_POP[:3]
    ms = [CC.M_PRAC]*8 + [CC.M_TRIP]*3
    return sum(m*abs(p[1]) for m, p in zip(ms, pts))

MPERS = None
def evalua(cid, cond, grupo, fill_tf, F, solo_tf=False, nombre="", franja=None):
    W, LCG, TCG = cond["W"], cond["LCG"], cond["TCG"]; KGv = cond["KG"] + cond["FS_tm"]/W; V0 = W/RHO
    formas = crear(F, grupo, fill_tf, solo_tf, franja); M = MotorAv(formas, F.Lw)
    Vres = M.vol(2.6, 0.0, 0.0)[0] - V0       # volumen neto con la flotacion llegando a la cubierta (z 2,6): reserva
    phis = np.array([-10, -6, -3, -1, 0, 1, 2, 3, 4, 6, 8, 10, 12, 15, 17.5, 20, 22.5, 25, 27.5, 30, 35, 40, 45, 50, 55, 60, 70, 80, 90], float)
    res = dict(cond=cid, caso=nombre or "+".join(grupo))
    try:
        # curva con continuacion desde phi = 0: primero positivos, luego negativos
        pos = [p for p in phis if p >= 0]; neg = [p for p in phis if p < 0][::-1]
        cp = curva(M, V0, LCG, KGv, TCG, pos, guess=(cond["T"] + 0.3, 0.0))
        cn = curva(M, V0, LCG, KGv, TCG, neg, guess=(cp[0]["T"], cp[0]["th"]))
    except Exception as ex:
        res.update(estado="NO FLOTA / sin equilibrio (" + str(ex)[:40] + ")", ok=False); return res, None, M
    cv = sorted(cn + cp, key=lambda q: q["phi"]); ph = np.array([q["phi"] for q in cv]); gz = np.array([q["GZ"] for q in cv])
    # escora de equilibrio: primer cruce ascendente de GZ (con signo; GZ(0) < 0 => escora a estribor)
    peq = None
    for i in range(1, len(ph)):
        if gz[i-1] < 0 <= gz[i]: peq = ph[i-1] + (ph[i]-ph[i-1])*(-gz[i-1])/(gz[i]-gz[i-1]); break
    if peq is None: peq = 0.0 if gz[list(ph).index(0.0)] >= 0 else float("nan")
    # estado de equilibrio exacto
    e = M.equilibrio(V0, LCG, peq, (cv[len(cn)]["T"], cv[len(cn)]["th"]), thmax=25.0)
    T, th = e["T"], e["th"]
    # flotacion en proa/popa, margenes a aberturas
    aber, _ = G.aberturas()
    marg = []
    for ab in aber:
        if ab["clase"] == "F": continue
        for xx in (ab["x0"], ab["x1"]):
            zw = M.agua(T, th, peq, xx, ab["ymax"]); marg.append((ab["z"] - zw, ab["id"], ab["clase"]))
    c = F.c; xs = np.linspace(0.0, c.x_top, 85)
    fbord = min(float(c.zd(x)) - M.agua(T, th, peq, x, float(c.hd(x))) for x in xs)       # francobordo minimo del borde de cubierta (lado estribor, el mas escorado)
    EXH = lambda i: i.startswith("E3_ESCAPE_GASES")
    mA = min([m for m in marg if m[2] in ("N", "W", "FALTA") and not EXH(m[1])], default=(9.9, "-", "-"))       # A*: aberturas no estancas / estancas a la intemperie, SIN la salida de gases (cota provisoria de A3)
    mB = min([m for m in marg if not m[1].startswith("ESC_MOT") and not EXH(m[1])], default=(9.9, "-", "-"))   # B: A* + escotillas estancas (E) salvo parches sellados
    zexh = M.agua(T, th, peq, 0.0, 1.1)                         # flotacion en el espejo (x 0, |y| 1,1): cota que debe superar la salida de gases
    mm = mB
    vlost = sum(MotorAv([f], F.Lw).vol(T, th, peq)[0] if f is not F else 0.0 for f in formas)     # vol() ya pondera por mu (negativo): flotabilidad perdida
    # angulo de inundacion progresiva (aberturas no F) sobre la curva
    def f_ab(q):
        a, b, dfun = M.plano(q["T"], q["th"], q["phi"]); r = []
        for ab in aber:
            if ab["clase"] not in ("N", "W", "FALTA") or ab["id"].startswith("E3_ESCAPE_GASES"): continue
            for xx in (ab["x0"], ab["x1"]): r.append(dfun(xx) - (a*ab["ymax"] + b*ab["z"]))
        return max(r)
    ff = np.array([f_ab(q) for q in cv]); th_prog = None
    for i in range(1, len(ph)):
        if ph[i] > peq and ff[i-1] < 0 <= ff[i]: th_prog = ph[i-1] + (ph[i]-ph[i-1])*(-ff[i-1])/(ff[i]-ff[i-1]); break
    if ff[list(ph).index(0.0)] >= 0 or (peq is not None and np.interp(peq, ph, ff) >= 0): th_prog = peq       # ya sumergida en el equilibrio
    # GZ residual
    f = PchipInterpolator(ph, gz); fine = np.arange(-10.0, 90.01, 0.25); g = f(fine)
    end = None
    for i in range(len(fine)):
        if fine[i] > peq + 0.25 and g[i-1] > 0 >= g[i]: end = fine[i-1] + 0.25*g[i-1]/(g[i-1]-g[i]); break
    if end is None: end = 90.0
    end_eff = min(end, th_prog) if th_prog is not None else end
    rango = max(0.0, end_eff - peq)
    lim27 = min(27.0, th_prog if th_prog is not None else 27.0)
    mk = (fine >= peq) & (fine <= max(peq, lim27)); area = float(np.trapezoid(np.clip(g[mk], 0, None), np.radians(fine[mk]))) if mk.sum() > 1 else 0.0
    mk2 = (fine >= peq) & (fine <= end_eff)
    gzmax = float(g[mk2].max()) if mk2.sum() else 0.0; phimax = float(fine[mk2][np.argmax(g[mk2])]) if mk2.sum() else float("nan")
    psi = math.degrees(math.acos(math.cos(math.radians(th))*math.cos(math.radians(peq))))
    wA, _zc, wZ, _d = G.viento(F.c, cond["T"], cond["asiento_deg"])
    HLw = PD*wA*wZ/(9810.0*W); HLc = MPERS*1.0/W; req = max(0.10, max(HLw, HLc) + 0.04)
    res.update(HL_viento=HLw, HL_aglom=HLc, GZ_req=req, estado="flota", T=T, th=th, phi_eq=peq, psi=psi, Tpp=T + F.Lw/2*math.tan(math.radians(th)), Tpr=T - F.Lw/2*math.tan(math.radians(th)),
               marg_min=mm[0], marg_id=mm[1], marg_clase=mm[2], marg_A=mA[0], id_A=mA[1], Hs_A=max(0.0, 2*mA[0]), vperdido=-vlost, z_flot_espejo=zexh, fb_borde=fbord, Hs_adm=max(0.0, 2*mm[0]), th_prog=th_prog, gzmax=gzmax, phimax=phimax, rango=rango, area_015=area, end=end,
               reserva_m3=Vres, acot=max(q["acot"] for q in cv))
    return res, (cv, peq), M

if __name__ == "__main__":
    F = MO.CascoA3(n=401); L = []
    def P(s=""): print(s); L.append(s)
    rows = list(csv.DictReader(open(RES))); conds = {}
    for r in rows:
        if r["id"] in ("C1", "C5", "C7"): conds[r["id"]] = dict(W=float(r["W"]), LCG=float(r["LCG"]), TCG=float(r["TCG"]), KG=float(r["KG"]), FS_tm=float(r["FS_tm"]), T=float(r["T"]), asiento_deg=float(r["asiento_deg"]))
    # T_LL provisional de A3 (1,10 m; francobordo 4-17 4.3.1.2): Delta del motor a asiento 0, KG virtual 1,85 m (maximo operativo), TCG 0, tanques llenos [A4-113: 5/03 7.1 T_cmp]
    _M = MO.Motor(F, F.Lw); _V, _LCB, _, _ = _M.vol(1.10, 0.0, 0.0)
    conds["TLL"] = dict(W=_V*RHO, LCG=_LCB, TCG=0.0, KG=1.85, FS_tm=0.0, T=1.10, asiento_deg=0.0)
    FILL = dict(C1=1.0, C5=0.10, C7=0.0, TLL=1.0)
    # momentos escorantes y viento sobre la flotacion sana (Anexo 8 2.1.3/2.1.4)
    Mpers = momentos_personas(); MPERS = Mpers
    P(f"C1.1.6 estabilidad con averia (HSC cap. 2 2.6/2.15; Anexo 8 sec. 2). nabla = {NABLA:.3f} m3, nabla^(1/3) = {N13:.3f} m")
    P(f"  Extension lateral: l = min(0,75 n13 = {0.75*N13:.3f}; 3+0,225 n13 = {3+0.225*N13:.3f}; 11) = {L_LAT:.3f} m; penetracion 0,2 n13 = {P_LAT:.3f} m; altura: toda. Popa: zona a popa de un plano a {D_POP:.3f} m del extremo popel. Proa: {L_LAT:.3f} m desde la roda.")
    P(f"  Fondo (2.6.9): 55 % L = {0.55*19.5:.2f} m desde proa o (L/2+10) % L = {(19.5/2+10)/100*19.5:.2f} m en cualquier lugar; penetracion min(0,04 n13 = {0.04*N13:.3f}; 0,5) = {min(0.04*N13,0.5):.3f} m; ancho 0,1 n13 = {0.1*N13:.3f} m. Fondo sin desgarro (2.6.10): l = {L_LAT:.2f} m, ancho {0.2*N13:.2f} m, penetracion {0.02*N13:.3f} m.")
    P(f"  Presion de viento en avería 120 (Vw/26)^2 con Vw = {VW} m/s -> {PD:.1f} Pa; momento de las 11 personas en una banda = {Mpers:.3f} t.m; Hs operativo Ord. 4-17 4.3.2 = {HS_OPER} m (50 % = {HS_OPER/2:.1f} m).")
    P("  Permeabilidades 2.6.2: E1 0,85 | E2 0,85 (tanques 0,95·(1-llenado)) | E3 0,85 | E4 0,95 | E5 0,60 | E6 0,95. Volumen de cada espacio (casco a cubierta):")
    for nm, xa, xb, mu, d in ESP:
        Cmp = Comp(F, float(F.x[0] if xa is None else xa), float(F.x[-1] if xb is None else xb), 1.0); M0 = MotorAv([Cmp], F.Lw); V = M0.vol(4.0, 0.0, 0.0)[0]; P(f"    {nm} x {Cmp.x[0]:.2f}-{Cmp.x[-1]:.2f}: {V:.2f} m3 (mu {mu}: {mu*V:.2f} m3 permeables) - {d}")
    allr = []; GZR = []
    for cid, cond in conds.items():
        for gr in GRUPOS:
            res, cu, M = evalua(cid, cond, gr, FILL[cid], F); allr.append(res)
            if cu is not None:
                for q in cu[0]: GZR.append(dict(cond=cid, caso="+".join(gr), phi=q["phi"], T=round(q["T"], 4), th=round(q["th"], 3), GZ=round(q["GZ"], 4), acot=q["acot"]))
            if res["estado"] == "flota":
                P(f"{cid:3s} {res['caso']:6s} T {res['T']:.3f} th {res['th']:+.2f} Tpp {res['Tpp']:.3f} Tpr {res['Tpr']:.3f} phi_eq {res['phi_eq']:+.2f} psi {res['psi']:.2f} | margen aberturas {res['marg_min']:+.3f} m ({res['marg_id']}) fb borde {res['fb_borde']:+.3f} Hs_adm {res['Hs_adm']:.2f} | GZmax {res['gzmax']:.3f}@{res['phimax']:.0f} rango {res['rango']:.1f} th_prog {res['th_prog'] if res['th_prog'] is None else round(res['th_prog'],1)} A {res['area_015']:.4f}")
            else: P(f"{cid:3s} {res['caso']:6s} {res['estado']}")
        for gr in GRUPOS:          # sensibilidad asimetrica: solo se inunda la franja de penetracion (y >= B/2 - 0,636) del compartimento (limite superior de escora si hubiese subdivision longitudinal)
            res, cu, M = evalua(cid, cond, gr, FILL[cid], F, nombre="+".join(gr) + "-franja", franja=3.0 - P_LAT); allr.append(res)
        res, cu, M = evalua(cid, cond, (), FILL[cid], F, solo_tf=True, nombre="TF_ES (solo tanque estribor)"); allr.append(res)
        if res["estado"] == "flota": P(f"{cid:3s} {res['caso']:6s} T {res['T']:.3f} th {res['th']:+.2f} phi_eq {res['phi_eq']:+.2f} GZmax {res['gzmax']:.3f} rango {res['rango']:.1f} margen {res['marg_min']:+.3f}")
    # ---------- veredictos ----------
    def veredicto(r):
        if r["estado"] != "flota": return dict(c215="NO", a8_range="NO", a8_area="NO", a8_gz="NO", fb="NO", flota="NO")
        rng_ok = r["rango"] >= 15.0 or (r["rango"] >= 10.0 and r["area_015"] >= 0.015*15.0/max(r["rango"], 1e-9))
        return dict(c215="SI" if (abs(r["phi_eq"]) <= 15.0 and r["psi"] <= 15.0) else "NO", a8_range="SI" if rng_ok else "NO", a8_area="SI" if r["area_015"] >= 0.015 else "NO",
                    a8_gz="SI" if r["gzmax"] >= r["GZ_req"] else "NO", fb="SI" if r["fb_borde"] > 0 else "NO", flota="SI")
    P("\n== VEREDICTO por caso (criterios: 2.15 phi_eq y psi <= 15 gr; Anexo 8 2.1.1 gama >= 15 gr; 2.1.2 area >= 0,015 m.rad hasta min(27 gr, inundacion progresiva); 2.1.3 GZmax >= max(M/Delta)+0,04 (min 0,10); 2.6.12.3 francobordo > 0) ==")
    P(f"{'cond':4s} {'caso':10s} {'flota':5s} {'2.15':4s} {'gama':4s} {'area':4s} {'GZ':3s} {'fb':3s} | phi_eq psi  rango  area  GZmax GZreq | marg A* (m) y abertura | marg B | Hs_adm A*/B | flot. espejo")
    rowsout = []
    for r in allr:
        v = veredicto(r)
        if r["estado"] == "flota":
            P(f"{r['cond']:4s} {r['caso'][:10]:10s} {v['flota']:5s} {v['c215']:4s} {v['a8_range']:4s} {v['a8_area']:4s} {v['a8_gz']:3s} {v['fb']:3s} | {r['phi_eq']:+5.2f} {r['psi']:4.1f} {r['rango']:5.1f} {r['area_015']:.4f} {r['gzmax']:.3f} {r['GZ_req']:.3f} | {r['marg_A']:+.3f} {r['id_A']} | {r['marg_min']:+.3f} {r['marg_id']} | {2*r['marg_A']:.2f}/{2*r['marg_min']:.2f} | {r['z_flot_espejo']:.3f}")
            rowsout.append(dict(cond=r["cond"], caso=r["caso"], T=round(r["T"], 4), asiento_deg=round(r["th"], 3), Tpp=round(r["Tpp"], 4), Tpr=round(r["Tpr"], 4), escora_eq_deg=round(r["phi_eq"], 3), inclinacion_total_deg=round(r["psi"], 3),
                                volumen_perdido_m3=round(r["vperdido"], 2), margen_aberturas_A_m=round(r["marg_A"], 3), abertura_A=r["id_A"], margen_aberturas_B_m=round(r["marg_min"], 3), abertura_B=r["marg_id"], Hs_adm_A_m=round(2*r["marg_A"], 2), Hs_adm_B_m=round(2*r["marg_min"], 2),
                                fb_borde_m=round(r["fb_borde"], 3), flot_espejo_z=round(r["z_flot_espejo"], 3), th_inund_progresiva_deg=("" if r["th_prog"] is None else round(r["th_prog"], 1)), rango_deg=round(r["rango"], 1), area_m_rad=round(r["area_015"], 4),
                                GZmax_res_m=round(r["gzmax"], 3), GZ_req_m=round(r["GZ_req"], 3), HL_viento=round(r["HL_viento"], 3), HL_aglom=round(r["HL_aglom"], 3), **{"cumple_" + k: x for k, x in v.items()}))
        else:
            P(f"{r['cond']:4s} {r['caso']:10s} {r['estado']}")
    with open(os.path.join(OUT, "averia_casos.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rowsout[0].keys())); w.writeheader(); w.writerows(rowsout)
    with open(os.path.join(OUT, "averia_gz.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(GZR[0].keys())); w.writeheader(); w.writerows(GZR)
    # peores casos por criterio (condiciones operativas C1, C5, C7 y, aparte, T_LL provisional 1,10 m)
    for tag, filt in (("C1/C5/C7 (condiciones de servicio)", lambda r: r["cond"] != "TLL"), ("T_LL provisional 1,10 m (A3; KG 1,85 m)", lambda r: r["cond"] == "TLL")):
        ok = [r for r in allr if r["estado"] == "flota" and filt(r)]
        P(f"\n== PEORES CASOS, {tag} (sin la salida de gases) ==")
        for nm, key, rev in (("mayor escora de equilibrio", "phi_eq", True), ("mayor inclinacion total", "psi", True), ("menor GZmax residual", "gzmax", False), ("menor rango", "rango", False), ("menor margen A*", "marg_A", False), ("menor margen B (con escotillas)", "marg_min", False), ("menor francobordo de borde", "fb_borde", False)):
            r = sorted(ok, key=lambda q: q[key], reverse=rev)[0]; P(f"  {nm}: {r['cond']} {r['caso']}: {key} = {r[key]:.3f}")
        zmax_esp = max(r["z_flot_espejo"] for r in ok)
        P(f"  Flotacion maxima en el espejo (x 0, |y| 1,1) tras averia: z = {zmax_esp:.3f} m. Cota minima de la salida de gases para que la flotacion final quede 50 % de Hs por debajo: Hs 1,5 m -> z >= {zmax_esp+0.75:.2f} m; Hs 2 m -> {zmax_esp+1.0:.2f} m; Hs 4 m -> {zmax_esp+2.0:.2f} m (cubierta de popa z 2,55): ver A4-113.")
    open(os.path.join(OUT, "averia.txt"), "w", encoding="utf-8").write("\n".join(L))
