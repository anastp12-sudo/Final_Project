"""Graficos C1: GZ por condicion, KN cruzadas, KG critico. Salida: salida/*.png"""
import os, csv, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "salida")
G = list(csv.DictReader(open(os.path.join(OUT, "gz_curvas.csv"))))
def curv(c, v="A", col="GZ"): 
    r = [x for x in G if x["cond"] == c and x["var"] == v]; return np.array([float(x["phi"]) for x in r]), np.array([float(x[col]) for x in r])
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
for c, st in (("C1", "-"), ("C2", "--"), ("C5", "-"), ("C7", ":"), ("C8", "--"), ("E3-C5", "-.")):
    p, g = curv(c); ax[0].plot(p, g, st, label=c)
p, g = curv("C5", "B"); ax[0].plot(p, g, "k:", lw=1, label="C5 con casilla (B)")
ax[0].axhline(0.20, color="r", lw=0.8); ax[0].axvline(30, color="gray", lw=0.5); ax[0].axvline(40, color="gray", lw=0.5); ax[0].set_xlabel("escora [gr]"); ax[0].set_ylabel("GZ [m]"); ax[0].set_title("GZ (KG virtual con SL; trim libre)"); ax[0].legend(); ax[0].grid(alpha=.3); ax[0].set_xlim(0, 90)
K = list(csv.DictReader(open(os.path.join(OUT, "kn_cruzadas.csv"))))
for D in sorted(set(float(r["Delta_t"]) for r in K)):
    r = [x for x in K if float(x["Delta_t"]) == D]; ax[1].plot([float(x["phi"]) for x in r], [float(x["KN"]) for x in r], label=f"{D:.0f} t")
ax[1].set_xlabel("escora [gr]"); ax[1].set_ylabel("KN [m]"); ax[1].set_title("Curvas cruzadas KN (trim libre, LCG = LCB adrizado)"); ax[1].legend(ncol=2, fontsize=7); ax[1].grid(alpha=.3); ax[1].set_xlim(0, 90)
plt.tight_layout(); plt.savefig(os.path.join(OUT, "gz_kn.png"), dpi=130); plt.close()
Kg = list(csv.DictReader(open(os.path.join(OUT, "kg_critico.csv")))); D = [float(r["Delta_t"]) for r in Kg]
plt.figure(figsize=(7, 4.5))
for k in ("K1", "K2", "K3", "K4", "K5", "K6", "K7"): plt.plot(D, [float(r[f"KGv_max_{k}"]) if r[f"KGv_max_{k}"] else np.nan for r in Kg], label=k)
plt.plot(D, [float(r["KGv_max"]) for r in Kg], "k", lw=2.5, label="KG max (rige)")
_rs = {r["id"]: r for r in csv.DictReader(open(os.path.join(OUT, "..", "..", "c1_salida", "c1_condiciones_resumen.csv")))}
for c, d_, kg in [(k, float(_rs[k]["W"]), float(_rs[k]["KG"]) + float(_rs[k]["FS_tm"])/float(_rs[k]["W"])) for k in ("L0", "C7", "C5", "C4", "C3", "C2", "C1")]: plt.plot(d_, kg, "ro", ms=4); plt.annotate(c, (d_, kg), fontsize=7, xytext=(2, 4), textcoords="offset points")
plt.xlabel("desplazamiento [t]"); plt.ylabel("KG virtual maximo [m]"); plt.title("KG critico por criterio (HSC/IS + K7 phi1 = 15 gr)"); plt.legend(fontsize=7, ncol=2); plt.grid(alpha=.3); plt.ylim(1.5, 4.5)
plt.tight_layout(); plt.savefig(os.path.join(OUT, "kg_critico.png"), dpi=130)
