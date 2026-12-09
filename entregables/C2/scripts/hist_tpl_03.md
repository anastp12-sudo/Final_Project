
# 8. Resultado esperado 6: selección de motor y reductor

## 8.1 Requisitos para la selección

8.1.1 Por motor se necesita una MCR de 1 094/2 = 547 kW como mínimo, en el régimen continuo (servicio medio comercial), a un régimen de entre 1 800 y 2 300 rpm compatible con un reductor angular de relación estándar que lleve la hélice a unas 770-850 rpm. El reductor debe tener ángulo de salida hacia abajo (la lancha lleva ejes inclinados ε = 7,85°) y capacidad para el par y las revoluciones de la línea. El peso y el volumen importan (ver apartado 8.6).

## 8.2 Motores candidatos del mercado

TABLA#motores|Candidatos de motor revisados (F49; datos de fabricante leídos como resumen de ficha; pesos secos [NV])
| Motor | Rating | kW a rpm | Peso [kg] | sfoc [g/kWh] | Conclusión |
|---|---|---|---|---|---|
| Volvo Penta D16 MH | 2, servicio medio comercial | 551 a 1 900 (RC 516) | 1 624 (KC) / 1 750 (HE) / 1 945 (RC) | 198 (1 200 rpm) a 215 (1 900 rpm) | SELECCIONADO: 551 kW exactos, 6 cilindros, 16,12 L |
| Volvo Penta D16 MH | 1 | 441 y 478 a 1 800 | igual | 203-207 | no cubre R +20 % (110 % de carga) |
| Caterpillar C18 (comercial) | D | 577 a 2 100 | 1 814-1 950 | 218,5 | alternativa D: +0,64 t y R +5,1 %, no compensa |
| MTU 8V 2000 M72 | M72 | 720 a 2 250 | 2 590 (con reductor ZF 2000) | 207 | sobredimensionado en peso |
| Scania DI16 072M | IFN | 552 (rpm [NV]) | ≈ 1 660-1 670 | [NV] | no se adopta: rpm y sfoc [NV] |
| MAN D2676 LE4xx | - | 478 a 2 100 | 1 215 | 209-225 | no alcanza 551; 91 % de MCR sin margen; sin ficha completa |
| Cummins QSM11 | HO/GS | 493-526 a 2 300-2 500 | 1 188 | [NV] | no alcanza 551 kW |
| Volvo Penta D13-900 | 5, pleasure | 662 a 2 300 | 1 560 | 209 | de recreo, ratings comerciales [NV] |

8.2.1 Criterio de selección: el D16 MH rating 2 es el único de los revisados que entrega 551 kW (igual a lo instalado en C0 v13) en servicio medio comercial y a un régimen (1 900 rpm) compatible con un reductor estándar. Aunque 551 kW está a 1 900 rpm y no a 2 100-2 300 rpm, la relación estándar 2,467 lleva la hélice a 770 rpm, que es el óptimo de la serie B para D = 0,90 m (apartado 6.3). El Cat C18 D tiene 4,7 % de reserva en potencia pero +0,64 t y +5 % de resistencia: neto no compensa. Los demás no alcanzan la potencia o carecen de ficha.

## 8.3 Motor seleccionado: especificaciones

TABLA|Volvo Penta D16 MH, rating 2 (servicio medio comercial). Fuente: ficha del fabricante en F49/F53 (manual 47708488), leída como resumen; [NV] = no figura
| Dato | Valor | Estado |
|---|---|---|
| Potencia al volante | 551 kW (750 hp) a 1 900 rpm; rating continuo "RC: 516" | significado de 516 [NV] |
| Par máximo | 3 267 N·m a 1 200 rpm | ficha |
| Par a potencia nominal | 2 769 N·m a 1 900 rpm (551 kW × 9 549/1 900) | cálculo |
| Cilindrada y configuración | 16,12 L, 6 cilindros en línea | ficha |
| Peso seco | 1 624 kg (KC) / 1 750 kg (HE) / 1 945 kg (RC) | seco [NV: con/sin fluidos] |
| Consumo específico a plena carga | 198 / 203 / 212 / 215 g/kWh a 1 200 / 1 500 / 1 800 / 1 900 rpm | ficha |
| Dimensiones L, A, H | cotas del plano 1 368; 2 356; 1 908; 1 590; 1 818; 1 133; 1 076 mm sin rotular | [NV]: no se asignan a L/A/H |
| Inclinación máxima de instalación | - | [NV] |
| Curva completa de par, potencia y consumo | - | [NV]: la curva de abajo es [EST] |

