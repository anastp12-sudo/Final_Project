#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Agrega a los informes C0, C0_version_alumna, C1, C2, C3 y C4 (fuentes .md) el anexo de coherencia con el cierre C5 v2
(registro_cambios_v14.md sec. 9 y 9b; A3-232...244, A4-224...242; valores canonicos C5 v2 de A4 y verificacion A7 C5-V01...V32).
No rehace calculos de C1/C2/C3/C4. Idempotente (marca 'Coherencia con el cierre C5 v2').
NOTA: los generadores gen_informe_md.py de C1 y C2 SOBRESCRIBEN su .md: si se corren, reaplicar refresca_c1_c3_c4v31.py y luego este script.
Luego regenerar docx/pdf con genera_informe_*.py y soffice."""
import os, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
E = os.path.join(RAIZ, 'entregables')
ARCH = {'C0': (os.path.join(E, 'C0', 'informe', 'informe_C0.md'), 'Anexo J', ''),
        'C0A': (os.path.join(E, 'C0_version_alumna', 'informe', 'informe_C0_alumna.md'), 'Anexo J', ''),
        'C1': (os.path.join(E, 'C1', 'informe', 'informe_C1.md'), 'Anexo E', ''),
        'C2': (os.path.join(E, 'C2', 'informe', 'informe_C2.md'), 'Anexo K', ''),
        'C3': (os.path.join(E, 'C3', 'informe', 'informe_C3.md'), 'Anexo D', ''),
        'C4': (os.path.join(E, 'C4', 'informe', 'informe_C4.md'), 'Anexo B', 'VERTICAL\n\n')}
c = lambda s: s.replace('.', ',')
filas = ['| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |', '|---|---|---|---|---|---|---|']
for l in open(os.path.join(RAIZ, 'calculos', 'agente4', 'c5_salida', 'c5_k1k9_v2.txt'), encoding='utf-8'):
    m = re.match(r'^(\S+)\s+KGv ([\d.]+) \(dKG ([+\-\d.]+) cm\) LCG ([\d.]+) TCG ([\-+\d.]+) GMc ([\d.]+) T ([\d.]+) thf ([\d.]+) thcub ([\d.]+) lw1 ([\d.]+) cm\s+K1-K9: (\w+)', l)
    if m and m.group(1) in ('L0', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'E3-C5', 'I1', 'C1ref', 'C5ref'):
        g = m.groups(); filas.append(f'| {g[0]} | {c(g[1])} | {c(g[3])} | {c(g[5])} | {c(g[6])} | {c(g[7])} | {g[10]} |')
TAB = '\n'.join(filas)
COMUN = """Este anexo registra la coherencia con el cierre **C5 v2** (sistemas auxiliares de máquinas; `equipo/registro_cambios_v14.md` secciones 9 y 9b; A3-232…244 ratificadas con A4-224…242; entrega `entregables/C5/`, cifras de `valores_canonicos_C5.md` v2 y verificación de A7 C5-V01…V32). El peso neto de C5 respecto de C0 v14 es **+797 kg sin escape de gases y +997 kg con escape** [EST ±30 %; banda +558…+1 036 kg sin escape], que el margen de 3,73 t absorbe. **Acumulado C4 v3.1 + C5: +2 039 kg = 55 % del margen; quedan 1,69 t = 6,8 % de la rosca, de modo que el criterio interno del 15 % ya no se cumple (era 10,8 % tras C4): decide la alumna.** El desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,099 m** (−7,7 cm), KG 1,768 → **1,796 m** (+2,8 cm), asiento 9,9 → **12,9 cm por popa** (límite 17 cm), GMc de C1 2,886 → **2,907 m**; K1–K9 cumplen en las 18 condiciones (mínimo GMc 2,447 m en E3-C5; K8 +33,8°). Autonomía: 11,80 L/MN, **366 MN totales y 305 MN con reserva del 20 %** [REF / orden de magnitud]."""
CAMBIOS = """- **Combustible:** consumo 139,4 L/h por motor al MCR y 248 L/h a 21 kn; los dos tanques integrales hacen de almacenamiento y servicio (sin tanque diario); 4 válvulas de cierre rápido con mando desde cubierta; llenado DN50 y venteo DN65 en las posiciones de C1 (x 3,50 y 4,20 m, |y| 1,95 m).
- **Refrigeración:** circuito cerrado agua-glicol con agua de mar abierta (375 kW por motor [EST], 51,5 m^{3}/h de diseño, DI 102), dos cajones de mar con válvula de fondo en línea y **3 descargas por el espejo** (2 × DN100 a z 1,75 m y 1 × DN65 a z 1,90 m) con retención de cierre positivo (Ord. 5/03 Ap. I 1.3.13 a).
- **Lubricación:** cárter 50 + 8 L y reductor 20 L por lado [EST], reserva limpia de 118 L, descarga de aceite usado a tierra.
- **Achique, lastre e incendio:** colector DN50 con BA1/BA2 (toma de fuerza, 25 m^{3}/h nominales, ~20 reales) y BA4 con separador; **lastre no aplica**; incendio con **BA3 de 25 m^{3}/h eléctrica en E1 con banco dedicado** y **colector DN65 sobre cubierta con VA-1** (HSC 7.7.5).
- **Escape de gases (faltaba en C0/C1):** escape húmedo DN250 por motor a |y| 1,40 m, z 1,95 m, con cuello de ganso y boca a z 2,90 m (+200 kg [EST ±35 %]). **Decisiones abiertas para la alumna:** opción de BA3, colector de cubierta, altura de boca y silenciador del escape, margen del 15 % y acceso a gatas bajo el escape.
- **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH y ZF 2050 A, simbología de cátedra."""
def anexo(k, ax):
    H = f'# {ax}. Coherencia con el cierre C5 v2 (sistemas auxiliares de máquinas)\n\n' + COMUN + '\n\n' + CAMBIOS + '\n\n'
    if k in ('C0', 'C0A'):
        return H + """**Efecto en el arreglo general (A3-241/244):** el modelo `arreglo_general.json` incorpora `sistemas_c5` (componentes, **34 tuberías con ruta real (104 m)**, 3 descargas al espejo y el escape DN250 con su cuello de ganso); `verificaciones_c04.csv` pasa a **122 filas** (5 verificaciones de C5). Mapa de circulación con los componentes de C5 como obstáculos: R6c 0,65 m, R6d 0,64 / 0,70 m y R6e 0,62 / 0,70 m (todos ≥ 0,60 m); la evacuación (174,9 s, límite 180 s) **no cambia**. BA3 y su banco quedan en E1 (x 1,45–1,95 m, |y| 0,34–0,80 m), BA1/BA2 en el frente de los motores (x 9,05–9,60 m), BA4 y el separador en E2 babor, la bomba y el manifold de aceite en E2 babor (x 3,00–3,35 m) y los cajones de mar en x 6,10–6,60 m. **Observación abierta:** el escape a z 1,80–2,10 m deja 0,90 m de altura libre sobre el piso de E2 sobre las bocas de hombre de los tanques y los prefiltros (acceso a gatas; alternativa B sin demostrar).

