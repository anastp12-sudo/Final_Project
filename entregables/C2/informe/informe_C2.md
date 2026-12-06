CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Versión: C2 v1 sobre la base C0 v13 y C1 (casco y condiciones de carga canónicas); la propuesta v14 de C0 (+0,99 t de grupo motor-reductor) NO está aplicada|Estado: propuesta preliminar para revisión de la alumna; las cifras que dependen del motor real se leen como referencia (ver apartado 1.5)

# Índice

INDICE

# Simbología y unidades

Todas las magnitudes están en el Sistema Internacional. Cuando se usa la unidad náutica (nudo, kn) se indica la conversión: 1 kn = 0,5144 m/s. La densidad del agua de mar es ρ = 1 025 kg/m^{3} y la aceleración de la gravedad g = 9,80665 m/s^{2}. Los subíndices B, D y H indican "al freno", "en la hélice (delivered)" y "casco".

TABLA|Simbología utilizada en el informe
| Símbolo | Descripción | Unidad |
|---|---|---|
| A_{E}/A_{0} | relación de áreas expandida (hélice) | - |
| A_{P}/A_{E} | relación de área proyectada / expandida (Ec. 29) | - |
| A_{f}, C_{D} | área frontal sobre la flotación / coeficiente de arrastre del aire | m^{2}, - |
| k_{app} | factor de apéndices sobre R_{casco} | - |
| R_{aire} | resistencia del aire | kN |
| f_{rug} | factor de rugosidad de la hélice (0,97 [EST]) | - |
| η_{S}, η_{G} | rendimiento de la línea de ejes / de la caja reductora (η_{M} = η_{S}·η_{G}) | - |
| V_{tip} | velocidad de punta de pala, π·n·D | m/s |
| ν | viscosidad cinemática del agua | m^{2}/s |
| L_{k} | eslora mojada media de planeo (Savitsky) | m |
| V_{g}, V_{c} | velocidad sobre el fondo / velocidad de la corriente | kn |
| p_{atm} | presión atmosférica | Pa |
| n_{0}, F, k | rpm del eje y factores F y k de la regla UR M68 (Ec. 39) | rpm, -, - |
| q | presión dinámica ½·ρ·V^{2} | Pa |
| A_{T}/A_{X} | relación de áreas espejo mojado / sección maestra | - |
| b, b_{wl} | manga de planeo (Savitsky) / manga en la flotación | m |
| B | manga del casco | m |
| C_{B}, C_{P} | coeficientes de bloque y prismático | - |
| C_{F}, C_{A}, C_{R} | coeficientes de fricción, de correlación y residual | - |
| C_{v} | número de Froude de manga, V/√(g·b) | - |
| CDL | coeficiente desplazamiento-eslora de la serie NTUA, Δ/(ρ·(L_{w}/10)^{3}) | - |
| d | diámetro de eje | mm |
| D | diámetro de la hélice | m |
| Fn, Fn_{∇}, Fn_{h} | Froude de eslora, de volumen y de profundidad | - |
| f_{ψ} | factor de inclinación de eje aplicado a η_{0} (0,966) | - |
| g | aceleración de la gravedad | m/s^{2} |
| h, h_{eje} | profundidad de agua / inmersión del eje de la hélice | m |
| i | relación de reducción del reductor (n_{motor}/n_{hélice}) | - |
| i_{E} | semiángulo de entrada en la flotación | grados |
| J | coeficiente de avance, V_{A}/(n·D) | - |
| K_{T}, K_{Q} | coeficientes de empuje y de par de la hélice | - |
| K | constante de Keller (monohélice 0,2; bihélice [NV]) | - |
| L_{w} | eslora en la flotación | m |
| MCR | potencia máxima continua del motor (551 kW cada uno) | kW |
| n | revoluciones | rpm o rps |
| p_{0}, p_{v} | presión estática al eje / presión de vapor | Pa |
| P/D | relación paso/diámetro de la hélice | - |
| P_{B}, P_{D}, P_{E} | potencia al freno, entregada a la hélice y efectiva | kW |
| P | factor propulsivo η_{H}·η_{R} (así llamado en C2) | - |
| Q | par | N·m |
| R, R_{T} | resistencia al avance total | kN |
| Re | número de Reynolds | - |
| S | superficie mojada | m^{2} |
| t | coeficiente de deducción de empuje | - |
| T | empuje de una hélice / calado según contexto | kN / m |
| T_{n} | empuje neto de las dos hélices, 2·T·(1 − t) | kN |
| V, V_{A} | velocidad del buque / velocidad de avance de la hélice | kn, m/s |
| w | coeficiente de estela (Taylor) | - |
| Z | número de palas | - |
| β | astilla muerta (deadrise) | grados |
| Δ, ∇ | desplazamiento (masa) / volumen desplazado | t, m^{3} |
| ε, ψ | inclinación del eje en el plano longitudinal / inclinación total respecto del flujo | grados |
| η_{0} | rendimiento de la hélice en aguas abiertas | - |
| η_{H}, η_{R}, η_{M} | rendimientos de casco, rotativo relativo y mecánico | - |
| λ | relación de mojado medio (Savitsky) | - |
| ρ | densidad del agua | kg/m^{3} |
| σ_{0,7R} | número de cavitación al 0,7 del radio | - |
| σ_{B} | resistencia a la tracción del material del eje | MPa |
| τ | ángulo de asiento dinámico / tensión de corte según contexto | grados / MPa |
| τ_{c} | coeficiente de carga de cavitación (Burrill) | - |

NOTA|Rótulos: [NV] = dato o fórmula no verificado contra su fuente original; [EST] = estimación del proyectista sin fuente; "referencia / orden de magnitud" = resultado con incertidumbre de 30 % o más (o proveniente de una regresión sin R² informado), que no se usa como valor adoptado.

# Resumen

Este informe desarrolla el diseño de la propulsión de la lancha de prácticos de 21 m (8 prácticos más 3 tripulantes, 21 kn de servicio, 300 MN de autonomía, hélice de paso fijo, Ordenanza PNA 4-17) siguiendo los ocho resultados esperados de la Consigna C2. Todo el cálculo es propio, en Python, sobre el casco y las condiciones de carga de C0 v13 y C1; no se usó software comercial. Los valores centrales, con su banda de incertidumbre, son los de la Tabla R.1.

TABLA#r1|~Valores canónicos de C2 (propuesta; referencia / orden de magnitud donde se indica; base C0 v13 + propuesta v14 no aplicada, apartado 1.5)
| Magnitud | Valor | Banda / nota |
|---|---|---|
| Resistencia total a 21 kn, calma, casco limpio, C1 plena (con peso real) | 39,7 kN [referencia] | 38,5-41,0 kN; ±20-30 % absoluto (referencia) |
| Potencia efectiva P_{E} a 21 kn | 429 kW [referencia] | 416-442 kW |
| Resistencia de servicio (+15 % mar) / severo (+15 % y sucio) | 45,7 / 47,6 kN | orden de magnitud |
| Factor propulsivo P = η_{H}·η_{R} (w −0,017; t 0,020; η_{R} 0,882) | 0,85 [referencia] | 0,82-0,88 (referencia) |
| Rendimiento mecánico η_{M} | 0,951 | 0,94-0,97 [EST] |
| Diámetro máximo alojable / adoptado | 0,93 m (cota) / 0,90 m | cobertura de punta 0,23-0,43 D |
| Hélice | B5-100, Z 5, D 0,90 m, P/D 1,31, 770 rpm | alternativa B: P/D 1,16, i 2,250, 844 rpm |
| η_{0} de diseño (referencia / orden de magnitud) | 0,62 | 0,58-0,66 (−8/+2 % [EST]) |
| MCR requerida total (referencia / orden de magnitud) | 1 094 kW [referencia] | 962-1 249 kW; instalada 2 × 551 = 1 102 kW (+0,7 %) |
| Motor y reductor (selección provisoria, envolvente [EST]) | 2 × Volvo Penta D16 MH (551 kW a 1 900 rpm) + 2 × ZF 2050 A, 10°, i 2,467 | pesos secos [NV]; curvas del fabricante pendientes |
| Potencia al freno por motor a 21 kn (prueba / servicio / severo) | 410 / 478 / 501 kW | 74 / 87 / 91 % MCR |
| rpm del motor (prueba / servicio / severo) | 96,1 / 99,1 / 100,0 % de 1 900 | severo = 100 % por construcción |
| Velocidad máxima libre (calma / +15 % / +15 % y sucio) | 22,2 / 21,3 / 21,0 kn [referencia] | ±0,4 kn (orden de magnitud) |
| Ordenanza 4-17, punto 4.11 (21 kn con ≤ 90 % MCR, calma) | cumple: 410 kW = 74 % MCR | margen 21 % hasta el 90 % |
| Eje portahélice / intermedio | 105 / 85 mm | [NV] a confirmar con la clase en C3 |
| Empuje estático (bollard pull), 2 hélices | 67-79 kN (6,8-8,1 tf) | orden de magnitud |

Mensajes principales:

- La resistencia sale de tres métodos independientes (Savitsky acotado, Mercier-Savitsky y Froude con C_{R} de la serie NTUA) que coinciden dentro de ±2,5 % a 21 kn, pero dos de los tres están extrapolados: la incertidumbre absoluta es de ±20-30 % y por eso la potencia se presenta con banda.
- La potencia instalada (2 × 551 kW) cubre la MCR requerida (1 094 kW) con apenas +0,7 %: no sobra potencia y el margen se agota con η_{0} = 0,58, P = 0,82 o P_{E} = 442 kW.
- La hélice de paso fijo queda "justa" en revoluciones en el servicio severo (100 % rpm por construcción); si la deducción de empuje real fuera t ≥ 0,07 ese caso no se sostendría a 21 kn. Se resuelve con ensayo de autopropulsión o CFD y ajustando el paso en pruebas.
- La cavitación se evaluó con Keller (cota K = 0,2) que exige A_{E}/A_{0} = 1,00; el segundo criterio (Burrill/Gawn) queda ABIERTO por falta del diagrama en las fuentes.
- La cobertura de la punta de pala (0,23-0,43 D) es menor que el 0,5 D deseable: aviso de riesgo de ventilación, sin criterio verificable.
- El motor y el reductor reales cambian C0: peso +0,99 a +1,24 t, eje 105 mm, izado de al menos 2,5 t, consumo +10 % y autonomía 375/312 MN (+4 % sobre 300 MN con 20 % de reserva, sin holgura). Esa propuesta v14 NO está aplicada.

