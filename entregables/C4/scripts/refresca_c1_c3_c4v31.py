#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reemplaza en los informes C1, C2 y C3 (fuentes .md) el anexo de coherencia con el cierre C4 v3 por el de C4 v3.1 (ronda 4: Ord. PNA 7/94 y 3/18;
registro_cambios_v14.md sec. 8; A3-225...231, A4-216...223). No rehace los calculos de C1/C2/C3. Cifras de calculos/agente4/c4_salida/c4_k1k9_v3.txt
y valores_canonicos_C4.md v3.1. Idempotente (marca 'Coherencia con el cierre C4 v3.1').
NOTA: los generadores de C1 y C2 (scripts/gen_informe_md.py) SOBRESCRIBEN informe_C1.md / informe_C2.md: si se corren, volver a ejecutar este script
(sobre el .md regenerado el anexo de v3 no existe y se agrega el de v3.1 al final)."""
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
COMUN = """Este anexo registra la coherencia con el cierre **C4 v3.1** (`equipo/registro_cambios_v14.md` secciones 7 y 8; A3-216…231 ratificadas con A4-208…223; entrega `entregables/C4/`). La ronda 4 incorporó los textos locales de las Ordenanzas PNA 7/94 (fondeo, amarre y remolque) y 3/18 (salvamento). El peso neto del equipo de seguridad respecto de C0 v14 es **+1 042 kg** (fondeo/amarre +325, salvamento −6, incendio +693, mástil/luces +30), que el margen de 3,73 t absorbe (**28 %**; quedan 2,69 t = **10,8 %** de la rosca sin margen, frente al 15 % del criterio interno: decide la alumna): el desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,226 m** (+5,03 cm), KG 1,768 → **1,798 m** (+3,01 cm), asiento 9,9 → **7,9 cm por popa**, GMc de C1 2,886 → **2,824 m**."""
CAMBIOS = """- **Fondeo y amarre (Ord. 7/94):** ancla HHP de 90 kg con **cadena Ø12,5 mm grado 2** de 96,25 m (356 kg; rotura 92 kN), remolque de poliamida Ø24 mm de B.S. ≥ 104 kN y 72 m, 4 estachas Ø20 mm de 72 m, bitón de popa Ø219,1 × 10 mm; molinete Maxwell HWC3500 con certificado o ≥ 2 kW (pendiente).
- **Salvamento (Ord. 3/18):** EPIRB en gabinete lateral de la timonera, escalas de embarco de 3,2 m, balsa lanzable por ambas bandas (portillo y tobogán de estribor: **propuesta, a confirmar por la alumna**; alternativa: 2.ª balsa de +126 kg), BH5 y tapa de ESC_CAD estancos con drenaje de la caja de cadenas con retención; L6/L7 en z 3,75 / 5,75 m; aislación de 75,5 m² (385 kg, sin cambio)."""
ANEXOS = {
'C1': ('# Anexo D.', """# Anexo D. Coherencia con el cierre C4 v3.1 (seguridad del equipo)

""" + COMUN + """

""" + CAMBIOS + """

**Alcance:** las tablas de este cuadernillo se calcularon con los pesos de C0 v14 **antes de C4** (motor de C1 sin regenerar por decisión de A4); los valores que siguen son los del mismo motor corrido por A4 con los pesos de C4 v3.1 (`calculos/agente4/c4_salida/c4_k1k9_v3.csv`), variante A, mástil de 1,6 m^{2} a z 7,0 m. Para operar el buque con el equipo de C4 deben usarse estos KG y LCG; las tablas anteriores quedan como v14 base.

TABLA|Condiciones principales con los pesos de C4 v3.1 (A4, `c4_k1k9_v3.txt`)
""" + TAB + """

- **K1–K9 cumplen en las 18 condiciones.** Peores márgenes: K1 +2,218 (E3-C5; v14 +2,282); K2 +0,508 (E3-C5); K3 29,0° (C1); K4 +0,167; K5 +0,108; K6 +0,270 (E3-C5); **K7 +0,193 (C7; v14 +0,227)**; K8 +34,8° (C1, θ_{f} 74,8°); K9 +2,90 (I1).
- GMc mínimos: E3-C5 2,368 m, C7 2,416 m, E1-C5 2,433 m, C5 2,441 m (regla ≥ 2,25–2,30 m: cumple). Escora estática en C1: 0,44° a babor (TCG −2,19 cm).
- Mástil: Ø193,7 × 5 mm, tope a z 9,25 m, área expuesta 1,6 m^{2} a z 7,0 m (antes 1,5 m^{2}); calado aéreo 9,25 m sobre la línea base (8,28 m sobre la flotación; abatido 5,8 m).
- Si el margen no absorbiera los +1 042 kg: Δ 35,446 t (+3,03 %), T +1,36 cm, dKG +2,87 cm, dLCG +6,65 cm (informativo).
- **Aberturas de inundación (a A7/A3):** agregar a la lista de C1 la boca de drenaje de la caja de cadenas (válvula de retención, piso de la caja a 0,48 m sobre la flotación de proa; escora de inmersión ≈ 40°; A3-228). El archivo de aberturas de este cuadernillo no se modificó. El tobogán de estribor (+8 kg [EST]) no está incluido en los pesos (A4 lo suma en la v3.2).
"""),
'C2': ('# Anexo J.', """# Anexo J. Coherencia con el cierre C4 v3.1 (seguridad del equipo)

""" + COMUN + """

""" + CAMBIOS + """

