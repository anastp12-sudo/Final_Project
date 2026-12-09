
# 5. Resultado esperado 3: diámetro máximo de hélice, arreglo de ejes y túnel

## 5.1 Decisión de arreglo: por qué ejes paralelos y túnel

5.1.1 **Decisión de Ana (2026-12-08).** La alumna pidió ejes paralelos a crujía, discos de hélice convencionales y túnel solo si hace falta para tener huelgos e inclinación razonables ("nada raro en los discos"). En la versión anterior de C0 los motores estaban en y ±1,10 m pero las hélices en y ±1,75 m: los ejes divergían hacia popa 7,13° (toe-out) y las hélices quedaban más separadas (3,50 m) que los motores (2,20 m) (A3-179). Con ejes paralelos los motores no se mueven (el cárter del D16 MH, de semiancho hasta 0,535 m [NV], no deja ir más afuera de y 1,10 m) y la hélice queda en y ±1,10 m: la transmisión es recta, sin acople angular y sin disco rotado.

5.1.2 **Consecuencia geométrica.** El fondo en V es más bajo cuanto más cerca de crujía: con el eje en y 1,10 m el centro de la hélice debe bajar de z 0,152 a 0,006 m y el eje sube su inclinación de 7,85° a 9,42° (A3-179); con la distancia punta-casco de Gerr de 0,175 D (opción P1b) llega a ε 9,67° y calado de navegación 1,441 m (A3-182). El reductor ZF 2050 A admite 10° entre ejes: el motor horizontal con ε = 10° eleva la brida 0,20 m y deja 0,012 m entre la tapa del motor y la viga de cubierta (inviable).

5.1.3 **Sin túnel no hay margen (opción S1).** La mejor alternativa sin túnel (A4-172, verificada por A3-187) es D 0,92 m, Z 4, A_{E}/A_{0} 0,90, P/D 1,27: ε 9,81° con centro z −0,031 m. El margen angular al tope de 10° es 0,19°, es decir 0,017 m de posición vertical del centro, menor que la tolerancia constructiva de ±0,02 m (con el centro 0,02 m más bajo, ε = 10,03°). Además A_{E}/A_{0} queda en el tope de Keller, P/D 1,27 es alto, la cobertura de la punta en C7 es 0,47 D (límite de la regla de dedo [NV]), la punta baja 0,48 m bajo la línea base y Z 4 produce más pulsos. Es viable en papel, pero sin tolerancia.

5.1.4 **Con túnel parcial (adoptado).** El túnel (Blount, F17) es una concavidad del casco concéntrica con la hélice: la hélice sigue siendo un disco circular normal a un eje recto y horizontal en planta; no hay hélice inclinada ni acoplamientos especiales. Con D 1,00 m, Z 5, d/D 4 %, p 15 %: centro z 0,230 m, ε 7,33° y ψ 11,32° (con asiento dinámico 3,99°), P/D 1,076 (centro del rango de la serie B), punta baja 0,27 m bajo la línea base (0,22 m menos que S1: menos riesgo en varada), calado de navegación 1,282 m (sin túnel 1,441-1,465 m), eje expuesto 2,38 m y cielo del túnel bajo la flotación de C7. Los costos son: resistencia +1,32 % [EST; banda 0…+2,47 %], MCR +1,4 %, vacío 0,429 m^{3} (asiento +3,2 cm por popa), +0,16 t, motor elevado 0,03 m y complejidad constructiva (arco asimétrico en el fondo en V, mamparo BH1 recortado, limeras). Con esos costos A3 y A4 recomiendan el túnel (A3-191, A4-173) y la decisión final de Ana fue adoptarlo.

TABLA#opciones|Comparación resumida de las dos opciones con ejes paralelos (detalle y opciones descartadas: Anexo H)
| Magnitud | Sin túnel (S1, descartada) | Con túnel (adoptada) |
|---|---|---|
| Hélice | D 0,92, Z 4, A_{E}/A_{0} 0,90, P/D 1,27 | D 1,00, Z 5, A_{E}/A_{0} 0,90, P/D 1,076 |
| Centro (z) / ε / ψ | −0,031 m / 9,81° / 13,70° | 0,230 m / 7,33° / 11,32° |
| Margen angular al tope de 10° del ZF | 0,19° = 0,017 m < tolerancia ±0,02 m | 2,67° (motor) |
| Calado de navegación / punta bajo la LB | 1,465 m / 0,48 m | 1,282 m / 0,27 m |
| Keller (K 0,2) frente a A_{E}/A_{0} 0,90 | 0,881: margen 2 % | 0,872-0,881: margen 2-3 % |
| MCR requerida / autonomía | 1 093 kW / 375-313 MN [REF] | 1 118 kW / 367-306 MN [REF] |