{{TAB_ENV}}

FIG|entregables/C2/informe/figuras/c2_grafico_envolvente.png|13.5|Envolvente de plena carga del D16 MH [EST], límite continuo de la caja ZF 2050 A (0,3111 kW/rpm) y las curvas de carga de la hélice con los puntos de 21 kn (A4-139).

8.3.1 Curva de funcionamiento: la curva de par y potencia del D16 MH no está en las fuentes (solo dos datos: par máximo y par nominal). La envolvente usada (Tabla 8.3) es lineal entre Q_{max} = 3 267 N·m a 1 200 rpm y Q_{nom} = 2 769 N·m a 1 900 rpm, con rpm mínima a plena carga 600 rpm [EST]: es "referencia", no es la curva del fabricante. La alumna debe aportar el manual del fabricante (apartado 12.3).

## 8.4 Reductor seleccionado: especificaciones y límites

TABLA|Reductor ZF 2050 A (ángulo descendente 10°). Fuente: ZF Marine, hoja técnica tds/197, F50/F53 (resumen de la hoja)
| Dato | Valor |
|---|---|
| Ángulo entre ejes de entrada y salida | 10° (descendente) |
| Relaciones disponibles | 1,267*; 1,512*; 1,763; 2,029; 2,250*; 2,467 (* = especial) |
| Capacidad continua | 0,3111 kW/rpm; a 1 900 rpm: 591 kW; a 2 100 rpm: 653 kW |
| Capacidad media (servicio medio) | 0,3771 kW/rpm; a 1 900 rpm: 716 kW; a 2 100 rpm: 792 kW |
| Revoluciones de entrada | máximo 2 600 rpm (continuo hasta 2 100 rpm) |
| Par de entrada límite (cálculo, Ec. 34) | continuo 2 971 N·m; medio 3 601 N·m |
| Peso seco | 350 kg |
| Dimensiones L × B × H | 589 × 640 × 575 mm (L, B1+B2, H2) |
| Descenso (offset) de ejes, rendimiento, empuje máximo | [NV]: no figuran en la hoja leída |

EQ|34|P_{lim} = k·n  [kW] ,  Q_{lim} = 9 549,3·P_{lim}/n = 9 549,3·k  [N·m]   con k = 0,3111 (continuo) o 0,3771 (medio) kW/rpm

EQ|35|n_{hélice} = n_{motor}/i ;  Q_{salida} = Q_{entrada}·i·η_{G} ;  Q_{motor} = 9 549,3·P_{B}/n_{motor}

8.4.1 Resultados de las Ecs. 34 y 35: límite continuo 9 549,3 × 0,3111 = 2 971 N·m y medio 9 549,3 × 0,3771 = 3 601 N·m, independientes de las rpm (el par límite es constante porque la capacidad crece lineal con las rpm). Con i = 2,467 y 1 900 rpm la hélice gira a 770 rpm y el par de salida nominal es 2 769 × 2,467 = 6 832 N·m (con i = 2,250: 844 rpm y 6 234 N·m).

## 8.5 Verificación de compatibilidad motor-reductor-línea