TABLA|Cambios del cierre C5 v2 respecto del cierre C4 v3.1 (A4, `valores_canonicos_C5.md` v2; A3-242…244)
| Magnitud | C0 v14 con C4 v3.1 | Con C5 v2 | Fuente |
|---|---|---|---|
| Peso neto de C5 | ítem global de 0,462 t de tuberías y sistemas | **+797 kg** sin escape; **+997 kg** con escape (200 kg) | C5-50…52, 63 |
| Acumulado C4 + C5 | +1 042 kg (28 % del margen) | **+2 039 kg (55 %)**; quedan 1,69 t = **6,8 %** | C5-52 |
| LCG / KG plena carga | 8,226 / 1,798 m | **8,099 / 1,796 m** (respecto de v14: 8,176 / 1,768) | C5-53 |
| Asiento | 7,9 cm por popa | **12,9 cm por popa** (límite 17 cm) | C5-53 |
| GMc de C1 / mínimo | 2,824 / 2,368 m | **2,907 / 2,447 m** (E3-C5) | C5-54 |
| Aberturas nuevas | – | 3 descargas del espejo y boca del escape (z 2,90 m); no gobiernan K8 (A7 C5-V26) | C5-25, 60 |
| Autonomía [REF] | 367 / 306 MN | **366 / 305 MN** (+1,6 % sobre 360 MN, ρ 0,84: +0,3 %) | C5-03; A7 C5-V02 |