NOTA|Fuente: A4-172 y A3-187 (S1) y A4-175/185 (túnel). Las cifras de MCR y autonomía son referencia / orden de magnitud; la penalidad del túnel (+1,32 % de R) es [EST]. La diferencia de potencia entre ambas es menor que la incertidumbre del modelo (±1 % de R).

## 5.2 Método y datos de arreglo

5.2.1 Se calcula con el módulo 3D de A3 (`c2_180_geom.py`, `c2_187_tunel_geom.py`) el máximo diámetro que se aloja y los huelgos: el huelgo punta-casco es la distancia 3D entre el círculo del disco normal al eje y la malla del casco (con el vacío del túnel, 5 604 puntos del arco). Datos de arreglo v14: centro de la hélice en (x; y; z) = (1,30; ±1,10; 0,230) m desde el espejo, crujía y línea base; brida de salida del reductor en (6,50; ±1,10; 0,899) m; eje de 5,24 m, ε = 7,33° (plano x-z); la hélice está a 2,20 m del eje opuesto. El método reproduce los resultados anteriores de A3 (huelgo 0,178 contra 0,180 m, A3-179).

5.2.2 Claras recomendadas (Gerr, F19, captura aportada por la alumna; fuente primaria exacta no verificada [NV]): punta-casco 0,15-0,20 D; punta-timón 0,15 D; entre hélices ≥ 0,5 D. Para el túnel (Blount, F17): d/D pequeño mejora el rendimiento y las presiones sobre el techo; X/D 0,5-0,6 de sección plena; techo ≤ 15° para Fn_{V} ≤ 2,5 y menor a mayor velocidad; Z y 2φ tales que no entre y salga una pala del túnel a la vez. El criterio de cobertura del túnel es que el cielo quede bajo la flotación: cielo ≤ z de la flotación de C7 − 0,05 m [EST]:

EQ|22|cielo ≤ z_{flotación,local,C7} − 0,05   ;  z_{flotación,local} = T_{m} + (L_{w}/2 − x)·tan(asiento)   [m]

5.2.3 La flotación local en x = 1,30 m es 1,016 m en C1 y 0,894 m en C7 (A4-176; T y asiento v14); el cielo (z 0,770 m) queda 0,246 m bajo C1 y 0,124 m bajo C7 (exigido ≥ 0,05 m): cumple.

## 5.3 Resultado

5.3.1 El diámetro adoptado es D = 1,00 m, con A_{E}/A_{0} = 0,90 y Z = 5. Se descarta D 1,05-1,10: con i 2,467 darían P/D < 1,0, reabren el túnel (centro, D_{t}) y no mejoran A_{E}/A_{0} (A4-172). El arreglo con el túnel cumple todas las claras recomendadas:

TABLA|Claras y arreglo de la hélice v14 (D = 1,00 m, con túnel)
| Cota | Valor | Criterio / estado |
|---|---|---|
| Huelgo punta - techo del túnel | 0,042 m medido (nominal 0,040 m = 4 % D; tolerancia ±0,010 m) | d/D ≥ 3 % con la tolerancia (A4-175); Blount F17 |
| Calado de navegación C1 (T_{nav}) | 1,282 m | < 1,40 m [EST A3-48]: cumple (sin túnel 1,44-1,47 m: no cumplía) |
| Punta baja bajo la línea base | 0,27 m | protección con zapata/skeg en C3 |
| Cielo del túnel bajo la flotación | C1 0,246 m; C7 0,124 m | ≥ 0,05 m (exigido) |
| Punta - quilla / punta - punta | 0,601 m / 1,20 m = 1,20 D | ≥ 0,5 D (Gerr) |
| Pala - timón (mecha x 0,40 m) | 0,89 m | ≥ 0,15 D (Gerr) |
| Entre ejes (y ±1,10) | 2,20 m | - |
| Tramo expuesto del eje | 2,38 m (salida del casco en x 3,66 m; z 0,533 m) | A3-190 (sin túnel 3,11 m) |
| Arbotante (centro) | x 1,875 m, apoyado sobre el techo del túnel | luz arbotante-pasacasco 17 d (A3-190) |
| Inclinación ε / ψ | 7,33° / 11,32° | ZF 10°; ψ ≤ 15° [NV] |

