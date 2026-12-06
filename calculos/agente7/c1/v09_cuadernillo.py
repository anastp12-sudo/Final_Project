"""C1-V25: lee las hojas de condicion del cuadernillo (informe_C1.md), re-suma los items DEL INFORME, recalcula con el motor A7
(libre trimado) T, asiento, KMt, GM, GZ(30), GZmax, areas K4-K6, y compara con lo impreso en el informe. K7/inundacion/borde: de criterios_a7.json (v04).
Uso: python3 -I v09_cuadernillo.py"""
import os, re, sys, json, numpy as np
from multiprocessing import Pool
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
R = os.path.abspath(os.path.join(H, "..", ".."))
MD = os.path.join(R, "..", "entregables", "C1", "informe", "informe_C1.md")
num = lambda s: float(s.replace("−", "-").replace(",", "."))
def parse():
    t = open(MD, encoding="utf-8").read().split("\n"); out = {}; cur = None; sec = None
    for ln in t:
        m = re.match(r"TABLA\|Condición (\S+): (detalle|parámetros|verificación)", ln)
        if m: cur, sec = m.group(1), m.group(2); out.setdefault(cur, dict(items=[], par={}, k={})); continue
        if not ln.startswith("|") or cur is None: 
            if ln.strip() == "" : pass
            continue
        c = [x.strip().replace("**", "") for x in ln.strip().strip("|").split("|")]
        if sec == "detalle":
            if len(c) >= 5 and re.match(r"-?\d", c[1]) :
                if c[0].startswith("TOTAL"): out[cur]["tot"] = [num(x) for x in c[1:5]]
                else: out[cur]["items"].append([num(x) for x in c[1:6] if x != "–"] if False else (num(c[1]), num(c[2]), num(c[3]), num(c[4]), num(c[5]) if c[5] != "–" else 0.0, c[0]))
        elif sec == "parámetros":
            if c[0] not in ("Parámetro",) and not c[0].startswith("---"):
                out[cur]["par"][c[0]] = c[1]; 
                if len(c) >= 4: out[cur]["par"][c[2]] = c[3]
        else:
            if re.match(r"K\d", c[0]) and len(c) == 5: out[cur]["k"][c[0]] = c[3]
    return out
def calc(args):
    cond, W, LCG, KGv = args
    c = M.Casco(1601); V0 = W / M.RHO; G = (LCG, 0.0, KGv); guess = (0.93, 0.0); o = []
    for ph in np.arange(0, 41.0, 1.0):
        e = c.equilibrio(V0, G, ph, guess=guess); guess = (e["T"], e["th"]); o.append((ph, e["GZ"], e["T"], e["th"]))
    e = c.equilibrio(V0, G, 0.25, guess=(o[0][2], o[0][3])); GM = e["GZ"] / np.sin(np.radians(0.25))
    return cond, o, GM
