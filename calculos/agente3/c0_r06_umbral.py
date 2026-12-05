"""R-05/R-06: umbral de puertas de cabina (Ord. 4.5: >= 450 mm, Marítima/Rio de la Plata exterior; -50 mm en puerta de crujia popel)
y areas de embarco.  Agente 3.  Lee salida_c04/arreglo_general.json (no lo modifica)."""
import json, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(os.path.join(H, 'salida_c04', 'arreglo_general.json')))
perf = d['cubierta']['perfil']; xs = [p['x'] for p in perf]; zc = [p['z_cub'] for p in perf]
zd = lambda x: float(np.interp(x, xs, zc))
print('areas de embarco (arreglo_general.json): popa x=%.1f-%.1f %.1f m2 (%.1f m de largo) ; proa x=%.1f-%.1f %.1f m2 (%.1f m)' % (
  d['cubierta']['areas_embarco']['popa']['x0'], d['cubierta']['areas_embarco']['popa']['x1'], d['cubierta']['areas_embarco']['popa']['area_m2'], d['cubierta']['areas_embarco']['popa']['x1'],
  d['cubierta']['areas_embarco']['proa']['x0'], d['cubierta']['areas_embarco']['proa']['x1'], d['cubierta']['areas_embarco']['proa']['area_m2'], d['cubierta']['areas_embarco']['proa']['x1'] - d['cubierta']['areas_embarco']['proa']['x0']))
puertas = [('S_POP (crujia, mamparo popel)', 7.5, 0.45 - 0.05), ('S_LAT (proa de cabina, x=10,55)', 10.55, 0.45)]
M_SUP = 2.935 + 0.350 + 1.851 + 0.150 + 1.015 + 0.275 + 0.050   # t sobre piso de cabina (tabla_pesos_centros_final.csv: superestructura, HVAC, habilitacion, navegacion, personas, seguridad, viveres)
for Zc in (3.05, 3.00, 2.95, 2.90):
    s = [(n, Zc - zd(x), req) for n, x, req in puertas]
    ok = all(u >= r for _, u, r in s)
    dKG = -(3.05 - Zc) * M_SUP / 34.884
    print(f"piso de cabina z={Zc:.2f} m: " + '; '.join(f"{n} umbral {u*1000:.0f} mm (req {r*1000:.0f})" for n, u, r in s) + f" -> {'cumple' if ok else 'NO cumple'}; dKG ~ {dKG*1000:+.0f} mm (masas sobre piso {M_SUP:.2f} t)")
print('Escalon en circulacion de cubierta: el umbral esta en la puerta (casillaje), no en la cubierta de embarco; la cubierta x=0-7,0 y x=13,5-20 es corrida (4.4.2.1).')
