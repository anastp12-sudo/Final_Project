"""R-10 (revision C0): perfil de mision por zona.  Agente 3.  SI: MN, kn, h, L.  [EST] = estimado, no verificado en fuentes/.
Consumos: 21 kn = curva de A4 (autonomia_c04.csv: 232,4 L/h; 11,07 L/MN); regimenes bajos [EST] (ver K_LH).
Reproducir: cd calculos/agente3 && python3 c0_r10_perfil.py"""
import os, csv
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
# ---- consumo A4 a 21 kn (verificado en salida_c04/autonomia_c04.csv)
rows = list(csv.DictReader(open(os.path.join(H, 'salida_c04', 'autonomia_c04.csv'))))
r21 = [r for r in rows if abs(float(r['V']) - 21) < 1e-6][0]
LH21, LMN21 = 930 * 0.215 / 0.85, 930 * 0.215 / 0.85 / 21; LUTIL = 4083.0   # valores canonicos C0-07/C0-08 (Agente 4, R-03): 930 kW, 235,3 L/h, 11,21 L/MN
print(f"A4 canonico a 21 kn: {LH21:.1f} L/h, {LMN21:.2f} L/MN (autonomia_c04.csv, corrida previa: {float(r21['Lh']):.1f} L/h); combustible util {LUTIL:.0f} L")
# ---- consumos a bajas velocidades [EST] (casco semidesplazamiento, 2 motores, helices FPP; carga parcial -> sfoc mayor)
K_LH = {'21': LH21, 'canal 10': 80.0, 'maniobra 5': 35.0, 'espera/ralenti': 15.0, 'atraque': 8.0}   # L/h [EST]
# ---- distancia Bahia Blanca -> Recalada: circulo maximo vs derrota costera (haversine; coordenadas aproximadas [EST])
def hav(a, b):
    R = 3440.065; la1, lo1, la2, lo2 = map(np.radians, (*a, *b))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(h))
BB = (-39.0, -61.9); QUE = (-38.58, -58.70); MDP = (-38.03, -57.52); CSA = (-36.30, -56.77); REC = (-35.17, -56.32); BA = (-34.6, -58.4)
gc = hav(BB, REC); leg = [hav(BB, QUE), hav(QUE, MDP), hav(MDP, CSA), hav(CSA, REC)]
print(f"BB-Recalada circulo maximo {gc:.0f} MN (cruza la provincia de Buenos Aires: NO navegable); derrota costera por Quequen-Mar del Plata-Cabo San Antonio {sum(leg):.0f} MN (+5 % de resguardo {1.05*sum(leg):.0f} MN) [EST]")
print(f"  tramos: BB-Quequen {leg[0]:.0f}, Quequen-MdP {leg[1]:.0f}, MdP-C.S.Antonio {leg[2]:.0f}, C.S.Antonio-Recalada {leg[3]:.0f} MN")
print(f"BB-Buenos Aires en linea recta {hav(BB, BA):.0f} MN (= 'findaport ~320 MN': distancia entre dos puertos, no derrota de lancha)")
# ---- ciclos: lista de tramos (nombre, MN, kn, categoria)  ; tiempos fijos (nombre, h, categoria)
def ciclo(nombre, tramos, fijos):
    t = {}; L = 0; d = 0; filas = []
    for n, mn, kn, cat in tramos:
        h = mn / kn; l = h * (K_LH['21'] if cat == '21' else K_LH[cat]); t[cat] = t.get(cat, 0) + h; L += l; d += mn; filas.append((n, mn, kn, h, l, cat))
    for n, h, cat in fijos:
        l = h * K_LH[cat]; t[cat] = t.get(cat, 0) + h; L += l; filas.append((n, 0, 0, h, l, cat))
    T = sum(t.values()); return dict(nombre=nombre, filas=filas, t=t, T=T, L=L, d=d)
def tabla(c):
    print(f"\n== {c['nombre']} ==")
    print(f"{'tramo':46s} {'MN':>6s} {'kn':>5s} {'h':>6s} {'L':>6s}")
    for n, mn, kn, h, l, cat in c['filas']: print(f"{n:46s} {mn:6.1f} {kn:5.1f} {h:6.2f} {l:6.0f}")
    print(f"{'TOTAL':46s} {c['d']:6.1f} {'':5s} {c['T']:6.2f} {c['L']:6.0f}   ({c['L']/max(c['d'],1):.1f} L/MN medio; {100*c['L']/LUTIL:.0f} % del util)")
    print('  % del tiempo: ' + ', '.join(f"{k} {100*v/c['T']:.0f} %" for k, v in c['t'].items()))
# ciclo 1: Bahia Blanca, d = 50 MN al exterior [EST] (se barre 20, 35, 50)
def bb(d):
    return ciclo(f'Bahia Blanca, d = {d} MN a la estacion [EST]',
      [('Salida del puerto de asiento y canal interior (ida)', 3, 10, 'canal 10'), ('Transito a 21 kn hacia la estacion (ida)', d - 3, 21, '21'),
       ('Transito a 21 kn de regreso', d - 3, 21, '21'), ('Canal interior y entrada al puerto (vuelta)', 3, 10, 'canal 10')],
      [('Preparacion, zarpada y atraque (2 x 0,25 h)', 0.5, 'atraque'), ('Aproximacion y maniobra de embarco/desembarco (2 x 0,25 h, ~5 kn)', 0.5, 'maniobra 5'), ('Espera en estacion', 0.25, 'espera/ralenti')])