# 1. Introducción, alcance y declaración de método

## 1.1 Objeto y alcance

1.1.1 La Consigna C2 pide determinar la potencia propulsiva y las características de la hélice óptimas para cumplir los requerimientos de proyecto, en condición de prueba y de servicio, a partir del sistema propulsivo adoptado en C0 (dos líneas de ejes con hélices de paso fijo). Este informe responde a los ocho resultados esperados en el mismo orden de la consigna (capítulos 3 a 10) y agrega el impacto sobre C0 (capítulo 11) y los pendientes (capítulo 12).

1.1.2 El informe es independiente de los de C0 y C1: reproduce los datos de partida que necesita (capítulo 2) y cita las decisiones del equipo (Agente 3: A3-149 a A3-170; Agente 4: A4-119 a A4-141) y la verificación independiente del Agente 7 (C2-V01 a C2-V36) que respaldan cada valor.

TABLA#mapa|Correspondencia entre los resultados esperados de la consigna y este informe
| Resultado esperado | Contenido | Capítulo |
|---|---|---|
| 1 | Resistencia por al menos dos métodos; condiciones de carga, mar, profundidad, corriente, remolque | 3 |
| 2 | Estela, deducción de empuje (en función de V), η_{R} y η_{M} por al menos dos métodos | 4 |
| 3 | Diámetro máximo de hélice con esquema dimensional | 5 |
| 4 | Relación de áreas contra cavitación; diámetro, paso y revoluciones óptimos | 6 |
| 5 | Potencia propulsiva y márgenes | 7 |
| 6 | Selección de motor y reductor con hojas, curvas y límites | 8 |
| 7 | Régimen motor-hélice en prueba y servicio | 9 |
| 8 | Performance de la hélice entre cero y la velocidad máxima | 10 |

## 1.2 Requerimientos del armador y normativa

1.2.1 Requerimientos: 8 prácticos más 3 tripulantes; 21 kn de velocidad de servicio; 300 MN de autonomía; hélice de paso fijo; Ordenanza N.º 4-17 de la Prefectura Naval Argentina (practicaje, pilotaje y baquía).

1.2.2 La Ordenanza 4-17, punto 4.11, establece que las embarcaciones desarrollarán la velocidad requerida con carga completa, mar calmo y al 90 % de su potencia máxima continua. El punto 4.3.2 exige adecuado comportamiento marinero con mar de altura significativa de hasta 4 m (Beaufort 6) en navegación marítima o fluvial; en este informe se trata como exigencia de maniobrabilidad y seguridad, no de mantener 21 kn (apartado 3.9).

## 1.3 Declaración honesta de método y herramientas

1.3.1 Todos los cálculos de este informe son programas propios escritos en Python (NumPy, SciPy, Matplotlib); no se usó Maxsurf, PropCalc, NavCad ni otro software comercial. La serie B de Wageningen se implementó con los coeficientes polinómicos de Oosterveld y van Oossanen transcriptos en la ficha F51 (39 coeficientes de K_{T} y 47 de K_{Q}); se verificó contra tres puntos de control publicados (B4-55 y B5-75 de P/D = 1,0), que coinciden a cuatro cifras. Esos puntos de control son solo de P/D = 1,0 y A_{E}/A_{0} ≤ 0,75: no validan la hélice final (P/D 1,31; A_{E}/A_{0} = 1,00), cuyo rendimiento es por lo tanto "referencia".

1.3.2 Las fuentes se leyeron como resúmenes de página (WebFetch) o como transcripciones hechas por el Agente 2; no se descargaron los PDF originales de los fabricantes ni de las publicaciones. Cada dato se rotula con su grado de verificación ([NV], [EST]) y las fichas están adjuntas en `entregables/C2/modelo/fuentes_adjuntas/` y resumidas en el Anexo A.

1.3.3 El apunte de la cátedra de performance de hélice que menciona el resultado 8 no está en el repositorio. Se usó el método estándar K_{T}-K_{Q}-J con la serie B y el procedimiento de marcha libre como cruce de curvas, rotulado [NV-cátedra]. Tampoco se dispone del diagrama de Burrill, de las curvas de par y potencia del motor, de la ficha de rendimiento del reductor ni del texto original de la regla de ejes IACS UR M68 (apartado 12.3).

## 1.4 Regla de regresiones y de incertidumbre

1.4.1 Por indicación de la alumna no se usa como dato de diseño ninguna regresión con R^{2} < 0,8, ni ningún resultado con 30 % de error o más: esos casos se rotulan "referencia / orden de magnitud" y solo acotan rangos. Toda regresión citada informa R^{2}, n y rango de validez; el Anexo E resume el estado de cada una. En particular, las fuentes de este informe (serie B, Keller, Mercier-Savitsky, NPL, Holtrop) no informan R^{2}; por lo tanto los valores derivados se adoptan con banda y se rotulan como referencia.

1.4.2 Las decisiones de diseño no triviales siguieron el protocolo de debate entre los Agentes 3 y 4: ambas posturas, cifras y rondas están en `equipo/decisiones_agente3.md` y `equipo/decisiones_agente4.md`. Al cierre de C2 las decisiones que se citan están "acordadas con Agente 4" (A3-165 a A3-169) sin desacuerdo abierto; el Agente 7 las verificó (C2-V01 a C2-V36, Anexo F).

## 1.5 Base de proyecto y lectura de las cifras que dependen del motor real

1.5.1 Base: C0 v13 y C1 entregados (casco, condiciones de carga, desplazamiento C1 plena 32,908 t, MCR 965 kW, η_{0} 0,58, η_{H} = η_{R} = 1, 850 rpm, P_{B} 868 kW, autonomía 413 / 344 MN). La propuesta v14 de C0 (grupo motor-reductor real, +0,99 a +1,24 t; capítulo 11) NO está aplicada: la decide la alumna con el procedimiento A4-95.

1.5.2 Lectura de las cifras: la tabla 2.1, Fn_{∇} y la geometría son v13. En cambio, la resistencia canónica (39,7 kN, P_{E} 429 kW), la MCR de 1 094 kW y las potencias por motor incluyen el peso real del motor elegido (+0,99 t, +3,1 % de R), es decir, mezclan base v13 con la propuesta v14. Esas cifras se leen como referencia / orden de magnitud (±20-30 %) y no como valores adoptados; el lector que compare con C0 v13 y C1 debe tener presente que C0/C1 dan MCR 965 kW y P_{B} 868 kW con otros supuestos.

1.5.3 Pendientes que NO resuelve este informe (datos de la alumna o decisiones de los Agentes 3 y 4): curvas de potencia, par y consumo del D16 MH y del rating continuo, dimensiones L×A×H e inclinación máxima del motor, rendimiento y descenso del ZF 2050 A (manual 47708488 y hoja tds/197 originales); mientras tanto el régimen de los capítulos 8.3 y 9.2.3 es una verificación preliminar contra una envolvente de plena carga [EST] lineal entre dos puntos de par, y la conclusión de que la hélice opera dentro de los regímenes del fabricante queda condicionada a esa curva. También quedan pendientes la decisión v14 y el cierre del segundo criterio de cavitación.

# 2. Datos de partida: casco y condiciones de carga

## 2.1 Casco (C0 v13)

2.1.1 El casco es de doble pantoque de 21,0 m de eslora total y 19,5 m en la flotación (L_{w}), manga B = 6,0 m, puntal 2,45 m, astilla muerta en el fondo de unos 16-19° y espejo de popa. Las formas, hidrostáticas y condiciones de carga provienen del modelo paramétrico del repositorio (`calculos/agente3/casco.py`, v13) y de las condiciones canónicas de C1 (A4-118).

TABLA#cond|Condiciones de carga usadas en C2 (de C1; calados en la mitad de L_{w} con el asiento de cada condición)
| Condición | Δ [t] | T [m] | Asiento [°] | S [m^{2}] | b_{wl} [m] | A_{T}/A_{X} | i_{E} [°] | CDL |
|---|---|---|---|---|---|---|---|---|
| C1 plena (carga completa, salida) | 32,908 | 0,952 | +0,197 | 80,4 | 5,166 | 0,627 | 17,0 | 4,33 |
| C5 llegada (consumibles al 10 %) | 29,235 | 0,917 | −0,273 | 76,1 | 4,891 | 0,460 | 16,7 | 3,85 |
| C7 ligera | 27,642 | 0,894 | −0,282 | 74,1 | 4,764 | 0,440 | 16,7 | 3,64 |

2.1.2 La condición C1 plena es la de proyecto para la prueba de velocidad (carga completa de la Ordenanza 4.11) y para dimensionar la potencia. C5 y C7 se usan para la inmersión de la hélice (peor caso de cobertura: C7) y para el rango de resistencia.

## 2.2 Sistema propulsivo de C0

2.2.1 C0 v13 adoptó dos motores de 551 kW (MCR instalada 1 102 kW), reductor angular de unos 6° supuesto, hélices de paso fijo de 0,90 m a 850 rpm con η_{0} = 0,58, η_{H} = η_{R} = 1,00 y una MCR requerida de 965 kW, con resistencia total de 38,5 kN a 21 kn (potencia efectiva de 416 kW). Esos supuestos son los que C2 revisa con base en fichas reales y en cálculo propio (capítulo 11).

# 3. Resultado esperado 1: resistencia al avance

## 3.1 Planteo y condiciones

