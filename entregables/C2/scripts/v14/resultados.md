
# 9. Resultado esperado 7: régimen motor-hélice

## 9.1 Método

9.1.1 Se verifica que a 21 kn (en prueba y en servicio) el empuje de las dos hélices iguala la resistencia y que la potencia y el par que absorbe la hélice quedan dentro de lo que el motor y el reductor pueden entregar. Para cada condición de resistencia (apartado 3.8) se resuelve el punto de equilibrio a 21 kn:

EQ|36|T_{n} = 2·T·(1 − t) = R_{tot} ;  K_{T}(J) = T / (ρ·n^{2}·D^{4}) ;  n = V_{A}/(J·D)

y luego K_{Q}, el par y la potencia al freno (Ecs. 31 y 35). La velocidad de hélice resulta del avance J que da el K_{T} necesario; con la hélice de paso fijo no se puede elegir libremente: queda fijada por la resistencia.

9.1.2 Los datos de entrada son los coeficientes canónicos (w −0,017; t 0,020; η_{R} 0,882, P = 0,85), f_{ψ} = 0,972 (ψ = 11,32°), η_{M} = 0,951 y las resistencias v14 de 40,9 / 47,0 / 48,9 kN (prueba / servicio / severo; apartado 3.13). Los cálculos los hace `perf_v14.py` con el modelo de A4 (apartado 1.3.3).

## 9.2 Resultados

TABLA#regimen|Régimen a 21 kn de la hélice B5-90 (Z 5, D 1,00 m, P/D 1,076) con D16 MH + ZF 2050 A i 2,467 (caso canónico P 0,85; resistencia v14 con túnel)
{{TAB_REG}}

9.2.1 Condición de prueba y punto 4.11 de la Ordenanza. A 21 kn, con carga completa y mar calmo, el motor absorbe 408 kW = 74 % de la MCR (≤ 90 % = 496 kW) a 96,9 % de las rpm: la lancha CUMPLE el punto 4.11 con 16 puntos de margen de potencia hasta el 90 %. Con el 90 % de la MCR instalada (496 kW por hélice) la velocidad sería 23,9 kn en calma y 21,8 kn con +15 % de resistencia de servicio (A4-175 §8; reproducido por A7, V14-20). Como la hélice es "liviana" respecto del motor, a 100 % de rpm la velocidad libre es 21,9 kn en calma: el 90 % de MCR no se alcanza en calma (el motor topa por rpm antes). Procedimiento de prueba propuesto (a consultar a la Prefectura): correr a 100 % de rpm (tope) y registrar V ≥ 21 kn y las rpm. El par del motor es 71 % del límite continuo de la caja (2 971 N·m) a 21 kn.

9.2.2 Condición de servicio y servicio severo. En servicio (+15 %) el motor trabaja a 99,4 % rpm y 85 % MCR; en el severo, a 100,2 % de rpm (la hélice se diseñó para 100 % con T_{sev} de A4-175; el modelo con la resistencia completa de v14 da 100,2 %) y 89 % de MCR. El rpm depende de w, t y R y no de η_{R}.

9.2.3 Dentro de lo recomendado por el fabricante: en las tres condiciones la hélice opera entre 96,9 y 100,2 % de las rpm nominales del motor, con potencia del 74 al 89 % de la MCR, dentro de la envolvente del motor [EST] y con potencia y par por debajo del límite continuo de la caja (peor caso 2 457 N·m = 83 % de 2 971 N·m). El rating de referencia es el 2 (servicio medio comercial); la definición exacta de horas y factor de carga de ese rating no figura en las fuentes [NV]: ver el apartado 12.3.

FIG|entregables/C2/informe/figuras/c2v14_regimen.png|14|Régimen motor-hélice v14 (potencia al freno contra rpm del motor): envolvente del D16 MH [EST], 90 % de la envolvente, límites de la caja ZF 2050 A, curva de marcha libre de 12 a 21 kn y puntos de 21 kn (prueba, servicio y severo).

## 9.3 Sensibilidad del régimen a los datos inciertos

9.3.1 La hélice de paso fijo queda justa en revoluciones en el servicio severo. A4-175 estudió el aumento de empuje: con T_{sev} +5 % el Keller no cubre A_{E}/A_{0} 0,90 (apartado 6.2) y, por el mismo motivo, la rpm requerida supera 100 %. En la versión anterior (sin túnel; hélice B5-100 D 0,90) el servicio severo con t = 0,07 pedía 100,3 % y con t = 0,12 pedía 101,6 % (histórico, Anexo H); la tendencia se mantiene: la rpm es sensible a t y a la resistencia, no a η_{R}.

