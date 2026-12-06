"""C2.5/C2.6 (A4-129) Tabla 'propuesta' de que cambia en C0 v13 con la seleccion C2 (NO aplicada). Usa pesos de F49/F50 y la MCR/eta_o de c2_regimen.
Reproducir: python3 -I c2_impacto_c0.py -> c2_salida/c2_impacto_c0.txt"""
import os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c2_salida"); L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
D1, LCG1, KG1, XM, ZM, w0 = 32.908, 8.193, 1.787, 7.75, 1.299, 2.958
opts = {"D16MH KC 1624 + ZF 350": 2*(1624+350)/1e3, "D16MH HE 1750 + ZF 350": 2*(1750+350)/1e3, "Cat C18 1950 + ZF 350": 2*(1950+350)/1e3, "MAN D2676 1215 + ZF 350 [rating NV]": 2*(1215+350)/1e3}
P("pesos (secos [NV]) y efecto sin absorber en el margen de 15 % (A4-123); dR = 0,95-1,0 x d(Delta)/Delta [EST: R ~ Delta^~1 a 21 kn, A4-123: +3,0 % Delta -> +3,1 % R]")
for k, w in opts.items():
    dW = w - w0; D2 = D1 + dW; LCG2 = (D1*LCG1 + dW*XM)/D2; KG2 = (D1*KG1 + dW*ZM)/D2
    P(f"{k:38s}: grupo {w:5.2f} t ({dW:+.2f} t = {100*dW/w0:+.0f} %), Delta {D2:.2f} t ({100*dW/D1:+.1f} %), dLCG {LCG2-LCG1:+.3f} m, dKG {KG2-KG1:+.3f} m, R x{1+1.03*dW/D1:.3f}; absorbe del margen 3,54 t: {100*dW/3.54:.0f} %")
P("\nMCR requerida (c2_regimen.txt, D16 MH i 2,467, caso M, eta_M 0,951): prueba P_B/0,90 = 391 kW/motor ; servicio severo P_B/0,95 = 453 kW/motor -> 906 kW total (banda N-H, eta_M 0,94-0,97: 840-952 kW). C0 v13: 965 kW (eta_o 0,58; P = 1,00). Con R x1,034 (motor +1,2 t): servicio P_B ~ +3,6 % -> ~ 940 kW total.")
P("Instalada 2 x 551 = 1 102 kW: reserva 17-31 % sobre la MCR requerida (banda N-H); aun con R +20 % (incertidumbre de Savitsky extrapolado) el servicio severo usa 95 % MCR; R +30 % supera (104 %).")
P("eta_o de servicio B5-95 (con psi 13,8 gr): 0,659-0,662 (banda 0,64-0,67) vs 0,58 de C0 (+14 %); eta_H eta_R: caso M 0,974 x 0,95 = 0,925 (C0: 1,00).")
open(os.path.join(OUT, "c2_impacto_c0.txt"), "w").write("\n".join(L))