5.3.2 La elección de D es robusta: una variación de D de ±0,05 m cambia P_{B} menos de 1 % (A4-127) y mueve el centro y el túnel. Con el punto del centro ±0,02 m (tolerancia) ε varía 7,1°-7,5° y Keller ±0,002 (A4-175).

## 5.4 Esquema dimensional

5.4.1 El esquema dimensional (perfil y vista desde popa, con cotas y cuadro) está en el plano C2_01 (A2, 1:25; DXF/PDF/PNG en `entregables/C2/planos/`). Muestra la hélice, el eje (105 mm hasta el pasacasco; 85 mm hasta la brida), el arbotante, el timón (cuerda 0,30 m, mecha en x = 0,40 m), el túnel con su rampa, la limera y las flotaciones C1 y C7. La línea de ejes completa en la sala de máquinas y las secciones del túnel están en los planos C2_02 y C2_03. Arbotante, timón, limera y maza (162 mm) son [EST].

5.4.2 El arbotante apoya sobre el techo del túnel con zapata de 10 mm y dos palmejas (zapata del arbotante 35,3 kN, A4-166; techo 10 mm con perfiles curvos por pulsos de hélice ×1,5 [NV], A4-185). El apoyo intermedio de eje es opcional (decide C3). El área de timón (0,29-0,64 m^{2} el total) es orden de magnitud; sale de maniobra (IMO MSC.137) o de ensayo.

## 5.5 Cobertura, ventilación y aleta

5.5.1 Con el túnel la cobertura de la punta no es el criterio: el cielo está bajo la flotación en C1, C5 y C7 (0,246, 0,147 y 0,124 m) y el túnel va inundado. Blount advierte (F17) que con poca carga sobre el cielo la hélice puede aspirar aire en marcha atrás o a baja velocidad: se prevé una aleta abatible en el espejo [EST; F17 2.3] y debe verificarse con el astillero o en ensayo. Alcance de lo verificado: no existe criterio normativo numérico de inmersión en las fuentes [NV]; el valor de 0,05 m es de proyecto.

PLANOREAL|entregables/C2/planos/C2_01_esquema_dimensional_helice.png|Plano C2_01 - Esquema dimensional de la hélice con túnel (perfil y popa), A2 1:25. Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.

PLANOREAL|entregables/C2/planos/C2_03_tunel_secciones.png|Plano C2_03 - Secciones transversales del túnel parcial de hélice (A3, 1:40). Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.

VERTICAL

# 6. Resultado esperado 4: cavitación y hélice óptima

## 6.1 Serie B de Wageningen: implementación y validez

6.1.1 La hélice se calcula con la serie B de Wageningen:

EQ|23|J = V_{A}/(n·D) ,  V_{A} = V·(1 − w)

EQ|24|K_{T} = T/(ρ·n^{2}·D^{4}) = Σ C_{s,t,u,v}·J^{s}·(P/D)^{t}·(A_{E}/A_{0})^{u}·Z^{v}   (39 términos, F51)

EQ|25|K_{Q} = Q/(ρ·n^{2}·D^{5}) = Σ C_{s,t,u,v}·J^{s}·(P/D)^{t}·(A_{E}/A_{0})^{u}·Z^{v}   (47 términos, F51)

EQ|26|η_{0} = J·K_{T}/(2π·K_{Q})

