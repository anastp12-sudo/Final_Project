"""A7 C0-CL: escora estatica (TCG), calado en agua dulce y a asiento 0. python3 -I cl_extra.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, json
from scipy.optimize import brentq
import cl_hidro_pesos as H
D=H.D
# TCG: masas fijas con y (items nuevos A3) + tanques (TCG de tanques_c04_A3.csv, masa98)
m=0; my=0
for key in ('nuevos_items_para_A4','nuevos_items_A3_41_para_A4'):
    for i in D[key]: m+=i['masa_t']; my+=i['masa_t']*i.get('y',0)
W,x,z,_,det=H.carga(1,1)
my_t=sum(det[n]['masa']*det[n]['tcg'] for n in det)
TCG=(my+my_t)/W
GM=H.hidro(0.952)['KMt']-z
print('TCG plena carga %.4f m (A4 +0,0069) ; escora tan = TCG/GMt: %.3f gr (A4 +0,152)'%(TCG,np.degrees(np.arctan(TCG/GM))))
# calado a asiento 0, mar, 32,906 t ; agua dulce
T0=brentq(lambda T:H.hidro(T)['V']*1.025-32.906,0.8,1.1); Tf=brentq(lambda T:H.hidro(T)['V']*1.000-32.906,0.8,1.1)
print('T asiento 0 mar %.4f (A3 0,955); T agua dulce asiento 0 %.4f (A3 0,969); LCB plano T0 %.3f'%(T0,Tf,H.hidro(T0)['LCB']))
