# Valores canónicos C5 v1 — Sistemas auxiliares de máquinas (A4, 2026-12-10) — TODO en estado **propuesta** (A3 ratifica y hace arreglo + 4 planos)

Base: diseño v14 + C4 v3.1 (+1 042 kg; `calculos/agente4/c4_salida/valores_canonicos_C4.md`), 2 × Volvo D16 MH 551 kW @ 1 900 rpm + ZF 2050 A, tanques de `calculos/agente3/salida_c04/tanques_c04_A3.csv`.
Cálculo reproducible (desde `calculos/agente4/`): `python3 c5_01_combustible.py && python3 c5_02_refrigeracion.py && python3 c5_03_lubricacion.py && python3 c5_04_achique_lastre_incendio.py && python3 c5_05_pesos.py && python3 c5_k1k9.py` (el último ~4 min, 4 procesos; usa el motor de C1 sin modificar). Salidas en `c5_salida/`. Sin regresiones (R² n/a: ninguna regresión usada). Etiquetas: **[V-local]** leído en el repo; **[NV]** no verificado (norma o ficha que no está en el repo); **[EST]** ±30 %; **[REF]** orden de magnitud; "práctica" = buena práctica sin fuente en el repo (no es requisito).
Fichas: no existen F75+ en `fuentes/`; web (2026-12-10) solo dio para el D16 MH: sfoc 196–215 g/kWh, PCI 42 700 kJ/kg, ρ ref 840 kg/m³ y alternador 24 V/110 A (pubs.volvopenta.com/publications/47708488 y /47706705); **sin** calor cedido, caudales de combustible/agua de mar, volumen de cárter, depresión admisible ni toma de fuerza → lo que depende de eso es [NV]/[EST] con sensibilidad.