6.1.2 Rango de la serie (F45/F51): Z de 2 a 7; A_{E}/A_{0} de 0,30 a 1,05; P/D de 0,5 a 1,4; Re ≥ 2·10^{6} (sin corrección de Reynolds [NV]). La hélice v14 (Z 5, A_{E}/A_{0} 0,90, P/D 1,076, Re_{0,75R} entre 6 y 10·10^{6}, según el cálculo de A7 o de A4) cae dentro del rango y el P/D en el centro de ese rango. R^{2} y n de la serie no son informados por F51 (ajuste de Oosterveld y van Oossanen sobre ensayos de modelo): η_{0} es un valor de referencia con banda −8/+2 % [EST: escala, inclinación de eje y rugosidad; sin fuente] y no un dato exacto. Validación propia: B4-55 P/D 1,0 J 0,5: K_{T} = 0,2652, 10·K_{Q} = 0,4178, η_{0} = 0,505 (F51: 0,265 / 0,418 / 0,505); B5-75 P/D 1,0 de MIT: J = 0,638 / 0,745 y η_{0} = 0,607 / 0,668 (MIT: 0,64 / 0,74 y 0,61 / 0,67). Son tres puntos de control (n = 3), todos de P/D 1,0 y A_{E}/A_{0} ≤ 0,75.

## 6.2 Relación de áreas contra cavitación

6.2.1 Criterio 1: Keller (F52, fuente secundaria):

EQ|27|(A_{E}/A_{0})_{min} = K + (1,3 + 0,3·Z)·T / ((p_{0} − p_{v})·D^{2}) ,  p_{0} = p_{atm} + ρ·g·h_{eje}

con p_{atm} = 101 325 Pa, p_{v} = 2 339 Pa (20 °C; a 15 °C y 30 °C la variación es ±2 %), Z = 5, D = 1,00 m y T por hélice según la condición. La constante K de la bihélice es [NV]: K = 0,2 es el valor de monohélice (cota); de memoria Carlton da K = 0,1 para bihélice [NV, pedido a A2]. El ejemplo de la ITU en F46 se reproduce con K = 0 (n = 1 dato). Se usa K = 0,2 como cota y K = 0,1 como alternativa.

6.2.2 Empuje por hélice a 21 kn, servicio severo (R × 1,15 + 1,9 kN, con la resistencia v14): T_{sev} = 24,68 kN (A4-175). Al incluir la penalidad del túnel (+1,32 %) en el empuje, que A4-175 había omitido, T_{sev} = 25,00 kN (A4-187, corrección de la verificación de A7 V14-22). La inmersión del eje que gobierna es la dinámica bajo el fondo: h_{mín} = 0,378 m (la estática de C7 es 0,664 m); como el túnel está inundado el efecto de h sobre Keller es menor de 3 %.

TABLA#keller|Relación de áreas mínima de Keller, K 0,2 y K 0,1 (D = 1,00 m; Z = 5; h_{mín} 0,378 m; servicio severo a 21 kn)
| Escenario | T_{sev} [kN] | Keller K 0,1 | Keller K 0,2 | Cobertura de A_{E}/A_{0} 0,90 |
|---|---|---|---|---|
| A4-175 (sin penalidad de túnel en T) | 24,68 | 0,772 | 0,872 | cubre, margen 3,2 % |
| A4-187 (con penalidad de túnel en T) | 25,00 | 0,781 | 0,881 | cubre, margen 2,2 % |
| T_{sev} +5 % (sin penalidad) | 25,91 | 0,806 | 0,906 | NO cubre |
| T_{sev} +5 % (con penalidad) | 26,25 | 0,815 | 0,915 | NO cubre |
| Z 4 en lugar de Z 5 (A4-175) | 24,68 | 0,700 | 0,800 | cubre; pero Z 4 prohibido (arco 2φ: entra y sale una pala) |

FIG|entregables/C2/informe/figuras/c2v14_keller.png|12|Relación de áreas mínima de Keller para K = 0; 0,1 y 0,2 (D 1,00 m, Z 5, T 25,0 kN por hélice) en función de la inmersión del eje, con A_{E}/A_{0} = 0,90 (adoptado) y 0,95.