TABLA|Verificación de la combinación D16 MH + ZF 2050 A (A4-129, A3-150, A3-167)
| Verificación | Valor | Resultado |
|---|---|---|
| Potencia de la caja a 1 900 rpm (continuo) frente a 551 kW | 591 kW (+7,3 %); medio 716 kW (+30 %) | cumple |
| Par de entrada nominal frente al límite continuo | 2 769 N·m frente a 2 971 N·m (93 %) | cumple |
| Par máximo del motor frente a la caja | 3 267 N·m a 1 200 rpm frente a 2 971 continuo / 3 601 medio | solo con rating medio de la caja [NV]; en servicio el par no pasa de 2 611 N·m |
| Par de servicio a 21 kn | 2 519 N·m (severo); peor caso con P 0,82: 2 611 N·m | 85 % / 88 % del continuo |
| rpm de entrada | 1 900 rpm máximo en servicio frente a 2 100 continuo | cumple |
| Relación y rpm de hélice | i = 2,467 estándar → 770 rpm | cumple (óptimo de la serie B) |
| Ángulo del reductor frente al eje | 10° frente a ε = 7,85° | motor 2,15° proa abajo [NV límite del D16 MH] |
| Huella del conjunto | 2,90 m máximo disponible (brida en x 6,5 hasta BH3 − 0,6 m); caja 0,589 m + motor [NV] | a verificar con las cotas rotuladas |
| Carter del motor | semiancho hasta 0,535 m (C0: 0,30 m) | a verificar |
| Izado y mantenimiento | motor solo hasta 1,75 t (×1,25 = 2,19 t) | SWL ≥ 2,5 t por línea (C0: 2 t no alcanza) |

8.5.1 Ángulo del eje. El reductor da 10° entre el eje de entrada y el de salida; con ε = 7,85° el motor debe ir inclinado 2,15° proa abajo. Un motor horizontal obligaría a ε = 10° (la brida sube 0,20 m, la luz entre la tapa del motor y la viga de cubierta cae a 0,012 m: inviable; ψ = 15,6° supera el 15° de Gerr [NV]). Se mantiene la opción A de A3-150 (motor 2,15° proa abajo, ε = 7,85°, ψ = 13,7°). El descenso real del ZF 2050 A no figura en la hoja (estimado 0,38 m [EST A3-88]): con 0,25 / 0,30 / 0,38 m ε sería 9,25° / 8,71° / 7,85°. El plano C2_02 muestra la disposición de la línea de ejes y de la sala de máquinas con el grupo real (Figura 8.2).

## 8.6 Pesos del grupo propulsor

TABLA|Peso del grupo motor y reductor frente a C0 v13 (pesos secos [NV]; dos líneas)
| Grupo | Peso [t] | Diferencia con C0 [t] | Δ plena [t] | ΔLCG [m] | ΔKG [m] | R |
|---|---|---|---|---|---|---|
| C0 v13: 2,4 + 0,45 kg/kW × 1 038 kW | 2,958 | - | 32,91 | - | - | - |
| D16 MH (KC) + ZF | 3,95 | +0,99 | 33,90 (+3,0 %) | −0,013 | −0,014 | ×1,031 |
| D16 MH (HE) + ZF | 4,20 | +1,24 | 34,15 (+3,8 %) | −0,016 | −0,018 | ×1,039 |
| D16 MH (RC) + ZF | 4,59 | +1,63 | 34,54 (+5,0 %) | −0,021 | −0,023 | ×1,051 |
| Cat C18 (1 950 kg) + ZF | 4,60 | +1,64 | 34,55 (+5,0 %) | −0,021 | −0,023 | ×1,051 |

8.6.1 C0 usaba 2,4 kg/kW (tomado del Scania DI13), optimista frente al D16 MH (2,95-3,18 kg/kW, RC 3,53) y al C18 (3,14-3,38). Los cocientes son de ficha, no regresiones.

PLANOREAL|entregables/C2/planos/C2_02_linea_ejes_sala_maquinas.png|Plano C2_02 - Disposición de la línea de ejes y de la sala de máquinas con el motor y el reductor reales, A3 1:50. Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.

VERTICAL

# 9. Resultado esperado 7: régimen motor-hélice

## 9.1 Método

9.1.1 Se verifica que a 21 kn (en prueba y en servicio) el empuje de las dos hélices iguala la resistencia y que la potencia y el par que absorbe la hélice quedan dentro de lo que el motor y el reductor pueden entregar. Para cada condición de resistencia (apartado 3.8) se resuelve el punto de equilibrio a 21 kn:

EQ|36|T_{n} = 2·T·(1 − t) = R_{tot} ;  K_{T}(J) = T / (ρ·n^{2}·D^{4}) ;  n = V_{A}/(J·D)

y luego K_{Q}, el par y la potencia al freno (Ecs. 31 y 35). La velocidad de hélice resulta del avance J que da el K_{T} necesario; con la hélice de paso fijo no se puede elegir libremente: queda fijada por la resistencia.

9.1.2 Los datos de entrada son los coeficientes canónicos (w −0,017; t 0,020; η_{R} 0,882, P = 0,85), ψ = 0,966, rugosidad 0,97, η_{M} = 0,951 y las resistencias de 39,7 / 45,7 / 47,6 kN (prueba / servicio / severo).

## 9.2 Resultados

TABLA#regimen|Régimen a 21 kn de la hélice B5-100, P/D 1,307 con D16 MH + ZF 2050 A i 2,467 (caso canónico P 0,85; A4-139, A3-167)
| Magnitud | Prueba (calma, limpio) | Servicio (+15 % mar) | Severo (+15 % y sucio) |
|---|---|---|---|
| Resistencia total [kN] | 39,7 | 45,7 | 47,6 |
| Empuje por hélice T [kN] | 20,3 | 23,3 | 24,3 |
| rpm del motor [% de 1 900] | 1 826 [96,1] | 1 882 [99,1] | 1 900 [100,0] |
| rpm de hélice | 740 | 763 | 770 |
| Potencia al freno por motor [kW] | 410 | 478 | 501 |
| Porcentaje de MCR (551 kW) | 74 | 87 | 91 |
| Par del motor [N·m] | 2 143 | 2 426 | 2 519 |
| Porcentaje del límite continuo de la caja | 72 | 82 | 85 |
| η_{0} de la hélice (con ψ y rugosidad) | 0,648 | 0,638 | 0,635 |
| Banda P 0,82-0,88: potencia por motor [kW] | 396-425 | 462-496 | 484-520 |
| Banda P 0,82-0,88: porcentaje de MCR | 72-77 | 84-90 | 88-94 |

9.2.1 Condición de prueba y punto 4.11 de la Ordenanza. A 21 kn, con carga completa y mar calmo, el motor absorbe 410 kW = 74 % de la MCR (≤ 90 % = 496 kW) a 96 % de las rpm: la lancha CUMPLE el punto 4.11 con 21 % de margen de potencia hasta el 90 % (banda de P: 396-425 kW). Como la hélice es "liviana" respecto del motor, a 100 % de rpm en calma absorbe solo ≈ 80 % de MCR (442 kW por motor, A7 C2-V30; la tabla 10.1 da 454 kW = 82 % a 22 kn) y la lancha haría 22,2 kn: el 90 % de MCR no se alcanza en calma (el motor no puede dar 90 % con esta hélice). Procedimiento de prueba propuesto (a consultar a la Prefectura): correr a 100 % de rpm (tope) y registrar V ≥ 21 kn y las rpm, ya que la prueba literal al 90 % de la potencia no es reproducible con esta hélice. El par del motor excede el límite continuo de la caja solo de 0 a ≈ 12 kn (rating medio [NV], tabla 10.1); a 21 kn es 85 % del continuo (A7 C2-V23). La Ordenanza 4.11 se cumple por tope de rpm y no por margen de potencia en servicio (observación de A3-163, ratificada).

9.2.2 Condición de servicio y servicio severo. En servicio (+15 %) el motor trabaja a 99,1 % rpm y 87 % MCR; en el severo, a 100 % de rpm por construcción (la hélice se diseñó para que a 100 % rpm se alcancen los 21 kn en esa condición) y 91 % de MCR (94 % con P = 0,82). El rpm depende de w, t y R y no de η_{R}: la banda de P mueve la potencia, no el rpm.