cbb = {d: bb(d) for d in (20, 35, 50)}
for d in (20, 35, 50): tabla(cbb[d])
# ciclo 2: Rio de la Plata, base Buenos Aires -> Recalada (130 MN verificado, F02 s.6), ida y vuelta
crp = ciclo('Rio de la Plata, Buenos Aires - Recalada - Buenos Aires (2 x 130 MN)',
  [('Dársena/canal de acceso, limite de velocidad (ida) [EST 15 MN a 10 kn]', 15, 10, 'canal 10'), ('Transito a 21 kn (ida)', 115, 21, '21'),
   ('Transito a 21 kn (vuelta)', 115, 21, '21'), ('Canal de acceso y Dársena (vuelta)', 15, 10, 'canal 10')],
  [('Atraque y zarpada (2 x 0,25 h)', 0.5, 'atraque'), ('Maniobra de embarco/desembarco en Recalada (2 x 0,25 h)', 0.5, 'maniobra 5'), ('Espera en Zona de Espera', 0.5, 'espera/ralenti')])
tabla(crp)
# ciclo 3: servicio local en Recalada (lancha estacionada en el area; buques a 5-15 MN) [EST]
cre = ciclo('Recalada: lanzadera pontón/buques, 10 MN por tramo [EST]',
  [('Pontón -> buque (ida), 10 MN', 10, 21, '21'), ('Buque -> pontón (vuelta), 10 MN', 10, 21, '21')],
  [('Aproximación y transferencia por escala (2 x 0,25 h)', 0.5, 'maniobra 5'), ('Espera / abarloado al pontón', 0.5, 'espera/ralenti')])
tabla(cre)
# ---- traslado Bahia Blanca -> Recalada
LT = 1.05 * sum(leg)
print(f"\nTraslado BB-Recalada por derrota costera ~{LT:.0f} MN a 21 kn: {LT/21:.1f} h, {LT*LMN21:.0f} L = {100*LT*LMN21/LUTIL:.0f} % del util -> NO alcanza con reserva 20 % (364 MN totales): requiere una escala (Quequen a {leg[0]:.0f} MN o Mar del Plata a {leg[0]+leg[1]:.0f} MN desde BB)")
# ---- embarques por dia [EST] y flota
print("\nCapacidad del servicio [EST]: 8 practicos por viaje; un viaje BB d=50 MN atiende hasta 4 buques (1 entrada + 1 salida c/u).")
print(f"Duracion de ciclo BB (d=50): {cbb[50]['T']:.1f} h -> max {24/cbb[50]['T']:.1f} ciclos/dia por lancha (24 h); con 2/3 de disponibilidad operativa: {24/cbb[50]['T']*2/3:.1f}")
print(f"Combustible por ciclo BB d=50: {cbb[50]['L']:.0f} L -> {LUTIL/cbb[50]['L']:.1f} ciclos con el util; reabastecer cada 3 ciclos (~{3*cbb[50]['L']:.0f} L = {100*3*cbb[50]['L']/LUTIL:.0f} %)")
# ---- grafico: % tiempo y consumo
cs = [cbb[20], cbb[50], crp, cre]; lbl = ['BB d=20', 'BB d=50', 'BA-Recalada', 'Recalada local']
cats = ['21', 'canal 10', 'maniobra 5', 'espera/ralenti', 'atraque']; col = ['#2a6f97', '#61a5c2', '#e9a03b', '#999', '#555']
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8)); bot = np.zeros(len(cs))
for c_, k in zip(col, cats):
    v = np.array([100 * c.get('t', {}).get(k, 0) / c['T'] for c in cs]); ax[0].bar(lbl, v, bottom=bot, color=c_, label=('21 kn' if k == '21' else k)); bot += v
ax[0].set_ylabel('% del tiempo del ciclo'); ax[0].legend(fontsize=6); ax[0].set_title('Reparto de tiempo por régimen [EST]', fontsize=8)
ax[1].bar(lbl, [c['L'] for c in cs], color='#2a6f97'); ax[1].axhline(LUTIL, c='r', ls='--'); ax[1].text(0, LUTIL * .94, 'combustible útil 4 083 L', fontsize=6, color='r')
for i, c in enumerate(cs): ax[1].text(i, c['L'] + 40, f"{c['T']:.1f} h\n{c['L']:.0f} L", ha='center', fontsize=6)
ax[1].set_ylabel('L por ciclo'); ax[1].set_title('Duración y consumo por ciclo', fontsize=8); ax[1].set_ylim(0, 4500)
fig.tight_layout(); fig.savefig(os.path.join(H, 'r10_perfil.png'), dpi=200)