6.2.3 Decisión (A4-175, ratificada por A3-192): A_{E}/A_{0} = 0,90 cubre K = 0,2 con 2-3 % de margen y K = 0,1 con más de 12 %, pero no cubre un aumento de 5 % del empuje (ni de la resistencia). A_{E}/A_{0} 0,85 solo cubre K = 0,1 (0,772-0,781). Alternativa Z 4: no se adopta porque con el arco 2φ = 91° del túnel la fracción 2φ·Z/360 vale 1,01 (entra y sale una pala a la vez: Blount 3.3 lo prohíbe), tiene MCR +1,3 % peor y más pulsos; con Z 5 la fracción es 1,27 (0,27). Queda como pedido a A2 el K de Keller para bihélice con fuente y subir a A_{E}/A_{0} 0,95 si se quisiera cubrir +5 % de T (A4-188).

6.2.4 Criterio 2 (Burrill / Gawn-Burrill): ABIERTO. Se calcularon los parámetros de entrada, pero el diagrama de Burrill y los coeficientes de Gawn no están en las fuentes ([NV]); la correlación de Carmichael de F46 (reconstruida por OCR) no se usa. Parámetros calculados (T severo por hélice, h_{mín} 0,378 m):

EQ|28|σ_{0,7R} = (p_{0} − p_{v}) / (½·ρ·(V_{A}^{2} + (0,7·π·n·D)^{2})) [Pa/Pa; p_{0} ya incluye ρ·g·h_{eje}, Ec. 27]

EQ|29|τ_{c} = T / (A_{P}·½·ρ·V_{R}^{2}) ,  A_{P}/A_{E} = 1,067 − 0,229·P/D ,  V_{tip} = π·n·D

A 770 rpm (n = 12,83 rps) y D = 1,00 m: V_{tip} = π × 12,83 × 1,00 = 40,3 m/s (límite habitual 40-45 m/s: orden de magnitud sin fuente); σ_{0,7R} = 0,219 y τ_{c} = 0,090 (la hélice sin túnel de la opción S1 daba 0,26 y 0,129: la carga baja 30 % por el mayor diámetro y Z 5). Solo con el diagrama de Burrill (τ_{c} contra σ_{0,7R}, 5-10 % de cavitación en el dorso) se podría cerrar el segundo criterio: es el primer pendiente de la alumna (apartado 12.3).

## 6.3 Hélice óptima: diámetro, paso y revoluciones

6.3.1 Método: con T = R/(2·(1 − t)) (Ec. 15), J = V_{A}/(n·D) y P/D (≤ 1,4) tales que K_{T}·ρ·n^{2}·D^{4} = T; luego K_{Q} da el par y la potencia:

EQ|30|T = R_{tot} / (2·(1 − t)) = K_{T}·ρ·n^{2}·D^{4}

EQ|31|Q_{0} = K_{Q}·ρ·n^{2}·D^{5} ;  P_{D} = 2π·n·Q_{0} / (f_{ψ}·η_{R}) ;  P_{B} = P_{D}/η_{M}   [kW, con Q_{0} en kN·m y n en rps]

Aquí Q_{0} es el par de la hélice en aguas abiertas, f_{ψ} = 1 − 0,0025·ψ = 0,972 el factor de inclinación de eje de η_{0} (ψ = 11,32°, 0,25 % por grado [EST A4-30]), η_{R} = 0,882 (= P/η_{H} = 0,85/0,964; no sale de K_{Q0}/K_{Q} de la Ec. 17) y P_{B} la potencia del motor (Ec. 18). El factor de rugosidad f_{rug} = 0,97 de la versión anterior no se aplica en los cálculos v14 de A4 (el modelo de A4-175 no lo incluye): su efecto es +3 % de P_{B} [EST], dentro de la banda.

6.3.2 Con el reductor estándar i = 2,467 y el motor a 1 900 rpm la hélice gira a 770 rpm, que es el óptimo de la serie B para D = 1,00 m con P/D en el centro del rango: J = 0,856 a 21 kn, η_{0} libre 0,687 (0,670 con ψ) con P/D 1,076. Para i = 2,029 (936 rpm) el óptimo caería a P/D ≈ 0,99 y η_{0} menor (−3 puntos) y la MCR sube 2,8 % (A4-172). La velocidad de punta 40,3 m/s está en el límite de 40-45 m/s.

