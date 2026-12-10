import csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
sys.path.insert(0, os.path.join(H, "..", "v14")); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7v14 as V14
M = V14.M
ITEMS = os.path.join(H, os.environ.get("C4_SAL", "salida"), "items_c4_a7.csv")
def cargas(path=ITEMS):
    it = {}
    for r in csv.DictReader(open(path)):
        it.setdefault(r["cond"], []).append((float(r["masa_t"]), float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])))
    out = {}
    for c, l in it.items():
        W = sum(i[0] for i in l)
        out[c] = dict(W=W, LCG=sum(i[0]*i[1] for i in l)/W, TCG=sum(i[0]*i[2] for i in l)/W, KG=sum(i[0]*i[3] for i in l)/W, FS=sum(i[4] for i in l))
        out[c]["KGv"] = out[c]["KG"] + out[c]["FS"]/W
    return out