9.2.3 Dentro de lo recomendado por el fabricante: en las tres condiciones la hélice opera entre 96,1 y 100 % de las rpm nominales del motor, con potencia del 74 al 91 % de la MCR, dentro de la envolvente del motor [EST] y con potencia y par por debajo del límite continuo de la caja (peor caso 88 % de potencia y 2 611 N·m < 2 971 N·m). El rating de referencia es el 2 (servicio medio comercial); la definición exacta de horas y factor de carga de ese rating no figura en las fuentes [NV]: ver el apartado 12.3.

FIG|entregables/C2/informe/figuras/c2_grafico_regimen.png|16|Régimen motor-hélice (potencia y par contra rpm del motor): envolvente del D16 MH [EST], 90 % de MCR, límites de la caja ZF 2050 A y curvas de carga de la hélice (12-24 kn) con los puntos de 21 kn; trazo punto-raya: hélice B5-95 descartada.

## 9.3 Sensibilidad del régimen a los datos inciertos

9.3.1 La hélice de paso fijo queda justa en revoluciones en el servicio severo. Sensibilidad del rpm y la potencia de ese caso (candidato A, 21 kn):

TABLA|Sensibilidad del servicio severo a w, t y R (hélice fija, A4-139 y A3-167)
| Caso | rpm del motor | P_{B} por motor | % MCR |
|---|---|---|---|
| Canónico (w −0,017; t 0,020) | 1 900 rpm (100,0 %) | 501 kW | 91 |
| Caso M (w 0; t 0,026) | 1 885 rpm (99,2 %) | 498 kW | 90 |
| Holtrop (w 0,019; t 0,032) | 1 869 rpm (98,4 %) | 495 kW | 90 |
| t = 0,07 (A2; w 0) | 1 906 rpm (100,3 %) | 525 kW | 95 |
| t = 0,12 (A2; w 0) | 1 931 rpm (101,6 %) | 559 kW | 102 |
| R × 0,9 | 1 858 rpm (97,8 %) | 448 kW | 81 |
| R × 1,1 | 1 941 rpm (102,1 %) | 556 kW | 101 |
| R × 1,2 | 1 980 rpm (104,2 %) | 612 kW | 111 |

9.3.2 Si el t real es ≥ 0,07 (rango de A2) o la resistencia supera +5 %, el 21 kn del servicio severo no se sostiene (aproximadamente −0,2 kn por cada 1 % de exceso de rpm). El 21 kn de servicio (+15 %) tiene 0,9 % de margen de rpm y 15 % de potencia. Se informa como límite de la solución y no como garantía. Se resuelve con ensayo de autopropulsión o CFD y con el ajuste del paso de la hélice en las pruebas (hélice de paso fijo).

# 10. Resultado esperado 8: performance de la hélice entre cero y la velocidad máxima

## 10.1 Método

10.1.1 Para cada velocidad V de 0 a 26 kn se calcula con la serie B (Ecs. 23 a 26) la curva de la hélice adoptada (B5-100, D = 0,90 m, P/D = 1,307, Z = 5) y se resuelve la rpm con el motor a plena admisión: la rpm queda limitada por el menor entre el 100 % de rpm del motor (1 900 rpm; 770 rpm de hélice) y el que permite la envolvente de par del motor [EST]. El empuje neto es T_{n} = 2·T·(1 − t) (Ec. 36) con t(V = 0) = 0,08 [NV] y la potencia es la absorbida por la hélice. La velocidad máxima libre es el cruce T_{n} = R_{tot}. Se aplica el método estándar K_{T}-K_{Q}-J [NV-cátedra]; el apunte de la cátedra no está en el repositorio.

EQ|37|V_{max}:  T_{n}(V_{max}) = R_{tot}(V_{max}) ;  K_{T}(J) = 0  ⇒  J_{0} = 1,35  (empuje nulo)

## 10.2 Resultados

FIG|entregables/C2/informe/figuras/c2_f_performance6.png|16.5|Performance de la hélice B5-100 con D16 MH + ZF 2050 A de 0 a 26 kn: K_{T} y 10·K_{Q}, empuje neto y resistencia, par del motor, rpm de hélice, potencia al freno y empuje por hélice (marcado el empuje estático).

{{TAB_PERF}}

