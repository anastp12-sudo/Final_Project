"""Control (pedido de Ana): los calculos del Agente 4 NO deben usar datos de combustible/autonomia del Excel de Ana
(contexto/material_ana). Busca en calculos/agente4 referencias a esas columnas y a la ruta del Excel/CSV."""
import os, re
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
pat_comb = re.compile(r"Combustible_lts|Autonomia_MN|Autonom", re.I)
pat_ruta = re.compile(r"material_ana|Datos_Proyecto_Final", re.I)
for dp, _, fs in os.walk(R):
    if "__pycache__" in dp: continue
    for f in fs:
        if f.endswith(".py") and f != "verifica_sin_excel.py":
            txt = open(os.path.join(dp, f), encoding="utf-8").read()
            a, b = bool(pat_comb.search(txt)), bool(pat_ruta.search(txt))
            if a or b: print(f"{os.path.relpath(os.path.join(dp, f), R)}: referencia a columnas de combustible/autonomia: {a}; referencia al Excel/CSV de Ana: {b}")
print("Fin. Si solo aparece muestra.py con combustible=False, el combustible no depende del Excel (muestra.py usa LOA, BOA, Calado, Desplazamiento, LSW, KW_instalada, V_servicio, Material).")