## 1. Combustible (C5.1)
| ID | Variable | Valor | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C5-01 | Auxiliares | **No hay motor auxiliar ni grupo** (C0-15): el "combustible de auxiliares" es la carga de los 2 alternadores 24 V/110 A (1,9 + 0,08 kW) = +0,7 L/h (+0,28 %) | `c5_01` §1; Ord. 4-17 4.9.4 | propuesta |
| C5-02 | Consumo | MCR **139,4 L/h por motor**; servicio 21 kn **247,1 + 0,9 = 248 L/h = 11,80 L/MN** [REF] | `c5_01` §1 | propuesta |
| C5-03 | Autonomía 300 MN | necesario 3 541 L; con reserva 20 %: **4 249 L ≤ 4 315 L útiles (+1,6 %)**; **366 MN totales / 305 con reserva 20 %** [REF/orden de magnitud] | `c5_01` §1 | propuesta |
| C5-04 | Tanques | los 2 TF integrales de C0 (2 × 2 157 L útiles) **hacen de almacenamiento y de servicio: sin tanque diario** (gasoil PI > 60 °C, sin calefacción ni separador; cada motor aspira de su banda con selector cruzado) | HSC 7.5.3 habla de tanques "de almacenamiento, decantación o uso diario"; ninguno obliga a uno de servicio [V-local] | propuesta |
| C5-05 | Cañerías | tubo inox 316L **Ø22×2 (DI 18)**, v **0,65 m/s** a 600 L/h por motor [EST caudal; 0,33–0,98 m/s con ×0,5…×1,5]; flexibles solo al motor (aprobados, HSC 10.2.4.9) | `c5_01` §3; HSC 7.5.4, 10.2.2 [V-local] | propuesta |
| C5-06 | Depresión en la entrada del motor | 0,18 bar (prefiltro limpio) / 0,33 bar (sucio) vs límite D16 [NV]: elevadora eléctrica 24 V por línea **solo si la ficha pide < 0,3 bar** (masa contada) | `c5_01` §3 | propuesta (pedido A2) |
| C5-07 | Filtros | prefiltro/separador de agua **duplex** conmutable (10–30 µm, ≥ 900 L/h) por motor en E2 z ≈ 0,95; fino del motor | práctica | propuesta |
| C5-08 | Retorno y temperatura | retorno 461 L/h por motor (+25 K [EST]) = 5,4 kW al tanque → combustible **+19 K** sobre el ambiente (44 °C con 25 °C); con 2 motores en un tanque **+37 K (62 °C)**: **sin enfriador**, **prohibida la alimentación cruzada prolongada**; enfriador de placas previsto si la ficha lo pide | `c5_01` §4 [EST: +25 K y U supuestos] | propuesta |
| C5-09 | Cierre rápido (HSC 7.5.3) | **4 válvulas** (suministro y retorno de cada tanque) en la tapa del tanque, mando por cable a caja en cubierta de popa x ≈ 5,6, y pulsador "parada de emergencia de combustible" en timonera | HSC 7.5.3, 10.2.4.5 [V-local] | propuesta |
| C5-10 | Conexiones | todas por la tapa (aspiración a 25 mm del fondo, retorno 100 mm bajo la tapa); **sin conexión en el fondo del casco**; purga de lodos por bomba manual | HSC 10.2.4 | propuesta |
| C5-11 | Trasiego | bomba 24 V 30 L/min (1,8 m³/h), tubo Ø28×1,5 (DI 25) v 1,02 m/s; 1° de escora = 0,73 t (862 L) de desbalance entre TF; 700 L en 23 min | `c5_01` §5 | propuesta |
| C5-12 | Llenado / venteo | llenado DN50 a 250 L/min (v 1,96 m/s) por banda, con retención; **venteo/rebose DN50** (1,0 × área de llenado): presión sobre la tapa 16,8 kPa (2,0 m de gasoil; **> la regla de C3 que asume boca a z 2,93**: A3/C3 lo verifican); alarma de nivel 95 % | `c5_01` §6; HSC 10.2.4.8 | propuesta |
| C5-13 | Cabezas de venteo | **|y| ≤ 2,0** (φ de inundación 44,5° con z 2,93; en el borde |y| 2,9 serían 33° < 40°): ubicarlas sobre el borde interior del tanque o más altas | `c5_01` §6 | propuesta (A3, A7: lista de aberturas de C1) |
| C5-14 | Sondeo | transmisor hidrostático por tanque + tubo recto de cubierta con tapón; ninguno termina en E2/E3 | HSC 10.2.4.7 | propuesta |
| C5-15 | Masa | **129 kg** (x 5,01, z 1,35), incl. 7 kg de gasoil en tuberías | `c5_01` §8 | propuesta [EST] |

