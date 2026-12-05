"""A4-44: eps, psi y huelgo punta-casco 3D con arreglo_general.json (A3-59, hub z 0,152; brida x 6,5). Reutiliza funciones de huelgos/eje_huelgos.py (sin editarlo).
Reproducir: cd calculos/agente4/cierre_v8 && python3 -I eje_v8.py"""
import os, sys, io, contextlib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(H, "..", "huelgos", "eje_huelgos.py"), encoding="utf-8").read()
src = src.split("def tip_hull")[0]                       # solo definiciones previas (angulos, zh, AG, HUB, BR)
src = src.replace("os.path.dirname(os.path.abspath(__file__))", repr(os.path.join(H, "..", "huelgos")), 1)
g = {"__file__": os.path.join(H, "..", "huelgos", "eje_huelgos.py")}
exec(compile(src, "eje_huelgos_head", "exec"), g)
full = open(os.path.join(H, "..", "huelgos", "eje_huelgos.py"), encoding="utf-8").read(); i = full.index("def tip_hull"); j = full.index("\n\n", i) if "\n\n" in full[i:i+3000] else i + 3000
exec(compile(full[i:full.index("\nP(", i)], "tip", "exec"), g)
hub, br = g["HUB"], g["BR"]; el3, elxz, pl, psi, L3 = g["angulos"](hub, br)
print(f"hub {hub}, brida {br}: eps(3D) {el3:.2f} gr, eps(x-z) {elxz:.2f} gr, planta {pl:.2f} gr, psi {psi:.2f} gr, L {L3:.2f} m")
r = g["tip_hull"](hub, br); print("punta-casco:", r)
