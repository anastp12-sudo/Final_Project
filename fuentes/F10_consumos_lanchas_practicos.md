# F10 | Consumos de referencia de lanchas de prácticos y afines (15–23 m) a 20–28 kn

**Consultada:** 2026-12-05. Objetivo: contrastar el consumo adoptado, **11,2 L/MN a 21 kn** (= 235 L/h; 930 kW de servicio x ~0,21 kg/kWh / 0,84 kg/L [estimado, cálculo del Agente 3/4; A3-34]).
Convenciones: L/MN = (L/h)/(kn). Diésel 0,84 kg/L [estimado].

| # | Lancha (eslora, material, desplazamiento) | Motores / potencia | Condición | Consumo | L/MN | Fuente / estado |
|---|---|---|---|---|---|---|
| 1 | BWB Pilot 20 WP (20,3 m, Al, ~33 t) | 2 x 478 kW (956 kW) | 22 kn | 150 L/h | **6,8** | datasheet bwb.ee (F09). Carga/estado de mar **no declarados** |
| 2 | BWB Pilot 20 WP | idem | 22 kn | 140 L/h (37 gal/h) | 6,4 | página balticworkboatsus.com (F09) |
| 3 | BWB Pilot 20 WP | idem | 28 kn | 220 L/h | 7,9 | folleto WP 2019 (F09) |
| 4 | BWB Patrol 22 WP (21,97 m, Al, ~40 t) | 2 x 405 kW (810 kW) | 20 kn (vmax 22 kn) | 150 L/h | **7,5** | folleto WP 2019 (F09). Patrullera, no pilot |
| 5 | BWB Pilot 15 WP (15 m, Al, ~22,9 t) | 2 x 368 kW | 25 kn | 150 L/h | 6,0 | folleto 2018/2019. Medido en 15 m similar: 115 L/h a 21 kn (5,5 L/MN) y 168 L/h a 27 kn (6,2 L/MN); no explícito que sea el mismo buque |
| 6 | Blyth Workcat 17 m (GRP, doble pantoque) | MAN "latest technology" (nº y kW no dados) | 20 kn / 18 kn / 26+ kn | 79 / 64 / 130 L/h **por motor** | 7,9 (si son 2 motores) / 7,1 / 10,0 | https://www.marinelink.com/news/consumption-confirmed345431 . Predicción MAN confirmada en 2 viajes; el 18 kn es medido con mar de 3 m. **Nº de motores no verificado (asumí 2)** |
| 7 | Pilot boat Damen usado 07602 (16,9 m, GRP, 25 GRT) | 2 x MAN D2840LE, 1086 hp total (≈ 810 kW) | vmax 26 kn | 224 L/h | 8,6 | https://medialibrary.damen.com/m/34605c5a17a6868c/original/07602-pilot-boat-damen-trading-specifiation.pdf (1997). Tanque 2800 L |
| 8 | Damen Stan Pilot 1905 (19,3 m, Al + FRP, waterjet) | no publicada | 30 kn (autonomía 320 MN a vmax) | tanque 3,1 m3 | <= 9,7 (derivado, incluye reserva) | https://www.damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-1905 ; waterjets: no es modelo válido |
| 9 | Damen Stan Pilot 2205 (22,7 m, 2 x 1800 kW?) | 1800 kW (meta-descripción, no verif.) | 300 MN a vmax 30 kn con 5 m3 | - | <= 16,7 (derivado) | F01 / buques_modelo.csv; cota superior, a 30 kn |
| 10 | BWB Pilot 22 WP (22 m, Al) | 2 x 478 kW | 25 kn, 300 MN, 3000 L | - | <= 10 (derivado) | datasheet [2] sin consumo; cota superior por autonomía con reserva |

## Lectura
- Las cifras "L/h a velocidad de servicio" directas (filas 1–7) están en **6,4–8,6 L/MN** (hasta 10 L/MN a vmax de lanchas de 17 m). Nuestro **11,2 L/MN a 21 kn es 1,3–1,75 veces** esas cifras, y 1,64 veces la de BWB 20 WP (A3-34).
- Pero las referencias no declaran carga ni margen de mar; son datos de astillero (**no verificados**), no ensayo independiente. Los BWB son wave-piercing doble pantoque (ventaja de resistencia, F06/F07).
- Contraste con potencia: BWB 20 WP a 22 kn implica ~590 kW (SFC 215 g/kWh [est.]); nuestro 930 kW a 21 kn (A3/A4). Mi cálculo indicativo con NTUA extrapolado (F07) da 650–750 kW al eje a 21 kn con Δ 35,2 t [estimado, fuera de rango]; o sea, el valor adoptado queda ~25–40 % arriba de esa estimación y ~58 % arriba del implícito BWB. **El 11,2 L/MN es conservador**, no contradictorio con la autonomía (300 MN x 11,2 = 3360 L + 15 % ≈ 3,9 m3).
- Dato faltante para contraste mejor: curva potencia-velocidad medida con carga conocida de alguna lancha 18–22 m (no encontrada en fuentes abiertas). Posibles pedidos: BWB (sales@bwb.ee), Damen, Safehaven Interceptor 60 (la página no da consumo).
