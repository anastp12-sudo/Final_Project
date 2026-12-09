# Valores canónicos C4 v3 (A4, 2026-12-09) — reemplaza a la v2 (A4-207)

Estado: lo marcado **acordada** es propuesta de A3 (A3-216…221) ratificada por A4 (sin objeción pendiente); lo marcado **propuesta (A3)** son correcciones/aportes de A4 que A3 debe ratificar. Cálculo reproducible: `calculos/agente4/c4_comun.py`, `c4_fondeo.py`, `c4_salvamento.py`, `c4_incendio.py`, `c4_rev_a3_luces.py`, `c4_rev_a3_seguridad.py`, `c4_mastil_modos.py`, `c4_reconciliacion_v3.py`, `c4_k1k9.py` (con `C4_TAG=v3`; motor de C1 sin modificar; control sin cambios reproduce `criterios_condiciones.csv` a ±0,004). Salidas en este directorio (`c4_reconciliacion_v3.txt`, `c4_pesos_v3.json`, `c4_k1k9_v3.{txt,csv}`, `c4_autonomia_v3.json`, `c4_mastil_modos.txt`). Sin regresiones (R² n/a): normativa, geometría y física elemental. [EST] = estimación ±30 % (orden de magnitud, no valor fino); [NV] = no verificado en el repo; [REF] = referencia/orden de magnitud. Ejes: x desde el espejo (+ proa), y + estribor (− babor), z desde la línea base.