6.3.3 Paso fijo y servicio severo. Con la hélice de paso fijo el diseño debe garantizar que a 21 kn el motor no pida más de 100 % de rpm en ninguna condición esperada. La hélice se diseña al servicio severo a 100 % rpm con T_{sev} = 24,68 kN (A4-175): P/D = 1,076 (con la penalidad del túnel en T, A4-187, 1,080: diferencia 0,4 %, dentro de la banda). En el modelo reproducido en este informe el servicio severo pide 100,2 % de rpm (apartado 9.2): sin margen. La alternativa es una hélice más pesada (P/D mayor) si el ensayo lo indica; el paso final se ajusta en pruebas.

6.3.4 Selección (A4-175, ratificada por A3-192): motor D16 MH 551 kW a 1 900 rpm con ZF 2050 A i = 2,467 (estándar; el 2,250 es "special order" con plazo y costo [NV]) y hélice B5-90, Z 5, D 1,00 m, A_{E}/A_{0} 0,90, P/D 1,076. Alternativas informadas y no adoptadas: A_{E}/A_{0} 0,85 (MCR 1 108 kW, +0,5 %; Keller solo K 0,1); túnel con α 15° (−0,2 % de R; riesgo de despegue en la rampa); d/D 3 % (huelgo real puede caer a 20 mm = 2 % D).

FIG|entregables/C2/informe/figuras/c2v14_aguas_abiertas.png|12.5|Curvas de aguas abiertas K_{T}, 10·K_{Q} y η_{0} de la hélice B5-90 con P/D 1,076 (serie B, F51), con el punto de 21 kn (J 0,856).

6.3.5 Datos de la hélice adoptada: J_{0} (K_{T} = 0) = 1,12; η_{0} libre a 21 kn 0,687 (con ψ: 0,670). Para η_{0} los valores de proyecto son "referencia" con banda −8/+2 %; la MCR requerida (capítulo 7) se calcula por razón de potencias al freno contra la hélice de referencia de la cadena canónica (η_{0} 0,62 de proyecto), de modo que no depende del valor absoluto de η_{0}.

# 7. Resultado esperado 5: potencia propulsiva y márgenes

## 7.1 Cadena de potencia

7.1.1 La potencia efectiva a 21 kn en prueba es P_{E} = R_{tot}·V: 40,33 kN × 10,80 m/s = 436 kW sin la penalidad del túnel y 40,86 kN × 10,80 = 442 kW con ella. La potencia al freno a 21 kn de la hélice v14 (K_{T}-K_{Q}, w −0,017; t 0,020; η_{R} 0,882; η_{M} 0,951; f_{ψ} 0,972) es 408 kW por motor, es decir 816 kW en total (74,0 % de 551 kW por motor).

7.1.2 **MCR requerida.** La cadena canónica de C2 (A4-127, A3-155) da una MCR de 1 094 kW para la hélice de referencia B5-100 D 0,90 (η_{0} 0,62; P 0,85; margen de servicio 15 %; 90 % de la Ordenanza 4.11). Para v14 A4 aplica la razón de potencias al freno a 21 kn entre la hélice v14 y esa referencia, con la misma resistencia relativa (+4,68 % por Δ, +1,32 % por túnel) y la misma pérdida por inclinación:

EQ|32|MCR_{v14} = MCR_{ref}·(P_{B,v14}/P_{B,ref}) = 1 094 kW × 1,0216 = 1 118 kW   [referencia / orden de magnitud]

EQ|33|margen disponible = 1,15·MCR_{inst}/MCR_{v14} − 1 = 1,15 × 1 102 / 1 118 − 1 = 13,4 %   (diseño: 15 %)

La razón 1,0216 es la de A7 (V14-19, reproducida con t 0,026 y w 0; con los coeficientes NPL canónicos da 1 122 kW, +0,4 %). La potencia instalada es 2 × 551 = 1 102 kW: la MCR requerida central la supera en 1,4 % (1 118 / 1 102). No hay "sobra" (valores retirados de versiones anteriores).

NOTA|En la Ec. 32 el 15 % de margen de servicio y el 0,90 de la Ordenanza están dentro de MCR_{ref}. El tope de servicio de 95 % MCR y la tolerancia de 5 % del motor [EST] NO entran en esta cuenta: aplicarlos (0,95 en lugar de 0,90) daría 1 059 kW; se informan como sensibilidad, no como valor adoptado. La MCR de 1 118 kW es un valor de verificación de referencia (±20-30 %: R, P de lecturas gráficas ±0,03, η_{0}), no una MCR adoptada con fundamento físico propio.

