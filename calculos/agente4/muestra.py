"""Muestra de lanchas (F01 fuentes/buques_modelo.csv + base de Ana contexto/material_ana/...hoja_Datos.csv) y regresiones de contraste.
Se usa para: (i) peso en rosca / desplazamiento vs LOA*B  (ii) potencia instalada vs Delta*V (contraste de C0.2.9).
Valores 'Desplazamiento' de Ana y 'despl_t' de F01 son desplazamientos publicados (carga de servicio, sin verificar); LSW/rosca se separa.
"""
import csv, os, numpy as np
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def _f(x):
    try: return float(x)
    except: return None

def cargar():
    filas = []
    with open(os.path.join(RAIZ, "fuentes", "buques_modelo.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["id"] in ("16", "17", "9"):   # monomotor / hielo / <14 m
                continue
            nm = _f(r["n_motores"])
            filas.append(dict(src="F01:" + r["nombre"], LOA=_f(r["LOA_m"]), B=_f(r["B_m"]), T=_f(r["T_m"]), Delta=_f(r["despl_t"]),
                              LSW=None, P=_f(r["P_total_kW"]), V=_f(r["vserv_kn"]) or _f(r["vmax_kn"]), mat=r["material"]))
    with open(os.path.join(RAIZ, "contexto", "material_ana", "Datos_Proyecto_Final_hoja_Datos.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if not r["Nombre"] or r["Nombre"].startswith("Cantidad"):
                continue
            d = _f(r["Desplazamiento"]); lsw = _f(r["LSW"])
            filas.append(dict(src="Ana:" + r["Nombre"], LOA=_f(r["LOA"]), B=_f(r["BOA"]), T=_f(r["Calado"]),
                              Delta=d / 1000 if d else None, LSW=lsw / 1000 if lsw else None,
                              P=_f(r["KW_instalada"]), V=_f(r["V_servicio"]), mat=r["Material"]))
    return filas

def ajuste_loglog(x, y):
    X = np.log(x); Y = np.log(y)
    A = np.vstack([X, np.ones_like(X)]).T
    (a, c), *_ = np.linalg.lstsq(A, Y, rcond=None)
    res = Y - A @ (a, c)
    return a, np.exp(c), float(np.std(res, ddof=2))

def regresion_desplazamiento():
    """Delta [t] = k*(LOA*B)^a  con los barcos con Delta publicado y LOA, B (o LSW por separado)."""
    F = [f for f in cargar() if f["Delta"] and f["LOA"] and f["B"] and "Rubani" not in f["src"]]  # Rubani: acero 12 pax, atipico
    x = np.array([f["LOA"] * f["B"] for f in F]); y = np.array([f["Delta"] for f in F])
    a, k, s = ajuste_loglog(x, y)
    return dict(n=len(F), a=a, k=k, sigma_ln=s, puntos=[(f["src"], f["LOA"], f["B"], f["Delta"]) for f in F])

def regresion_lsw():
    F = [f for f in cargar() if f["LSW"] and f["LOA"] and f["B"]]
    return [(f["src"], f["LOA"], f["B"], f["LSW"], f["LSW"] / (f["LOA"] * f["B"])) for f in F]

def regresion_potencia():
    """P_inst[kW] = k*(Delta*V)^a. Delta publicado (o de la regresion Delta-LOA*B si falta), V = velocidad de servicio (o max)."""
    rd = regresion_desplazamiento()
    X = []; Y = []; nom = []
    for f in cargar():
        if not (f["P"] and f["V"] and f["LOA"] and f["B"]): continue
        D = f["Delta"] or rd["k"] * (f["LOA"] * f["B"]) ** rd["a"]
        X.append(D * f["V"]); Y.append(f["P"]); nom.append((f["src"], D, f["V"], f["P"], bool(f["Delta"])))
    a, k, s = ajuste_loglog(np.array(X), np.array(Y))
    return dict(n=len(X), a=a, k=k, sigma_ln=s, puntos=nom)

if __name__ == "__main__":
    rd = regresion_desplazamiento(); print("Delta=k(LOA*B)^a", rd["n"], rd["a"], rd["k"], rd["sigma_ln"])
    for p in rd["puntos"]: print(p)
    for p in regresion_lsw(): print(p)
    rp = regresion_potencia(); print("P=k(Delta*V)^a", rp["n"], rp["a"], rp["k"], rp["sigma_ln"])
    print("P(30 t, 21 kn)=", rp["k"] * (30 * 21) ** rp["a"])
