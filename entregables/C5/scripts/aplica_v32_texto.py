#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasa texto_c5.md de C5 v3.1 a C5 v3.2 (A4-253...259, A3-256...258, valores_canonicos_C5.md v3.2, verificacion A7 C5v3-V01...V28).
Respaldo previo: texto_c5_v31_respaldo.md. Idempotente (si ya trae 'C5 v3.2' en la caratula, no hace nada)."""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'texto_c5.md')
t = open(P, encoding='utf-8').read()
if 'versión C5 v3.2' in t.split('\n')[0]:
    print('ya aplicado'); raise SystemExit
def R(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:70])
    t = t.replace(old, new)
# --- caratula / resumen
R('Base: C0 v14 con cierres C4 v3.1 y C5 v3.1 (opción convencional pedida por la alumna; A4-243…252 y A3-245…255); cifras desde `valores_canonicos_C5.md` (v3.1, 2026-12-11)|Estado: propuesta para la alumna (versión C5 v3.1, 2026-12-11)',
  'Base: C0 v14 con cierres C4 v3.1 y C5 v3.2 (opción convencional pedida por la alumna; A4-243…259 y A3-245…258; verificación de A7 C5v3-V01…V28); cifras desde `valores_canonicos_C5.md` (v3.2, 2026-12-11)|Estado: propuesta para la alumna (versión C5 v3.2, 2026-12-11)')
R('de 25 m^{3}/h a 380 kPa, en E1 y E5 | – |', 'de 25 m^{3}/h a 400 kPa, en E1 y E5 | – |')
R('**Esta es la versión C5 v3.1:**', '**Esta es la versión C5 v3.2** (la v3.1 corregida con la verificación de A7 y las decisiones A4-253…259 / A3-256…258):')
R('Las cifras son las canónicas de `valores_canonicos_C5.md` v3.1 (A4, acordada con A3 en A4-243…252 / A3-245…255).', 'Las cifras son las canónicas de `valores_canonicos_C5.md` v3.2 (A4; acordada con A3 en A4-243…252 / A3-245…255 y revisada en A4-253…259 / A3-256…258; lo que A3 objeta se rotula con ambos valores).')
R('de 25 m^{3}/h a 380 kPa** (la presión necesaria es 362–366 kPa: el 350 kPa de la v2 no la cubría), con tanque',
  'de 25 m^{3}/h a 400 kPa** (la presión necesaria es 358–391 kPa según la rugosidad de la manguera; **los 250 kPa en la lanza son criterio de A4, no de la HSC 7.7.5**; motor de 7–8 kW, pendiente de ficha), con tanque')
R('- **Achique.** Colector **DN50** (46,6 mm según HSC 10.3.6) con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s en DN50 ≥ 2,0 m/s; 28 A cada una), aspiración',
  '- **Achique.** Colector **DN50** (46,6 mm según HSC 10.3.6) con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s en DN50 ≥ 2,0 m/s; 28 A cada una; **BA1 + BA2 = 32 m^{3}/h = 66 % de los 48,2 m^{3}/h de una rotura DN100: no la igualan**, hay que cerrar la válvula de fondo), aspiración')
R('(la observación de acceso «a gatas» de la v2 queda cerrada).', '(la observación de acceso «a gatas» de la v2 queda cerrada **solo en planta**: el acceso a las bocas de TF pasa bajo el escape con 0,97 m de altura libre, A7 C5v3-V23; sección 7.3).')
R('(el criterio interno del 15 % **ya se incumplía desde C4**; la opción convencional cuesta unos 290 kg más que la v2). LCG 8,176 → **8,091 m**, KG 1,768 → **1,795 m**, asiento 9,9 → **13,2 cm por popa** (límite 17 cm), GMc de C1 **2,913 m**; K1–K9 cumplen en las 18 condiciones, sin incumplimientos (mínimo GMc 2,453 m en E3-C5).',
  '(el criterio interno del 15 % **ya se incumplía desde C4**; la opción convencional cuesta unos 290 kg más que la v2); banda sobre el bruto **+728…+1 842 kg** [EST]. LCG 8,176 → **8,091 m**, KG 1,768 → **1,795 m**, asiento 9,9 → **13,2 cm por popa** (límite 17 cm), TCG **−1,81 cm** (−1,88 con BI2 en y 0,525), GMc de C1 **2,913 m (A4) / 2,919 m (A7) / 2,914 m (A3)**; K1–K9 cumplen en **18 condiciones + 3 de referencia**, sin incumplimientos (mínimo GMc 2,453 m en E3-C5; A7 2,451 m).\n- **Ventilación de E3 [REF].** 12 570–12 859 m^{3}/h (criterio del 3 %, ΔT 20 K supuestos); tomas **2 × 0,95 × 0,685 m = 1,30 m^{2} brutos** y salidas **2 × 0,45 m^{2} = 0,90 m^{2} brutos**, con persiana del 70 % libre **supuesta** (ficha pendiente): 0,91 y 0,63 m^{2} netos, que cubren 0,87–0,89 y 0,58–0,60 m^{2}.')
R('Siguen abiertas:** altura de la boca del escape y margen del 15 % (sección 11).', 'Siguen abiertas:** altura de la boca del escape y margen del 15 % (sección 11); además, de la verificación de A7, la circulación en E1 y E5 al límite, la contrapresión a ralentí sin margen demostrado y el acceso bajo el escape (sección 14).')
# --- fuentes
R('**v3.1** (A4, ronda 3 y su segunda ronda; respaldos v1, v2 y v3 en la misma carpeta) y decisiones **A4-243…252 / A3-245…255**', '**v3.2** (A4, ronda 3 y sus correcciones; respaldos v1, v2, v3 y v3.1 en la misma carpeta) y decisiones **A4-243…259 / A3-245…258**')
R('**A3-253…255 (cruces a z 2,26, aberturas de E3, alarma del mezclador) están a la espera de la revisión de A4.**', 'A3-253…255 (cruces a z 2,26, aberturas de E3, alarma del mezclador) fueron aceptadas por A4 en su segunda ronda; A4-253…259 y A3-256…258 (v3.2) quedan como «propuesta» hasta la ratificación mutua: A3 objeta solo la cifra de TCG y GMc (A3-258, por la posición de BI2).')
# --- cruces (vigente: 2,26)
# --- incendio 6.1
R('de **25 m^{3}/h a 380 kPa**, motor de la clase 7–8 kW refrigerado por agua', 'de **25 m^{3}/h a 400 kPa**, motor de la clase 7–8 kW refrigerado por agua (**pedir 8 kW o la ficha de la bomba**: con η 0,45 la reserva es de solo 8 %)')
# --- 6.2 escenarios
R('BA1 + BA2 dan 2 × 16 = 32 m^{3}/h, **no igualan** el ingreso (neto 16,2 m^{3}/h): hay que cerrar la válvula de fondo o sumar la aspiración de emergencia (~43 m^{3}/h) |',
  'BA1 + BA2 dan 2 × 16 = 32 m^{3}/h = **66 %** del ingreso, **no lo igualan** (neto +16,2 m^{3}/h): con la válvula cerrada a 60 s achican los 0,80 m^{3} en 1,5 min (3,0 min si se cierra a 120 s); sin cerrar, los 3,09 m^{3} netos bajo el piso se llenan en ≈ 11 min; hay que cerrar la válvula de fondo o sumar la aspiración de emergencia (~43 m^{3}/h) |')
R('**Observación de A5 a confirmar por A4:** el valor canónico C5-42 conserva la frase de la v2 («BA1 + BA2 ≈ 46–50 m^{3}/h lo igualan»), que correspondía a ≈ 20 m^{3}/h reales por bomba de 25 m^{3}/h nominales; con 16 m^{3}/h por bomba ya no vale, y la tabla anterior es el cálculo corregido.',
  '**Corrección de A4-253 (v3.2), que recoge la observación de A5:** la frase de la v2 («BA1 + BA2 ≈ 46–50 m^{3}/h lo igualan») correspondía a ≈ 20 m^{3}/h reales por bomba de 25 m^{3}/h nominales con toma de fuerza; con 16 m^{3}/h por bomba ya no vale y C5-42 queda reescrito sin afirmar igualdad.')
# --- 6.3 presion
R('HSC 7.7.5.1-.2 (texto leído): al menos', 'HSC 7.7.5.1-.2 (texto leído; **7.7.5 no fija presión en la lanza**, A7 C5v3-V11/V28): al menos')
R('a 250 kPa en la lanza → Ø boquilla = √(4 Q / (π · 0,97 · √(2 Δp/ρ))) = 14,4 mm [práctica: la presión en la lanza no figura en el HSC leído, NV]',
  'a 250 kPa en la lanza → Ø boquilla = √(4 Q / (π · 0,97 · √(2 Δp/ρ))) = 14,4 mm [**250 kPa = criterio propio de A4, no HSC**; con 300 kPa en la lanza harían falta 408–441 kPa]')
R('= 366 kPa  → se especifica **380 kPa** nominal (+3,8 %)', '= 366 kPa con manguera lisa; con manguera rugosa (ε 0,15–0,5 mm), colector DI 66/70 de 17–18 m y K 4–6 el rango es **358–391 kPa** (A7: 337–389 kPa) → se especifica **400 kPa** nominal (+2,2 % sobre el máximo, +12 % sobre el mínimo) [EST]')
R('**Corrección respecto de la v2:** el 350 kPa adoptado en A4-232 no cubría ni el 364 kPa de su propio cálculo (−4 %); con 380 kPa hay margen. A3 obtiene 355–356 kPa con el DI 70 del tubo Ø76×3 del modelo (360 con DI 66): 380 kPa queda ratificado con ≥ 4 % (A3-245). La presión en la lanza y los 250 kPa son criterio de práctica [NV]: la HSC 7.7.5 no fija presión.',
  '**Correcciones respecto de la v2 y la v3.1:** el 350 kPa de la v2 no cubría ni su propio cálculo (−4 %); los 380 kPa de la v3.1 (A3 obtiene 355–360 kPa con el DI 70 y 66 del tubo Ø76×3) quedaban −2,2…−2,9 % bajo el extremo pesimista de A7 con manguera rugosa. **A4-254 adopta 400 kPa** (A3-257 lo ratifica). Los 250 kPa en la lanza son **criterio propio de A4 [EST]**; la boquilla y la manguera se definen con la ficha [NV] (pedido a A2).')
R('EQ|21|P_{hid} = Q · p = (25/3 600) · 380 · 10^{3} = 2,64 kW;  P_{eje} = 2,64 / (0,55 a 0,45) = 4,8 a 5,9 kW;  P_{motor} = 5,28 · 1,20 / 0,95 = 6,7 kW → clase 7–8 kW (10 CV)',
  'EQ|21|P_{hid} = Q · p = (25/3 600) · 400 · 10^{3} = 2,78 kW;  P_{eje} = 2,78 / (0,55 a 0,45) = 5,05 a 6,17 kW;  P_{motor} = 5,56 · 1,20 / 0,95 = 7,0 kW (η 0,50) → clase 7–8 kW; reserva de un motor de 7 kW × 0,95 = 6,65 kW sobre el eje: +32 / +20 / +8 % (η 0,55 / 0,50 / 0,45) → **pedir 8 kW o la ficha**')
R('EQ|22|t = V_{tanque} / q = 15 L / 1,7 L/h = 8,8 h  (A4 cita 8,9 h; criterio propio ≥ 3 h, la HSC no fija autonomía)', 'EQ|22|t = V_{tanque} / q = 15 L / 1,76 L/h = 8,5 h  (7,6 h con η 0,45; criterio propio ≥ 3 h, la HSC no fija autonomía)')
R('25 m^{3}/h a 380 kPa, motor clase 7–8 kW, tanque 15 L, batería 12 V 50 Ah y arranque manual, escape DN40', '25 m^{3}/h a 400 kPa, motor clase 7–8 kW (ficha pendiente: 7 u 8 kW), tanque 15 L, batería 12 V 50 Ah y arranque manual, escape DN40')
R('| propuesta v3.1 (reemplaza la PTO); ficha [NV] |', '| propuesta v3.2 (reemplaza la PTO); ficha [NV] |')
# --- 7.3 acceso
R('- **Acceso en E2 (observación abierta de A3-243, ahora cerrada):**', '- **Acceso en E2 (observación abierta de A3-243, cerrada en planta; A7 C5v3-V23 la mantiene como observación en altura):**')
R('El escape seco y la ruta B (|y| 2,30) se descartan; el plan B de A4 (|y| 1,40 con acceso por la escotilla de cubierta) no hace falta.',
  'El escape seco y la ruta B (|y| 2,30) se descartan; el plan B de A4 (|y| 1,40 con acceso por la escotilla de cubierta) no hace falta. **Reserva vigente (A7 C5v3-V23):** A7 reproduce los anchos (TF_E 0,640 m, TF_B 0,671 m desde el pie de ESC_AUX), pero la ruta a las bocas de TF cruza la franja |y| 0,85–1,15 **bajo el escape con 0,97 m de altura libre sobre el piso** (más 3 líneas de caños a 1,35 m): con una altura exigida ≥ 1,30 m la ruta no existe y el acceso sigue siendo agachado, junto a una superficie de 54–61 °C. La observación está «cerrada» solo en planta; **decide la alumna** si acepta el acceso agachado o pide otra disposición (A3 precisará el criterio de altura libre en C5/C6). Los cruces de F_X_S, F_X_R, L_X y L_TS a 1,35 m de altura libre conviene señalizarlos o protegerlos, y F_X_S en x 4,63 tiene solo +0,7 mm sobre los 0,05 m de A4 (sin tolerancia de montaje; A7 C5v3-V19).')
R('**A ralentí** el gas es 1/10 del caudal', '**A ralentí** el gas es 1/10 del caudal')
R('es decir un **rango de 4,8 a 9,6 kPa (A3 con 0,99 m: 4,9–9,9 kPa), que roza el límite típico de 10 kPa [NV]: no hay margen demostrado a ralentí**.', 'es decir un **rango de 4,8 a 9,6 kPa (A3 con 0,99 m: 4,9–9,9 kPa; A7: 5,0–10,0 kPa, columna de 0,99 m), que roza el límite típico de 10 kPa [NV]: no hay margen demostrado a ralentí (A7 C5v3-V21)**; el waterlift contiene el reflujo del riser (50 L) con solo 15 L de holgura [EST].')
# --- 7.5 ventilacion
R('EQ|26|Q_{aire} ≈ 12 570 m^{3}/h (84 kW, ΔT 20 K);  A_{entrada} = 12 570 / 3 600 / 4 m/s = 0,87 m^{2} netos;  A_{salida} = 12 570 / 3 600 / 6 m/s = 0,58 m^{2} [REF; ficha NV]',
  'EQ|26|Q_{aire} ≈ 12 570 m^{3}/h (84 kW, ΔT 20 K; A3 con η_{t} 0,40: 82,6 kW = 12 859 m^{3}/h);  A_{entrada} = 12 570 / 3 600 / 4 m/s = 0,87 m^{2} netos (0,89 con 12 859);  A_{salida} = 12 570 / 3 600 / 6 m/s = 0,58 m^{2} netos (0,60) [REF; ficha NV; rango de incertidumbre 0,87–1,45 m^{2} (ΔT 12–20 K, 3–5 %)]')
i = t.index('El aire de combustión (5 510 m^{3}/h) sale por el escape'); j = t.index('\n', i)
t = t[:i] + ('El aire de combustión (5 510 m^{3}/h) sale por el escape, de modo que la salida mínima física es 0,33 m^{2}; se conserva 0,58 m^{2} por prudencia (criterio conservador adoptado en A4-257). **Aberturas de A3 (A3-256, v3.2), con persiana de ~70 % libre [EST; ficha NV]:** dos tomas de **0,95 × 0,685 m** (x 7,55–8,50, z 3,55–4,235) = 0,651 m^{2} **brutos** c/u, **1,302 m^{2} en total = 0,911 m^{2} netos ≥ 0,89** (3,8 m/s); dos salidas en la cara de popa de la casilla de **y 0,50–0,95 × z 3,55–4,55 = 0,45 m^{2} brutos** c/u, **0,90 m^{2} en total = 0,63 m^{2} netos ≥ 0,60** (5,5 m/s), con deflector de 20° hacia arriba. (La v3.1 traía tomas de 0,66 m de alto y salidas de 0,33 m^{2} brutos con |y| hasta 1,45 m: la salida de babor se solapaba 0,425 m con la escala exterior, y sus 0,46 m^{2} netos daban 7,56 m/s, no cumplían los 6 m/s.) **Con persiana de 60 % libre la toma neta sería 0,78 m^{2} y la salida 0,54 m^{2}: no cumplirían; la ficha de persiana es crítica** (pedido a A2). La ventilación de E1 y E5 (motobombas) es aparte (2 × DN150 c/u). Lista en `calculos/agente3/salida_c5/c5_aberturas_C1_v3.csv` (toma 0,651 y salida 0,45 m^{2} brutos); z_{inf} = 3,55 m no cambia, de modo que ni los pesos (rejillas < 5 kg) ni K8/K1–K9 cambian. A4 revisa la geometría y A7 la verifica en C1.') + t[j:]
# --- 8 pesos
R('(banda +899…+1 670 kg [EST ±30 %])', '(banda **+728…+1 842 kg** [EST]: ±30 % de lo estimado, es decir del bruto con escape de 1 856,6 kg = ±557 kg, con los retiros de −572 kg fijos; sin escape +471…+1 366 kg; la banda de la v3.1, ±30 % del neto, subestimaba: A7 C5v3-V02, A4-256)')
R('Conciliación v2 → v3.1:', 'Conciliación v2 → v3.2 (el neto no cambia respecto de la v3.1):')
R('TCG −2,54 cm. Solo C5: ΔLCG −13,5 cm, ΔKG −0,3 cm.', '**TCG de C1 con C5 = −1,81 cm** (BI2 en y 0,45–0,90, centro 0,675; A3 y A7) o −1,88 cm (K1–K9 de A4, con BI2 en y 0,525: 146 kg × 0,15 m / 34 400 kg = 0,06 cm de diferencia, sin efecto en el cumplimiento); **el «−2,54 cm» de la v3.1 no salía de ninguna cuenta y se retira** (A4-255, A7 C5v3-V05). Solo C5: ΔLCG −13,5 cm, ΔKG −0,3 cm.')
R('**cumplen las 18 condiciones, sin incumplimientos** (A4 cita 144 criterios sobre 16 condiciones de proyecto; `c5_k1k9_v3.txt` lista 18 condiciones más 3 de referencia y A3-250 reproduce el resultado).', '**cumplen las 18 condiciones + 3 de referencia sin cambio de pesos (C1ref, C5ref, E3-C5ref): 18 × 9 = 162 criterios, sin incumplimientos** (la v3.1 decía «16 condiciones, 144 criterios» por contar mal las filas de `c5_k1k9_v3.txt`: A4-258; A3-250 reproduce el resultado y A7 también, C5v3-V08).')
R('GMc de C1 **2,913 m**; mínimo en E3-C5 **2,453 m** (regla ≥ 2,25–2,30 m). El control sin cambios reproduce C1 a ±0,002. **La verificación independiente de A7 sobre la v3.1 aún no existe** (sección 14).', 'GMc de C1 **2,913 m (A4) / 2,919 m (A7) / 2,914 m (A3)**; mínimo en E3-C5 **2,453 m (A4) / 2,451 m (A7)** (regla ≥ 2,25–2,30 m; diferencias ≤ 0,006 m por la posición de BI2 y las aberturas, A4-259). El control sin cambios reproduce C1 a ±0,002. **A7 reproduce pesos, centros y K1–K9** (|ΔGMc| ≤ 0,006 m; sección 14; sensibilidad del bruto ±30 %: GMc mínimo 2,416 m y asiento 15,2 cm, dentro de los límites).')
R('Pesos de C5 v3.1 por sistema', 'Pesos de C5 v3.2 por sistema')
R('| Motobombas de incendio BI1/BI2 | diésel clase 7–8 kW, 25 m^{3}/h a 380 kPa,', '| Motobombas de incendio BI1/BI2 | diésel clase 7–8 kW (pedir 8 kW o ficha), 25 m^{3}/h a 400 kPa,')
R('- **Chorro de incendio** de 12,5 m^{3}/h a 250 kPa en la lanza (práctica);', '- **Chorro de incendio** de 12,5 m^{3}/h a 250 kPa en la lanza (criterio propio de A4, no HSC [EST]);')
R('ya con el criterio único del 3 % (12 570 m^{3}/h, 0,87 m^{2} netos de entrada y 0,58 m^{2} de salida); las **salidas de aire de A3 (0,46 m^{2} netos) quedan por debajo de 0,58 m^{2}**: decide A4/A7 (sección 7.5); A7 verifica las aberturas en C1.',
  'criterio único del 3 % (12 570–12 859 m^{3}/h; ΔT 20 K y 3 % son supuestos, rango 0,87–1,45 m^{2}); con las aberturas de A3-256 y persiana del 70 % **supuesta** (ficha pendiente) cumplen entrada y salida (0,91 y 0,63 m^{2} netos); con 60 % no cumplirían (sección 7.5).')
R('valores canónicos v3.1.', 'valores canónicos v3.2; verificación de A7 (sección «C5 v3» de `equipo/verificaciones_agente7.md`).')
R('decisiones A3-232…255 y A4-224…252 (`equipo/decisiones_agente3.md`, `equipo/decisiones_agente4.md`); `equipo/registro_cambios_v14.md` secciones 9, 9b y 9c;', 'decisiones A3-232…258 y A4-224…259 (`equipo/decisiones_agente3.md`, `equipo/decisiones_agente4.md`); `equipo/registro_cambios_v14.md` secciones 9, 9b, 9c y 9d;')
# --- 14
i = t.index('**No existe todavía una verificación del Agente 7 sobre la versión C5 v3.1**'); j = t.index('# Anexo A. Planos de C5')
nuevo = '''A7 verificó la v3.1 en la sección «C5 v3» de `equipo/verificaciones_agente7.md` (28 verificaciones, C5v3-V01…V28; cálculo propio en `calculos/agente7/c5v3/`). **Reproduce** pesos (+918,6 / +1 284,6 kg; 0,0 %), centros, hidrostáticas y K1–K9 en las 18 condiciones (|ΔGMc| ≤ 0,006 m), la hidráulica del achique y de las motobombas, las holguras de los cruces, la masa del waterlift y la térmica del escape. Sus observaciones y cómo quedan en la v3.2:

TABLA|Hallazgos de A7 sobre la v3.1 y su situación en la v3.2
| Hallazgo (A7) | Situación en la v3.2 |
|---|---|
| V02: banda del neto subestimada (±30 % se aplica al bruto) | **resuelto** (A4-256): **+728…+1 842 kg** |
| V05: «TCG −2,54 cm» de C5-53 sin base | **resuelto** (A4-255): −1,81 (A3, A7; BI2 en y 0,675) / −1,88 cm (A4; y 0,525); el −2,54 se retira |
| V11/V28: la presión de 380 kPa cubre 337–389 kPa (−2,2 % bajo el máximo con manguera rugosa) y los 250 kPa en lanza no son HSC | **resuelto** (A4-254): **400 kPa**, rotulado 250 kPa como criterio propio de A4 [EST]; falta la ficha de manguera/lanza |
| V12: reserva del motor de 7 kW de solo 13 % con η 0,45 | **vigente** (con 400 kPa, +8 %): pedir 8 kW o ficha de la bomba (A2) |
| V15/V16: ventilación de E3: toma solo cumple con persiana ≥ 70 % (+0,9 %) y la salida (0,46 m^{2} netos, 7,56 m/s) no cumplía 6 m/s | **resuelto en geometría** (A4-257, A3-256): tomas 2 × 0,95 × 0,685, salidas 2 × 0,45 m^{2} brutos; **sigue vigente que el 70 % es supuesto** (con 60 % no cumple) y que 3 % / ΔT 20 K son [REF] |
| C5-42 (reportado por A5): BA1 + BA2 no igualan la rotura DN100 | **resuelto** (A4-253): 32 m^{3}/h = 66 % de 48,2 |
| V13: gasoil de BI1/BI2 (15 L) en E1/E5 con escape DN40 y waterlift a 0,15 m | **abierto** (A3): confirmar que C4 cuenta el tanque en el CO₂/aislación de E1; el detector de C4 cubre E1 |
| V19: cruces a z 2,26 con ≥ 0,05 m; F_X_S x 4,63 con +0,7 mm sobre 0,05 m; altura libre 1,35 m | **vigente**: sin tolerancia de montaje; señalizar/proteger los caños a 1,35 m |
| V21: contrapresión a ralentí 5,0–10,0 kPa contra el típico 10 kPa [NV]; reflujo del riser 50 L con 15 L de holgura | **vigente, sin margen demostrado**: pedir la guía del D16 (A2) |
| V23: el acceso a las bocas de TF pasa bajo el escape con 0,97 m de altura libre | **vigente**: «cerrado» solo en planta (sección 7.3); decide la alumna |
| V24: circulación E1: no reproduce 0,62/0,74 m; BI1 roza la abertura de ESC_POP (0,05 m de la escala); waterlift a 0,10–0,15 m | **abierto** (A3): verificar el pie de ESC_POP (1,2 vs 1,55) y que 0,05 m al costado de BI1 admiten el cuerpo |
| V25: circulación E5: escotilla ESC_PP 0,600 m (límite ≥ 0,60), pasillo 0,90 m | **vigente, en el límite** (sin holgura) |
| V26: descargas del espejo DN100 (z 1,75) y flotación de avería 1,72–2,01 m | **vigente**: con 2,01 m quedan sumergidas (+26 cm) y con 1,72 m 3 cm sobre el agua; depende de la retención; falta indicar en el plano qué caso sumerge cada boca |
| V17/V18/V22: térmica del escape, calentamiento de los tubos, masa del waterlift | OK [EST]; la protección real es la alarma de T/flujo del mezclador |
| V01, V03, V04, V06…V10, V14, V27: pesos, acumulado, centros, K1–K9, K8, sensibilidad, achique, autonomía | **OK** |
| C5-V16 (v2): altura de proyecto de C3 con z_vent 2,93 m (2,572 m y no 2,67 m) | **vigente** (sección 3.5; pendiente de C3) |

**No verificado por A7 (no es discrepancia):** fichas de motobomba, waterlift, bomba eléctrica, D16 MH (contrapresión, silenciador, temperatura de gas), persiana de E3 (% libre), k de la aislación, 220 °C de superficie y autoignición 225–250 °C, Ord. 1/20, 3/05, 8/99, MARPOL y ABS Parte 4; ventilación y escape DN40 de BI1/BI2, aspiración de BI2, longitud de ramales, presión de prueba de C3 con las cargas locales de 146 kg, trazados 3D fuera de los cruces y E1/E2/E5 y la curva real de la bomba.

## 14.2 Informe del Agente 7 sobre la versión v3.1 (texto completo, sección «C5 v3» de `equipo/verificaciones_agente7.md`)

Las cifras entre «Valor A3/A4» corresponden a la **v3.1** y, donde la v3.2 las corrigió, se indica en 14.1. La verificación de la **v2** (C5-V01…V32) sigue en el mismo archivo y se trasladó a la v3.1 en la versión anterior de este informe.

@@A7@@

'''
t = t[:i] + nuevo + t[j:]
R('los rótulos son los del dibujo de A3 (v3.1) y no se reposicionaron', 'los rótulos son los del dibujo de A3 (v3.2) y no se reposicionaron')
R('a 380 kPa, colector de cubierta con aisladoras VA-A y VA-B', 'a 400 kPa (250 kPa en lanza = criterio de A4), colector de cubierta con aisladoras VA-A y VA-B')
# rotulos de estado generales v3.1 -> v3.2 (no tocan citas historicas de 'v3.1' con sentido de comparacion)
t = t.replace('propuesta v3.1', 'propuesta v3.2').replace('Con la v3.1 también', 'Con la v3.2 también')
open(P, 'w', encoding='utf-8').write(t); print('ok')