## 7.2 Márgenes y banda

7.2.1 Márgenes incluidos: mar de servicio +15 % (cubre H_{s} ≈ 1,0-1,35 m, apartado 3.9); ensuciamiento (+1,9 kN, solo en el servicio severo); el 90 % de MCR de la Ordenanza 4.11. A MCR = 551 kW por motor, el 90 % es 496 kW.

TABLA#banda|MCR requerida total v14 para variaciones del costo del túnel y de otros supuestos (A4-175, §4 y §8), comparada con 1 102 kW instalados
| Escenario | MCR requerida [kW] | Frente a 1 102 kW | Autonomía 21 kn [MN] |
|---|---|---|---|
| Central: túnel +1,32 % de R (d/D 4 %, α 12°) | 1 118 | +1,4 % | 367 / 306 |
| Túnel sin costo (0 %) | 1 103 | +0,1 % | 372 / 310 |
| Túnel sin crédito de eje expuesto (cota superior +2,47 %) | 1 130 | +2,6 % | 363 / 302 |
| Eje expuesto 2,44 m (brida sin elevar) | 1 118 | +1,5 % | 367 / 306 |
| Margen de pesos fijo (Δ 34,209 t) | 1 112 | +0,9 % | 369 / 307 |
| A_{E}/A_{0} 0,85 | 1 108 | +0,5 % | 370 / 308 |
| α 15° (rampa más corta) | 1 116 | +1,2 % | 367 / 306 |
| Z 4 (descartada) | 1 132 | +2,7 % | 362 / 302 |

7.2.2 La banda de MCR por el túnel es de 1 103 a 1 130 kW (de +0,1 a +2,6 % sobre la instalada). Con η_{0} = 0,58 (valor de C0 anterior) la MCR subiría a unos 1 170 kW (−5,8 % de cobertura) y con el rating continuo de 516 kW por motor que anota F49 ("RC: 516", significado [NV]) la instalada sería 1 032 kW: ambas son sensibilidades de la cadena canónica y no valores adoptados.

7.2.3 Conclusión de potencia: la potencia instalada no cubre con el margen de 15 % la MCR requerida central (13,4 %), pero la Ordenanza 4.11 se cumple con 74 % de MCR a 21 kn. Por la regla de regresiones, la banda es un cálculo de verificación y no un valor adoptado; la decisión de aceptar 1 102 kW instalados queda condicionada a ensayo de autopropulsión o CFD. Palancas si Ana quisiera recuperar el 15 % (ninguna aplicada): A_{E}/A_{0} 0,85 (MCR −0,9 %), margen de pesos fijo (−0,5 %), casco estructural real de A4-168 (R hasta −8 %), α 15° (−0,2 %), ensayo o CFD del túnel.

## 7.3 Consumo y autonomía a 21 kn

7.3.1 Con sfoc = 0,215 kg/kWh [EST; las fichas dan 198-215 g/kWh], ρ_{comb} = 0,85 kg/L y la potencia al freno de servicio de 977 kW (88,7 % de 1 102 kW; razón 1,0216 sobre los 956 kW de la cadena canónica):

EQ|q1|q = P_{B,serv}·sfoc / (ρ_{comb}·V) = 977 kW × 0,215 kg/kWh / (0,85 kg/L × 21 kn) = 11,77 L/MN   (247 L/h)

EQ|q2|autonomía = V_{comb}/q = 4 315 L / 11,77 L/MN = 367 MN ;  con reserva de 20 %: 367/1,2 = 306 MN

7.3.2 La autonomía exigida de 300 MN con 20 % de reserva (360 MN) se cumple con +1,9 % (reserva real 22,3 %). Banda [referencia / orden de magnitud]: 363 MN (túnel sin crédito de eje) a 381 MN (cadena absoluta de A7 con P_{B,serv} 941 kW); con reserva 302-317 MN. El valor central 367 / 306 MN no tiene margen frente a la cota baja (+0,8 %): es un punto justo del diseño (A4-187).