3.1.1 La resistencia se calcula por tres métodos independientes para las tres condiciones de carga, de 4 a 26 kn, en mar calmo y casco limpio; luego se agregan apéndices, aire, peso real de motores, ensuciamiento y mar. Se definen:

EQ|1|Fn = V / √(g·L_{w})

EQ|2|Fn_{∇} = V / √(g·∇^{1/3})

EQ|3|C_{v} = V / √(g·b)

3.1.2 A 21 kn (V = 10,80 m/s), con L_{w} = 19,5 m, ∇ = 32,11 m^{3} (Δ/ρ = 32,908/1,025) y b = 5,166 m (C1 plena), resulta Fn = 0,78 (Ec. 1), Fn_{∇} = 1,94 (Ec. 2) y C_{v} = 1,52 (Ec. 3). Es régimen semiplaneante, en el borde superior del rango de Mercier-Savitsky (Fn_{∇} de 1,0 a 2,0).

## 3.2 Método 1: Savitsky (1964) acotado a la eslora de flotación

3.2.1 El método de planeo de Savitsky resuelve el equilibrio de fuerzas y momentos en el plano longitudinal para obtener el asiento dinámico τ y la resistencia. Se usan las expresiones de sustentación y resistencia

EQ|4|C_{Lβ} = Δ·g / (½·ρ·V^{2}·b^{2}) = C_{L0} − 0,0065·β·C_{L0}^{0,6}

EQ|5|R = Δ·g·tan τ + R_{F} / cos τ ,  R_{F} = C_{F}·½·ρ·V_{1}^{2}·λ·b^{2} / cos β

EQ|6|C_{F} = 0,075 / (log_{10} Re − 2)^{2} + C_{A}

donde C_{L0} es el coeficiente de sustentación de la placa plana (función de τ, λ y C_{v}), V_{1} la velocidad media sobre el fondo, Re = V_{1}·λ·b/ν con ν = 1,188·10^{−6} m^{2}/s, y C_{A} = 0,0004 (corrección de correlación, [EST]); la fricción es la de la línea ITTC-1957 (Ec. 6).

3.2.2 Condición de validez: C_{v} ≥ 1 (V ≥ 13,8 kn). El método libre da una longitud mojada mayor que L_{w} (L_{k}/L_{w} = 1,19 a 21 kn); como eso es físicamente inconsistente con un casco de 19,5 m de flotación, se acota L_{k} ≤ L_{w}, lo que es conservador (+11 %). El error del método acotado es de ±20-30 %: método de dimensionado, no valor exacto (A4-34, A4-119).

3.2.3 Resultado (C1 plena, 21 kn): τ = 3,89° (A3 obtuvo 3,94°; el Agente 7, 3,92°), R_{casco} = 33,1 kN. Con b = 5,15 m (flotación media), ITTC-57 y C_{A} = 0,0004. Con la manga de pantoque b = 5,45 m resultaría +3 % (34,2 kN, verificación A7 C2-V02), dentro de la banda de P_{E}.

## 3.3 Método 2: Mercier-Savitsky (1973)

3.3.1 Regresión de van Oossanen (1979, F22) sobre los ensayos de Mercier y Savitsky: n = 1 285 puntos de 118 modelos de siete series, Fn_{∇} de 1,0 a 2,0; error menor de 10 % en el 90 % de los casos; R^{2} no informado por la fuente. Calcula R/Δ como función de cuatro variables adimensionales:

EQ|7|R / Δ = f(X, Z, U, W) ,  X = ∇^{1/3}/L_{w} ,  Z = ∇/B^{3} ,  U = √(2·i_{E}) ,  W = A_{T}/A_{X}

con 14 términos y coeficientes de la Tabla 4 de F22 (`F22_Tabla4_Mercier_Savitsky.csv`, adjunto), más la corrección por desplazamiento (Eq. 19 de F22) y la superficie mojada. Las definiciones X, Z, U correctas son las de F22; una versión previa usaba otras y se retiró como errata (A4-119).

3.3.2 Valores a 21 kn, C1 plena: X = 0,163; Z = 0,233 (con B = b_{wl}); i_{E} = 17,0° ⇒ U = 5,83 (i_{E} en grados); A_{T}/A_{X} = 0,627. Resulta R/Δ = 0,0950 (Eq. 18 de F22, antes de la corrección por desplazamiento) y R_{casco} = 32,6 kN (32,4 kN con B = b de pantoque). El factor ½ de la Eq. 19 de F22 fue leído de imagen: con 1,0 el resultado es 34,6 kN. Es el [NV] que el Agente 7 señaló (C2-V04); no discrimina entre los métodos porque ambos valores caen dentro de ±5 % de Savitsky.

3.3.3 Sensibilidades (A3-153, A4-119, A7): i_{E} de 10° a 20° da 29,5 a 33,8 kN; A_{T}/A_{X} de 0,3 a 0,9 da 35,4 a 27,8 kN. Rango de validez: i_{E} ≥ 11° con A_{T}/A_{X} ≈ 0,41-0,52 (parente NPL); la lancha tiene A_{T}/A_{X} = 0,63 y Fn_{∇} = 1,94 (borde): extrapolación. Se usa como cota / contraste.

## 3.4 Método 3: Froude con CR medido de la serie NTUA

3.4.1 La serie sistemática NTUA de doble pantoque (Grigoropoulos y Loukakis, 2002, F07; Apéndice I) entrega el coeficiente residual medido C_{R}(Fn, CDL) para L/B = 4,00 y CDL = 3,00; 3,62; 4,23. Son datos medidos de modelo, no una regresión. La resistencia se obtiene por el procedimiento de Froude:

EQ|8|R_{T} = ½·ρ·V^{2}·S·(C_{F} + C_{R} + C_{A})

con C_{F} de ITTC-57 y C_{A} = 0,0004. Se interpola C_{R} en CDL = 4,33 (valor de C1) y en Fn.

3.4.2 Resultado a 21 kn, C1 plena: C_{R}·10^{3} = 4,80 ⇒ R_{casco} = 34,3 kN (con CDL 4,23 sería 33,6 kN). La serie se extrapola: L/B de la lancha = 3,5 a 3,85 frente a 4,00 mínimo, CDL 4,33 frente a 4,23 máximo, y el casco es de doble pantoque alabeado. Por eso es "referencia / orden de magnitud". Rango de Fn de la tabla: 0,22 a 1,14.

## 3.5 Reconciliación de los tres métodos

3.5.1 A 21 kn, C1 plena, casco desnudo, los tres métodos dan 33,1 (M1), 32,6 (M2) y 34,3 kN (M3): media 33,3 kN y dispersión de ±2,5 %. Para C5: 29,4 / 31,8 / 29,5 kN y para C7: 27,8 / 30,8 / 27,5 kN. Las curvas completas están en la Figura 3.1 y la Tabla 3.1.

3.5.2 El acuerdo es notable pero no reduce la incertidumbre absoluta: M2 y M3 están extrapolados y M1 está acotado (±20-30 %). El acuerdo entre métodos no es validación. Se adopta M1 como método de dimensionado por estar dentro de su rango de C_{v} y ser el más conservador de los que tienen base física directa; M2 y M3 se informan como contraste. Con ese criterio se verifica además que los resultados son consistentes con el comportamiento esperado: R/Δ crece monótonamente con la velocidad por encima de 14 kn (sin "joroba" de resistencia: el máximo de C_{R} en Fn = 0,44 queda por debajo de la rampa V^{2}), por lo que el empuje de diseño es el de 21 kn. El trimado de M1 (3,89°) es mayor que el del NTUA (2,2-2,3°): conservador.

FIG|entregables/C2/informe/figuras/c2_f_R_3metodos.png|14.5|Resistencia de casco desnudo de C1 plena por tres métodos (A4-119; c2_R_V.csv).

## 3.6 Apéndices, aire, peso real de motores y valor canónico

3.6.1 Se suman a la resistencia de casco desnudo los apéndices y la resistencia del aire:

EQ|9|R_{tot} = R_{casco}·(1 + k_{app}) + R_{aire} ,  R_{aire} = ½·ρ_{a}·V^{2}·C_{D}·A_{f}   [kN; R_{tot} y R_{casco} en kN, V en m/s, A_{f} en m^{2}]

con k_{app} = 0,12 (cota de C0), ρ_{a} = 1,225 kg/m^{3}, C_{D} = 0,8 y A_{f} = 24,6 m^{2} (área frontal sobre la flotación, [EST]; el factor 2,0 de la fórmula de C0 es supuesto sin fuente y su efecto es menor de 1 % de R_{tot}, C2-V06). A 21 kn: R_{aire} = 1,41 kN y apéndices = 0,12·33,14 = 3,98 kN, de modo que R_{tot} = 33,14 + 3,98 + 1,41 = 38,53 kN (sin peso real).

3.6.2 Una estimación física de apéndices (ejes expuestos de 2,5 m a ψ 13,8°, arbotantes, timones, cubos, interferencia ×1,5) da 2,0 kN a 21 kn, es decir 6 % de R_{casco}; se mantiene 12 % como cota hasta tener planos de apéndices (la diferencia, unos 2 kN o 5 % de R_{tot}, es holgura potencial). El eje de 105 mm expuesto de 3,25 m suma solo +0,2 kN (A3-157).

3.6.3 El peso real del grupo motor-reductor (apartado 8.4) es 0,99 t mayor que el supuesto en C0, lo que aumenta el desplazamiento 3,0 % y la resistencia 3,1 %. El peso se cuenta una sola vez:

EQ|10|R_{tot,can} = R_{tot}·1,031 = 38,53 kN × 1,031 = 39,7 kN ,  P_{E} = R_{tot,can}·V = 39,72 kN × 10,80 m/s = 429 kW

La coincidencia de 39,7 kN con la resistencia que obtuvo el Agente 7 con su propio M1 sin sumar peso es numérica y no un segundo aumento (A4-136, C2-V05). La banda de P_{E} a 21 kn es de 416 kW (sin peso) a 442 kW (método A7 más peso). El +3,1 % de R por peso es [EST] (R ∝ Δ, sin fuente).

