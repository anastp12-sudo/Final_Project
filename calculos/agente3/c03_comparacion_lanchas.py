"""A3-57: relaciones geometricas de lanchas de practicos (F01 buques_modelo.csv + F27 Stan Pilot 1905) vs nuestro casco.
Reproducir: python3 -I c03_comparacion_lanchas.py"""
import csv, statistics as st
rows = list(csv.DictReader(open('../../fuentes/buques_modelo.csv', encoding='utf-8')))
def f(x):
    try: return float(x.replace(',', '.'))
    except: return None
out=[]
for r in rows:
    L, B, T, D, LW = f(r['LOA_m']), f(r['B_m']), f(r['T_m']), f(r['D_m']), f(r['LWL_m'])
    if L and B:
        out.append((r['nombre'][:34], L, B, T, D, L/B, (B/T if T else None), (D/L if D else None), (LW/B if LW else None), f(r['vmax_kn']), r['propulsion'][:18]))
print(f"{'lancha':36s} {'LOA':>5s} {'B':>4s} {'T':>4s} {'LOA/B':>6s} {'B/T':>5s} {'D/LOA':>6s} {'LWL/B':>6s} {'vmax':>5s}")
for o in out:
    print(f"{o[0]:36s} {o[1]:5.1f} {o[2]:4.1f} {(o[3] or 0):4.2f} {o[5]:6.2f} {(o[6] or 0):5.2f} {(o[7] or 0):6.3f} {(o[8] or 0):6.2f} {(o[9] or 0):5.1f}")
def stat(i, nom):
    v=[o[i] for o in out if o[i]]
    print(f"{nom}: n={len(v)} min {min(v):.2f} mediana {st.median(v):.2f} max {max(v):.2f}")
stat(5,'LOA/B'); stat(6,'B/T'); stat(7,'D/LOA'); stat(8,'LWL/B')
print("Nuestro casco: LOA/B 3,50; Lw/B(pantoque 6,0) 3,25; Lw/b flotacion 3,69; B/T(flot.) 5,39 (B 6,0/T 0,98: 6,12); D/LOA 2,45/21 = 0,117")
print("Stan Pilot 1905 (F27): LOA/B 4,02; B/T 4,4; D/LOA 0,109; 8 practicos + 2 tripulantes en 19,3 m, 30 kn waterjet")
print("Escalado de Damen 1905 a nuestra LOA 21 m: B 5,2 m, T 1,2 m (vs B 6,0 y T 0,98)")