## 1. Equipos: fabricante/modelo, especificación, cantidad, masa y centro
| ID | Equipo | Fabricante / modelo y especificación (fuente) | Cant. | Masa [kg] | Centro x / y / z [m] | Estado |
|---|---|---|---|---|---|---|
| C4-01 | Ancla | HHP de astillero (p. ej. Damen/AKF HYT-12, 20–100 000 kg, o Bruce/Pool TW HHP; F64): **90 kg**; dimensiones y poder de agarre [NV] (pedido A2) | 1 | 90 | 19,55 / 0 / 3,05 | acordada, condicionada a Prefectura (un ancla) y a Ana |
| C4-02 | Cadena | Ø12,5 mm grado 1, **96,25 m**; 3,41 kg/m [EST, fórmula de memoria, NV]; B.S. 65,9 kN [NV]; caja 0,974 m³ (ocupa 0,165) | 96,25 m | 328 | 18,5 / 0 / 1,8 | acordada (cond.) |
| C4-03 | Molinete | **Maxwell HWC3500** horizontal, 1 200 W 24 V, tiro 1 590 kg, cadena 10–13 mm, 10 m/min; 515 × 549 × 316 mm, agujeros 260 × 308 (F64) | 1 | 57 | 19,3 / 0 / 3,2 | acordada |
| C4-04 | Estopor + escobén + boza | sin hoja de fabricante [NV]; tubo de cadena Ø114 en x 18,96 con nicho a 19,06; ESC_CAD x 18,20–18,80 | 1 jgo | 23 | 19,8 / 0 / 3,0 | propuesta (A3): geometría A4-202 |
| C4-05 | Estachas + cabo de remolque | poliamida Ø20/22 [NV masa/B.S.]; cabo de remolque B.S. ≥ 65 kN | 1 jgo | 55 | 16,1 / 0 / 1,4 | acordada |
| C4-06 | Bitas/cornamusas | Al: 2 bitas de proa x 17,6 (|y| 1,0) con **brida de 2 ramales** vía guías x 18,5 (|y| 1,25); cornamusas de través x 14,2 y x 6,0; 2 bitas de popa x 2,9; **bitón de popa x 3,7**; las de zonas de embarco (x 17,6; 2,9; 3,7) **abatibles**; **sin bita central x 19,9** | 9 + 4 abat. | 55 + 6 | ≈ 10,0 / 0 / 2,6 | acordada (A3-216) |
| C4-07 | Luces de navegación | L1/L8 tope 5 MN (Lopolight 300-037B 225°, 7 W 24 V, IP68, F66); L4/L5 costado, L6 popa, L7 remolque, L2/L3/L10 todo horizonte, L9 fondeo: 2 MN (4,29 cd), modelo con COLREG/MED [NV: sin hoja de práctico/costado en F66]; 67 W (107 W con práctico), 4,5 A | 10 | incl. en mástil | mástil x 8,30 | acordada (A3-211) con L6/L7 abajo |
| C4-08 | Mástil | tubo Al **Ø193,7 × 5 sin riostras**, abatible; tope z 9,25 (L1 z 9,15 = 6,70 m s/cubierta ≥ BOA 6,55); f₁ 4,9 Hz [EST] | 1 | 30 | 8,30 / 0 / 7,34 | propuesta (A3) |
| C4-09 | Extintores portátiles | Viking 6 kg ABC (9,3 kg, MED; F68) o Gloria PD 6 GA; CO₂ 5 kg tipo Gloria KS 5 (13,5 kg); espuma 9 L (SKA+ 9 PRO) + manta 1,2 × 1,8: **7** (5 polvo 6 kg + 2 CO₂ 5 kg) | 7 | 77 | ≈ 8,0 / 0 / 3,0 | acordada |
| C4-10 | Aislación A-60/A-30 | A-60: Rockwool SeaRox FM 6050 ALU 75 mm, 5,3 kg/m² (un lado); A-30: ISOVER U SeaProtect Slab 66 (LR23165765SF) ≈ 4,0 kg/m²; sobre BH2, BH3, cubierta de E3 (**paneles desmontables en ESC_MOT x 5,3–7,5**), BH1 y cubierta de E2: ≈ 54 m²; tiempo de protección 60/30 min [cuadros HSC 7.4-1/2 NV] | ≈ 54 m² | 385 [EST −30/+40 %] | 7,6 / 0 / 1,9 | acordada |
| C4-11 | CO₂ fijo | HSC 7.7.3.4: 40 % × 48,2 m³ / 0,56 = 34,4 kg por descarga; **2 cilindros de 45 kg** (90 ≥ 68,9 kg por 2 descargas), tara ≈ 70 kg c/u [EST; ficha de cilindro NV]; selectora E3/E2; 2 mandos con llave, aviso 30 s | 2 | 230 | 4,7 / **−2,6** / 3,0 | acordada (A3-218) |
| C4-12 | Cofre de CO₂ | cubierta de popa, babor: **x 4,30–5,10, \|y\| 2,35–2,85, h 1,5 m**, 0,8 × 0,5 m, ventilado, puerta hacia afuera; pasillo central 2,00 m ≥ 0,70 | 1 | 38 | 4,7 / −2,6 / 3,2 | acordada |
| C4-13 | Tuberías, toberas, válvulas, mandos de CO₂ | acero; a E3 por BH2 y a E2 con selectora (detalle C5) | 1 jgo | 30 | 7,5 / 0 / 2,0 | propuesta |
| C4-14 | Detección | humo 7 + térmico E3, E2 + llama E3 + calor E4 + 6 pulsadores + **2 cámaras TV (E3, E2)** + panel 8 zonas con monitor en consola (modelos y masa [NV]); HSC 7.7.1 | 1 jgo | 28 | 9,0 / 0 / 3,0 | propuesta (A3): E3 por texto; E2 criterio A4 |
| C4-15 | Bombas y bocas | 2 motobombas (PTO + eléctrica) ≥ 25 m³/h, **3 bocas** (x 5,9 y +1,9; x 13,4 y +1,9; x 1,8 y −1,9), mangueras 2 × 15 m; PTO del D16 [NV] | 1 jgo | 85 + 25 | 7,5 / 0 / 1,4 (mang. 9,0 / 0 / 2,8) | propuesta |
| C4-16 | Equipos de bombero | 2 (analogía HSC 7.10) | 2 | 45 | 9,5 / 0 / 3,4 | propuesta |
| C4-17 | Balsa | Survitec Zodiac 12 pers. throw-over-board SOLAS A/B, contenedor MK14 1 156 × 612 × 584 mm, 108 kg (126 kg con caja/cuna del fabricante; F70); zafa hidrostática; **1** (Ord. 4-17 Ag. 3: 100 %); 2 balsas = +126 kg: decide Ana | 1 | 126 | 15,4 / **−1,95** / 3,0 | acordada (técnica) |
| C4-18 | Cuna elevada + rampa | **cuna elevada 0,25 m a babor, x 14,75–16,0, \|y\| 1,60–2,30; rampa 0,80 m a 15° hasta \|y\| 3,07 por el portillo x 14,8–16,0**; fuerza de lanzamiento 45–57 kgf (μ 0,1–0,2) | 1 | 20 [EST] | 15,4 / −1,95 / 2,9 | acordada (A3-217) |
| C4-19 | Escalas de embarco | **2 × 3,0 m** (L ≥ 1,75 + 0,75 + 0,15 + 0,40 = 3,05; 10 peldaños); una por portillo + 2 portillos con cadena/pestillo | 2 | 12 + 4 | 15,0 / 0 / 2,9 | propuesta (A3) (A3 usa 2 m) |
| C4-20 | Chalecos / aros / pirotecnia | 17 chalecos SOLAS 150 N (Lalizas, 1 kg [EST]); 4 aros (2 con guindola con luz y humo); 6 cohetes + 6 bengalas + 2 fumígenas (Ord. 3/18 1.4 mínimo 3/4/2) | 17 / 4 / 14 | 17 + 18 + 6 | ≈ 8–12 / 0 / 3,2–3,6 | propuesta (A3) en cantidades |
| C4-21 | Radio-salvamento | EPIRB 406 McMurdo/Orolia SmartFind G8 (0,71 kg; zafa 1,075 kg; F70) 1; **SART 2**; VHF portátil 2; reflector orientable 360°; botiquín/megáfono/linternas/bichero 12 kg | 1 jgo | 8,4 + 12 | ≈ 11 / 0 / 3,4–5,0 | propuesta (A3) |
| C4-22 | Dispositivo articulado de recuperación | tipo articulado (Ord. 4-17 6.1; catálogo [NV]); **C0 ya lo tenía (45 kg)**; reflector 25 m | 1 | 45 | 6,2 / 0 / 3,1 | acordada (A3-220) |