9.3.2 Si el t real fuera mayor que 0,07 (rango de A2) o la resistencia superara +5 %, el 21 kn del servicio severo no se sostendría (aproximadamente −0,2 kn por cada 1 % de exceso de rpm). El 21 kn de servicio (+15 %) tiene 0,6 % de margen de rpm y 15 % de potencia. Se informa como límite de la solución y no como garantía. Se resuelve con ensayo de autopropulsión o CFD y con el ajuste del paso de la hélice en las pruebas (hélice de paso fijo).

# 10. Resultado esperado 8: performance de la hélice entre cero y la velocidad máxima

## 10.1 Método

10.1.1 Para cada velocidad V de 0 a 26 kn se calcula con la serie B (Ecs. 23 a 26) la curva de la hélice adoptada (B5-90, D = 1,00 m, P/D = 1,076, Z = 5) y se resuelve la rpm con el motor a plena admisión: la rpm queda limitada por el menor entre el 100 % de rpm del motor (1 900 rpm; 770 rpm de hélice) y el que permite la envolvente de par del motor [EST]. El empuje neto es T_{n} = 2·T·(1 − t) (Ec. 36) con t(V = 0) = 0,08 [NV] y la potencia es la absorbida por la hélice. La velocidad máxima libre es el cruce T_{n} = R_{tot}. Se aplica el método estándar K_{T}-K_{Q}-J [NV-cátedra]; el apunte de la cátedra no está en el repositorio.

EQ|37|V_{max}:  T_{n}(V_{max}) = R_{tot}(V_{max}) ;  K_{T}(J) = 0  ⇒  J_{0} = 1,12  (empuje nulo)

EQ|x38|Q_{motor} = K_{Q}·ρ·n^{2}·D^{5} / (f_{ψ}·η_{R}·η_{M}·i) ;  P_{B} = 2π·n_{motor}·Q_{motor} / 1 000   [N·m; kW]

## 10.2 Resultados

FIG|entregables/C2/informe/figuras/c2v14_performance6.png|16.5|Performance de la hélice B5-90 con D16 MH + ZF 2050 A de 0 a 26 kn: K_{T} y 10·K_{Q}, empuje neto y resistencia, par del motor, rpm de hélice, potencia al freno y empuje por hélice.

{{TAB_PERF}}

10.2.1 Hasta unos 18 kn el motor entrega su par máximo (limitado por la envolvente de par [EST]) y las rpm de hélice crecen; a partir de ahí la hélice llega al 100 % de las rpm del motor y la potencia absorbida deja de crecer. El salto entre 0 y 0,5 kn proviene de t(0) [NV] y del par máximo supuesto: es un artefacto del modelo y no de la hélice. Los valores por debajo de 14 kn dependen de una resistencia que es referencia / orden de magnitud.

10.2.2 Velocidad máxima libre (T_{n} = R_{tot}, motor a 100 % rpm): {{VMAX}}. Orden de magnitud: R ± 10 % equivale a ± 0,4 kn. El servicio severo a 21 kn queda justo (apartado 9.3).

FIG|entregables/C2/informe/figuras/c2v14_R_PE.png|15|Resistencia total y potencia efectiva v14 de C1 plena (con túnel y Δ 34,404 t): calma y limpio (prueba), servicio +15 % y severo; V < 14 kn es referencia / orden de magnitud.

## 10.3 Gráficos de KT, KQ, empuje, par, rpm y potencia

10.3.1 La figura de performance muestra K_{T} y 10·K_{Q} en función de la velocidad (a través de J), el empuje neto y la resistencia, el par, las revoluciones, la potencia al freno y el empuje por hélice. La curva de aguas abiertas completa (K_{T}, K_{Q} y η_{0} contra J) está en la figura de 6.3. El rendimiento η_{0} de la hélice a 21 kn es 0,687 (J = 0,856).

## 10.4 Empuje estático (bollard pull)

10.4.1 A velocidad cero (J = 0) K_{T0} = {{KT0}} y 10·K_{Q0} = {{KQ0}} (extrapolación de la serie, sin ventilación ni cavitación). Con el par máximo del motor [EST], {{BOLLARD}} Es una cota de orden de magnitud (±30 % o más): no se usa como valor adoptado. Con túnel y poca carga sobre el cielo (0,124 m en C7) el bollard puede ventilar: valor de referencia.

EQ|x39|T_{bollard} = K_{T0}·ρ·n^{2}·D^{4}   [kN por hélice; n en rps]

10.4.2 Aceleración. No se calcula en v14: el tiempo teórico de 0 a 21 kn de la versión anterior (12-13 s, cota optimista) no se usa como valor adoptado (A4-130).

# 11. Impacto sobre C0, C1 y C3 (aplicado en v14)