## 2. Refrigeración (C5.2)
| ID | Variable | Valor | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C5-20 | Configuración | circuito **cerrado agua-glicol 50 %** en cada motor con intercambiador de calor, **agua de mar abierta** (bomba del motor) → postenfriador / intercambiador / enfriador de aceite del ZF → descarga; keel cooler **descartado** (29 m² por motor = 72 % del fondo mojado entre los dos) | `c5_02` §2 | propuesta |
| C5-21 | Calor cedido al mar | **375 kW por motor** (camisa+aceite 0,40 P, postenfriador 0,25 P, reductor 0,03 P: **fracciones de práctica, ±25 %; ficha NV**) | `c5_02` §1 | propuesta [EST] |
| C5-22 | Caudal de mar | nominal **41 m³/h** (ΔT 8 K; 0,075 m³/h/kW); **de diseño 51,5 m³/h (14,3 L/s) por motor** (+25 %); el real lo da la bomba del motor [NV] | `c5_02` §2 | propuesta [EST] |
| C5-23 | Cañerías de mar | **DI 102 (4")**: v 1,75 m/s a +25 % (≤ 2,0 aspiración); DI 89 daba 2,30 (no cumple el criterio de práctica); aspiración 0,89 m c.a., descarga 0,92 m c.a.; carga total de tuberías 3,0 m c.a. | `c5_02` §3 | propuesta |
| C5-24 | Tomas de fondo | **2 cajones de mar** de Al (SC_E, SC_B) en x 6,10–6,60, |y| 0,15–0,50 (hueco bajo el piso ≥ 0,49 m), rejilla **230 × 230 mm** (neta ≥ 3,0 × el tubo), **válvula de fondo de bronce DN100** con aislación dieléctrica y vástago hasta el piso, colador de cesto; derivación DN65 a incendio/achique | Ord. 5/03 Ap. I 1.3.13 [V-local]; HSC 10.3.9 | propuesta |
| C5-25 | Descargas | **2 × DN100 por el espejo** a y ±0,50, **z 1,75** (0,74 m sobre la flotación; **φ = 56° > 40°**), bucle interior a z 2,20, válvula de retención de cierre positivo con indicador + chapaleta; sin descargas ni tomas en x 0–3,0 (hélices/túnel) | Ord. 5/03 1.3.13 a) [V-local] | propuesta |
| C5-26 | Ejes paralelos / túnel | líneas de mar a y ±0,45–0,50 (sin cruzar los ejes y ±1,10), tendido aéreo z 1,6–2,2 sobre BAT en E2; derivación DN12 (5 L/min [EST]) al sello de BH2; arbotante lubricado por agua | `c5_02` §4 | propuesta |
| C5-27 | Dato para A3 (no pedido) | aire de combustión 2 755 m³/h por motor; ventilación de E3 **8 380 m³/h** (ΔT 20 K, 2 % del combustible como calor) → **0,58 m² netos** de entrada a 4 m/s [REF] | `c5_02` §5 | propuesta [REF] |
| C5-28 | Masa | **456 kg** (x 5,75, z 1,25) incluyendo 105 kg de agua de mar en mangueras y 127 kg de glicol | `c5_02` §6 | propuesta [EST] |

## 3. Lubricación (C5.3)
| ID | Variable | Valor | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C5-30 | Volúmenes | cárter D16 **50 L + filtros 8 L** por motor, ZF 2050 A **20 L** [EST; fichas NV]: primera carga 156 L = 137 kg | `c5_03` §1 | propuesta [EST] |
| C5-31 | Reserva y usado | consumo 300 MN: 5–16 L (0,3–1,0 g/kWh); cambio de UN motor + reductor = 70 L ≤ 118 L (limpio 59 %, sucio 66 % con filtros); ambos = 140 L (118 % del sucio: en 2 tandas) | `c5_03` §1 | propuesta |
| C5-32 | Trasiego | bomba 24 V reversible 10 L/min + manual; líneas Ø20×2 (v 0,83 m/s; dp 15–83 kPa de 70 a 15 °C); manifold de 5 válvulas; descarga **a tierra** | `c5_03` §2 | propuesta |
| C5-33 | Normas | HSC 10.2.5: tanques de aceite < 500 L sin válvulas remotas; 7.5.2: aluminio aceptado en cárter/filtros; Ord. 4-17 4.7: alarmas baja presión de aceite / alta temp. de agua (timonera + E3) e instrumentos | HSC 10.2.5, 7.5.2; Ord. 4-17 4.7 [V-local] | propuesta |
| C5-34 | Masa | **191 kg** (de los cuales 137 kg de aceite) (x 6,92, z 1,01) | `c5_03` §4 | propuesta [EST] |

