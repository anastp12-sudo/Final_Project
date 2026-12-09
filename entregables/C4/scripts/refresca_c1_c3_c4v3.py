#!/usr/bin/env python3
"""Agrega a los informes C1, C2 y C3 (fuentes .md) un anexo de coherencia con el cierre C4 v3 (idempotente).
Las cifras se leen de calculos/agente4/c4_salida/c4_k1k9_v3.txt y valores_canonicos_C4.md; no se rehacen los calculos de C1/C2/C3
(el motor de C1 y las salidas de A4 de C1 no se regeneraron: ver registro_cambios_v14.md sec. 7)."""
import os, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
K = open(os.path.join(RAIZ, 'calculos', 'agente4', 'c4_salida', 'c4_k1k9_v3.txt'), encoding='utf-8').read().split('\n')
filas = []
for l in K:
    m = re.match(r'^(\S+)\s+KGv ([\d.]+) \(dKG ([+\-\d.]+) cm\) LCG ([\d.]+) TCG ([\-+\d.]+) GMc ([\d.]+) T ([\d.]+) thf ([\d.]+) thcub ([\d.]+) lw1 ([\d.]+) cm\s+K1-K9: (\w+)', l)
    if m and m.group(1) in ('L0', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'E3-C5', 'I1', 'C1ref', 'C5ref'):
        g = m.groups(); c = lambda s: s.replace('.', ',')
        filas.append(f'| {g[0]} | {c(g[1])} | {c(g[3])} | {c(g[5])} | {c(g[6])} | {c(g[7])} | {g[10]} |')