if __name__ == "__main__":
    P = parse(); L = []
    def pr(s=""): print(s); L.append(s)
    jobs = []; ref = {}
    for cnd, d in P.items():
        W = sum(i[0] for i in d["items"]); LCG = sum(i[0]*i[1] for i in d["items"])/W; TCG = sum(i[0]*i[2] for i in d["items"])/W
        KG = sum(i[0]*i[3] for i in d["items"])/W; FS = sum(i[4] for i in d["items"]); KGv = KG + FS/W
        ref[cnd] = dict(W=W, LCG=LCG, TCG=TCG, KG=KG, FS=FS, KGv=KGv); jobs.append((cnd, W, LCG, KGv))
    pr(f"hojas leidas: {len(P)}: {list(P)}")
    pr("== A. Re-suma de items del informe vs fila TOTAL impresa ==")
    for cnd, r in ref.items():
        t = P[cnd]["tot"]; pr(f"{cnd:7s} W {r['W']:.3f}/{t[0]:.3f}  LCG {r['LCG']:.3f}/{t[1]:.3f}  TCG {r['TCG']:+.4f}/{t[2]:+.3f}  KG {r['KG']:.3f}/{t[3]:.3f}  FS {r['FS']:.4f}  KGv {r['KGv']:.4f}")
    with Pool(4) as p: R_ = {c: (o, gm) for c, o, gm in p.imap_unordered(calc, jobs)}
    CR = json.load(open(os.path.join(H, "salida", "criterios_a7.json")))
    pr("\n== B. Recalculo A7 (desde items del informe) vs impreso (informe | A7) ==")
    pr(f"{'cond':7s} {'T':>13s} {'asiento cm':>14s} {'GM corr':>13s} {'GM s/FS':>13s} {'KMt-KGv':>8s} {'GZ30':>13s} {'GZmax(ang)':>17s} {'K4':>13s} {'K5':>13s} {'K6':>13s}")
    for cnd in P:
        o, gm = R_[cnd]; ph = np.array([q[0] for q in o]); gz = np.array([q[1] for q in o]); f = PchipInterpolator(ph, gz)
        tt = np.linspace(0, 40, 8001); K4 = float(np.trapezoid(f(np.linspace(0,30,3001)), np.radians(np.linspace(0,30,3001))))
        x5 = np.linspace(30,40,3001); K5 = float(np.trapezoid(f(x5), np.radians(x5))); K6 = K4 + K5
        par = P[cnd]["par"]; k = P[cnd]["k"]
        g = lambda key: num(re.findall(r"-?\d+,\d+|-?\d+", par[key])[0])
        T_i = g("Calado medio T"); as_i = g("Asiento (+ popa)"); gm_i = g("GM corregido (programa propio)"); gms_i = g("GM sólido"); kmt = g("KMt (con asiento)")
        kg_i = g("KG virtual (KGv)")
        e = R_[cnd]; T7 = o[0][2]; as7 = 100*M.LW*np.tan(np.radians(o[0][3]))
        k2 = num(k["K2"].split()[0]); k4 = num(k["K4"].split()[0]); k5 = num(k["K5"].split()[0]); k6 = num(k["K6"].split()[0])
        m3 = re.findall(r"\d+,?\d*", k["K3"]); a3 = num(m3[0]); gzm = num(m3[1])
        G30 = float(f(30.0)); 
        ps = np.argmax(f(tt)); 
        pr(f"{cnd:7s} {T_i:6.3f}|{T7:6.3f} {as_i:+6.1f}|{as7:+6.1f} {gm_i:6.3f}|{gm:6.3f} {gms_i:6.3f}|{gm+(ref[cnd]['KGv']-ref[cnd]['KG']):6.3f} {kmt-kg_i:8.3f} {k2:6.3f}|{G30:6.3f} {a3:3.0f} {gzm:.3f}|{tt[ps]:4.1f} {float(f(tt[ps])):.3f} {k4:6.4f}|{K4:6.4f} {k5:6.4f}|{K5:6.4f} {k6:6.4f}|{K6:6.4f}")
    pr("\n== C. Criterios impresos vs criterios_a7.json (K7, thf, borde, escora) ==")
    for cnd in P:
        par = P[cnd]["par"]; k = P[cnd]["k"]; c = CR[cnd]
        thf_i = num(re.findall(r"-?\d+,\d+", par["θf (abertura no estanca más baja)"])[0]); bd_i = num(re.findall(r"-?\d+,\d+", par["θ borde de cubierta"])[0])
        esc_i = num(re.findall(r"-?\d+,\d+", par["Escora estática"])[0])
        k7 = k.get("K7"); s7 = ""
        if k7 and c["K7"]:
            m = re.findall(r"\d+,\d+", k7); s7 = f"phi0 {m[0]}|{c['K7']['phi0']:.1f} a {m[1]}|{c['K7']['a']:.4f} b {m[2]}|{c['K7']['b']:.4f} b/a {m[3]}|{c['K7']['ba']:.2f}"
        pr(f"{cnd:7s} thf {thf_i:5.1f}|{c['thf_N']:5.1f} borde {bd_i:5.1f}|{c['th_deck']:5.1f} esc {esc_i:5.2f}|{c['phi_est']:5.2f}  {s7}")
    open(os.path.join(H, "salida", "v09_cuadernillo.txt"), "w", encoding="utf-8").write("\n".join(L))