## 3.7 Curva de resistencia y potencia efectiva en función de la velocidad

3.7.1 La curva de diseño usa M1 para V ≥ 14 kn (rango de validez) y, por debajo, M3 multiplicado por la relación M1/M3 a 14 kn (1,15 para C1 plena, 1,20 para C5, 1,23 para C7) para dar continuidad: ese tramo de V < 14 kn es "referencia / orden de magnitud" y se usa solo para la curva de performance, no para dimensionar. La curva incluye apéndices, aire y peso real, y la de servicio agrega 15 % (apartado 3.8) y la severa agrega además ensuciamiento.

TABLA#rv|Resistencia de C1 plena: casco desnudo por tres métodos (M1 Savitsky acotado, M2 Mercier-Savitsky, M3 NTUA; * = fuera del rango de validez del método) y resistencia total canónica (apéndices 12 %, aire, peso real) en calma, servicio y severo
| V [kn] | Fn | C_{v} | M1 [kN] | M2 [kN] | M3 [kN] | R_{tot} calma [kN] | R_{tot} +15 % [kN] | R_{tot} severo [kN] | P_{E} calma [kW] |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0,22 | 0,43 | 26,1* | 10,0* | 3,4 | 4,6 | 5,3 | 5,3 | 14 |
| 8 | 0,30 | 0,58 | 26,8* | 10,2* | 7,3 | 9,9 | 11,4 | 11,4 | 41 |
| 10 | 0,37 | 0,72 | 27,5* | 10,3* | 13,3 | 18,0 | 20,7 | 22,7 | 93 |
| 12 | 0,45 | 0,87 | 28,3* | 15,0 | 20,6 | 27,9 | 32,1 | 34,1 | 172 |
| 14 | 0,52 | 1,01 | 29,2 | 20,0 | 25,4 | 34,4 | 39,6 | 41,5 | 248 |
| 16 | 0,60 | 1,16 | 30,2 | 23,7 | 28,2 | 35,7 | 41,1 | 43,1 | 294 |
| 18 | 0,67 | 1,30 | 31,3 | 26,4 | 30,9 | 37,2 | 42,8 | 44,8 | 345 |
| 20 | 0,74 | 1,45 | 32,5 | 29,4 | 33,2 | 38,8 | 44,7 | 46,6 | 400 |
| 21 | 0,78 | 1,52 | 33,1 | 32,6 | 34,3 | 39,7 | 45,7 | 47,6 | 429 |
| 22 | 0,82 | 1,59 | 33,8 | 36,7* | 35,5 | 40,6 | 46,7 | 48,7 | 460 |
| 24 | 0,89 | 1,74 | 35,2 | 37,1* | 38,3 | 42,6 | 49,0 | 50,9 | 526 |
| 26 | 0,97 | 1,88 | 36,8 | 37,6* | 42,1 | 44,7 | 51,4 | 53,4 | 598 |

FIG|entregables/C2/informe/figuras/c2_f_R_PE_curva.png|16|Resistencia total y potencia efectiva de C1 plena entre 0 y 26 kn: calma y limpio (prueba), servicio +15 % y severo.

FIG|entregables/C2/informe/figuras/c2_f_R_condiciones.png|13|Resistencia total (sin el +3,1 % de peso) por condición de carga C1, C5 y C7 (A4-119; c2_R_V_diseno.csv).

3.7.2 No hay joroba de R(V) por encima de 14 kn: la resistencia crece desde 33,4 kN a 14 kn hasta 43,4 kN a 26 kn (sin peso, C1 plena). Valores clave sin peso real: 0,5 kN a 2 kn, 4,5 kN a 6 kn, 17,5 kN a 10 kn, 27,1 kN a 12 kn, 33,4 kN a 14 kn, 38,5 kN a 21 kn; P_{E}: 4, 14, 90, 167, 240 y 416 kW respectivamente.

EQ|11|P_{E} = R_{tot}·V_{ms} ,  V_{ms} = V·0,5144

## 3.8 Condiciones de prueba, servicio y severo; ensuciamiento

3.8.1 Se definen tres condiciones de resistencia a 21 kn para C1 plena, que se usan a lo largo del informe:

- Prueba (carga completa, mar calmo, casco limpio): 39,7 kN y P_{E} = 429 kW. Es la condición del punto 4.11 de la Ordenanza.
- Servicio (+15 % de mar): 45,7 kN. El margen de 15 % de C0 es el margen de mar de servicio.
- Severo (+15 % de mar y casco sucio): 47,6 kN. El ensuciamiento es un aumento de la correlación C_{A} de +0,0004, equivalente a +1,9 kN (+5,8 % de R_{casco}) a 21 kn.

3.8.2 Régimen de potencia: el punto 4.11 limita a 90 % de la potencia máxima continua para la prueba; el 90 % es solo el límite de la prueba 4.11 y no del servicio. En el dimensionado de la MCR (capítulo 7, Ec. 33) el 90 % entra como divisor, y además se explicita un tope de servicio de 95 % MCR con 5 % de tolerancia del motor [EST, sin ficha]: con el tope de 95 % la MCR requerida sería 1 037 kW (1 094 × 0,90/0,95), que no es el valor central (ver 7.1.2). El servicio severo a 21 kn llega a 91 % MCR (> 90 %): no es la prueba de la Ordenanza.

## 3.9 Mar: resistencia añadida (orden de magnitud)

3.9.1 La resistencia añadida en olas de proa se estima con la RAO de resistencia añadida de la serie NTUA (F08, Fig. 11, pico ≈ 6 a λ/L_{w} entre 1,2 y 1,4), solo disponible a Fn = 0,34 y 0,68 (la lancha opera a Fn 0,78: fuera de rango), con forma lognormal supuesta [EST] y espectro de Bretschneider. Es "referencia / orden de magnitud" con incertidumbre ±50-100 %.

3.9.2 Resultado: el 15 % de margen de C0 se consume con una altura significativa H_{s} ≈ 1,0-1,35 m (período de 4 a 7 s) y el 25 % con 1,25-1,7 m. El Río de la Plata exterior tiene H_{s} de 0,6 a 1,4 m en el 80 % de los casos (`perfil_operacional_local`, apartado 6), de modo que el margen cubre aproximadamente ese 80 %. Con H_{s} = 4 m (Ordenanza 4.3.2) la resistencia añadida sería de 25 a 80 kN (65 a 200 % de la resistencia en calma): a 21 kn no se mantiene la velocidad. La exigencia de la Ordenanza en ese caso es una velocidad mínima de seguridad (14 kn, A4-119) que se verifica con la curva de empuje del capítulo 10: el empuje neto a 14 kn es de 57 kN contra una resistencia de 34-41 kN.

## 3.10 Profundidad restringida

3.10.1 Para aguas poco profundas se usa la corrección de Schlichting-Lackenby, que da la pérdida de velocidad a potencia constante:

EQ|12|ΔV/V = 0,1242·(A_{X}/h^{2} − 0,05)^{1/2} + 1 − [tanh(g·h/V^{2})]^{1/4}

con A_{X} = 2,32 m^{2}, válida para Fn_{h} = V/√(g·h) < 0,9. La forma escrita arriba es la de memoria del Agente 4 y NO está en `fuentes/` [NV, pedido a A2]. La verificación independiente (A6 C2-R04) indica que la forma usual (Molland et al., Ship Resistance and Propulsion) lleva el último término con exponente 1/2, [tanh(g·h/V^{2})]^{1/2}, y no 1/4; el informe no puede resolverlo sin la fuente, de modo que el resultado se reclasifica como cota inferior / orden de magnitud. Además, con A_{X} = 2,32 m^{2} y h ≥ 15 m el término A_{X}/h^{2} − 0,05 es negativo: el primer término se anula (se toma 0 si A_{X}/h^{2} < 0,05).

3.10.2 Resultado a 21 kn: h = 30, 20 y 15 m dan, con el exponente 1/4 escrito, 0,3; 1,7 y 3,9 % (cota inferior); con el exponente 1/2 serían ≈ 0,65; 3,4 y 7,8 % (A7/A6). Se informa el rango 0,3-8 % como orden de magnitud, no como resultado. Con h < 14,7 m a 21 kn, Fn_{h} supera 0,9 (crítico en h = 11,9 m, Fn_{h} = 1) y no hay método aplicable: se reporta el riesgo sin cuantificarlo. Las profundidades de los canales de Bahía Blanca y del Río de la Plata (10-14 m en tramos) son [NV, pedir a A2]. Propuesta operativa: limitar a 14-16 kn en canales de menos de 15 m. Para un casco semiplaneante la resistencia en Fn_{h} > 1 puede ser menor que en aguas profundas, pero sin datos propios no se aprovecha.

## 3.11 Corriente y remolque

3.11.1 La corriente no cambia R(V_{agua}) sino la velocidad sobre el fondo V_{g} = V ± V_{c}. Con corriente de 2 kn de proa a 21 kn de velocidad en el agua: V_{g} = 19 kn y el tiempo y el combustible por milla crecen 11 %; mantener 21 kn sobre el fondo exige 23 kn en el agua (R +5 %, P_{E} +15 %). Con 3 kn de proa: V_{g} = 18 kn (+17 %). Con 2 kn a favor: V_{g} = 23 kn (−9 %). Los valores de corriente de marea (1-3 kn en Bahía Blanca) son [NV].

EQ|13|V_{g} = V_{agua} + V_{c} ,  tiempo por milla = 1/V_{g}

3.11.2 Remolque: no aplica como requisito de proyecto (la lancha no remolca). El empuje a velocidad cero (bollard pull) se calcula en el apartado 10.4.

## 3.12 Incertidumbre de la resistencia

