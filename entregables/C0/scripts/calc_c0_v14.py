#!/usr/bin/env python3
"""Cálculos de apoyo del informe C0 (v14): reproduce con los módulos de A3/A4 (solo lectura) las cifras de las ecuaciones
del informe a Δ/LCG/KG de plena carga v14 y el contraste NTUA a esa Δ. Salida: texto en stdout (se copia al informe)."""
import sys, os, json, math
sys.dont_write_bytecode = True
from dataclasses import replace
R = '/home/claude/Final_Project/calculos'
for p in (R + '/agente3', R + '/agente4', R + '/agente4/ntua_bwb', R + '/agente4/tanques'):
    sys.path.insert(0, p)
import numpy as np
from params import OPCION_B_21M, G
import potencia, ntua
import casco as C
c = C.Casco()
W, LCG, KG = 34.4043, 8.1756, 1.7681
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.25, eta_G=0.97)
s = potencia.savitsky_acotado(d0, W, LCG, KG)
for k, v in s.items():
    print(k, v)
pf = potencia.potencia_freno(d0, s['PE_kW'])
print(pf)
V = 21 * 0.514444
Cv = V / math.sqrt(9.80665 * 5.15)
tau, lam, beta = s['tau'], s['lam'], 19.14
CL0 = tau ** 1.1 * (0.012 * lam ** 0.5 + 0.0055 * lam ** 2.5 / Cv ** 2)
CLb = CL0 - 0.0065 * beta * CL0 ** 0.6
print('Cv', Cv, 'CL0', CL0, 'CLb', CLb, 'N', CLb * 0.5 * 1025 * V ** 2 * 5.15 ** 2 / 1000)
print('Lk', lam * 5.15 + 5.15 * math.tan(math.radians(beta)) / (2 * math.pi * math.tan(math.radians(tau))))
# NTUA a Δ v14: WS estática (casco sin el vacío del túnel) a T 0,9738 y asiento 9,9 cm/19,5 m
th = math.degrees(math.atan(0.0991 / 19.5))
WS = c.sup_mojada(0.9738, th)
print('WS', WS, 'asiento gr', th)
kw = dict(R_aire_kN=s['R_aire_kN'])
n = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, **kw)
n_a = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_LB=False, **kw)
n_b = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_LB=False, extrap_cdl=False, **kw)
n_c = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_cdl=False, **kw)
for lab, r in (('central', n), ('solo CDL', n_a), ('solo LB', n_c), ('sin extrap', n_b)):
    print(lab, {k: round(float(v), 4) for k, v in r.items() if isinstance(v, (int, float, np.floating))}, 'dif', 100 * (r['R_tot_kN'] / s['R_tot_kN'] - 1))
import resist2
lam_m = s['lam'] * d0.b
ms = resist2.mercier_savitsky(d0, W, 21.0, WS, lam_m)
R_ms = ms['R_casco_kN'] * 1.12 + s['R_aire_kN']
print('MS', ms['R_casco_kN'], R_ms, 100 * (R_ms / s['R_tot_kN'] - 1), 'PE', R_ms * V)
# consumo: cascada del cierre v13 (η_o 0,58, solo contraste; el consumo v14 es el de la cadena de C2, A4-176)
RHO = 0.85
lmn = lambda kW, sf, Vk=21.0: kW * sf / RHO / Vk
PB0 = pf['PB_calma_kW']; PBs = pf['PB_servicio_kW']
print('cascada: serv', PBs, lmn(PBs, .215), PBs * .215 / RHO, '| calma', PB0, lmn(PB0, .215), PB0 * .215 / RHO)
e62 = 0.62 / 0.58
PB62 = PB0 / e62
print('eta .62', PB62, lmn(PB62, .215), 'sfoc .205', lmn(PB62, .205), PB62 * .205 / RHO)
e65 = 0.65 * 0.98 * 0.97
for Dl in (28, 30, 33, W):
    s22 = potencia.savitsky_acotado(d0, Dl, 0.43 * 19.5, 1.75, V_kn=22.0)
    print('Delta', Dl, 'R22', s22['R_tot_kN'], 'PB22 .65', s22['PE_kW'] / e65, 'L/h', s22['PE_kW'] / e65 * .205 / RHO, 'L/MN', lmn(s22['PE_kW'] / e65, .205, 22.0))
# regresión de potencia
print('P_inst regr', 16.9 * (W * 21) ** 0.630)
# Admiralty
print('Admiralty', W ** (2 / 3) * 21 ** 3 / pf['PB_calma_kW'], W ** (2 / 3) * 21 ** 3 / pf['PB_servicio_kW'])
