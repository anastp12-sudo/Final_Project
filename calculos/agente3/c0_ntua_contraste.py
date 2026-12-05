"""Contraste del casco actual con la serie NTUA double-chine (Grigoropoulos & Loukakis).  Agente 3.  SI.
Datos: Tabla 1 de contexto/texto/NTUA_2_Seakeeping.txt (modelos 'small' y 'big'; celda = LWL, WS, BWL, masa kg, LCG [m desde
seccion media, + a proa], T).  CB = masa/(rho*LWL*BWL*T) con rho = 1000 kg/m3 (agua dulce, supuesto: el paper no lo dice).
Se omiten celdas con BWL ilegible. Nada de resistencia (eso es del Agente 4)."""
import numpy as np
rho = 1000.0
# (L/B, CDL, LWL, WS, BWL, masa_kg, LCG, T, LOA_modelo)
S = [
 (4.00,3.00,2.109,0.808,0.488,28.174,-0.305,0.080,2.292),(4.00,3.62,2.110,0.857,0.492,33.993,-0.307,0.087,2.292),(4.00,4.23,2.123,0.903,0.494,40.462,-0.305,0.096,2.292),
 (4.75,2.23,2.103,0.689,0.410,20.741,-0.307,0.068,2.292),(4.75,3.00,2.124,0.763,0.416,28.745,-0.301,0.081,2.292),(4.75,3.62,2.137,0.812,0.420,35.357,-0.300,0.086,2.292),(4.75,4.23,2.150,0.859,0.422,42.039,-0.294,0.100,2.292),
 (5.50,2.23,2.123,0.660,0.358,21.506,-0.294,0.070,2.292),(5.50,3.00,2.145,0.728,0.362,29.615,-0.297,0.083,2.292),(5.50,3.62,2.160,0.782,0.366,36.513,-0.288,0.095,2.292),(5.50,4.23,2.175,0.834,0.368,43.530,-0.280,0.106,2.292),
 (4.00,3.00,3.514,2.244,0.813,130.436,-0.509,0.134,3.820),(5.50,1.61,3.497,1.635,0.590,69.103,-0.511,0.097,3.820),(5.50,1.00,3.430,1.365,0.561,41.443,-0.480,0.077,3.820),
]
print("L/B  CDL  LWL/BWL BWL/T   CB   S/sqrt(V*L)  LCG/LWL(s.med.) LCB desde espejo (a: med=LWL/2 ; b: med=LOA/2)")
rows=[]
for lb,cdl,L,WS,B,m,lcg,T,loa in S:
    V=m/rho; cb=V/(L*B*T); cdl_c=V/(0.1*L)**3
    a=0.5+lcg/L; b=(loa/2+lcg)/L
    rows.append((lb,cdl,L/B,B/T,cb,a,b))
    print(f"{lb:4.2f} {cdl:4.2f}({cdl_c:4.2f}) {L/B:5.2f}  {B/T:5.2f}  {cb:5.3f}  {WS/np.sqrt(V*L):5.2f}   {100*lcg/L:6.1f} %      {a:5.3f} / {b:5.3f}")
r=np.array(rows)
print("\nRangos serie (solo modelos con CDL 3.00-4.23, i.e. comparables con el nuestro):")
m=r[(r[:,1]>=3.0)]
for i,n in ((2,'LWL/BWL'),(3,'BWL/T'),(4,'CB'),(5,'LCB/Lw (a)'),(6,'LCB/Lw (b)')): print(f"  {n:12s} {m[:,i].min():.3f} - {m[:,i].max():.3f}")
# casco actual (salida_c03/resumen_c03.txt)
Vol,Lw,bwl,T,LOA,Bch,Btr=34.0331,19.5,5.2891,0.98,21.0,5.45,6.0
print("\nCasco actual: CDL = V/(0.1 Lw)^3 = %.2f ; Lw/bwl %.2f ; LOA/B(trancanil 6,00) %.2f ; LOA/b(pantoque 5,45) %.2f ; LOA/Lw %.3f (serie 2.292/2.145 = %.3f)"
      %(Vol/(0.1*Lw)**3,Lw/bwl,LOA/Btr,LOA/Bch,LOA/Lw,2.292/2.145))
print("  Fn_L = %.2f (serie: pre-planeo 0.50-0.90)"%(21*0.514444/np.sqrt(9.80665*Lw)))
# trimado estatico por LCB != LCG
print("\nTrim estatico: 11,9 cm sobre Lw=19,5 m -> %.2f gr (NTUA: variaciones ~0,5 gr no afectan significativamente R; trim por proa 0,8 gr reduce R, trim por popa 0,5 gr la aumenta)"%np.degrees(np.arctan(0.119/19.5)))
# desplazamiento de LCG necesario para anular el trimado (MTC 0.9512 t m/cm)
MTC=0.9512; dx=11.9*MTC/34.88
print("Mover LCG a proa %.2f m (= %.1f %% Lw) anula el trimado; con Delta 34,88 t: momento %.1f t.m (p.ej. 4,1 t de combustible 2,8 m a proa)"%(dx,100*dx/Lw,11.9*MTC))
# resistencia: lectura de Fig. 6 (NTUA_2) a Fn=0.78, CDL=3.00 (lectura grafica, +-0.003)
print("\nFig.6 (CDL 3.00, Fn 0.78): R/D doble pantoque sin spray rails ~0.108; pantoque simple (Series 62, Deep-V) con rails ~0.113-0.118 -> ventaja ~4-8 %")
print("  Nuestro Savitsky acotado: R/D = 41.9/(35.23*9.807) = %.3f"%(41.9/(35.23*9.80665)))