NOTA|Los cuerpos y los anexos históricos de este informe conservan los valores de las versiones previas (v14 y cierre C4 v3.1), rotulados como tales; este anexo da los de C5 v2.
"""
    if k == 'C1':
        return H + """**Alcance:** las tablas de este cuadernillo se calcularon con los pesos de C0 v14 antes de C4 y de C5 (motor de C1 sin regenerar, decisión de A4); los valores siguientes son los del mismo motor corrido por A4 con los pesos de C5 v2 (+2 039 kg acumulados con C4), variante A (`calculos/agente4/c5_salida/c5_k1k9_v2.txt`, verificado por A7 con módulos propios: diferencias K1–K7 ≤ 0,006).

TABLA|Condiciones principales con los pesos de C4 v3.1 + C5 v2 (A4, `c5_k1k9_v2.txt`; C1ref y C5ref son las condiciones sin cambio)
""" + TAB + """

- **K1–K9 cumplen en las 18 condiciones (168 criterios, 0 incumplimientos).** Peores márgenes: K1 +2,297 (E3-C5), K2 +0,515, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,274, K7 +0,197 (C7), **K8 +33,8° (C1)**, K9 +2,94 (I1). Mínimo GMc operativo E3-C5 **2,447 m** (regla ≥ 2,25–2,30 m); con ±30 % de masa de C5, A7 obtiene un mínimo de 2,412 m y un asiento de hasta 15,0 cm (dentro de 17 cm).
- **Aberturas de inundación (K8):** se agregan las **3 descargas del espejo** (2 × DN100 en x 0, |y| 0,46, z 1,75 m y 1 × DN65 en |y| 0,75, z 1,90 m, con retención de cierre positivo) y la **boca del escape** (cuello de ganso en x 0,15, |y| 1,40, z 2,90 m). Con el motor de A7 θ_{f} ≥ 88° en C1, E3-C5, C7 y L0: **no gobiernan K8**, que sigue rigiendo el llenado de combustible (74,3° en C1). Llenado y venteo **no cambian de posición** (x 3,50 / 4,20 m, |y| 1,95 m, z 2,935 / 3,077 m); el venteo pasa a DN65.
- La flotación final de avería del espejo (1,72–2,01 m, sección 12) sumerge las bocas de z 1,75 y 1,90 m con 2,01 m (+26 y +11 cm) y no con 1,72 m (DN100 3 cm sobre el agua): dependen de la retención de cierre positivo según el caso (A7 C5-V28).
- **`E3_ESCAPE_GASES`** pasa de «FALTA» a **definido** (escape húmedo DN250, boca z 2,90 m). Incendio: hidrantes H1 (x 5,9; y +1,9), H2 (x 13,4; +1,9), H3 (x 1,8; −1,9) y subida del colector de cubierta (y 2,45, z 2,60 m); sin efecto en la estabilidad más que el peso.
- Tablas GM/KG/LCG y hojas de condición: usar los KG y LCG de esta tabla para operar con el equipo de C4 y C5; las tablas anteriores quedan como v14 base. Si el margen no absorbiera el Δ de +2 039 kg: Δ +5,93 %, T +2,67 cm, KG +2,56 cm (informativo).
"""
    if k == 'C2':
        return H + """**Efecto en la propulsión:** el desplazamiento de plena carga es el mismo (34,404 t), de modo que la resistencia (R 40,3 kN a 21 kn), la potencia efectiva, la hélice, los ejes y la MCR **no cambian**; el corrimiento de LCG (−7,7 cm respecto de v14) y del asiento (9,9 → 12,9 cm por popa) es de segundo orden frente a la incertidumbre del método. **Consumo y autonomía:** 247,9 L/h = **11,80 L/MN** a 21 kn (247,1 L/h de propulsión de C2 + 0,69 L/h de los alternadores + 0,05 L/h de C5; C2 daba 11,77 L/MN: +0,28 %), 3 541 L para 300 MN y 4 249 L con reserva del 20 % contra 4 315 L útiles (+1,6 %): **366 MN totales y 305 MN con reserva del 20 %** [REF / orden de magnitud; con la densidad de la ficha de 0,84 kg/L el margen baja a +0,3 %, A7 C5-V02].

