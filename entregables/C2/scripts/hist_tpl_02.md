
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

{{TAB_PROP}}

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

{{TAB_CAND}}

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
