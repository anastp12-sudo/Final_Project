# Valores canónicos C4 (A4, 2026-12-09) — propuesta hasta ratificación de A3

Fuente de cálculo (reproducible): `calculos/agente4/c4_fondeo.py`, `c4_salvamento.py`, `c4_incendio.py`, `c4_rev_a3_luces.py`, `c4_rev_a3_seguridad.py`, `c4_k1k9.py` (motor de C1 sin modificar). Salidas en este directorio. Sin regresiones (R² n/a): normativa, geometría y física elemental; todo lo rotulado [EST] es estimación ±30 % (orden de magnitud) y [NV] no verificado. Valores de C0–C3 **sin cambio** salvo lo indicado.

| ID | Variable | Valor canónico C4 | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C4-01 | Mástil: tope / L1 (tope) / L2 / L3 / L8 | **z 9,25 / 9,15 / 8,65 / 6,55 / 7,10 m** (L1 = 6,698 m s/cubierta ≥ BOA 6,55; margen +0,148 m) | A3-211 recalculado: `c4_rev_luces.txt` §1–2 | ratificada (A4) |
| C4-02 | Mástil 8,05 / 8,15 | **superados** (5,60 / 5,70 m s/cubierta < 6,00: NO CUMPLEN) | `c4_rev_luces.txt` §1 | – |
| C4-03 | Alcances (L 21 m, Regla 22) | **tope 5 MN = 52,3 cd; costado/popa/remolque/todo horizonte 2 MN = 4,29 cd** | Anexo I 8 (F65) | ratificada |
| C4-04 | Luces: separación L6–L7 (popa/remolque) | **2,00 m** (A3: 1,00 m) [NV: texto Regla 24 / Anexo I 2(i)] | `c4_rev_luces.txt` §2 | propuesta (A3) |
| C4-05 | Cuña de montaje de lámparas L1/L8/L4/L5 | **−2° (proa-abajo)**: margen de cabeceo a 21 kn 1,0° → 3,0° (trim 3,99°) | `c4_rev_luces.txt` §5 | propuesta (A3) |
| C4-06 | Mástil: peso y centro | **+25 kg [EST] en x 8,30, z 7,34**; tubo Al Ø168,3×5 (6,82 kg/m); σ pie 27 N/mm² ≪ 100; f₁ 4,8 Hz [EST] (rige la rigidez: riostras a C3) | `c4_rev_luces.txt` §7 | propuesta |
| C4-07 | Área de viento del mástil (K7) | 1,5 m² a z 7,0 (antes 1,0 m² a z 6,2): lw₁ C1 14,22 → 14,83 cm | `c4_rev_luces.txt` §6 | propuesta |
| C4-08 | Fondeo adoptado (A4-192, sin cambio) | **1 ancla HHP 90 kg + 96,25 m cadena Ø12,5 gr. 1**; EN 50,6 (UA3); caja 0,974 m³ (necesario 0,165) | A4-191…193 | propuesta (A3/Ana) |
| C4-09 | Tubo de cadena / ESC_CAD | tubo Ø114 en x 18,96 (nicho a 19,06); ESC_CAD x 18,20–18,80 (separación 0,10 m); hoy solape 0,027 m | `c4_rev_seg.txt` §7 | propuesta (A3) |
| C4-10 | Remolque | cabo BS ≥ 65 kN; bitón x 3,7 Ø193,7×8 (78 kN: σ 75); bitas 9/10 de proa con pie de gallo Ø168,3×8 (45 kN c/u: σ 58) | A4-194; `c4_rev_seg.txt` §7 | propuesta |
| C4-11 | Extintores | **7** (2 CO₂ 5 kg + 5 polvo 6 kg: A3-213) ≥ 5; ≥ 1 por entrada (3 entradas, ≤ 0,6 m) | HSC 7.7.4; `c4_rev_seg.txt` §1 | ratificada |
| C4-12 | Detección | **7 humo + 4 calor/llama (E3 llama + térmico, E2 térmico, E4) + 6 pulsadores + 2 cámaras TV (E3, E2) + panel**; A3 no tenía térmico E2/E3 ni TV (HSC 7.7.1) | `c4_rev_seg.txt` §2 | propuesta (A3) |
| C4-13 | CO₂ fijo | **2 × 45 kg (90 kg ≥ 68,9 kg por 2 descargas)**; recipientes en cofre de cubierta de popa, babor, x 4,2–5,1, \|y\| 1,9–2,5 (**fuera de E2**; la batería en E2 de A3-213 no cumple 7.7.3.3.11); mando remoto en consola; sin descarga automática | A4-198; `c4_rev_seg.txt` §4 | propuesta (A3) |
| C4-14 | Bocas contra incendio | **3** (x 5,9 y +1,9; x 13,4 y +1,9; x 1,8 y −1,9); 2 bocas ya dan doble cobertura 115/115 puntos | HSC 7.7.5; `c4_rev_seg.txt` §3 | propuesta |
| C4-15 | Salvamento (11 personas) | 1 balsa 12 pers. (126 kg con cuna); 17 chalecos; 4 aros; 6 cohetes + 6 bengalas + 2 fumígenas; EPIRB 1; **SART 2**; VHF port. 2; dispositivo articulado (H1 0,12 t) | Ord. 4-17 Ag. 3; F69/F70 | propuesta (Ana: 1 vs 2 balsas) |
| C4-16 | Embarco | francobordo en x 15,3: **1,693–1,746 m** (v14: C1 1,722) > 1,5 m → **2 escalas de 3,0 m** (una por portillo) | HSC 8.7.5; `c4_rev_seg.txt` §6 | propuesta |
| C4-17 | Evacuación | 174,9 s pesimista (margen 5,1 s) **sin cambio**; la prueba termina en el puesto de reunión (no incluye embarco a la balsa) | A3-109; Ord. 4-17 4.6.2.11 | ratificada |
| C4-18 | Pesos C4 vs C0 (neto) | **+1 152 kg** (fondeo +258, salvamento −83, incendio +937, A3-211…214 +39); **31 % del margen de 3,73 t** (quedan 2,58 t = 10,4 % de la rosca; criterio interno 15 %) | `c4_rev_seg.txt` §8 | propuesta (A3 ratifica) |
| C4-19 | Efecto sobre C1 plena (margen absorbe; Δ 34,404 t sin cambio) | LCG 8,176 → **8,158 m**; KG 1,768 → **1,790 m** (+2,18 cm); **TCG +0,66 → −1,03 cm**; GMc 2,886 → **2,876 m** (motor); asiento +0,7 cm por popa (9,9 → 10,6 cm, límite 17) | `c4_k1k9.txt` | propuesta |
| C4-20 | K1–K9 con C4 | **CUMPLEN en las 18 condiciones** (variante A); peor: K7 C7 +0,203 (antes +0,227), K1 E3-C5 +2,268, K8 C1 +34,3° (thf 74,3°), K9 I1/E3-C5 +2,66/+4,10 | `c4_k1k9.csv` (control sin cambios reproduce el publicado a 4 decimales) | propuesta |
| C4-21 | GMc mínimo (regla ≥ 2,25–2,30) | C7 **2,468 m**, C5 2,493 m | `c4_k1k9.txt` | propuesta |
| C4-22 | Autonomía a 21 kn [REF] | con margen que absorbe: **367 / 306 MN (reserva 20 %)**, igual que v14 (banda 363–381 / 302–317); **si el margen NO absorbe (Δ +1,15 t): 355 / 296 MN, −1,4 % vs 360 → NO cumple** (R +3,5 %) | `c4_rev_seg.txt` §9; A4-176 | propuesta |
| C4-23 | Carga eléctrica de luces (C5) | 67 W navegando / 107 W con práctico = 4,5 A a 24 V; 12 h = 1,28 kWh (HSC 12.7.3) | A3-211 [EST], verificado ×1 | a C5 |
| C4-24 | Calado aéreo | tope 9,25 m s/l.b. = 8,28 m s/flotación (antes 7,07); abatido 5,8 m | `c4_rev_luces.txt` §8 | informativo |

Rótulos: pesos de C4 [EST ±30 %: orden de magnitud]; autonomía [REF/orden de magnitud] (escala por R de Savitsky acotado); frecuencia del mástil [EST]; extintores/CO₂/aislación: cantidades por norma (HSC 7.7.x [V-local]), masas de catálogo F68 [V-web].
