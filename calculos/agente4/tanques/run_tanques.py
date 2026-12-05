"""C0.4.3 Tablas de tanques (volumen, LCG, TCG, VCG, I_T, I_L vs nivel), validacion y salidas en salida/."""
import os, sys, csv, json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tanques import Espacio, casco
import layout_A4 as LA

OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

def obtener():
    r = LA.desde_arreglo_A3()
    if r is not None:
        P("Fuente de geometria: zonas de tanques y espacios de calculos/agente3/salida_c04/arreglo_general.json (A3) con tanques dimensionados por A4"); return (r[0], r[1]), "A3"
    P("Fuente de geometria: PROPUESTA DE A4 (calculos/agente4/tanques/layout_A4.py); arreglo_general.json de A3 aun no existe")
    return LA.construir(), "A4"

def main():
    (T, S), fuente = obtener()
    c = casco()
    json.dump(dict(fuente=fuente, ejes="x desde espejo (Ppp) + proa; y + estribor; z desde linea base",
                   tanques=[t.dict_def() for t in T], espacios=[s.dict_def() for s in S]),
              open(os.path.join(OUT, "tanques_A4.json"), "w"), indent=1, ensure_ascii=False)
    P("\n=== C0.4.3  Resumen de tanques (volumenes en litros; centros a llenado 98 % [LCG x desde espejo, TCG y + estribor, VCG z desde linea base]) ===")
    P(f"{'tanque':16s} {'fluido':26s} {'x1-x2':>11s} {'V geom':>8s} {'V neto98':>8s} {'V util':>8s} {'masa t':>7s} {'LCG':>6s} {'TCG':>6s} {'VCG':>5s} {'IT m4':>6s}")
    filas = []
    for t in T:
        full = t.props(t.zmax + 1)
        c98 = t.condicion(1.0)
        pr = t.props(t.nivel_para_volumen(t.V_geom * 0.5))
        P(f"{t.nombre:16s} {t.fluido:26s} {t.x1:5.2f}-{t.x2:5.2f} {t.V_geom*1000:8.1f} {t.V_neto*1000:8.1f} {t.V_util*1000:8.1f} {c98['masa']:7.3f} {c98['LCG']:6.2f} {c98['TCG']:6.2f} {c98['VCG']:5.2f} {pr['I_T']:6.3f}")
        filas.append(dict(tanque=t.nombre, fluido=t.fluido, rho=t.rho, x1=t.x1, x2=t.x2, y1=t.y1, y2=t.y2, z1=t.z1, z2=t.zmax,
                          V_geom_L=t.V_geom * 1000, V_neto98_L=t.V_neto * 1000, V_util_L=t.V_util * 1000, masa98_t=c98["masa"],
                          LCG_m=c98["LCG"], TCG_m=c98["TCG"], VCG_m=c98["VCG"], I_T_50pct_m4=pr["I_T"], material=t.material))
        with open(os.path.join(OUT, f"tabla_{t.nombre}.csv"), "w", newline="") as f:
            tb = t.tabla(21)
            w = csv.DictWriter(f, fieldnames=list(tb[0].keys())); w.writeheader()
            for r in tb: w.writerow({k: (f"{v:.5f}") for k, v in r.items()})
    with open(os.path.join(OUT, "resumen_tanques.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys())); w.writeheader()
        for r in filas: w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    # espacios
    P("\n=== Espacios (compartimentos propuestos; limites a conciliar con los mamparos de A3) ===")
    P(f"{'espacio':22s} {'x1-x2':>13s} {'V m3':>7s} {'LCG':>6s} {'VCG':>5s}  nota")
    esp = []
    for s in S:
        p = s.props(s.zmax + 1)
        P(f"{s.nombre:22s} {s.x1:6.2f}-{s.x2:6.2f} {p['V']:7.2f} {p['LCG']:6.2f} {p['VCG']:5.2f}  {s.nota}")
        esp.append(dict(espacio=s.nombre, x1=s.x1, x2=s.x2, V_m3=p["V"], LCG_m=p["LCG"], VCG_m=p["VCG"], nota=s.nota))
    with open(os.path.join(OUT, "espacios_A4.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(esp[0].keys())); w.writeheader()
        for r in esp: w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})
    # validaciones
    P("\n=== Validacion del modulo ===")
    # (1) la suma de espacios hasta la flotacion debe dar el volumen del casco a T=0,98 (A3: 34,049 m3)
    tot = 0.0
    for s in S:
        e = Espacio("x", s.x1, s.x2, -4, 4, 0.0, 0.98, fluido="-", rho=0, n_x=61)
        tot += e.props(0.98)["V"]
    h = c.hidrostaticas(0.98)
    P(f"  volumen bajo z=0,98 sumando espacios: {tot:.3f} m3 vs casco.hidrostaticas {h['V']:.3f} m3 (dif {100*(tot/h['V']-1):+.2f} %); el rango x 0-20,9 cubierto")
    # (2) conservacion de volumen con escora: V(h, phi) por nivel; centro de gravedad del liquido sube/baja
    t = T[0]
    Vt = 0.5 * t.V_geom
    for phi in (0, 5, 10, 20):
        hh = t.nivel_para_volumen(Vt, escora=phi); pp = t.props(hh, escora=phi)
        P(f"  {t.nombre} 50 % V={Vt*1000:.0f} L, escora {phi:2d} gr: nivel en el centro {hh:.3f} m; V {pp['V']*1000:.1f} L; TCG {pp['TCG']:+.3f} m; VCG {pp['VCG']:.3f} m; I_T {pp['I_T']:.3f} m4")
    # (3) tanque rectangular de prueba (analitico)
    e = Espacio("test", 8.0, 9.0, -0.5, 0.5, 0.60, 1.60, fluido="agua", rho=1.0, n_x=21)
    P(f"  caja de prueba 1,0 x 1,0 x 1,0 m dentro del casco: V = {e.V_geom:.4f} m3 (analitico 1,0000); I_T al 50 % = {e.props(1.1)['I_T']:.4f} (analitico {1*1**3/12:.4f})")
    json.dump(dict(V_suma=tot, V_casco=h["V"]), open(os.path.join(OUT, "validacion.json"), "w"))
    # grafico
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    for t in T[:1] + T[2:3]:
        tb = t.tabla(41); ax[0].plot([r["sonda_m"] for r in tb], [r["V_neto_m3"] * 1000 for r in tb], label=t.nombre)
    ax[0].set_xlabel("sonda desde el fondo del tanque [m]"); ax[0].set_ylabel("volumen neto [L]"); ax[0].legend(); ax[0].grid(alpha=.3); ax[0].set_title("Volumen vs sonda (COMB_ES, AGUA_DULCE)")
    tb = T[0].tabla(41)
    ax[1].plot([r["pct_llenado"] for r in tb], [r["LCG_m"] for r in tb], label="LCG [m]"); ax[1].plot([r["pct_llenado"] for r in tb], [r["TCG_m"] for r in tb], label="TCG [m]")
    ax[1].plot([r["pct_llenado"] for r in tb], [r["VCG_m"] for r in tb], label="VCG [m]"); ax[1].set_xlabel("llenado [% V geom]"); ax[1].legend(); ax[1].grid(alpha=.3); ax[1].set_title("Centros del liquido - COMB_ES")
    ax[2].plot([r["pct_llenado"] for r in tb], [r["momento_sl_t_m"] for r in tb], "r"); ax[2].set_xlabel("llenado [% V geom]"); ax[2].set_ylabel(r"$\rho I_T$ [t m]"); ax[2].grid(alpha=.3); ax[2].set_title("Momento de superficie libre (por tanque)")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "tanques_curvas.png"), dpi=130)
    # planta y perfil de los tanques
    fig, ax = plt.subplots(2, 1, figsize=(14, 7.5))
    for s in S:
        ax[0].add_patch(plt.Rectangle((s.x1, -3.2), s.x2 - s.x1, 6.4, fill=False, ec="gray", lw=.6)); ax[0].text(0.5 * (s.x1 + s.x2), 3.0, s.nombre.replace("_", "\n"), ha="center", va="top", fontsize=6)
        ax[1].add_patch(plt.Rectangle((s.x1, 0), s.x2 - s.x1, 3.4, fill=False, ec="gray", lw=.6))
    for t in T:
        ax[0].add_patch(plt.Rectangle((t.x1, t.y1), t.x2 - t.x1, t.y2 - t.y1, color="#4c78a8" if "COMB" in t.nombre else "#f58518", alpha=.5)); ax[0].text(0.5 * (t.x1 + t.x2), 0.5 * (t.y1 + t.y2), t.nombre.replace("_", "\n"), ha="center", va="center", fontsize=5)
        ax[1].add_patch(plt.Rectangle((t.x1, t.z1), t.x2 - t.x1, t.zmax - t.z1, color="#4c78a8" if "COMB" in t.nombre else "#f58518", alpha=.5))
    xx = np.linspace(0, 20.9, 200)
    ax[0].plot(xx, c.hd(xx), "k", lw=.8); ax[0].plot(xx, -c.hd(xx), "k", lw=.8); ax[0].plot(xx, c.hc(xx), "k--", lw=.6); ax[0].plot(xx, -c.hc(xx), "k--", lw=.6)
    ax[1].plot(xx, c.zk(xx), "k", lw=.8); ax[1].plot(xx, c.zd(xx), "k", lw=.8); ax[1].axhline(0.98, color="c", lw=.6)
    ax[0].set_xlim(-0.5, 21.5); ax[0].set_ylim(-3.4, 3.4); ax[0].set_aspect("equal"); ax[0].set_title("Planta (propuesta A4, a conciliar con A3)"); ax[1].set_xlim(-0.5, 21.5); ax[1].set_ylim(-0.1, 3.6); ax[1].set_aspect("equal"); ax[1].set_title("Perfil")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "tanques_planta_perfil.png"), dpi=140)
    open(os.path.join(OUT, "resumen_tanques.txt"), "w").write("\n".join(L))
    return T, S

if __name__ == "__main__":
    main()