TAB = '| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |\n|---|---|---|---|---|---|---|\n' + '\n'.join(filas)
COMUN = """Este anexo registra la coherencia con el cierre **C4 v3** (`equipo/registro_cambios_v14.md` sección 7; A3-216…224 ratificadas con A4-208…215; entrega `entregables/C4/`). El peso neto del equipo de seguridad respecto de C0 v14 es **+981 kg** (fondeo/amarre +264, salvamento −7, incendio +693, mástil/luces +30), que el margen de 3,73 t absorbe (26 %): el desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,211 m**, KG 1,768 → **1,798 m**, asiento 9,9 → **8,5 cm por popa**, GMc de C1 2,886 → **2,833 m**."""
ANEXOS = {
'C1': """

# Anexo D. Coherencia con el cierre C4 v3 (seguridad del equipo)

""" + COMUN + """

**Alcance:** las tablas de este cuadernillo se calcularon con los pesos de C0 v14 **antes de C4** (motor de C1 sin regenerar por decisión de A4); los valores que siguen son los del mismo motor corrido por A4 con los pesos de C4 v3 (`calculos/agente4/c4_salida/c4_k1k9_v3.csv`), variante A, mástil de 1,6 m^{2} a z 7,0 m. Para operar el buque con el equipo de C4 deben usarse estos KG y LCG; las tablas anteriores quedan como v14 base.

TABLA|Condiciones principales con los pesos de C4 v3 (A4, `c4_k1k9_v3.txt`)
""" + TAB + """

- **K1–K9 cumplen en las 18 condiciones.** Peores márgenes: K1 +2,227 (E3-C5; v14 +2,282); K2 +0,509 (E3-C5); K3 29,0° (C1); K4 +0,167; K5 +0,108; K6 +0,270 (E3-C5); **K7 +0,193 (C7; v14 +0,227)**; K8 +34,7° (C1, θ_{f} 74,7°); K9 +2,90 (I1).
- GMc mínimos: E3-C5 2,377 m, C7 2,425 m, E1-C5 2,442 m, C5 2,450 m (regla ≥ 2,25–2,30 m: cumple). Escora estática en C1: 0,44° a babor (TCG −2,19 cm).
- Mástil nuevo: Ø193,7 × 5 mm, tope a z 9,25 m, área expuesta 1,6 m^{2} a z 7,0 m (antes 1,5 m^{2}); calado aéreo 9,25 m sobre la línea base (8,28 m sobre la flotación; abatido 5,8 m).
- Si el margen no absorbiera los +981 kg: Δ 35,385 t (+2,85 %), T +1,28 cm, dKG +2,90 cm, dLCG +5,09 cm (informativo).
""",
'C2': """

# Anexo J. Coherencia con el cierre C4 v3 (seguridad del equipo)

""" + COMUN + """

**Efecto en la propulsión:** el desplazamiento de plena carga es el mismo (34,404 t), por lo que la resistencia (R 40,3 kN a 21 kn), la potencia efectiva, la hélice, los ejes y la MCR requerida de este informe **no cambian**; el corrimiento de LCG (+3,5 cm) y del asiento (9,9 → 8,5 cm por popa) es de segundo orden respecto de la incertidumbre del método (±1 % de R por el túnel [EST]; Savitsky acotado ±20–30 %), y no se recalcula. La autonomía a 21 kn con los pesos de C4 queda en **367 MN totales = 306 MN con reserva del 20 %** (exigencia 300 MN + 20 % = 360 MN: cumple por +1,9 %; **referencia / orden de magnitud**, sin regresión); si el margen no absorbiera los +981 kg serían 356 MN (reserva 18,8 %: cumple 300 MN con reserva ≥ 10 %, no el 20 % de convención).

Interfaces con C4: toma de fuerza del D16 MH para las motobombas contraincendio [NV: pedir a A2], molinete de 1 200 W / 50 A a 24 V y luces de navegación de 67/107 W a C5. El mástil de luces (tubo Ø193,7 × 5 mm, f_{1} ≈ 4,9 Hz [EST]) queda por debajo de 0,5 f_{eje} (eje 12,4–12,8 Hz; paso de pala 49,8 Hz): sin resonancia.
""",
'C3': """

# Anexo C. Coherencia con el cierre C4 v3 (seguridad del equipo)

""" + COMUN + """

**Efecto en la estructura:** Δ y la presión de diseño (n_{cg} 2,496 g) **no cambian**, por lo que los escantillones de C3 v14.2 siguen vigentes. Interfaces de C4 que C3 debe ratificar (propuestas de A4, no incorporadas a los pesos de casco de este informe):

- **Proa:** chapa insertada de Al 5083 de 10 mm (0,9 × 0,9 m) bajo molinete, estopor y escobén (cubierta de 5 mm → 10 mm local), 2 baos reforzados T100×6+50×6 y puntal en la cuaderna #38 (x 19,0 m): +21 kg [EST]; 4 pernos M16 8.8 y 2 calzas para el molinete (carga 33,0 kN por perno).
- **Bita de remolque:** tubo de aluminio Ø193,7 × 8 mm; carga de diseño 78,0 kN a 0,20 m de altura (momento 15,6 kN·m, σ = 75 N/mm^{2} ≤ 100) y brida de dos ramales (34,0 kN por ramal) a las bitas de proa; bitas y cornamusas abatibles en las zonas de embarco.
- **Mástil de luces:** tubo Ø193,7 × 5 mm sin riostras, tope a z 9,25 m, f_{1} ≈ 4,9 Hz [EST] (A3: 6,9 Hz); con riostras laterales f_{1} caería en 8–16 Hz y podría entrar en la ventana del eje (10,0–15,4 Hz); σ de viento < 27 N/mm^{2}.
- **Cubierta de popa:** cofre de CO_{2} de aluminio (0,8 × 0,5 m, h 1,5 m, x 4,30–5,10 m, |y| 2,35–2,85 m; 38 kg + 2 cilindros de 90 kg de CO_{2}) y cuna elevada de balsa a babor (x 14,75–16,0 m, balsa de 126 kg) con rampa y portillos del pasamanos.
"""}
for c, txt in ANEXOS.items():
    p = os.path.join(RAIZ, 'entregables', c, 'informe', f'informe_{c}.md')
    t = open(p, encoding='utf-8').read()
    if 'Coherencia con el cierre C4 v3' in t: print(c, 'ya aplicado'); continue
    open(p, 'w', encoding='utf-8').write(t.rstrip('\n') + txt); print(c, 'ok')