10.2.1 Hasta unos 20 kn el motor entrega su par máximo (limitado por la envolvente de par [EST]; 85-100 % MCR) y las rpm de hélice crecen de 540 a 770; a partir de 20 kn la hélice llega al 100 % de las rpm del motor y la potencia absorbida cae al aumentar la velocidad (J crece y K_{Q} baja). Entre 0,5 y 17 kn el empuje neto de las dos hélices supera 53 kN, de modo que sobra empuje para acelerar. El salto entre 0 y 0,5 kn proviene de t(0) [NV] y del par máximo supuesto: es un artefacto del modelo y no de la hélice.

10.2.2 Velocidad máxima libre (T_{n} = R_{tot}, motor a 100 % rpm): 22,24 kn en calma y casco limpio; 21,30 kn con +15 % de mar; 21,00 kn con +15 % y sucio. Orden de magnitud: R ± 10 % equivale a ± 0,4 kn. Con la resistencia del Agente 7 (un 3 % mayor) las velocidades serían 22,04 / 21,08 / 20,78 kn; el servicio severo daría 0,2 kn menos que 21 kn (C2-V14), consistente con el límite declarado en el apartado 9.3.

FIG|entregables/C2/informe/figuras/c2_grafico_empuje_resistencia.png|13.5|Empuje neto disponible de las dos hélices frente a la resistencia (calma, +15 % y severo), C1 plena (A4-139).

## 10.3 Gráficos de KT, KQ, empuje, par, rpm y potencia

10.3.1 La Figura 10.1 muestra K_{T} y 10·K_{Q} en función de la velocidad (a través de J), el empuje neto y la resistencia, el par, las revoluciones, la potencia al freno y el empuje por hélice. La curva de aguas abiertas completa (K_{T}, K_{Q} y η_{0} contra J) está en la Figura 6.2. El rendimiento η_{0} máximo de la hélice en aguas abiertas es 0,705 a J = 1,08; a 21 kn trabaja en J = 0,95, cerca del máximo.

## 10.4 Empuje estático (bollard pull)

10.4.1 A velocidad cero (J = 0) K_{T0} = 0,664 y 10·K_{Q0} = 1,280 (extrapolación de la serie, sin ventilación ni cavitación). Con el par máximo del motor [EST], n_{hélice} = 565 rpm y cada hélice entrega T = 39,6 kN; el empuje neto es 67-79 kN (6,8-8,1 tf) con t_{0} de 0,16 a 0 [NV]. Es una cota de orden de magnitud (±30 % o más): no se usa como valor adoptado. Respecto de la potencia absorbida (457 kW por motor) son unos 65 N de empuje por bhp; el P/D alto reduce el bollard pull (P/D ≈ 0,6 lo favorece), y los 130 N/bhp de un remolcador de la ficha de la ITU no son comparables.

EQ|38|T_{bollard} = K_{T0}·ρ·n^{2}·D^{4} = 0,664 × 1 025 × (9,42 rps)^{2} × 0,90^{4} = 39,6 kN por hélice

10.4.2 Aceleración. El tiempo teórico de 0 a 21 kn sería de unos 12-13 s (cota optimista: sin joroba de resistencia ni trimado; la resistencia por debajo de 14 kn es "referencia"). No se usa como valor adoptado (A4-130).

# 11. Impacto sobre C0 (propuesta v14, NO aplicada)

## 11.1 Qué cambiaría en C0 con la selección de C2

11.1.1 La selección de motor, reductor y hélice de C2 modifica supuestos de C0 v13. Esa reapertura formal v13 a v14 es una PROPUESTA: no se aplicó en C0 y la decide la alumna con el procedimiento A4-95 (se reabre solo si cambian arreglo, pesos o potencia).