## 11.1 Qué cambió en C0 con la decisión de arreglo y la selección de C2

11.1.1 Por autorización de Ana, C0 y C1 se cambiaron directamente (registro en `equipo/registro_cambios_v14.md`; A3-194/195); C3 se recalculó con el túnel (A4-183). La tabla resume lo que C2 aporta a esos entregables (valores v14; los anteriores son históricos y están en el Anexo H).

TABLA#c0|Cambios de C0 / C1 / C3 originados en C2 (v14 vigente; fuente A4-178, A4-181/182, A3-192/194)
| Ítem | Anterior (histórico, no vigente) | v14 vigente |
|---|---|---|
| Disposición de ejes | divergentes (toe-out 7,13°), hélices en y ±1,75 m | paralelos a crujía, y ±1,10 m, sin toe-out |
| Hélice | D 0,90 m, Z 5, P/D 1,31 (B5-100) | D 1,00 m, Z 5, P/D 1,076 (B5-90), 770 rpm |
| Túnel | no | parcial: d/D 4 %, p 15 %, α 12°, 2,99 m; vacío 0,429 m^{3}; +0,161 t |
| Inclinación ε / ψ | 7,79° / 13,8° | 7,33° / 11,32° |
| Motor + reductor | 2,958 t (clase menor) | D16 MH + ZF 2050 A: 4,058 t (+1,10 t), elevado 0,03 m |
| Salida del eje | x 4,50 m | x 3,66 m (tramo expuesto 2,38 m) |
| Δ de plena carga / T / asiento (C1) | 32,908 t / 0,952 m / +7,3 cm | 34,404 t / 0,974 m / +9,6 cm |
| KG / LCG (C1) | 1,787 / 8,193 m | 1,768 / 8,184 m |
| GM_{c} (C1 / C5) | 2,73 / 2,32 m | 2,88 / 2,50 m (cota sin crédito del túnel: C5 2,39) |
| MCR requerida / margen | 1 094 kW / +0,7 % cubierto | 1 118 kW / la requerida supera 1,4 % a la instalada; margen 13,4 % |
| Consumo / autonomía a 21 kn | 11,50 L/MN / 375-313 MN | 11,77 L/MN / 367-306 MN (banda 363-381 / 302-317) |
| Equipos | fondeo móvil x 16,0 m; seguridad x 15,0 m | x 18,2 m; x 16,0 m (A3-193; A4 proponía 17,0) |
| Regla de GM de C1 | GMc ≥ 2,15 m | GMc ≥ 2,30 m (A4-187: el agua dulce exige 2,254-2,272 m) |
| C3: n_cg / túnel como estructura | 1,42 g / - | 2,50 g (costero; A4-185) / techo 10 mm, 221 kg + arbotante 16 kg [EST ±30 %] |

11.1.2 Izado: el grupo D16 MH + ZF pesa 1,97-2,10 t (RC 2,30 t); con +5 % de fluidos 2,42 t < 2,5 t: el cáncamo de 2,5 t (A4-164) se mantiene. La elevación del motor 0,03 m deja 0,216 m entre la tapa y la viga de cubierta (A3-190). Quedan abiertos del lado de C3 (A4-188, A3-205): huelgo del cárter D16 MH con las varengas y el forro, y el recálculo del techo del túnel con 117 kPa.

11.1.3 Estabilidad (C1 v14, A4-176/182): el motor real y el túnel suben GM (KG −0,02 m, KMt +0,14 m): GM_{c} de C1 2,88 m y de C5 2,50 m; K1-K9 cumplen en todas las condiciones. El túnel no abre al interior y no es abertura de inundación; resta 0,34 m³ a E1 y 0,072 m³ a E2 en el cálculo de averías.

# 12. Conclusiones, pendientes y límites del trabajo

## 12.1 Conclusiones

12.1.1 La disposición con ejes paralelos y túnel parcial da una hélice de D 1,00 m (Z 5, A_{E}/A_{0} 0,90, P/D 1,076) con margen en todo lo convencional (ε 7,33°, ψ 11,32°, huelgo, calado de navegación 1,282 m) y sin elementos especiales en el disco. Sin túnel el margen angular era menor que la tolerancia constructiva (0,017 m < ±0,02 m).

12.1.2 La potencia instalada de 2 × 551 kW queda 1,4 % por debajo de la MCR requerida central (1 118 kW; banda 1 103-1 130 kW): el margen de servicio disponible es 13,4 % y no 15 %, pero el punto 4.11 se cumple con 74 % de MCR a 21 kn (23,9 kn en calma al 90 %; 21,8 kn con +15 %). Es el valor central de una cadena con incertidumbre de ±20-30 %: referencia / orden de magnitud.