**Efecto en la propulsión:** el desplazamiento de plena carga es el mismo (34,404 t), por lo que la resistencia (R 40,3 kN a 21 kn), la potencia efectiva, la hélice, los ejes y la MCR requerida de este informe **no cambian**; el corrimiento de LCG (+5,0 cm) y del asiento (9,9 → 7,9 cm por popa) es de segundo orden respecto de la incertidumbre del método (±1 % de R por el túnel [EST]; Savitsky acotado ±20–30 %), y no se recalcula. La autonomía a 21 kn con los pesos de C4 queda en **367 MN totales = 306 MN con reserva del 20 %** (exigencia 300 MN + 20 % = 360 MN: cumple por +1,9 %, dentro del error de ±3 % del modelo; **referencia / orden de magnitud**, sin regresión); si el margen no absorbiera los +1 042 kg serían 356 MN (reserva 18,6 %: cumple 300 MN con reserva ≥ 10 %, no el 20 % de convención). La resistencia de aire de los apéndices C4 suma ΔR ≈ 0,05 kN (+0,12 %).

Interfaces con C4: toma de fuerza del D16 MH para las motobombas contraincendio [NV: pedir a A2], molinete de 1 200 W / 50 A a 24 V (**si se cambia a ≥ 2 kW por la Ord. 7/94 3.1.4, la corriente de C5 sube**) y luces de navegación de 67/107 W a C5. El mástil de luces (tubo Ø193,7 × 5 mm, f_{1} ≈ 4,9 Hz [EST]) queda por debajo de 0,5 f_{eje} (eje 12,4–12,8 Hz; paso de pala 49,8 Hz): sin resonancia.
"""),
'C3': ('# Anexo C.', """# Anexo C. Coherencia con el cierre C4 v3.1 (seguridad del equipo)

""" + COMUN + """

""" + CAMBIOS + """

**Efecto en la estructura:** Δ y la presión de diseño (n_{cg} 2,496 g) **no cambian**, por lo que los escantillones de C3 v14.2 siguen vigentes **salvo los refuerzos locales de la proa y de las bitas, cuyas cargas aumentan con la ronda 4**. Este anexo es una **nota de impacto: no se rehacen los cálculos de C3**; las cargas nuevas (A3-231, A4-217/218) son propuestas de C4 que C3 debe ratificar y recalcular:

TABLA|Cargas nuevas de C4 v3.1 que C3 debe ratificar (no incorporadas a los pesos de casco ni a los escantillones de este informe)
| Elemento | Carga nueva | Antes (C3 v14.2 / C4 v3) | Observación |
|---|---|---|---|
| Refuerzo bajo estopor, escobén y chapa del molinete | **73,6 kN** (0,8 × 92 kN de rotura, cadena grado 2) | 52,7 kN | ×1,40; la chapa insertada de Al 5083 de 10 mm (0,9 × 0,9 m) y los 4 pernos M16 8.8 se dimensionaron con 52,7 kN; con 2 cordones de 150 mm τ = 87 N/mm^{2} > 75 (con base de 250 mm y cateto 5 mm: 42 N/mm^{2}) |
| Molinete (freno y soporte) | **41,4 kN** (0,45 × 92 kN) | 29,7 kN | el HWC3500 da 21,6 kN estático: lo toma el estopor |
| Bitas de proa 9/10 (brida de 2 ramales) | **65,4 kN por ramal** (54,5 × 1,2) | 41 kN | tubo Ø168,3 × 8 mm, σ = 85 N/mm^{2} ≤ 100 |
| Bitón de popa de remolque (abatible) | **125 kN** (1,2 × 104 kN) | 78 kN | tubo **Ø219,1 × 10 mm**, σ = 76 N/mm^{2} (con Ø193,7 × 10: 99, al límite) |
| Guías y pasacabos de proa y popa | SWL ≤ 100 kN | – | marcado y plano de remolque y amarre (Ord. 7/94 3.7); guías 11/12 a 0,30 m del borde: carga lateral no verificada (C4-V21) |
| Portillo y tobogán de estribor | refuerzo de cubierta simétrico al de babor | solo babor | propuesta, a confirmar por la alumna (ambas bandas) |
| Caja de cadenas | BH5 y tapa de ESC_CAD estancos; drenaje con retención | – | pasa-mamparos estancos de los cables del molinete: C5 |

Interfaces que no cambian respecto de la v3: chapa insertada y baos de proa (+21 kg [EST]; con la carga nueva a recalcular); **mástil de luces** tubo Ø193,7 × 5 mm sin riostras, tope a z 9,25 m, f_{1} ≈ 4,9 Hz [EST] (A3: 6,9 Hz; con riostras laterales f_{1} caería en 8–16 Hz y podría entrar en la ventana del eje 10,0–15,4 Hz), σ de viento < 27 N/mm^{2}; **cofre de CO_{2}** de aluminio (0,8 × 0,5 m, h 1,5 m, x 4,30–5,10 m, |y| 2,35–2,85 m; 38 kg + 2 cilindros de 90 kg de CO_{2}) y cuna elevada de balsa a babor (x 14,75–16,0 m, balsa de 126 kg) con rampa y portillo.
""")}
for c, (head, txt) in ANEXOS.items():
    p = os.path.join(RAIZ, 'entregables', c, 'informe', f'informe_{c}.md')
    t = open(p, encoding='utf-8').read()
    if 'Coherencia con el cierre C4 v3.1' in t: print(c, 'ya aplicado'); continue
    L = t.split('\n')
    ix = [i for i, l in enumerate(L) if l.startswith(head) and 'Coherencia con el cierre C4 v3' in l]
    if ix: L = L[:ix[0]]; print(c, 'anexo v3 reemplazado')
    open(p, 'w', encoding='utf-8').write('\n'.join(L).rstrip('\n') + '\n\n' + txt); print(c, 'ok')
