
# Anexo A. Fuentes, bibliografía y fichas adjuntas

Todas las fichas están copiadas sin modificar en `entregables/C2/modelo/fuentes_adjuntas/`. Las fichas F45-F54 fueron redactadas por el Agente 2 a partir de la lectura de páginas web y hojas de fabricante (resúmenes); los PDF originales no se descargaron. [NV] = no verificado en el original.

TABLA|Fuentes usadas en C2
| Ficha | Referencia | Uso en el informe | Limitación |
|---|---|---|---|
| - | Savitsky, D. (1964), "Hydrodynamic design of planing hulls", Marine Technology 1(1), SNAME, 71-95; ITTC (1957), línea de fricción ITTC-57 | Método 1 de resistencia (apartado 3.2); coeficiente de fricción | fuente bibliográfica; ficha NO adjunta en `fuentes/` (verificada por A7 con su propio M1, ±3,3 %) |
| F45 | Oosterveld, M.W.C.; van Oossanen, P. (1975), Further computer-analyzed data of the Wageningen B-screw series, Int. Shipbuilding Progress 22; coeficientes en Roddy, Hess y Faller (2006), NSWCCD-50-TR-2006/004 (DTIC ADA455497) | serie B (resultados 4, 6, 8) | solo resumen; sin R^{2} informado |
| F51 | Coeficientes C(s,t,u,v) de K_{T} (39) y K_{Q} (47) de la serie B (Carlton 2007, Tabla 6.6; contraste con propy y Bernitsas 1981) | implementación propia de la serie B | validada solo en 3 puntos (P/D 1,0) |
| F46, F52 | MIT OCW 2.611 Cavitation; ITU Takinaci Week 07; Keller (A_{E}/A_{0})_{min} (vía docstring de kcs-resistance-propulsion) | Keller y σ_{0,7R}, V_{tip} | K de bihélice [NV]; Burrill y Gawn no obtenidos |
| F47 | MIT OCW 2.611 (open water test; KT-KQ design); de Zwaan (1991); Roddy et al. (2006) | performance 0-V_{max}; bollard pull | apunte de cátedra NO está en el repositorio |
| F48 | Holtrop y Mennen (1982), sección 3; Rana, Damodaran y Kang (1992), Defence Science Journal 42(1); Molloy (2001); Radojčić et al. (2026) | w, t y η_{R} (método H) | buques de desplazamiento; R^{2} y n no informados |
| F20 | Bailey, D. (1976), The NPL High Speed Round-Bilge Displacement Hull Series, RINA Maritime Technology Monograph 4 | w, t y P del método N (figuras 43-45, págs. 81-83) | escaneo sin OCR; lecturas ±0,03; casco redondo |
| F22, F26 | van Oossanen (1979), Resistance prediction of small high-speed displacement vessels; Mercier y Savitsky (1973), SIT-DL-73-1667 | Método M2; Tabla 4 en CSV | Eq. 19 leída de imagen [NV]; F26 original ilegible |
| F07, F08 | Grigoropoulos y Loukakis (2002), SNAME Trans. 110; Grigoropoulos, Damala y Loukakis (2010), 2nd Chesapeake Power Boat Symposium | Método M3 (C_{R}); resistencia añadida en olas | extrapolada: L/B 3,5 < 4,00; CDL 4,33 > 4,23 |
| F19 | Gerr, huelgos de hélice (captura aportada por la alumna) | claras y cobertura | fuente primaria exacta [NV] |
| F49 | Fichas de motores marinos de 500-650 kW (Volvo Penta D16 MH, Caterpillar C18, MTU, Scania, MAN, Cummins) | selección de motor | resúmenes de ficha; pesos secos [NV] |
| F50, F53 | ZF Marine tds/197 (ZF 2050 A), tds/23, tds/19; Twin Disc 2102; Reintjes; Volvo Penta 47708488 | selección de reductor y límites | descenso, rendimiento e inclinación máxima [NV] |
| F54 | IACS UR M68 Rev. 2 (reconstruida); Wärtsilä Encyclopedia (área de timón) | eje, timón | fórmula reconstruida [NV]; sin original |
| - | Ordenanza N.º 4-17 (DPSN), PNA, puntos 4.3.2 y 4.11 | requisitos de velocidad y mar | texto completo en `contexto/` |
| - | Informes C0 v13 y C1; `calculos/agente3/casco.py`; `entregables/C0/modelo/arreglo/arreglo_general.json` | datos de partida | propuesta v14 no aplicada |