3.12.1 Resumen de la incertidumbre: M1 ±20-30 % absoluto; M2 y M3 extrapolados; apéndices 6 a 12 %; aire menor de 1 %; ensuciamiento +5,8 %; peso real +3,1 %; mar ±50-100 % en la parte añadida. Para la potencia se usa una banda y no un valor único (capítulo 7). Una variación de R de ±10 % cambia la velocidad máxima ±0,4 kn.


# 4. Resultado esperado 2: estela, deducción de empuje y rendimientos

## 4.1 Definiciones

4.1.1 La estela, la deducción de empuje y los rendimientos se definen con las ecuaciones siguientes, usadas a lo largo del informe:

EQ|14|w = 1 − V_{A}/V   (estela de Taylor);   V_{A} = V·(1 − w)

EQ|15|t = 1 − R_{tot}/T_{tot}   (deducción de empuje);   T_{tot} = R_{tot}/(1 − t)

EQ|16|η_{H} = (1 − t)/(1 − w)   (rendimiento de casco)

EQ|17|η_{R} = K_{Q0}(J)/K_{Q}(J)   (rendimiento rotativo relativo)

EQ|18|η_{M} = P_{D}/P_{B} = η_{S}·η_{G}   (rendimiento mecánico: línea de ejes por reductor)

4.1.2 Se llama P al producto η_{H}·η_{R}. Hay dos hélices; el empuje que absorbe cada una es T = R_{tot}/(2·(1 − t)).

## 4.2 Métodos aplicados

4.2.1 Para el casco semiplaneante bihélice con ejes inclinados no hay un método con regresión verificada (R^{2} ≥ 0,8) en las fuentes. Se aplicaron tres métodos y se informa la banda:

- Método N (NPL, F20): curvas medias de los autores del NPL (Bailey, 1976) para modelos autopropulsados bihélice de pantoque redondo, ejes de 5° a 12,5°, M = L_{w}/∇^{1/3} ≈ 6 y sin cuña. Las figuras 43-45 del escaneo (págs. 81-83) fueron leídas gráficamente por el Agente 4: lectura ±0,02 en w y ±0,03 en t y P; dispersión de puntos ±0,04-0,05; unos 10-15 puntos por curva (conteo visual); no son regresiones (sin R^{2}). Rango Fn 0,3-1,1; casco redondo con C_{B} = 0,397 (el de la lancha es de doble pantoque con C_{B} = 0,335); sin corrección de escala.
- Método H (Holtrop-Mennen, 1982, bihélice, F48): w = 0,3095·C_{B} + 10·C_{V}·C_{B} − 0,23·D/√(B·T); t = 0,325·C_{B} − 0,1885·D/√(B·T); η_{R} = 0,9737 + 0,111·(C_{P} − 0,0225·lcb) − 0,06325·P/D. R^{2} y n no informados; es una muestra de buques de desplazamiento: referencia / orden de magnitud.
- Método B (física): capa límite turbulenta de placa plana (perfil 1/7) bajo el fondo en el disco. A 21 kn el espesor es δ = 0,13 m y el huelgo punta-casco es 0,18-0,20 m, es decir que el disco queda casi fuera de la capa límite: w_{BL} ≈ 0 (solo estela, no informa t ni η_{R}).

EQ|19|w_{H} = 0,3095·C_{B} + 10·C_{V}·C_{B} − 0,23·D/√(B·T)

EQ|20|t_{H} = 0,325·C_{B} − 0,1885·D/√(B·T)

EQ|21|η_{R,H} = 0,9737 + 0,111·(C_{P} − 0,0225·lcb) − 0,06325·P/D

4.2.2 Datos de entrada de los métodos: C_{B} = 0,335; C_{P} = 0,722; b_{wl} = 5,166 m; T = 0,952 m; D = 0,90 m; lcb = −8,07 % L (a popa de la sección media); M = 6,13; Fn = 0,78 a 21 kn.

## 4.3 Resultados en función de la velocidad

TABLA|Estela, deducción de empuje y rendimientos en función de la velocidad: NPL (N) y Holtrop con P/D 1,2 (H). Por debajo de 10,8 kn (Fn < 0,4) NPL está extrapolado
| V [kn] | Fn | w_{N} | t_{N} | η_{H,N} | η_{R,N} | P_{N} | w_{H} | t_{H} | η_{R,H} | P_{H} |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0,22 | 0,012 | 0,160 | 0,850 | 1,022 | 0,869 | 0,021 | 0,032 | 0,998 | 0,986 |
| 8 | 0,30 | 0,012 | 0,160 | 0,850 | 1,022 | 0,869 | 0,021 | 0,032 | 0,998 | 0,986 |
| 10 | 0,37 | 0,012 | 0,121 | 0,890 | 0,976 | 0,869 | 0,020 | 0,032 | 0,998 | 0,986 |
| 12 | 0,45 | 0,008 | 0,080 | 0,928 | 0,939 | 0,871 | 0,020 | 0,032 | 0,998 | 0,986 |
| 14 | 0,52 | 0,002 | 0,059 | 0,944 | 0,926 | 0,874 | 0,020 | 0,032 | 0,998 | 0,985 |
| 16 | 0,60 | -0,004 | 0,038 | 0,958 | 0,915 | 0,876 | 0,020 | 0,032 | 0,998 | 0,985 |
| 18 | 0,67 | -0,010 | 0,030 | 0,961 | 0,915 | 0,879 | 0,020 | 0,032 | 0,998 | 0,985 |
| 20 | 0,74 | -0,015 | 0,023 | 0,963 | 0,916 | 0,882 | 0,019 | 0,032 | 0,998 | 0,985 |
| 21 | 0,78 | -0,017 | 0,020 | 0,964 | 0,916 | 0,883 | 0,019 | 0,032 | 0,998 | 0,985 |
| 22 | 0,82 | -0,019 | 0,018 | 0,964 | 0,918 | 0,885 | 0,019 | 0,032 | 0,998 | 0,985 |
| 24 | 0,89 | -0,022 | 0,015 | 0,964 | 0,921 | 0,888 | 0,019 | 0,032 | 0,998 | 0,985 |
| 26 | 0,97 | -0,022 | 0,014 | 0,965 | 0,920 | 0,888 | 0,019 | 0,032 | 0,998 | 0,985 |

FIG|entregables/C2/informe/figuras/c2_f_estela_deduccion.png|16|Estela, deducción de empuje y factor propulsivo en función de la velocidad (NPL y Holtrop); sombreado: extrapolación por debajo de Fn 0,4 (V < 10,8 kn).

4.3.1 A 21 kn (Fn 0,78): NPL da w = −0,017; t = 0,020; η_{H} = (1 − 0,020)/(1 + 0,017) = 0,964 (Ec. 16) y P = 0,883, de donde η_{R} implícita = 0,883/0,964 = 0,92. Holtrop da w = 0,019; t = 0,032; η_{H} = 0,987; η_{R} = 0,998 con P/D = 1,2 (Ec. 21) y P = 0,985. La estimación física da w ≈ 0.

4.3.2 Variación con la velocidad: w_{T}(V) es casi constante (de −0,02 a +0,01) y t(V) decrece con V (0,080 a 12 kn; 0,038 a 16 kn; 0,020 a 21 kn; 0,015 a 24 kn): la hélice trabaja con menor deducción a velocidad de servicio. Por debajo de 10,8 kn (Fn < 0,4) el NPL está extrapolado: t sube a 0,12-0,16 hacia Fn 0,3. Holtrop casi no depende de V (solo vía C_{V}). En V = 0 (bollard) t no está en las fuentes [NV] y se toma 0,08 como central con banda 0-0,16.

## 4.4 Discrepancia y valor de diseño del factor propulsivo P

4.4.1 C0 supuso η_{H} = η_{R} = 1,00 (P = 1,00). Holtrop da 0,99 (compatible con C0) pero NPL, el único dato medido de bihélice con ejes inclinados y M ≈ 6 del repositorio, da 0,88 ± 0,03. El resumen de las fuentes (A2) da t entre 0,05 y 0,15 y P entre 0,82 y 0,88 para M ≈ 6 y Fn 0,7-0,9; la lectura de t = 0,02 del Agente 4 está en el extremo superior de P.

4.4.2 Decisión acordada entre los Agentes 3 y 4 (A3-154, A4-133): P de diseño = 0,85 con banda de 0,82 a 0,88, "referencia / orden de magnitud"; el valor de Holtrop (P = 0,985 = η_{H} 0,987 × η_{R} 0,998, tabla 4.2) queda como cota optimista no adoptable. Con P = 0,85 el η_{R} efectivo es 0,882 (0,85/0,964) para los coeficientes canónicos w = −0,017 y t = 0,020. Se conserva el factor de inclinación de eje ψ = 13,8° (η_{0} × 0,966) aunque el NPL ya incluye ejes de hasta 12,5°; el exceso de 1,3° vale 0,3 % y no 3,4 %, de modo que el 0,966 es prudente (−3,1 % de más), declarado.

TABLA|Resumen de los métodos de estela, deducción y rendimiento rotativo a 21 kn
| Método | w | t | η_{H} | η_{R} | P = η_{H}·η_{R} | Estado |
|---|---|---|---|---|---|---|
| N: NPL (F20) | −0,017 | 0,020 | 0,964 | 0,92 (implícita) | 0,883 → 0,85 adoptado | referencia, lectura ±0,03 |
| H: Holtrop (F48), P/D 1,2 | 0,019 | 0,032 | 0,987 | 0,998 | 0,985 | orden de magnitud |
| B: física (capa límite) | ≈ 0 | - | - | - | - | solo w |
| C0 (supuesto) | - | - | 1,00 | 1,00 | 1,00 | retirado |
| Adoptado (canónico) | −0,017 | 0,020 | 0,964 | 0,882 | 0,85 (0,82-0,88) | referencia |

## 4.5 Rendimiento mecánico

