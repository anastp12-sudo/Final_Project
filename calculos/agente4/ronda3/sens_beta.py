"""A4-68: sensibilidad a beta +-2 gr (Savitsky acotado, v9 plena carga W 36,597 t, LCG 8,253 m, KG 1,837 m; eta_o 0,58; margen 15 %).
Reproducir: cd calculos/agente4/ronda3 && python3 -I sens_beta.py"""
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..")); sys.path.insert(0,os.path.join(H,"..","..","agente3"))
from dataclasses import replace
import potencia
from params import OPCION_B_21M
d0=replace(OPCION_B_21M,T=1.55,eta_o=0.58,margen_servicio=0.15,margen_rosca=0.15,b=5.15,beta=19.14,eps_eje=9.25,eta_G=0.97)
W,LCG,KG=36.597,8.253,1.837
base=None
for db in (-2,0,2):
    d=replace(d0,beta=19.14+db); s=potencia.savitsky_acotado(d,W,LCG,KG); pf=potencia.potencia_freno(d,s["PE_kW"])
    if db==0: base=pf["MCR_adoptada_kW"]
    print(f"beta {d.beta:5.2f}: R {s['R_tot_kN']:.2f} kN tau {s['tau']:.2f} Lk/Lw {s['Lk_Lw']:.2f} PE {s['PE_kW']:.0f} MCR req {pf['MCR_adoptada_kW']:.0f} kW")