# Anexo B. Hojas técnicas de motor y reductor (datos de fabricante transcriptos)

B.1 Las hojas originales del fabricante no están en el repositorio (solo resúmenes de ficha). Se transcriben los datos usados; para el D16 MH, las únicas curvas disponibles son los dos puntos de par (3 267 N·m a 1 200 rpm y 2 769 N·m a 1 900 rpm) y cuatro valores de consumo específico; la envolvente de la Figura 8.1 es [EST]. Fuentes de las hojas: Volvo Penta, manual de instalación 47708488 (https://pubs.volvopenta.com/publications/47708488) y ZF Marine, TDS (https://marine.zf.com/Matran_WS/data/file/tds/197).

EQ|39|d = F·k·[(P/n_{0})·560/(σ_{B} + 160)]^{1/3}·[1/(1 − (d_{i}/d_{o})^{4})]^{1/3} ;  τ = 16·Q / (π·d^{3})   [d en mm; P en kW; n_{0} en rpm; τ en MPa con Q en N·m y d en m]

TABLA|Reductores revisados (F50). Capacidad a otro régimen = kW/rpm × rpm de entrada
| Modelo | Ángulo | Relaciones (* especial) | kW/rpm medio / continuo | rpm máx. entrada | Peso [kg] | Conclusión |
|---|---|---|---|---|---|---|
| ZF 2050 A (tds/197) | 10° | 1,267*; 1,512*; 1,763; 2,029; 2,250*; 2,467 | 0,3771 / 0,3111 | 2 600 (cont. 2 100) | 350 | SELECCIONADO |
| ZF 3055 A (tds/23) | 10° | 1,351* a 3,444* (2,520; 2,034 estándar) | 0,5513 medio; continuo [NV] | 2 600 | 490 | sobredimensionado (+140 kg) |
| ZF 3050 (tds/19) | no indicado | 1,5; 2,037; 2,5 | 0,5153 / 0,4664 | 2 600 (cont. 2 100) | 482 | ángulo [NV] |
| ZF 325-1 A (tds/1) | 7° | 1,485; 1,733; 2,037 | 0,1776 / 0,1556 | 3 000 | 130 | potencia insuficiente |
| Twin Disc MGX-5114 | 7° (RV) / 14° (IV) | 1,03-2,57 | 504 kW máx. a 2 100 rpm (intermedio) | - | 240-269 | no cubre 551 kW |
| Reintjes WAF/LAF | [NV] | [NV] | 250-1 200 kW (selección gráfica) | - | 455-760 | ángulo y capacidad [NV] |

B.2 Cálculos con las hojas: la capacidad del ZF 2050 A a 1 900 rpm es 591 kW continuo y 716 kW medio; el par de entrada de 551 kW a 1 900 rpm es 2 769 N·m y a 2 100 rpm sería 2 506 N·m; el par de salida a 770 rpm es 6 832 N·m (6 190 N·m a 850 rpm). La hoja da kW/rpm y no N·m: el límite de par es un cálculo derivado (Ec. 34).

TABLA|Eje portahélice d [mm] por IACS UR M68 reconstruida: d = F·k·[(P/n_{0})·560/(σ_{B} + 160)]^{1/3}; F = 100; P = 551 kW; n_{0} = 770 rpm (i 2,467) [NV: UR M68 original ausente; k incierto]
| σ_{B} [MPa] | k = 1,00 | k = 1,10 | k = 1,15 | k = 1,20 | k = 1,22 | k = 1,26 |
|---|---|---|---|---|---|---|
| 400 | 89,4 | 98,4 | 102,9 | 107,3 | 109,1 | 112,7 |
| 450 | 86,9 | 95,6 | 100,0 | 104,3 | 106,0 | 109,5 |
| 500 | 84,7 | 93,1 | 97,4 | 101,6 | 103,3 | 106,7 |
| 600 | 80,8 | 88,9 | 92,9 | 96,9 | 98,6 | 101,8 |

B.3 El eje de 105 mm (tensión de corte τ = 16·Q/(π·d^{3}) = 30,1 MPa con Q = 6 832 N·m) cubre k ≤ 1,26 con σ_{B} ≥ 540 MPa y k ≤ 1,22 con σ_{B} ≥ 470 MPa; si la clase fija k = 1,26 y σ_{B} = 500 MPa se usaría 110 mm (maza 1,47 d: pedir maza comercial de 0,20 D = 180 mm). El eje intermedio (k = 1,0): 80,8 mm con σ_{B} = 600 MPa, adoptado 85 mm [NV]. El exponente del término de agujero se corrigió de 1/4 a 1/3 (torsión): inocuo para eje macizo.

# Anexo C. Tablas complementarias

TABLA|Resistencia total (sin el +3,1 % de peso real) en tres condiciones de carga a velocidades seleccionadas (curva de diseño: V ≥ 14 kn M1; V < 14 kn M3 escalado, referencia / orden de magnitud)
{{TAB_COND}}

# Anexo D. Trazabilidad de las decisiones

TABLA|Decisiones del equipo que respaldan cada resultado
| Resultado | Agente 4 | Agente 3 | Verificación A7 | Estado |
|---|---|---|---|---|
| 1 Resistencia | A4-119, A4-120, A4-136, A4-137 | A3-153, A3-165 | C2-V01 a V06 | acordada con Agente 4 |
| 2 Estela, t, η_{R}, η_{M} | A4-121, A4-122, A4-133 | A3-154 | C2-V10, V12 | P 0,85: acordada |
| 3 Diámetro | A4-127 | A3-149, A3-152, A3-158 | C2-V18 | acordada |
| 4 Cavitación, hélice | A4-125 a A4-127, A4-138, A4-139 | A3-159, A3-160, A3-161, A3-166, A3-167 | C2-V07 a V09 | acordada (2.º criterio ABIERTO) |
| 5 Potencia | A4-128, A4-133, A4-136 | A3-155, A3-162, A3-165 | C2-V13 | acordada (η_{0} 0,62 referencia) |
| 6 Motor y reductor | A4-123, A4-129, A4-139 | A3-150, A3-163, A3-167 | C2-V16, V19 | acordada |
| 7 Régimen | A4-130, A4-139 | A3-163, A3-167 | C2-V10, V11, V14, V15 | acordada |
| 8 Performance | A4-130, A4-139 | A3-163 | C2-V14, V17 | acordada |
| Eje, arbotante, timón | A4-134, A4-140 | A3-151, A3-157, A3-168 | C2-V20 | acordada [NV clase] |
| Impacto en C0 | A4-123, A4-131, A4-141 | A3-164, A3-169, A3-170 | C2-V19, V21 | propuesta, NO aplicada |

# Anexo E. Regresiones, R2, n y rango de validez (regla de la alumna)

TABLA|Estado de cada regresión o curva empírica usada
| Método | R^{2} | n | Rango de validez | Uso en el informe |
|---|---|---|---|---|
| Mercier-Savitsky (F22/F26) | no informado (error < 10 % en 90 % de casos) | 1 285 puntos, 118 modelos, 7 series | Fn_{∇} 1,0-2,0; i_{E} ≥ 11° (A_{T}/A_{X} 0,41-0,52) | contraste, orden de magnitud |
| Serie B de Wageningen (F45/F51) | no informado | n = 3 puntos de control propios (P/D 1,0) | Z 2-7; A_{E}/A_{0} 0,30-1,05; P/D 0,5-1,4; Re ≥ 2·10^{6} | referencia: η_{0} con banda −8/+2 % [EST] |
| Keller (F52) | no informado | n = 1 (ejemplo ITU, K = 0) | K de bihélice [NV] | cota K 0,2; banda K 0-0,2 |
| NPL Bailey (F20): w, t, P | no son regresiones (lecturas gráficas ±0,03) | 10-15 puntos por curva | Fn 0,3-1,1; casco redondo C_{B} 0,397 | referencia: P 0,85 (0,82-0,88) |
| Holtrop-Mennen (F48): w, t, η_{R} | no informado | no informado | buques de desplazamiento | orden de magnitud |
| NTUA C_{R} (F07) | datos medidos (no regresión) | 3 CDL × L/B 4,00 | Fn 0,22-1,14; L/B ≥ 4,00; CDL ≤ 4,23 | extrapolado: orden de magnitud |
| Savitsky 1964 (fuente bibliográfica: Savitsky, D., "Hydrodynamic design of planing hulls", Marine Technology 1(1), SNAME, 1964, pp. 71-95; no está adjunta en `fuentes/`) | método semi-empírico: no se informa R^{2}; no se usa como regresión | - | C_{v} ≥ 1 | método de dimensionado, ±20-30 %: orden de magnitud |
| Schlichting-Lackenby (Molland et al.: forma usual con exponente 1/2; la usada, 1/4, de memoria) | no es regresión; fuente no adjunta [NV] | - | Fn_{h} < 0,9 | cota inferior / orden de magnitud (0,3-8 %) |

NOTA|Las fuentes no informan R^{2} para las regresiones indicadas como "no informado": un R^{2} desconocido no equivale a R^{2} ≥ 0,8. Por eso ninguna de ellas se usa como dato de diseño adoptado: se usan solo como referencia con banda, y todas las magnitudes derivadas (resistencia, P, η_{0}, MCR, selección del motor) se rotulan referencia / orden de magnitud. Ajustes de n y rango informados: Mercier-Savitsky n = 1 285 puntos; serie B n = 3 puntos de control propios, rango en la tabla; para el resto, n y R^{2} no disponibles.

# Anexo F. Verificación independiente del Agente 7 (C2-V01 a C2-V36)

TABLA|Resumen de la verificación de C2 por el Agente 7 (tolerancias propias de cada ítem)
| Ítem | Tema | Resultado | Acción |
|---|---|---|---|
| V01 | Geometría C1 plena (T, asiento, S, b, A_{M}, A_{T}) | OK (diferencias ≤ 2 %) | ninguna |
| V02 | R casco M1 a 21 kn | A7 34,19 kN (b = 5,45) frente a 33,1 kN: +3,3 % | indicar b, C_{F}: hecho (apartado 3.2) |
| V03 | M1 libre | 30,9 kN, L_{k}/L_{w} 1,2: confirma acotar | ninguna |
| V04 | M2 y factor ½ de la Eq. 19 | 32,69 kN; con 1,0 daría 34,7 kN: [NV] | rotulado [NV] |
| V05 | R_{tot} y P_{E} | 39,70 kN y 429 kW, coincidencia con A4 + peso: no doblar | peso contado una vez |
| V06 | Aire | 1,41 kN reproducido; factor 2,0 sin fuente | rotulado [EST] |
| V07, V08 | Serie B: puntos de control y B5-95 | idénticos; solo validan P/D 1,0 | rótulo de alcance |
| V09 | Keller | confirma 0,95 < 0,976 con K 0,2: no cubre | Ae/A0 = 1,00 |
| V10 | Punto de operación a 21 kn | reproduce exactamente | ninguna |
| V11, V12 | con R de A7 y con P 0,85 | severo 100,7 % / 101,5 % rpm | hélice con P/D 1,31 |
| V13 | Cadena MCR | 1 094 kW con η_{0} 0,62 y P 0,85 | MCR única |
| V14 | V_{max} libre | 22,24 / 21,30 / 21,00 kn | nota de orden de magnitud |
| V15 | Sensibilidad a R | consistente | ninguna |
| V16 | Caja y motor | par máximo del motor supera el límite continuo de la caja | aclarado rating medio |
| V17 | Bollard | orden de magnitud (±30 %) | rotulado |
| V18 | Cobertura de punta | 0,43 D (C1), 0,28 D (C7), 0,23 D dinámica | aviso de ventilación |
| V19 | Peso del grupo | 3,948-4,200 t (+0,99 / +1,24 t) | ninguna |
| V20 | Eje portahélice | fórmula reconstruida [NV]; 100 mm corto para k 1,26 | eje 105 mm |
| V21 | Consistencia aritmética de decisiones | reproducidas | ninguna |
| V22 | Hélice B5-100 en aguas abiertas | J_{0} 1,354; η_{0} máx 0,705; 39,6 kN: OK (≤ 0,2) | ninguna |
| V23 | Régimen a 21 kn | OK; reproduce solo con rugosidad 0,97 | Ec. 31 con f_{rug} (hecho) |
| V24 | Ec. 31 escrita frente a usada | −3 % sin la rugosidad | f_{rug} agregado; η_{R} = P/η_{H} (hecho) |
| V25 | Sensibilidad del servicio severo | OK (≤ 2 %) | ninguna |
| V26 | Candidatos A/B/C | OK; D/E (C18) no verificados | rotulado |
| V27 | Cadena MCR y banda | OK salvo fila η_{0} 0,648: 1 046 kW, +5,3 % | tabla 7.2.1 corregida |
| V28 | Keller con B5-100 | OK | ninguna |
| V29 | τ_{c} de Burrill | 0,127 (B5-100); 0,123 superado | corregido |
| V30 | V_{max} libre y punto 4.11 | 22,20 / 21,29 / 21,00 kn; 442 kW = 80 % MCR (no 69 %) | corregido |
| V31 | Performance 0-26 kn y bollard | OK ±0,5 % a 21 kn; bollard orden de magnitud | rotulado |
| V32 | Resistencia (tabla 3.7, Ec. 9-11) | OK; ∇ 32,11 m^{3} | corregido |
| V33 | Estela, deducción y rendimientos | OK; C_{V} de la Ec. 19 sin definir | pendiente (A4) |
| V34 | Eje portahélice 105 mm | OK (16 celdas ≤ 0,1 mm) | [NV] clase |
| V35 | Consumo y autonomía | OK; ambigüedad de base | base aclarada |
| V36 | Consistencia con el CSV canónico y barrido de superados | τ_{c} y 69 % superados (corregidos); resto OK | hecho |

# Anexo G. Reproducción y archivos

G.1 Los cálculos fuente son los programas de `calculos/agente4/` (`c2_cierre.py`, `c2_resistencia.py`, `c2_propulsivos.py`, `c2_cavitacion.py`, `c2_helice_optima.py`, `c2_regimen.py`, `c2_performance.py`, `c2_impacto_motor.py`, `c2_serieB.py`) y `calculos/agente3/` (`c2_149` a `c2_165`); los resultados están copiados en `entregables/C2/modelo/datos/` y los programas, en `entregables/C2/modelo/programas/`. Los gráficos de este informe se regeneran con `entregables/C2/scripts/gen_graficos.py`, los planos con `gen_plano_C2_01.py`, `gen_plano_C2_02.py` y `gen_plano_C2_03.py` y el informe con `gen_informe_md.py` y `genera_informe_c2.py`.

G.2 Planos entregados (carpeta `entregables/C2/planos/`, DXF para AutoCAD con capas normalizadas, PDF y PNG): C2_01 esquema dimensional de la hélice (A2, 1:30); C2_02 línea de ejes y sala de máquinas con el motor y el reductor reales (A3, 1:50, con persona de 1,75 m como escala humana y niveles de piso); C2_03 régimen motor-hélice (A3, gráficos).