## 4. Achique, lastre, incendio (C5.4)
| ID | Variable | Valor | Fuente / cálculo | Estado |
|---|---|---|---|---|
| C5-40 | Colector de achique | **d = 25 + 1,68 √(L(B+D)) = 46,6 mm → DN50 (DI 50)**; cada bomba ≥ 14,1 m³/h (2 m/s); ramales E2/E3 DI 40, E1/E4/E5 DI 32, E6 DI 25 (con retención y colador) | HSC 10.3.5–10.3.7, 10.3.15 [V-local] | propuesta |
| C5-41 | Bombas | BA1/BA2 autocebantes **25 m³/h a 3,5 bar** por toma de fuerza de cada motor (mismas que incendio, HSC 10.3.4); BA3 electrobomba de emergencia **24 V 10 m³/h** en E1 (1,55 kW, 64 A); BA4 membrana 1,2 m³/h para sentinas de servicio → separador 15 ppm → SENTINAS_LODOS; aspiración de emergencia de E3 DN65 (10.3.8) | HSC 10.10.1, 10.3.8 [V-local] | propuesta (PTO del D16: NV) |
| C5-42 | Escenarios | rotura de manguera DN100 junto a la válvula: **48 m³/h** (carga 0,38 m): en 60 s sube a z 0,34 (piso 0,70); BA1+BA2 (≈ 46–50 m³/h) lo igualan; falla de cierre de eje 3,1 m³/h por eje; → alarma de E3 en 2 etapas, válvulas accesibles | `c5_04` §2 (criterio propio, no reglamentario) | propuesta [EST] |
| C5-43 | Alarmas | nivel alto de sentinas en E1, E2, E3 (×2), E4, E5, E6 (HSC 10.3.12) en panel único | HSC 10.3.12 | propuesta |
| C5-44 | **Lastre** | **NO APLICA**: sin tanques ni bombas de lastre (+1 t = +1,18 kN ≈ +21 kW ≈ 2 % de potencia con autonomía justa; GMc ≥ 2,368 m y K1–K9 cumplen sin lastre; la escora se gobierna con el trasiego de combustible) | HSC 10.4 [V-local]; `c5_04` §3 | propuesta |
| C5-45 | Incendio: bombas | 2 × 25 m³/h (HSC 7.7.5) a **350 kPa**: boquilla Ø14,4 mm a 250 kPa [práctica], manguera Ø38 15 m (59 kPa), colector DN65 (v 2,03 m/s, 19 kPa), elevación 21 kPa; **4,4 kW al eje por bomba** (22 N·m a 1 900 rpm): electrobomba inviable (216 A) | `c5_04` §4 | propuesta (PTO NV; alternativa motobomba diesel: decide Ana) |
| C5-46 | Incendio: colector | DN65 Al (o CuNi con bridas dieléctricas) desde BA1/BA2 a H1 (x 5,9), H3 (x 1,8), H2 (x 13,4) + 3 mangueras Ø38 × 15 m con lanza de doble efecto; BA3 alimenta el mismo colector (fuego en E3 detiene ambos motores) | HSC 7.7.5; cobertura ya verificada en C4 | propuesta |
| C5-47 | CO₂ | sin cambio (C4): 2 × 45 kg, 34,4 kg por descarga, cofre x 4,3–5,1 y −2,35…−2,85; caudal mínimo 0,244 kg/s (85 % en 2 min); tuberías DN20 Sch 80 y toberas con el programa del fabricante [NV] | C4-11…13; HSC 7.7.3.4 | acordada (C4) |
| C5-48 | Masa achique + incendio | **394 kg** (x 6,50, z 1,39) incl. 77 kg de agua en el colector (cargado) | `c5_04` §6 | propuesta [EST] |
| C5-49 | Cargas eléctricas de C5 | continua **80 W** (+12 W de BA4) → total medio 1,99 kW ≪ 6,2 kW (2 × 28 V × 110 A); emergencia +1,55 kW (BA3) = 3,5 kW: cumple | `c5_04` §5 | propuesta |

