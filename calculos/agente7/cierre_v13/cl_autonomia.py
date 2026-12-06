import numpy as np, sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cl_potencia import sav_acot
W,lcg,vcg=32.906,8.193,1.787; etaS=0.98*0.97
for V in (15.5,21.0):
    s=sav_acot(W,lcg,vcg,V,eps_d=9.25); PB=s['PE']/0.58/etaS; PBs=PB*1.15
    sf=0.215*(1.05 if V<20 else 1.0); q=PBs*sf/0.85/V
    print(f'V {V}: tau {s["tau"]:.2f} Rt {s["Rt"]:.1f} PE {s["PE"]:.0f} PBs {PBs:.0f} sfoc {sf:.4f} {q:.2f} L/MN aut {4315/q:.0f} MN / {4315/q/1.2:.0f} con 20 %')
print('BB-Recalada 350 MN a 10,456 L/MN: %.0f L = %.1f %% del util'%(350*10.456,100*350*10.456/4315))
print('combustible 98 %%: geom 4609.8 L -> neto %.0f L; masa %.3f t'%(4609.8*.98*.97,4609.8*.98*.97*.85/1000))
