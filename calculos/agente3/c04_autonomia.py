"""C0.4.6 punto 4: autonomia y combustible con la curva de potencia del Agente 4 (Savitsky acotado, geometria real; modulos de A4 importados, no editados).
A3-192 (alineado con v14, A4-179): Delta/LCG/KG = plena carga C1 modo SUMA (con vidrio 12+12) leidos de calculos/agente4/cierre_v14/salida/condiciones_v14.json (V14C); cadena de potencia = la de C0 (eta_o 0,58): SOLO ORDEN DE MAGNITUD y curvas relativas; el valor de diseno a 21 kn es el de A4-176 (11,77 L/MN; 367/306 MN). Antes A3-118 (v13, A4-94); combustible util = suma de COMB_ES+COMB_BR de tanques_c04_A3.csv (4 315 L; tanque x 2,5-5,15 m).
L/MN(V) = P_B,serv(V) * sfoc(V) / rho_gasoil / V.  P_B,serv incluye margen de servicio 15 % (mar) sobre P_B de calma.
sfoc(V): 0,215 kg/kWh a 21 kn (A4-04) con penalidad por carga parcial [EST, sin curva de fabricante en fuentes/]: +5 % por debajo del 60 % de MCR.
Reproducir: cd calculos/agente3 && python3 c04_autonomia.py"""
import os, sys, csv, re
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(HERE, "..", "agente4")
sys.path.insert(0, A4)
from params import OPCION_B_21M      # noqa: E402
import potencia                       # noqa: E402
OUT = os.path.join(HERE, "salida_c04")
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
RHO_GO, MCR = 0.85, 1102.0   # A3-88: 2 x 551 kW (cierre v10)
LUTIL = sum(float(r["V_util_L"]) for r in csv.DictReader(open(os.path.join(OUT, "tanques_c04_A3.csv"))) if r["tanque"].startswith("COMB"))
import json
_c1 = json.load(open(os.path.join(A4, "cierre_v14", "salida", "condiciones_v14.json"), encoding="utf-8"))["V14C"]["C1"]      # A3-192 (v14): plena carga C1 de A4-179 (motor real, tunel, helices, corrimientos)
W, LCG, KG = _c1["W"], _c1["LCG"], _c1["KG"]
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9, eta_G=0.97)
P(f"Base (v14 plena carga C1 SUMA, casillaje 1,4 t, casco 12,5 t, con vidrio 12+12): Delta {W} t, LCG {LCG} m, KG {KG} m, b 5,15 m, beta 19,1, eps 9,9 (eje 8,5 + rocker 1,4), eta_o 0,58, margen de servicio 15 %, sfoc 0,215 kg/kWh (21 kn); util {LUTIL:.0f} L")
P(f"{'V kn':>5s} {'Cv':>5s} {'tau':>5s} {'R kN':>6s} {'PE kW':>6s} {'PB serv':>7s} {'%MCR':>5s} {'sfoc':>6s} {'L/h':>6s} {'L/MN':>6s} {'aut. total MN':>13s} {'aut. c/res.20 %':>15s} {'t 350 MN h':>10s} {'comb. 350 MN L':>14s} {'reserva 350 MN %':>16s}")
rows = []
for V in (21.0, 19.0, 17.0, 16.0, 15.5, 15.0, 14.0):
    d = replace(d0, V_kn=V); s = potencia.savitsky_acotado(d, W, LCG, KG); pf = potencia.potencia_freno(d, s["PE_kW"])
    pb = pf["PB_servicio_kW"]; frac = pb / MCR; sfoc = 0.215 * (1.05 if frac < 0.60 else 1.0)
    lh = pb * sfoc / RHO_GO; lmn = lh / V; aut = LUTIL / lmn; comb350 = 350 * lmn
    rows.append(dict(V=V, Cv=s["Cv"], tau=s["tau"], R=s["R_tot_kN"], PE=s["PE_kW"], PB=pb, frac=frac, sfoc=sfoc, Lh=lh, LMN=lmn, aut=aut, aut_res=aut / 1.2, t350=350 / V, c350=comb350, res350=100 * (LUTIL - comb350) / comb350))
    r = rows[-1]
    P(f"{V:5.1f} {r['Cv']:5.2f} {r['tau']:5.2f} {r['R']:6.1f} {r['PE']:6.0f} {pb:7.0f} {100*frac:5.0f} {sfoc:6.3f} {lh:6.0f} {lmn:6.2f} {aut:13.0f} {r['aut_res']:15.0f} {r['t350']:10.1f} {comb350:14.0f} {r['res350']:16.0f}")
with open(os.path.join(OUT, "autonomia_c04.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow({k: round(float(v), 3) for k, v in r.items()}) for r in rows]
P("Notas: (1) la resistencia de Savitsky acotado (Lk = Lw) es casi plana con V (R/Delta 0,12 a 21 kn, 0,11 a 15,5 kn): sobre el 'joroba' (Fn ~0,6, 12-15 kn) un semiplaneante real puede tener mas resistencia que la calculada; Cv < 1,2 por debajo de ~16 kn queda en el borde de validez del metodo (Cv_min 1,0).")
P(f"(2) especificacion del armador: 300 MN a 21 kn con 20 % de reserva ({LUTIL:.0f} L utiles) = {LUTIL/rows[0]['LMN']:.0f} MN de autonomia total a 21 kn; BB-Recalada ~350 MN: a 21 kn consume el {100*350*rows[0]['LMN']/LUTIL:.0f} % del util (reserva real {rows[0]['res350']:.0f} %).")
P("(3) a 15-16 kn la autonomia total sube a ~382-398 MN (+6 a +10 %), o ~319-332 MN manteniendo el 20 % de reserva: el traslado de ~350 MN en un solo tramo queda con una reserva de solo 9-14 % (22-23 h de navegacion); no hay ganancia fuerte por bajar la velocidad porque el casco semiplaneante tiene R/Delta casi constante y la sfoc empeora a carga parcial. Se necesita escala de reabastecimiento (Quequen / Mar del Plata) para conservar el 20 % de reserva.")
open(os.path.join(OUT, "autonomia_c04.txt"), "w").write("\n".join(L) + "\n")