4.5.1 η_{M} se calcula por dos métodos (Ec. 18): M1 (C0, A4-07): η_{S} = 0,98 (línea de ejes con prensaestopa, dos apoyos y arbotante) por η_{G} = 0,97 (reductor angular ZF 2050 A de dos etapas) = 0,951. M2 (por componente): reductor angular de dos etapas 0,985^{2} = 0,970 por línea de ejes (0,995^{2} de apoyos por 0,995 del sello) = 0,985, ambos [NV: valores típicos de catálogo], da 0,955. Se mantiene η_{M} = 0,951 con banda 0,94-0,97 [EST]; ni la ficha del reductor (F50) ni la del motor (F49) dan eficiencia. A carga parcial (< 30 % de potencia, 6-10 kn) η_{G} baja 1 a 2 puntos.

# 5. Resultado esperado 3: diámetro máximo de hélice

## 5.1 Método y datos de arreglo

5.1.1 Se calcula el máximo diámetro que se aloja sin túnel ni pocket (descartados en A4-32) con los ejes inclinados de C0 v13: hub de la hélice en (x; y; z) = (1,30; ±1,75; 0,152) m desde el espejo, crujía y línea base, brida de salida en (6,50; ±1,10; 0,869) m, de donde el eje mide 5,29 m e inclina ε = 7,85° en el plano longitudinal (7,79° en 3D, toe-out 7,13°). El método (A3-149) mide el huelgo punta-casco en 3D entre el círculo del disco normal al eje y la malla del casco, y reproduce el resultado previo de C0 (hub z 0,152; D 0,90: huelgo 0,180 m = 0,20 D; ψ 13,7°).

5.1.2 Claras recomendadas (Gerr, F19, captura aportada por la alumna; fuente primaria exacta no verificada [NV]): punta-casco 0,15-0,20 D; punta-timón 0,15 D; entre hélices ≥ 0,5 D. La cobertura de la punta superior de la pala bajo la flotación (inmersión) es:

EQ|22|cobertura = z_{flotación,local} − z_{punta superior} ;  z_{flotación,local} = T_{m} + (L_{w}/2 − x)·tan(asiento)   [cobertura y z en m]

5.1.3 La flotación local en x = 1,30 m vale: C1 0,981 m; C5 0,876 m; C7 0,853 m (peor); L0 0,858 m. La cobertura del disco (hub z 0,152; D 0,90 m) vale: C1 0,383 m = 0,43 D; C5 0,31 D; C7 0,255 m = 0,28 D (peor caso real; el 0,30 D de verificaciones previas correspondía a llegada); L0 0,29 D; dinámica a 21 kn ≈ 0,21 m = 0,23 D [EST A3].

## 5.2 Resultado

5.2.1 El diámetro máximo alojable con huelgo punta-casco ≥ 0,20 D, ε ≤ 10° y calado navegacional de C1 ≤ 1,40 m [EST A3-48] es ≈ 0,93 m como cota (0,98 m solo aceptando 0,42 D de cobertura y ψ = 14,4°). Para otras exigencias de cobertura en C1: 0,5 D → 0,86 / 0,93 / 1,00 m según calado navegacional 1,30 / 1,40 / 1,50 m; 0,30 D en C7 → 0,90 / 0,97 / 1,05 m.

5.2.2 Se mantiene D = 0,90 m con hub z = 0,152 m (97 % de la cota; calado navegacional 1,274 m). Si se pidiera D > 0,90 m, cada +0,05 m exigiría bajar el hub 0,035 m: ε +0,35°, ψ +0,3°, calado +0,06 m y aun así no llega a 0,5 D en C7. Una hélice de 0,93 m reduce la potencia al freno menos de 1 % (396,6 → 393,8 kW, A4-127): no compensa.

TABLA|Claras y cobertura de la hélice (D = 0,90 m)
| Cota | Valor | Criterio / estado |
|---|---|---|
| Calado navegacional en la hélice, C1 plena | 1,274 m | ≤ 1,40 m [EST A3-48] |
| Cobertura de la punta, C1 plena | 0,383 m = 0,43 D | < 0,5 D deseable (Gerr [NV]) |
| Cobertura de la punta, C7 ligera | 0,255 m = 0,28 D | peor caso |
| Cobertura dinámica a 21 kn | ≈ 0,21 m = 0,23 D | [EST] |
| Timón - pala | 0,89 m = 0,98 D | ≥ 0,15 D (Gerr) |
| Huelgo punta - casco (3D) | 0,180 m = 0,20 D | 0,15-0,20 D (Gerr) |
| Entre puntas de hélices | 2,60 m = 2,9 D | ≥ 0,5 D |
| Punta interior - crujía | 1,30 m = 1,44 D | - |
| Punta exterior - pantoque | 0,43 m | - |

## 5.3 Esquema dimensional

5.3.1 El esquema dimensional (perfil y vista desde popa, con cotas numeradas y cuadro) está en el plano C2_01 (Figura 5.1, DXF/PDF/PNG en `entregables/C2/planos/`). Muestra la hélice, el eje (105 mm hasta el pasacasco en x = 4,50 m; 85 mm hasta la brida), el arbotante (cojinete de 4 d = 0,42 m, centro en x = 1,87 m, voladizo 5,5 d), el timón (cuerda 0,30 m, mecha en x = 0,40 m) y las flotaciones C1 y C7. Todo el esquema es propuesta preliminar; arbotante, timón y maza son [EST].

5.3.2 El voladizo del arbotante (5,5 d) no tiene fuente (típico guiado ≤ 3-4 d [NV, sin cita]): objeción leve registrada en A4-134, a resolver con la clase en C3. El apoyo intermedio de eje es opcional (decide C3). El área de timón (0,29-0,64 m^{2} el total) es orden de magnitud; sale de maniobra (IMO MSC.137) o de ensayo.

## 5.4 Aviso de ventilación

5.4.1 La cobertura de punta (0,23-0,43 D) es menor que el 0,5 D deseable: hay riesgo de ventilación con cabeceo u ola a 21 kn. No existe criterio normativo verificable en las fuentes [NV]; bajar el hub da más cobertura pero aumenta ε, ψ y calado, y D ≥ 0,93 m no lo resuelve (A3-149). Se informa como aviso de diseño; la estabilidad del empuje en olas debe verificarse con el astillero o en ensayo.

PLANOREAL|entregables/C2/planos/C2_01_esquema_dimensional_helice.png|Plano C2_01 - Esquema dimensional del alojamiento de la hélice (perfil y popa), A2 1:30. Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.

VERTICAL

# 6. Resultado esperado 4: cavitación y hélice óptima

## 6.1 Serie B de Wageningen: implementación y validez

6.1.1 La hélice se calcula con la serie B de Wageningen:

EQ|23|J = V_{A}/(n·D) ,  V_{A} = V·(1 − w)

EQ|24|K_{T} = T/(ρ·n^{2}·D^{4}) = Σ C_{s,t,u,v}·J^{s}·(P/D)^{t}·(A_{E}/A_{0})^{u}·Z^{v}   (39 términos, F51)

EQ|25|K_{Q} = Q/(ρ·n^{2}·D^{5}) = Σ C_{s,t,u,v}·J^{s}·(P/D)^{t}·(A_{E}/A_{0})^{u}·Z^{v}   (47 términos, F51)

EQ|26|η_{0} = J·K_{T}/(2π·K_{Q})

6.1.2 Rango de la serie (F45/F51): Z de 2 a 7; A_{E}/A_{0} de 0,30 a 1,05; P/D de 0,5 a 1,4; Re ≥ 2·10^{6} (sin corrección de Reynolds [NV]). La hélice (Z 5, A_{E}/A_{0} 1,00, P/D 1,31, Re_{0,75R} ≈ 8,7·10^{6}) cae dentro del rango, a 5 % del borde en A_{E}/A_{0}. R^{2} y n de la serie no son informados por F51 (ajuste de Oosterveld y van Oossanen sobre ensayos de modelo): η_{0} es un valor de referencia con banda −8/+2 % [EST: escala, inclinación de eje y rugosidad; sin fuente] y no un dato exacto. Validación propia: B4-55 P/D 1,0 J 0,5: K_{T} = 0,2652, 10·K_{Q} = 0,4178, η_{0} = 0,505 (F51: 0,265 / 0,418 / 0,505); B5-75 P/D 1,0 de MIT: J = 0,638 / 0,745 y η_{0} = 0,607 / 0,668 (MIT: 0,64 / 0,74 y 0,61 / 0,67). Son tres puntos de control, todos de P/D 1,0 y A_{E}/A_{0} ≤ 0,75 (C2-V07/V08).

## 6.2 Relación de áreas contra cavitación

6.2.1 Criterio 1: Keller (F52, fuente secundaria):

EQ|27|(A_{E}/A_{0})_{min} = K + (1,3 + 0,3·Z)·T / ((p_{0} − p_{v})·D^{2}) ,  p_{0} = p_{atm} + ρ·g·h_{eje}

con p_{atm} = 101 325 Pa, p_{v} = 2 339 Pa (20 °C; a 15 °C y 30 °C la variación es ±2 %), Z = 5, D = 0,90 m y T por hélice según la condición. La constante K de la bihélice es [NV]: K = 0,2 es el valor de monohélice; el ejemplo de la ITU en F46 (Z 5, T 22,9 kN, D 1,0 m, h 1,0 m → 0,591) se reproduce con K = 0 (0,588; n = 1 dato), y de memoria Carlton da K = 0,1 para bihélice [NV, pedido a A2]. Se usa la banda K = 0-0,2 y como cota K = 0,2.

6.2.2 Empuje por hélice a 21 kn con los coeficientes canónicos (w −0,017, t 0,020, Ec. 15): prueba 20,27 kN; servicio +15 %: 23,31 kN; severo: 24,31 kN. Inmersión del eje por condición: C1 estática h = 0,829 m; C7 estática h = 0,701 m; 21 kn dinámica h = 0,656 m [EST A3-149]. La presión estática varía poco (p_{0} − p_{v} de 105 a 107 kPa): el efecto de la inmersión sobre Keller es menor de 2 %.

