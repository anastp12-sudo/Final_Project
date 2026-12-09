# -*- coding: utf-8 -*-
"""C4.5 (A4, C4.1.5/C4.3.7/C4.4.4): efecto conjunto de los pesos de C4 sobre rosca, KG, LCG, asiento y GMc de C1. Lee c4_salida/*.json (correr antes c4_fondeo, c4_salvamento, c4_incendio)."""
import json
from c4_comun import *
o = Out('c4_pesos.txt')
F = json.load(open(os.path.join(SAL, 'c4_fondeo.json'))); S = json.load(open(os.path.join(SAL, 'c4_salvamento.json'))); I = json.load(open(os.path.join(SAL, 'c4_incendio.json')))
C0 = [('C0 ancla+molinete', -0.15, 19.3, 2.8), ('C0 cadena', -0.15, 18.4, 2.0), ('C0 estachas+def.portatiles (parte estachas)', -0.05, 16.1, 1.4), ('C0 seguridad removible', -0.275, 16.0, 3.011)]
o('== C4: efecto conjunto de pesos (propuesta; margen de 3,73 t absorbe) ==')
GMc0, trim0 = 2.89, 9.9
rows = [('C4.1 fondeo/amarre (B1)', F['items'] + C0[:3]), ('C4.4 salvamento', S['items'] + C0[3:]), ('C4.3 incendio (incremento)', I['items'])]
tot = []
for nm, its in rows:
    r = efecto_pesos(its); tot += its
    o(f'  {nm:32s} neto {r["masa_t"]*1000:+6.0f} kg  dLCG {r["dLCG"]*100:+5.1f} cm  dKG {r["dKG"]*100:+5.2f} cm  asiento {r["dtrim_cm_proa"]:+5.1f} cm (+ proa)')
r = efecto_pesos(tot)
o(f'  TOTAL C4                              neto {r["masa_t"]*1000:+6.0f} kg  dLCG {r["dLCG"]*100:+5.1f} cm  dKG {r["dKG"]*100:+5.2f} cm  asiento {r["dtrim_cm_proa"]:+5.1f} cm por proa')
o(f'  Uso del margen de 3,73 t: {r["masa_t"]/margen_t*100:.0f} % (queda {margen_t-r["masa_t"]:.2f} t = {(margen_t-r["masa_t"])/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen 24,88 t; el criterio interno es 15 %)')
o(f'  LCG {LCG:.3f} -> {LCG+r["dLCG"]:.3f} m ; KG {KG:.3f} -> {KG+r["dKG"]:.3f} m ; GMc {GMc0:.2f} -> {GMc0-r["dKG"]:.2f} m (regla >= 2,30) ; asiento plena carga {trim0:.1f} cm por popa -> {trim0-r["dtrim_cm_proa"]:.1f} cm por popa (limite 0,5 grados = 17 cm)')
r2 = efecto_pesos(tot, absorbe_en_margen=False)
o(f'  Si el margen NO absorbe (Delta crece): dDelta {r2["dDelta"]*1000:+.0f} kg -> Delta {Delta_pc+r2["dDelta"]:.3f} t, dT {r2["T_cm"]:+.2f} cm, dLCG {r2["dLCG"]*100:+.1f} cm, dKG {r2["dKG"]*100:+.2f} cm -> GMc {GMc0-r2["dKG"]:.2f} m')
o('  Conclusion: C0/C1 NO cambian por el criterio de margen (efecto < 1 % de Delta, KG +1 a +2 cm, asiento < 1 cm); se propone anotarlo en C0/C1 como "pesos C4 dentro del margen" y NO regenerar C1. A3 ratifica (afecta pesos/centros).')
o.close()