## 5. Pesos y estabilidad (regla de pesos; motor de C1 sin modificar)
| ID | Variable | Valor | Fuente | Estado |
|---|---|---|---|---|
| C5-50 | Bruto C5 | combustible 129 + refrigeración 456 + lubricación 191 + achique/incendio 394 = **1 171 kg** (de los cuales **≈ 487 kg son fluidos**: agua de mar, glicol, aceites, gasoil en tuberías, agua del colector) | `c5_05_pesos.txt` | propuesta [EST ±30 %] |
| C5-51 | Neto vs C0 + C4 v3.1 | 1 171 − 462 (C0 "tuberías y fluidos" 0,40 + 0,066 t, ya en rosca) − 110 (C4-15 se rehace) = **+599 kg** [banda +419…+778]; los fluidos de motor reales (264 kg) superan los 66 kg de C0 en +198 kg (el peso seco de ficha no incluye fluidos [NV]) | idem | propuesta |
| C5-52 | Acumulado C4 + C5 | **+1 641 kg = 44 % del margen de 3,73 t**; quedan **2,09 t = 8,4 % de la rosca** (criterio interno 15 %: **ya incumplido desde C4 (10,8 %)**, decide Ana) | idem | propuesta |
| C5-53 | Centros (margen absorbe, Δ fijo) | LCG 8,176 → **8,162 m** (C4 solo 8,226: C5 pesa a popa, x ≈ 6); KG 1,768 → **1,793 m**; asiento 9,9 → **10,4 cm por popa** (límite 17); TCG −2,85 cm | idem | propuesta |
| C5-54 | **K1–K9 (18 condiciones, motor C1, mástil v3)** | **CUMPLEN TODAS (144 criterios, 0 incumplimientos).** Peores márgenes: K1 +2,262 (E3-C5; C4 +2,218), K2 +0,514, K3 29,0° (C8), K4 +0,169, K5 +0,109, K6 +0,273, K7 +0,196 (C7), K8 +34,3° (C1), K9 +2,93 (I1). GMc C1 2,870 m; mínimo E3-C5 2,412 m (regla ≥ 2,25–2,30). Control sin cambios reproduce C1 a ±0,004. Las aberturas nuevas (descargas 56°, cabezas de venteo ≥ 44,5°) bajarían K8 a ≥ +4,5°: cumple | `c5_k1k9.txt/.csv` | propuesta |
| C5-55 | Si el margen NO absorbiera | Δ +1 641 kg (+4,77 %), T +2,15 cm, KG +2,33 cm; autonomía 349 MN (16,4 % de reserva sobre 300) [REF] | `c5_05` | informativo |

## 6. Pendientes [NV] para Ana (no leídos; no se dan por leídos)
1. **Ord. 1/20, 3/05 (lucha contra incendio; derogó el Ag. 3 de la 4-17), 8/99 (lucha contra inundación; capacidad de achique/bombas portátiles) — texto completo.** Todo C5.4 se contrastó solo con HSC/NGV 2000 y ABS HSC (7/2/3 pruebas).
2. **MARPOL 73/78 Anexos I (sentinas, separador 15 ppm < 400 GT, aceite usado), IV (toilette A3: descarga con retención/bypass a > 12 MN), V; reglas de descarga de hidrocarburos** (Prefectura/REGINAVE). Se propone circuito sin descarga al mar de sentinas de servicio.
3. ABS HSC Parte 4 Cap. 4 (tuberías, bombas, sentinas) y 4-6 (combustible): el repo tiene solo la Parte 3; SOLAS II-1 reg. 21/35-1 (fórmula de ramales), FSS cap. 5 / NFPA 12 (caudal de CO₂), ISO 15540/15541 (flexibles), MSC/Circ. 647.
4. **Fichas D16 MH (guía de instalación)**: calor cedido (camisa, aceite, postenfriador), caudal y altura de la bomba de mar, caudal de alimentación/retorno de combustible, depresión máxima y temperatura de combustible, volumen de cárter/refrigerante, toma de fuerza (par), peso húmedo; **ZF 2050 A** (volumen de aceite, enfriador); bombas autocebantes 25 m³/h; válvulas de fondo de bronce DN100; electrobomba 24 V 10 m³/h.
5. Consultas a Prefectura: aluminio en tramos pasacasco y bronce con aislación; descargas por espejo con retención de cierre positivo (1.3.13 a); necesidad de bomba de incendio de emergencia fuera de E3; **conexión internacional a tierra** (HSC 7.9) para 21 m.