Interfaces con C5: (1) **toma de fuerza** de BA1/BA2 (25 m^{3}/h a 350 kPa: 4,4 kW al eje por bomba = 0,8 % de un motor, par 22 N·m a 1 900 rpm) [NV: PTO del D16 MH]; (2) **contrapresión del escape húmedo DN250**: 2,1 kPa a plena carga y 4,8–9,6 kPa a ralentí contra un límite típico de 10 kPa [NV; ficha del D16 MH]: una contrapresión excesiva resta potencia y sube la temperatura de gas; (3) calor cedido al agua de mar de 375 kW por motor y caudal de 51,5 m^{3}/h [EST], dependientes de la ficha de la bomba de mar del motor [NV]; (4) corriente de los alternadores: demanda media 1,99 kW ≪ 5,3–6,2 kW; BA3 funciona con su banco dedicado. El peso del escape (+200 kg [EST]) y del sistema de refrigeración no cambia la potencia de servicio.
"""
    if k == 'C3':
        return H + """**Efecto en la estructura:** Δ y la presión de diseño (n_{cg} 2,496 g) **no cambian**, por lo que los escantillones de C3 v14.2 siguen vigentes; este anexo es una **nota de impacto, no se rehacen los cálculos de C3**. Cargas y detalles locales nuevos de C5 que C3 debe ratificar:

TABLA|Impactos de C5 v2 que C3 debe ratificar (no incorporados a los escantillones ni a los pesos de casco de este informe)
| Elemento | Impacto de C5 v2 | Observación |
|---|---|---|
| **Presión de prueba de los tanques de combustible (venteo y rebose)** | venteo DN65 a z 3,077 m: columna de rebose a 250 L/min de **z 3,39 m (12,8 kPa)**; estática hasta la boca z 3,08 m; con limitador de llenado a 125 L/min, z 3,16 m | C3 usa z_{vent} = 2,93 m, es decir una altura de proyecto de **2,572 m y no 2,67 m** (2,67 m corresponde a la boca real; A7 C5-V16): con 3,077 m los paneles con z_{inf} ≳ 1,25 m suben ≈ +1 kN/m^{2} (+7 a +14 %) y la tapa pasa de 7,0 a 8,0 kN/m^{2}, sin cambiar el espesor gobernante; la prueba (ABS 3-7-1 Tabla 1: mayor entre el tope del rebose y 2,4 m sobre la tapa, z 4,26 m) cubre el rebose |
| **Pasacascos del espejo (3)** | 2 × DN100 (|y| 0,46, z 1,75 m) y 1 × DN65 (|y| 0,75, z 1,90 m) con retención de cierre positivo | tubos cortos de Al 5083 soldados al forro con doblador; con la flotación final de avería de 2,01 m quedan sumergidos: dependen de la retención (A7 C5-V28) |
| Cajones de mar (2) | x 6,10–6,60 m, |y| 0,15–0,50 m, hueco bajo el piso 0,43 m en |y| 0,50 | interrumpen el longitudinal de fondo y 0,30: marco soldado y refuerzo local, +8 kg; válvula de fondo en línea (x 6,60–6,82 m) |
| Pasamamparos | BH1 6, BH2 12, BH3 1; **pasamuros de camisa DN250 del escape en BH1/BH2** | estanqueidad e interrupción de refuerzos; el escape sube en x 0,15 m frente al servo |
| Colector de incendio sobre cubierta (estribor) | apoyos cada 1,0 m y **canaletas rasantes con tapa** en la banda de embarco de popa (x 2,3–7,0 m), en la puerta S_LAT_E (umbral 0,484 m) y en la subida de BA1/BA2 | protección de media caña (+15 kg); carga local en cubierta |
| BA3 y su banco en E1 | bomba de 25 m^{3}/h y 2 × 12 V 150 Ah en estante (x 1,45–1,95 m, |y| 0,34–0,80 m), +140 kg | apoyo y fijación a la estructura de E1 |
| Escape húmedo DN250 | tubo a z 1,95 m con soportes y cuello de ganso en x 0,15 m (boca z 2,90 m) | apoyos en la estructura y el parche de ESC_MOT contra el tramo desmontable del bucle de descarga |
| Tomas de fuerza de BA1/BA2 | soporte de bomba en el frente de los motores | cargas de fundación del motor [NV] |