TABLA#c0|Cambios propuestos para C0 v14 (A3-170, A4-141; sin aplicar)
| Ítem | C0 v13 | Con C2 | Efecto |
|---|---|---|---|
| Motor y reductor (2 líneas) | 2,958 t | D16 MH + ZF 2050 A: 3,95-4,20 t | +0,99 a +1,24 t (+33-42 %); pesos secos [NV] |
| Desplazamiento C1 / LCG / KG | 32,91 t / 8,193 m / 1,787 m | 33,90-34,15 t | +3,0-3,8 %; LCG −0,013 a −0,016 m; KG −0,014 a −0,018 m; calado +1,3 a 1,6 cm |
| Eje portahélice / intermedio | 100 / 80 mm | 105 / 85 mm [NV] | maza 162 mm = 1,54 d; arbotante x 1,86 → 1,87 m |
| rpm de hélice / hélice | 850 rpm; B5, sin calcular A_{E}/A_{0} | 770 rpm (i 2,467); B5-100 P/D 1,31 | −9,4 % rpm sin pérdida de η_{0} |
| MCR de diseño | 965 kW | 1 094 kW (962-1 249) | +13 %; 1 102 instalados cubren +0,7 % |
| η_{0} / P | 0,58 / 1,00 | 0,62 / 0,85 [referencia] | convenciones corregidas |
| Reductor y ángulo | "ZF 665" 6° | ZF 2050 A, 10°, 589 × 640 × 575 mm, 350 kg | motor 2,15° proa abajo [NV límite] |
| Huella / carter | 2,50 m; semiancho 0,30 m | 2,90 m; 0,535 m | verificar con cotas reales |
| Izado | SWL 2 t | SWL ≥ 2,5 t por línea | A3-83: 2 t no alcanza |
| Consumo y autonomía | 413 / 344 MN (20 % de reserva) | ≈ 375 / 312 MN | +10 % de P_{B} de servicio; 300 MN queda justo |
| Cobertura de hélice | 0,23-0,43 D | sin cambio | aviso de ventilación |

11.1.2 Consumo y autonomía. La potencia al freno de servicio a 21 kn pasa de 868 kW (C0) a 2 × 478 = 956 kW (+10,1 %, servicio +15 %); en calma y limpio el consumo baja 14 % respecto del servicio de C2 (autonomía +17 %; respecto de los 868 kW de C0: −5,5 % y +5,9 %). Con sfoc de 0,215 kg/kWh constante [EST; las fichas dan 198-215 g/kWh] la autonomía de C0 (413 / 344 MN) bajaría a unos 375 / 312 MN con 20 % de reserva: 375 / 312 MN ya incluyen la reserva de 20 % y superan las 300 MN en +4 % (300 × 1,2 × 10,46 L/MN × 1,101 = 4 146 L < 4 315 L): margen +4 % sobre 300 MN, sin holgura frente a la incertidumbre del sfoc (±8 %). Es orden de magnitud; A3 y A4 recalculan con la curva real del D16 MH.

11.1.3 Estabilidad (A3-170, modo SUMA con 3,948 t): el motor real mejora el GM (KG baja y KM sube por mayor calado): GM_{c} de C1 pasa de 2,733 a 2,771 m; el menor GM (C5 llegada) de 2,316 a 2,373 m; trimado ≤ 0,5 cm. Los criterios de C1 (GM ≥ 0,15 m) conservan holgura. Lo que SÍ cambia es calado (+1,3 a 1,4 cm: a verificar con el francobordo mínimo de C1), consumo e izado. Las curvas de brazo adrizante y las condiciones con embarco deben recalcularse en C1 (no se hizo). El "modo ABSORBE" (el margen de 3,54 t baja a 2,30-2,55 t y Δ no cambia) es una alternativa; se recomienda SUMA.

# 12. Conclusiones, pendientes y límites del trabajo

## 12.1 Conclusiones

12.1.1 La potencia instalada de 2 × 551 kW cubre la MCR requerida de 1 094 kW con +0,7 %; es una cobertura justa que depende de η_{0} ≥ 0,62, P ≥ 0,85 y P_{E} ≤ 429 kW. El punto 4.11 se cumple con 74 % de MCR a 21 kn.

