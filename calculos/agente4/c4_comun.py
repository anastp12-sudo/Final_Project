# -*- coding: utf-8 -*-
"""C4 (A4) - datos comunes. Fuente de cada valor en el comentario. Unidades SI. Ejes: x desde el espejo (+proa), y + estribor, z desde la linea base.
Reproducir cualquier c4_*.py:  cd calculos/agente4 && python3 c4_xxx.py   (salida: c4_salida/)"""
import os, sys, math, io
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'agente3'))
sys.path.insert(0, os.path.join(_HERE, 'tanques'))
import casco as C            # modelo de casco de A3 (casco_params.json v14)
import tanques as TQ         # Espacio (caja intersectada con el casco)
SAL = os.path.join(_HERE, 'c4_salida'); os.makedirs(SAL, exist_ok=True)
g = 9.81
# --- valores canonicos C0/C1 v14 (valores_finales_C0.md, registro_cambios_v14.md) ---
LOA, Lw, B, D = 21.00, 19.50, 6.00, 2.45        # m
L_reglas = 19.58                                  # m, 0,96 x L85 (A3-16)
Delta_pc = 34.404                                 # t, plena carga v14 (C1)
Delta_rosca_sin_margen = 24.88                    # t (v14), rosca sin margen
Delta_rosca_con_margen = 28.61                    # t (v14), con margen 15 %
margen_t = 3.73                                   # t (15 %)
LCG, KG = 8.176, 1.768                            # m (plena carga v14)
TPC, MTC = 0.764, 0.882                           # t/cm ; t m/cm (valores_finales_C0 seccion 3)
LCF = 7.846                                       # m
x_margen, z_margen = 8.78, 1.75                   # centro del margen de diseno (arreglo_general.json)
class Out:
    def __init__(self, nombre): self.f = open(os.path.join(SAL, nombre), 'w', encoding='utf-8'); self.n = nombre
    def __call__(self, *a):
        s = ' '.join(str(x) for x in a); print(s); self.f.write(s + '\n')
    def close(self): self.f.close()
def efecto_pesos(items, Delta=Delta_pc, LCG0=LCG, KG0=KG, absorbe_en_margen=True):
    """items = [(nombre, masa_t, x, z)] con masa NETA a agregar (negativa = quitar). Si absorbe_en_margen, la suma neta sale del margen de diseno (Delta fijo; centro del margen x 8,78 z 1,75)
    y el efecto es el corrimiento de centros; si no, Delta crece. Devuelve dict con dLCG, dKG, dtrim [cm, + por proa], dDelta."""
    m = sum(i[1] for i in items); mx = sum(i[1]*i[2] for i in items); mz = sum(i[1]*i[3] for i in items)
    if absorbe_en_margen:
        mx -= m*x_margen; mz -= m*z_margen; dD = 0.0
        dLCG = mx/Delta; dKG = mz/Delta
    else:
        dD = m; dLCG = (Delta*LCG0 + mx)/(Delta+m) - LCG0; dKG = (Delta*KG0 + mz)/(Delta+m) - KG0
    # trimado: momento M = Delta*dLCG [t m] -> + por proa si LCG sube (mas a proa); asiento = M/MTC [cm] por proa
    Mom = Delta*dLCG if absorbe_en_margen else (m*(sum(i[1]*i[2] for i in items)/m - LCF) if m else 0.0)
    dtrim = (Mom/MTC) if absorbe_en_margen else (Mom/MTC)
    return dict(masa_t=m, dLCG=dLCG, dKG=dKG, dDelta=dD, dtrim_cm_proa=dtrim, T_cm=(dD/TPC))
