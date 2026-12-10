# -*- coding: utf-8 -*-
"""C5 (A4) - datos y utilidades comunes. Sistemas auxiliares de maquinas sobre el diseno v14 + C4 v3.1 (+1 042 kg).
Unidades SI. Ejes: x desde el espejo (+proa), y + estribor, z desde la linea base.
Reproducir: cd calculos/agente4 && python3 c5_01_combustible.py (etc.). Salidas en c5_salida/.
Etiquetas: [V-local] leido en contexto/ del repo; [NV] no verificado (norma o ficha no esta en el repo); [EST] estimacion de ingenieria (+-30 %);
[REF] orden de magnitud; criterio de practica = valor de buena practica naval SIN fuente en el repo (no es requisito normativo).
Sin regresiones (R2 n/a) en todo C5."""
import os, sys, math, json
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from c4_comun import (Out as _Out4, efecto_pesos, g, LOA, Lw, B, D, L_reglas, Delta_pc, Delta_rosca_sin_margen, margen_t, LCG, KG, TPC, MTC, LCF, x_margen, z_margen, C, TQ)
SAL5 = os.path.join(_HERE, 'c5_salida'); os.makedirs(SAL5, exist_ok=True)
class Out:
    def __init__(self, nombre): self.f = open(os.path.join(SAL5, nombre), 'w', encoding='utf-8')
    def __call__(self, *a):
        s = ' '.join(str(x) for x in a); print(s); self.f.write(s + '\n')
    def close(self): self.f.close()
# ---- fluidos
RHO_GO, NU_GO = 850.0, 5.0e-6      # gasoil: 0,85 t/m3 (C0; ficha Volvo: 840 kg/m3 a 15 C); nu 5 cSt a ~20 C (practica)
RHO_SW, NU_SW = 1025.0, 1.05e-6    # agua de mar
RHO_OIL = 880.0                    # aceite SAE 15W-40 [EST]
# ---- hidraulica
def area(d): return math.pi*d*d/4.0
def vel(Q_m3s, d): return Q_m3s/area(d)
def f_darcy(Re, d, eps=0.045e-3):
    if Re < 2300: return 64.0/max(Re, 1e-9)
    return 0.25/(math.log10(eps/(3.7*d) + 5.74/Re**0.9))**2          # Swamee-Jain
def dp_linea(Q, d, L, K, rho, nu, eps=0.045e-3):
    """Perdida [Pa] por friccion + accesorios: dp = (f L/d + sumK) rho v2/2."""
    v = vel(Q, d); Re = v*d/nu; f = f_darcy(Re, d, eps)
    return (f*L/d + K)*rho*v*v/2.0, v, Re, f
def tubo_masa(dext, esp, rho=8000.0):
    """kg/m de un tubo."""
    return math.pi/4*(dext**2 - (dext-2*esp)**2)*rho
def fl(x, n=2): return f'{x:.{n}f}'.replace('.', ',')