TABLA|Relación de áreas mínima de Keller por condición (D = 0,90 m; Z = 5)
| Condición | h_{eje} [m] | K = 0 | K = 0,1 | K = 0,2 |
|---|---|---|---|---|
| prueba (calma, limpio) | 0,656 (dinámica) | 0,664 | 0,764 | 0,864 |
| servicio +15 % mar | 0,656 (dinámica) | 0,763 | 0,863 | 0,963 |
| severo +15 % y sucio | 0,829 (C1 estática) | 0,783 | 0,883 | 0,983 |
| severo +15 % y sucio | 0,701 (C7 estática) | 0,792 | 0,892 | 0,992 |
| severo +15 % y sucio (gobernante) | 0,656 (dinámica) | 0,796 | 0,896 | 0,996 |

FIG|entregables/C2/informe/figuras/c2_f_keller.png|13|Relación de áreas mínima de Keller para K = 0; 0,1 y 0,2, con las líneas de A_{E}/A_{0} = 0,95; 1,00 y 1,05.

6.2.3 Decisión (A4-138, ratificada en A3-166 como cota): A_{E}/A_{0} ≥ máx. de Keller con K = 0,2 en el servicio severo ⇒ A_{E}/A_{0} = 1,00 (B5-100). Cubre K = 0,2 con 0,4 % (justo) y K = 0,1 con 12 %; el límite de la serie es 1,05. Con 0,95 (valor previo) solo se cubre K ≤ 0,15: el rango "0,74-0,94" de una versión anterior omitía el servicio severo y el peso real. Consecuencia en el rendimiento: η_{0} libre baja de 0,6824 (0,95) a 0,6779 (1,00), −0,7 %, despreciable frente a la banda de −8/+2 %. Alternativa: Z = 4 con A_{E}/A_{0} = 0,95 (K = 0,2 da 0,911), con más pulsaciones y menor rendimiento. Sensibilidad que A4 no informó y A3 cuantificó: con t = 0,07 la cota K = 0,2 da 1,033 y con t = 0,12 da 1,080, mayor que el límite 1,05 de la serie: la cavitación es sensible al mismo t incierto que gobierna las rpm.

6.2.4 Criterio 2 (Burrill / Gawn-Burrill): ABIERTO. Se calcularon los parámetros de entrada, pero el diagrama de Burrill y los coeficientes de Gawn no están en las fuentes ([NV]); la correlación de Carmichael de F46 (reconstruida por OCR) da τ_{c} < 0 en casi todo el rango y no se usa. Parámetros calculados:

EQ|28|σ_{0,7R} = (p_{0} − p_{v}) / (½·ρ·(V_{A}^{2} + (0,7·π·n·D)^{2})) [Pa/Pa; p_{0} ya incluye ρ·g·h_{eje}, Ec. 27]

EQ|29|τ_{c} = T / (A_{P}·½·ρ·V_{R}^{2}) ,  A_{P}/A_{E} = 1,067 − 0,229·P/D ,  V_{tip} = π·n·D

A 770 rpm (n = 12,83 rps) y D = 0,90 m: V_{tip} = π × 12,83 × 0,90 = 36,3 m/s (límite habitual 40-45 m/s: orden de magnitud sin fuente); σ_{0,7R} = 0,270 (h = 0,656 m); σ de punta = 0,144. τ_{c} ≈ 0,127 para la hélice adoptada (B5-100, A_{E}/A_{0} 1,00, P/D 1,307, T severo 24,3 kN, 770 rpm; verificado por A7 C2-V29) y 0,119 con A_{E}/A_{0} 1,05; los 0,123 / 0,112 de una versión previa eran de la B5-95 (P/D 1,25) y están superados. Solo con el diagrama de Burrill (τ_{c} contra σ_{0,7R}, 5-10 % de cavitación en el dorso) se podría cerrar el segundo criterio: es el primer pendiente de la alumna (apartado 12.3).

## 6.3 Hélice óptima: diámetro, paso y revoluciones

6.3.1 Método: con T = R/(2·(1 − t)) (Ec. 15), J = V_{A}/(n·D) y P/D (≤ 1,4) tales que K_{T}·ρ·n^{2}·D^{4} = T; luego K_{Q} da el par y la potencia:

EQ|30|T = R_{tot} / (2·(1 − t)) = K_{T}·ρ·n^{2}·D^{4}

EQ|31|Q_{0} = K_{Q}·ρ·n^{2}·D^{5} ;  P_{D} = 2π·n·Q_{0} / (f_{ψ}·η_{R}·f_{rug}) ;  P_{B} = P_{D}/η_{M}   [kW, con Q_{0} en kN·m y n en rps]

Aquí Q_{0} es el par de la hélice en aguas abiertas, f_{ψ} = 0,966 el factor de inclinación de eje de η_{0} (ψ = 13,8°, 0,25 % por grado [EST A4-30]), f_{rug} = 0,97 el factor de rugosidad de la hélice real [EST, sin fuente; incluido en las cifras 410 / 478 / 501 kW y sin el cual darían 398 / 464 / 486 kW, −3 %, A7 C2-V24], η_{R} = 0,882 (= P/η_{H} = 0,85/0,964; no sale de K_{Q0}/K_{Q} de la Ec. 17) y P_{B} la potencia del motor (Ec. 18).

6.3.2 Óptimo libre en rpm (servicio, caso intermedio, Z 5): D = 0,90 m da n ≈ 770 rpm, P/D 1,26 y η_{0} 0,686 (0,662 con ψ); D = 0,93 m da 730 rpm, P/D 1,27, η_{0} 0,691. El efecto de D = 0,90 → 0,93 m es menor que 1 % de P_{B} (396,6 → 393,8 kW): se mantiene 0,90 m. El óptimo en rpm cae justo en 770 rpm (reductor estándar de 2,467 con motor a 1 900 rpm): la pérdida de revoluciones frente a las 850 rpm de C0 no cuesta rendimiento; con i = 2,029 (936 rpm) el óptimo sería P/D 0,99 y η_{0} 0,639 (−3 puntos).

6.3.3 Paso fijo y servicio severo. Con la hélice de paso fijo el diseño debe garantizar que a 21 kn el motor no pida más de 100 % de rpm en ninguna condición esperada. La versión previa (B5-95, P/D 1,279) pedía 101,5 % rpm en el servicio severo con los coeficientes canónicos (A7 C2-V12, A4-139) y no se sostenía: el motor no tiene envolvente por encima de 1 900 rpm [NV]. La solución es una hélice más pesada (P/D mayor), no otro motor: B5-100, P/D 1,307 diseñada al servicio severo a 100 % rpm.

TABLA#cand|Candidatos de motor y reductor con hélice B5-100 (D 0,90 m, Z 5) diseñada al servicio severo a 100 % rpm; columnas de régimen = % rpm / kW por motor / % MCR (porcentaje sobre la MCR de cada motor: 551 kW el D16 MH y 577 kW el C18) (A4-139)
| Candidato | P/D | η_{0} prueba | Prueba | Servicio | Severo | V_{max} libre calma / +15 % / sucio [kn] | MCR requerida frente a instalada [kW] |
|---|---|---|---|---|---|---|---|
| A) D16 MH 551@1900 + ZF 2050 A i 2,467 (std) -→ 770 rpm | 1,307 | 0,648 | 96,1 / 410 / 74 | 99,1 / 478 / 87 | 100 / 501 / 91 | 22,24 / 21,30 / 21,00 | 1 094 frente a 1 102 (0,7 %) |
| B) D16 MH 551@1900 + ZF 2050 A i 2,250 (especial) -→ 844 rpm | 1,158 | 0,640 | 96,3 / 414 / 75 | 99,1 / 481 / 87 | 100 / 503 / 91 | 22,15 / 21,28 / 21,00 | 1 094 frente a 1 102 (0,7 %) |
| C) D16 MH 551@1900 + ZF 2050 A i 2,029 (std) -→ 936 rpm | 1,015 | 0,616 | 96,5 / 431 / 78 | 99,2 / 496 / 90 | 100 / 519 / 94 | 22,07 / 21,26 / 21,00 | 1 094 frente a 1 102 (0,7 %) |
| D) Cat C18 577@2100 + ZF 2050 A i 2,467 -→ 851 rpm (+0,64 t, R +5,1 %) | 1,152 | 0,639 | 96,3 / 423 / 73 | 99,1 / 491 / 85 | 100 / 514 / 89 | 22,16 / 21,28 / 21,00 | 1 115 frente a 1 154 (3,5 %) |
| E) Cat C18 577@2100 + ZF 2050 A i 2,250 -→ 933 rpm (+0,64 t, R +5,1 %) | 1,024 | 0,618 | 96,5 / 438 / 76 | 99,1 / 505 / 88 | 100 / 528 / 91 | 22,09 / 21,26 / 21,00 | 1 115 frente a 1 154 (3,5 %) |

6.3.4 Selección (A4-139, acordada A3-167): candidato A: motor D16 MH 551 kW a 1 900 rpm con ZF 2050 A i = 2,467 (estándar; 770 rpm de hélice) y hélice B5-100, Z 5, D 0,90 m, P/D 1,31 (1,307). Motivos: reductor estándar (el 2,250 es "special order" con plazo y costo [NV]); η_{0} 0,8 puntos mayor que B y 3 puntos mayor que C; el Cat C18 gana 3 % de cobertura a costa de +0,64 t y +2 % de resistencia (no compensa); el punto 4.11 se cumple. Riesgo declarado: P/D 1,31 es alto (límite de la serie 1,4; el polinomio solo está validado en P/D 1,0). La alternativa B (i = 2,250, 844 rpm, P/D 1,158; eje ≈ 4 % menor) queda si el fabricante objeta P/D > 1,25 o si C3 o el ensayo lo piden. La hélice es de paso fijo: el paso final se ajusta en pruebas.