## 2. Pesos, centros y estabilidad (C1 plena carga con el margen de 3,73 t absorbiendo; Δ 34,404 t sin cambio)
| ID | Variable | Valor canónico | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C4-30 | **Peso neto C4 vs C0 v14** | **+981 kg** (fondeo/amarre +264, salvamento −7, incendio +693, mástil/luces +30, ver puente en A4-213) = **26 % del margen** (quedan 2,75 t = 11,1 % de la rosca sin margen 24,88 t; criterio interno 15 %) | `c4_reconciliacion_v3.txt` | propuesta (A3 ratifica la cifra) |
| C4-31 | Cifra de A3 y de A4 antes | A3 +957 kg; A4 v2 +1 152 kg: **ninguna es canónica** | A4-213 | – |
| C4-32 | Cambio de LCG / KG / asiento | **LCG 8,176 → 8,211 m (+3,52 cm)**; **KG 1,768 → 1,798 m (+3,03 cm)**; asiento +1,37 cm por proa (**9,9 → 8,5 cm por popa**, límite 17); TCG +0,66 → **−2,19 cm** (motor C1) | `c4_pesos_v3.json`, `c4_k1k9_v3.txt` | propuesta |
| C4-33 | GMc (motor C1, con asiento) | C1 **2,833 m** (v14 2,886); mínimos: **E3-C5 2,377**, C7 2,425, E1-C5 2,442, C5 2,450 (regla ≥ 2,25–2,30: cumple) | `c4_k1k9_v3.txt` | propuesta |
| C4-34 | Escora estática en C1 | 0,44° a babor (TCG −2,19 cm / GMc 2,833); K9 (≤ 5°) mínimo +2,90° en I1 | idem | propuesta |
| C4-35 | **K1–K9 (18 condiciones, variante A, mástil 1,6 m² a z 7,0)** | **CUMPLEN TODAS.** Peores márgenes: K1 +2,227 (E3-C5; v14 +2,282); K2 +0,509 (E3-C5); K3 29,0° (C1); K4 +0,167; K5 +0,108; K6 +0,270 (E3-C5); **K7 +0,193 (C7; v14 +0,227)**; K8 +34,7° (C1, thf 74,7°); K9 +2,90 (I1) | `c4_k1k9_v3.csv` | propuesta |
| C4-36 | Si el margen NO absorbiera | Δ 35,385 t (+2,85 %), T +1,28 cm, dKG +2,90 cm, dLCG +5,09 cm | `c4_reconciliacion_v3.txt` | informativo |
| C4-37 | **Autonomía a 21 kn [REF/orden de magnitud]** | **367 MN totales = 306 MN con reserva de 20 %** (exigencia: 300 MN + 20 % = 360 MN: **cumple +1,9 %**; reserva real sobre 300 MN 22,3 %); si el margen no absorbe: 356 MN (reserva 18,8 %: cumple 300 MN con reserva ≥ 10 %, **no** alcanza el 20 % de convención) | A4-215; `c4_autonomia_v3.json` | propuesta |
| C4-38 | Carga eléctrica de luces (C5) | 67 / 107 W; 12 h = 1,28 kWh (HSC 12.7.3) | A3-211 verificado | a C5 |