12.1.3 La selección es 2 × D16 MH rating 2 + 2 × ZF 2050 A (i 2,467, 770 rpm) con hélices B5-90 de 1,00 m (paso fijo, a ajustar en pruebas). El eje portahélice de 105 mm y el intermedio de 85 mm son [NV] a confirmar por la clase en C3. La autonomía de 367 / 306 MN (banda 363-381 / 302-317) cumple los 300 MN con 20 % de reserva por +1,9 %, sin margen en la cota baja.

## 12.2 Límites, riesgos y autocrítica

- La hélice queda "justa" en rpm en el servicio severo (100,2 %) y Keller (K 0,2) no cubre un aumento de 5 % del empuje: es una decisión de proyecto y no una garantía.
- El costo del túnel (+1,32 % de R) es [EST] (banda 0…+2,47 %); el modelo de Ellis/Borda (+21…43 %) no aplica al casco de planeo (Fn_{V} 1,92) pero no hay ensayo: se recomienda CFD o ensayo.
- La pérdida por inclinación de eje (0,25 %/°) y el η_{0} de proyecto son [EST]; P/D 1,076 está en el centro del rango de la serie B pero los puntos de control son de P/D 1,0 (n = 3).
- La envolvente del motor es [EST] (dos datos de la ficha); la curva real no está.
- Los coeficientes w y t son lecturas gráficas del NPL (±0,03; no son regresiones).
- La resistencia a menos de 14 kn, la resistencia en mar y la profundidad restringida son orden de magnitud o sin método; la corrección de Schlichting-Lackenby es [NV].
- El factor ½ de la Eq. 19 de F22 es [NV] (leído de imagen); el área frontal y el factor 2,0 del aire son [EST].
- El peso del túnel y de las hélices es [EST ±30 %] (Δ ±0,2 t); la masa de las hélices de Ni-Al Ø 1,00 m está pendiente de ficha.
- La punta baja de la hélice queda 0,27 m bajo la línea base: exige protección (zapata o skeg) en C3; el calado de navegación 1,282 m está bajo la referencia de 1,40 m [EST].
- Las fuentes se leyeron como resúmenes; no se descargaron los PDF originales.

## 12.3 Qué falta de la alumna

TABLA|Material que debe aportar la alumna y qué cierra
| Pendiente | Qué cierra |
|---|---|
| Apunte de la cátedra de performance de hélice (resultado 8) | contrastar el método K_{T}-K_{Q}-J y la marcha libre; bollard pull |
| Diagrama de Burrill (τ_{c} contra σ_{0,7R}) o Carlton cap. 9, coeficientes de Gawn; K de Keller para bihélice con fuente | segundo criterio de cavitación (ABIERTO); A_{E}/A_{0} 0,95 si se quiere cubrir +5 % de T |
| Curvas de par, potencia y consumo completas del D16 MH y su rating continuo; manual de instalación (inclinación máxima, ancho del cárter, descenso del ZF, peso húmedo) | reemplazar la envolvente [EST]; confirmar motor 2,67° proa abajo y huelgo del cárter |
| Ficha de rendimiento del ZF 2050 A; confirmar con ZF el rating "medio" a baja rpm | η_{M} y par máximo del motor frente a la caja |
| Texto original de IACS UR M68 y confirmación de la clase en C3 (factor k, σ_{B}) | diámetro de eje 105 mm [NV] (rango 100-110 mm) |
| Ficha de masa de la hélice Ni-Al Z 5 Ø 1,00 m | peso del túnel y hélices (+0,2 t [EST]) |
| Mercier-Savitsky F26 original (factor ½ de la Eq. 19); texto de Gerr y Ellis-Alder (F16, F25) sobre túneles | M2 sin [NV]; techo ≤ 12° y rampa |
| Datos medidos de t y w a Fn 0,7-0,9 o ensayo de autopropulsión / CFD del túnel | rpm del servicio severo, P y costo del túnel |
| Percentil y período de la carta H-5099 (F62) y datos de corrientes y profundidades locales | límite de mar de servicio (apartado 3.9) |
| Datos de carátula: nombre, docente, fecha, legajo | carátula y rótulos de planos ([completar]) |

12.3.1 Pedidos vigentes a A2: Burrill/Gawn y K de Keller bihélice; F26 original; UR M68 original; curva de par y rating continuo del D16 MH; límite de inclinación y descenso del ZF 2050 A; datos de t y w a Fn 0,7-0,9; profundidades y corrientes de Bahía Blanca y del Río de la Plata.

12.3.2 Las planillas de cálculo son programas de Python: no se adjuntan archivos de Excel.