Para los tanques de combustible integrales, la presión de prueba y las alturas de proyecto anteriores deben revisarse al rehacer C3 si la alumna lo decide; el peso estructural de C3 (casco + casilla 10,71 t) no cambia.
"""
    if k == 'C4':
        return H + """**Seguridad contra incendio y achique, coherentes con BA1–BA3:** el sistema de **C4-15** (2 motobombas con 3 hidrantes, 0,110 t) **se reemplaza** por el de C5, y esos 110 kg se restan del neto de C5 para no contarlos dos veces. En concreto: (1) **BA1 y BA2** son bombas de 25 m^{3}/h por toma de fuerza en el frente de cada motor (E3) [NV]; (2) **BA3** de 25 m^{3}/h a 350 kPa, **eléctrica de 24 V en E1** con **banco dedicado de 2 × 12 V 150 Ah** (la HSC 7.7.5.1-.2 exige dos bombas independientes de ≥ 25 m^{3}/h y que un incendio en un compartimiento no las deje todas fuera: BA1/BA2 están ambas en E3); la autonomía de 27–32 min no está demostrada (A7 C5-V13: 15–26 min con Peukert 1,2–1,3); (3) **colector DN65 sobre cubierta** en estribor con **VA-1** fuera del espacio de máquinas (7.7.5.3), hidrantes H1 (x 5,9; y +1,9), H2 (x 13,4; +1,9) y H3 (x 1,8; −1,9) con mangueras Ø38 × 15 m (12,5 m^{3}/h por hidrante, dos chorros simultáneos: Ord. 3/18 8.11.4.1 b), con canaletas CAN-1…3 donde cruza la banda de embarco y el umbral de S_LAT_E; (4) el **achique** usa BA1/BA2 por el colector DN50 (≈ 20 m^{3}/h reales ≥ 14,1 m^{3}/h), la aspiración de emergencia a la bomba de agua de mar (HSC 10.3.8), BA3 y BA4; con ambos motores parados por inundación de E3 el achique queda solo en BA3. El **CO₂ fijo no cambia** (2 × 45 kg en cofre de cubierta, DN20 Sch 80).

**Efecto en los demás cálculos de C4:** acumulado C4 + C5 de +2 039 kg (55 % del margen; quedan 6,8 % de la rosca, no 10,8 %: el criterio del 15 % sigue incumplido); LCG 8,099 m, KG 1,796 m, asiento 12,9 cm por popa, GMc 2,907 m. Los pesos de C4 v3.1 (+1 042 kg) no se modifican. **Cargas eléctricas:** sumadas a C4 (molinete de 1,2 kW, luces, detección), el total medio navegando es 1,99 kW frente a 5,3–6,2 kW del alternador; si el molinete pasa a ≥ 2 kW por la Ord. 7/94 3.1.4, la corriente sube. El drenaje de la caja de cadenas (Ord. 7/94 3.6) sale al mar por gravedad con retención; no es una abertura nueva de C5.

TABLA|Sistema contra incendio y achique: C4 v3.1 frente a C5 v2
| Elemento | C4 v3.1 | C5 v2 |
|---|---|---|
| Bombas de incendio | 2 motobombas ≥ 25 m^{3}/h (toma de fuerza y eléctrica) en E2/E3 | BA1/BA2 por toma de fuerza (E3) + **BA3 eléctrica con banco en E1** |
| Colector | no definido | DN65 sobre cubierta, VA-1 sobre cubierta |
| Hidrantes | 3 (H1, H2, H3) | 3, con H3 por ramal propio de BA3 |
| Achique | en el ítem global de tuberías de C0 | colector DN50, BA1/BA2/BA4, aspiración de emergencia, 8 alarmas de sentina |
| Peso | C4-15: 0,110 t | se resta y se reemplaza por 565 kg de achique e incendio en C5 |
"""
for k, (p, ax, pre) in ARCH.items():
    t = open(p, encoding='utf-8').read()
    if 'Coherencia con el cierre C5 v2' in t: print(k, 'ya aplicado'); continue
    open(p, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n\n' + pre + anexo(k, ax)); print(k, 'ok')