## 3. Luces, mástil, seguridad (resumen de decisiones)
| ID | Variable | Valor canónico | Estado |
|---|---|---|---|
| C4-40 | Mástil/luces | tope z 9,25; L1 z 9,15 (6,698 m ≥ 6,55); L2 8,65; L3 6,55; L8 7,10; 8,05/8,15 superados; alcances tope 52,3 cd, resto 4,29 cd | acordada |
| C4-41 | **L6 (popa) y L7 (remolque)** | **L6 z 3,75 → 4,15** (el cofre de CO₂ de z 3,97 tapa el sector de popa a ≈ 27–36° de babor); **L7 a 2,00 m de L6 = z 6,15** (A3: 4,75; Anexo I 2(i) [NV literal]) | propuesta (A3) |
| C4-42 | Cuña de lámparas L1/L8/L4/L5 | −2° (proa-abajo): margen de cabeceo 1,0° → 3,0° (trim dinámico 3,99°) | propuesta (A3) |
| C4-43 | Mástil: estructura (a C3) | Ø193,7 × 5 sin riostras: f₁ 4,9 Hz [EST] frente al eje 12,4–12,8 Hz y paso de pala 49,8 Hz; σ de viento < 27 N/mm²; con riostras laterales f₁ cae entre 8 y 16 Hz según k y altura (puede caer en la ventana del eje 10,0–15,4 Hz) | propuesta (A3, C3) |
| C4-44 | E2/tanques (HSC 7.5.2) | TF integrales x 2,5–5,15; BH2 a 0,35 m (cofferdam ventilado); E3 único espacio A de propulsión; E2 = A para detección/extinción, B para tanques; plan B (A-60 en caras de TF, +84 kg) solo si Prefectura la califica A | acordada (consulta a Prefectura) |
| C4-45 | Evacuación | 174,9 s pesimista (margen 5,1 s) sin cambio; el nuevo puesto de reunión (x 14,0–16,0, y −1,50…+0,45 = 3,90 m² ≥ 3,85) y el punto de la prueba (14,0; −1,375) dentro | acordada |
| C4-46 | Calado aéreo | 9,25 m s/l.b. = 8,28 m s/flotación; abatido 5,8 m | informativo |