12.1.2 La selección propuesta es 2 × D16 MH rating 2 + 2 × ZF 2050 A (i 2,467, 770 rpm) con hélices B5-100 de 0,90 m y P/D 1,31 (paso fijo, a ajustar en pruebas), Z = 5. El eje portahélice de 105 mm y el intermedio de 85 mm son [NV] a confirmar por la clase en C3.

12.1.3 La resistencia tiene una incertidumbre de ±20-30 %: todas las magnitudes de potencia y velocidad máxima se informan con banda y rotuladas como referencia / orden de magnitud.

## 12.2 Límites, riesgos y autocrítica

- La hélice queda "justa" en rpm en el servicio severo (100 % por construcción); es una decisión de proyecto y no una garantía. Con t ≥ 0,07 o R ≥ +5 % el 21 kn del severo no se sostiene.
- η_{0} de diseño 0,62 incluye un −4 % [EST] sin fuente; P/D 1,31 está fuera de los puntos de control de la serie B (P/D 1,0, n = 3).
- La envolvente del motor es [EST] (dos datos de la ficha); la curva real no está.
- Los coeficientes w y t son lecturas gráficas del NPL (±0,03; no son regresiones).
- La resistencia a menos de 14 kn, la resistencia en mar y la profundidad restringida son orden de magnitud o sin método; la corrección de Schlichting-Lackenby es [NV] y solo orden de magnitud (exponente 1/4 frente a 1/2 sin resolver; 0,3-8 % de pérdida de velocidad a h = 30-15 m).
- El factor ½ de la Eq. 19 de F22 es [NV] (leído de imagen); el área frontal y el factor 2,0 del aire son [EST].
- Las fuentes se leyeron como resúmenes; no se descargaron los PDF originales.
- Una versión previa de resist2.py usaba definiciones de M-S equivocadas (X, Z, U) y daba 64,8 kN: es errata corregida (A4-119); el dictamen que de ahí se derivó fue retirado.

## 12.3 Qué falta de la alumna

TABLA|Material que debe aportar la alumna y qué cierra
| Pendiente | Qué cierra |
|---|---|
| Apunte de la cátedra de performance de hélice (resultado 8) | contrastar el método K_{T}-K_{Q}-J y la marcha libre; bollard pull |
| Diagrama de Burrill (τ_{c} contra σ_{0,7R}) o Carlton cap. 9, coeficientes de Gawn | segundo criterio de cavitación (ABIERTO) y K de Keller para bihélice con fuente |
| Curvas de par, potencia y consumo completas del D16 MH y su rating continuo; manual de instalación (inclinación máxima, dimensiones L × A × H, descenso del ZF, peso húmedo) | reemplazar la envolvente [EST]; confirmar motor 2,15° proa abajo y huella |
| Ficha de rendimiento del ZF 2050 A; confirmar con ZF el rating "medio" a baja rpm | η_{M} y par máximo del motor frente a la caja |
| Texto original de IACS UR M68 y confirmación de la clase en C3 (factor k de chaveta o cono, σ_{B} del material) | diámetro de eje 105 mm [NV] (rango 100-110 mm) |
| Mercier-Savitsky F26 original (factor ½ de la Eq. 19) | M2 sin [NV] |
| Datos medidos de t y w a Fn 0,7-0,9 o ensayo de autopropulsión/CFD | rpm del servicio severo y P |
| Decisión de aplicar o no la propuesta v14 de C0 (y modo SUMA/ABSORBE) | cierre de C0 |
| Datos de carátula: nombre, docente, fecha, legajo | carátula y rótulos de planos ([completar]) |

12.3.1 Pedidos vigentes a A2: Burrill/Gawn y K de Keller bihélice; F26 original; UR M68 original; curva de par y rating continuo del D16 MH; límite de inclinación y descenso del ZF 2050 A; datos de t y w a Fn 0,7-0,9; profundidades y corrientes de Bahía Blanca y del Río de la Plata.

12.3.2 Las planillas de cálculo son programas de Python: no se adjuntan archivos de Excel.

PLANOREAL|entregables/C2/planos/C2_03_regimen_motor_helice.png|Plano C2_03 - Régimen motor-hélice (gráficos de régimen y puntos de operación), A3. Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.

VERTICAL
