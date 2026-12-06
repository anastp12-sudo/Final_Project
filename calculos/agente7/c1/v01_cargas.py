"""C1-V01: re-suma independiente de pesos y centros por condicion (items de A4: c1_condiciones_items.csv, solo como dato de entrada).
Salida: salida/cargas_a7.json y salida/cargas_a7.txt. Compara con c1_condiciones_resumen.csv (A4) y con C0 v13 (verificado en C0-CL01..03)."""
import csv, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
ITEMS = os.path.join(R, "agente4", "c1_salida", "c1_condiciones_items.csv")
RESUMEN = os.path.join(R, "agente4", "c1_salida", "c1_condiciones_resumen.csv")
def cargas():
    it = {}
    for r in csv.DictReader(open(ITEMS)):
        it.setdefault(r["cond"], []).append((float(r["masa_t"]), float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])))
    out = {}
    for c, l in it.items():
        W = sum(i[0] for i in l); out[c] = dict(W=W, LCG=sum(i[0]*i[1] for i in l)/W, TCG=sum(i[0]*i[2] for i in l)/W,
                                                 KG=sum(i[0]*i[3] for i in l)/W, FS=sum(i[4] for i in l))
        out[c]["KGv"] = out[c]["KG"] + out[c]["FS"]/W
    return out
if __name__ == "__main__":
    A = cargas(); L = []
    res = {r["id"]: r for r in csv.DictReader(open(RESUMEN))}
    L.append(f"{'cond':8s} {'W A7':>8s} {'W A4':>8s} {'LCG A7':>8s} {'LCG A4':>8s} {'TCG A7':>8s} {'TCG A4':>8s} {'KG A7':>7s} {'KG A4':>7s} {'FS A7':>7s} {'FS A4':>7s} {'KGv A7':>7s} {'KGv A4':>7s}")
    for c, v in A.items():
        r = res[c]; kgv4 = float(r["KG"]) + float(r["dGM_FS"])
        L.append(f"{c:8s} {v['W']:8.3f} {float(r['W']):8.3f} {v['LCG']:8.3f} {float(r['LCG']):8.3f} {v['TCG']:+8.4f} {float(r['TCG']):+8.4f} {v['KG']:7.3f} {float(r['KG']):7.3f} {v['FS']:7.4f} {float(r['FS_tm']):7.4f} {v['KGv']:7.3f} {kgv4:7.3f}")
    json.dump(A, open(os.path.join(H, "salida", "cargas_a7.json"), "w"), indent=1)
    open(os.path.join(H, "salida", "cargas_a7.txt"), "w").write("\n".join(L)); print("\n".join(L))