FIG|entregables/C2/informe/figuras/c2_f_aguas_abiertas.png|12.5|Curvas de aguas abiertas K_{T}, 10·K_{Q} y η_{0} de la hélice B5-100 con P/D 1,307 (serie B, F51), con el punto de 21 kn en servicio severo.

6.3.5 Datos de la hélice adoptada: J_{0} (K_{T} = 0) = 1,35; η_{0} máximo en aguas abiertas 0,705 a J = 1,08; punto de servicio severo J = 0,951, η_{0} libre 0,678 (B5-100). Para la prueba de velocidad η_{0} con ψ y rugosidad es 0,648 (η_{0}·0,966·0,97). El η_{0} de diseño adoptado es 0,62 (banda 0,58-0,66), que incluye un −4 % [EST] adicional sin fuente por escala, cavitación y ventilación (A4-133). Hay un desacuerdo resuelto entre A3 (0,58, valor de C0) y A4 (0,66): se acordó 0,62 como referencia. Resumen de dónde se usa cada η_{0}: régimen y prueba (cálculo directo, con ψ y rugosidad) 0,635-0,648; MCR requerida (Ec. 32-33) 0,62; óptimo libre analítico (6.3.2, no es la hélice adoptada) 0,678-0,691.

# 7. Resultado esperado 5: potencia propulsiva y márgenes

## 7.1 Cadena de potencia

7.1.1 A 21 kn, con la P_{E} canónica de 429 kW (peso contado una vez), el factor propulsivo P = 0,85, η_{0} = 0,62 y η_{M} = 0,951, la potencia al freno total es:

EQ|32|P_{B,total} = P_{E} / (η_{0}·P·η_{M}) = 429 kW / (0,62 × 0,85 × 0,951) = 856 kW

7.1.2 La potencia máxima continua requerida (MCR) se obtiene con el margen de servicio del 15 % y el límite del 90 % de la Ordenanza (una sola cuenta, acordada A3-155/A3-162/A4-133/A4-136):

EQ|33|MCR_{total} = P_{E}·1,15 / (0,90·η_{0}·P·η_{M}) = 429 × 1,15 / (0,90 × 0,62 × 0,85 × 0,951) = 1 094 kW   [referencia / orden de magnitud]

NOTA|En la Ec. 33 el 0,90 es el límite de la Ordenanza 4.11 (divisor). El tope de servicio de 95 % MCR y la tolerancia de 5 % del motor [EST] NO entran en esta cuenta: aplicarlos (0,95 en lugar de 0,90) daría 1 037 kW; se informan como sensibilidad, no como valor adoptado. La MCR de 1 094 kW es un valor de verificación de referencia (cadena de valores con ±20-30 %: R, P de lecturas gráficas ±0,03, η_{0} con −4 % [EST]); con R +20 % la MCR requerida es ≈ 1,3 MW, mayor que los 1 102 kW instalados.

La potencia instalada es 2 × 551 = 1 102 kW: cubre con +0,7 % en el caso central. No hay "sobra del 20 %" (valor retirado de una versión previa, como el de 906 kW que usaba η_{0} 0,659 y P 0,925).

## 7.2 Márgenes y banda

7.2.1 Márgenes incluidos: mar de servicio +15 % (cubre H_{s} ≈ 1,0-1,35 m); ensuciamiento (+1,9 kN, solo en el servicio severo); el 90 % de MCR de la Ordenanza 4.11. A MCR = 551 kW por motor, el 90 % es 496 kW.

TABLA#banda|MCR requerida total para variaciones de un parámetro por vez (los demás en el valor central), comparada con 1 102 kW instalados
| Parámetro variado | MCR requerida [kW] | Cobertura de 1 102 kW |
|---|---|---|
| Central (P_{E} 429; η_{0} 0,62; P 0,85; η_{M} 0,951) | 1 094 | +0,7 % |
| P_{E} 416 (sin peso real) | 1 061 | +3,9 % |
| P_{E} 442 (método A7 más peso) | 1 127 | −2,2 % |
| η_{0} 0,58 (valor de C0) | 1 170 | −5,8 % |
| η_{0} 0,66 | 1 028 | +7,2 % |
| η_{0} 0,648 (cálculo directo, sin el −4 % [EST]) | 1 046 | +5,3 % |
| P 0,82 | 1 134 | −2,8 % |
| P 0,88 | 1 057 | +4,3 % |
| η_{M} 0,94 | 1 107 | −0,4 % |
| η_{M} 0,97 | 1 073 | +2,7 % |

7.2.2 La banda prudente (η_{0} 0,58-0,66; P 0,82-0,88; P_{E} 416-442 kW) es de 962 a 1 249 kW (extremos combinados 944-1 263 kW, no probables a la vez). Con el rating continuo de 516 kW por motor que anota F49 ("RC: 516", significado [NV]) la instalada sería 1 032 kW y faltaría 5,7 %. Cálculo directo de control: la potencia al freno de prueba es 410 kW por motor, que da 1 047 kW total con 1,15/0,90 sin el −4 % [EST]; en servicio severo cada motor entrega 501 kW = 91 % de MCR.

7.2.3 Conclusión de potencia: la potencia instalada cubre la MCR requerida central y la mayor parte de la banda, pero no cubre η_{0} = 0,58, P = 0,82 ni P_{E} = 442 kW. Por la regla de regresiones, la banda es un cálculo de verificación y no un valor adoptado: la MCR de 1 094 kW es un valor de referencia (no una MCR adoptada con fundamento físico propio) y la decisión de aceptar 1 102 kW instalados queda condicionada a ensayo de autopropulsión o CFD.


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

TABLA|Envolvente de plena carga del D16 MH [EST: lineal entre los dos puntos de la ficha] y límites de la caja ZF 2050 A por rpm del motor
| n_{motor} [rpm] | Q_{max} [N·m] | P_{max} [kW] | ZF continuo [kW] | ZF medio [kW] | 90 % de P_{max} [kW] |
|---|---|---|---|---|---|
| 800 | 3 267 | 274 | 249 | 302 | 246 |
| 1000 | 3 267 | 342 | 311 | 377 | 308 |
| 1200 | 3 267 | 411 | 373 | 453 | 369 |
| 1500 | 3 054 | 480 | 467 | 566 | 432 |
| 1700 | 2 911 | 518 | 529 | 641 | 466 |
| 1900 | 2 769 | 551 | 591 | 716 | 496 |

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

TABLA#perf|Performance de las dos hélices B5-100 con D16 MH + ZF 2050 A, plena admisión, C1 plena (A4-139; resistencia R_{tot} canónica; V < 14 kn de la resistencia: referencia)
| V [kn] | n_{hélice} [rpm] | J | T por hélice [kN] | T_{n} neto [kN] | Q_{motor} [N·m] | P_{B} por motor [kW] | % MCR | R calma [kN] | R severo [kN] | Límite activo |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 565 | 0,00 | 39,6 | 72,9 | 3 129 | 457 | 83 | 0,0 | 0,0 | par |
| 1 | 541 | 0,06 | 35,3 | 59,2 | 3 171 | 444 | 81 | 0,2 | 0,2 | par |
| 2 | 548 | 0,13 | 35,0 | 58,8 | 3 159 | 448 | 81 | 0,5 | 0,6 | par |
| 4 | 565 | 0,25 | 34,4 | 57,8 | 3 130 | 457 | 83 | 2,1 | 2,4 | par |
| 6 | 584 | 0,36 | 33,7 | 56,6 | 3 096 | 467 | 85 | 4,6 | 5,3 | par |
| 8 | 606 | 0,46 | 33,0 | 55,4 | 3 058 | 478 | 87 | 9,9 | 11,4 | par |
| 10 | 629 | 0,55 | 32,2 | 56,5 | 3 017 | 490 | 89 | 18,0 | 22,7 | par |
| 12 | 655 | 0,64 | 31,3 | 57,5 | 2 972 | 503 | 91 | 27,9 | 34,1 | par |
| 14 | 682 | 0,72 | 30,4 | 57,1 | 2 924 | 515 | 94 | 34,4 | 41,5 | par |
| 16 | 711 | 0,79 | 29,4 | 56,5 | 2 874 | 528 | 96 | 35,7 | 43,1 | par |
| 18 | 740 | 0,85 | 28,3 | 54,9 | 2 822 | 540 | 98 | 37,2 | 44,8 | par |
| 20 | 770 | 0,91 | 27,1 | 53,0 | 2 755 | 548 | 99 | 38,8 | 46,6 | 100 % rpm |
| 21 | 770 | 0,95 | 24,3 | 47,6 | 2 519 | 501 | 91 | 39,7 | 47,6 | 100 % rpm |
| 22 | 770 | 1,00 | 21,5 | 42,2 | 2 283 | 454 | 82 | 40,6 | 48,7 | 100 % rpm |
| 24 | 770 | 1,09 | 15,9 | 31,3 | 1 812 | 360 | 65 | 42,6 | 50,9 | 100 % rpm |
| 26 | 770 | 1,18 | 10,4 | 20,5 | 1 346 | 268 | 49 | 44,7 | 53,4 | 100 % rpm |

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
| V [kn] | C1: R_{tot} [kN] | C1: P_{E} [kW] | C5: R_{tot} [kN] | C5: P_{E} [kW] | C7: R_{tot} [kN] | C7: P_{E} [kW] |
|---|---|---|---|---|---|---|
| 6 | 4,5 | 14 | 4,3 | 13 | 4,2 | 13 |
| 10 | 17,5 | 90 | 15,8 | 81 | 15,2 | 78 |
| 14 | 33,4 | 240 | 28,8 | 208 | 27,0 | 194 |
| 18 | 36,1 | 334 | 31,7 | 294 | 29,9 | 277 |
| 21 | 38,5 | 416 | 34,3 | 370 | 32,5 | 351 |
| 24 | 41,3 | 510 | 37,2 | 459 | 35,5 | 438 |
| 26 | 43,4 | 580 | 39,3 | 526 | 37,7 | 504 |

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

