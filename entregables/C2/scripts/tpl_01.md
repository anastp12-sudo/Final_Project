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

{{TAB_RV}}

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
