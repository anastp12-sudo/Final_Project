# Buques modelo: lanchas de prácticos de 14-23 m (Consigna C0, tareas C0.1.3 y C0.2.1)

Fecha de consulta: 2026-12-05. Datos extraídos de fichas de astilleros y catálogos en línea (lectura automática de las páginas). Todo dato dudoso está marcado "no verificado". CSV con columnas numéricas SI: `buques_modelo.csv` (25 filas; celdas vacías = dato no publicado).

Convenciones: kn y MN según fuente; hp convertidos a kW con 0,7355 (hp métrico) salvo CAT/Detroit (bhp, 0,7457). `P_total_kW` es la potencia de los motores instalados sumada. Los desplazamientos publicados pueden ser a plena carga o "lightship"; se aclara en la nota.

## Tabla (resumen)
| # | Lancha | LOA m | LWL m | B m | T m | Despl. t | Motores / P total | v kn (máx / serv.) | Autonomía MN / combustible L | Mat. | Propulsión | Fuente |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Holyhead 16m | 16,6 | 14,5 | 4,6 | 1,3 | n/d | 2x Scania DI16 600 hp (~883 kW; no verificado si por motor) | 27 / n/d | n/d / n/d | GRP | 2 FPP | [pdf](https://www.holyheadmarine.co.uk/wp-content/uploads/2015/02/16m-Pilot-Boat-18.pdf) |
| 2 | Holyhead 15m | 16,5 | 14,5 | 4,6 | 1,3 | 24 | 2x Scania DI13 550 hp (~809 kW) | 24 plena carga | n/d / 2000 | GRP | 2 FPP | [pdf](https://pdf.nauticexpo.com/pdf/holyhead-marine-services/15m-pilot-boat/32852-135957.html) |
| 3 | Damen Stan Pilot 1605 FRP | 15,7 | n/d | 4,8 | 0,8 | n/d | diésel, P n/d | 28,5 | 200 (a vmax) / 1800 | FRP | 2 waterjets | [web](https://www.damen.com:443/vessels/high-speed-crafts/stan-pilots/stan-pilot-1605-frp) |
| 4 | Damen Stan Pilot 1905 | 19,3 | n/d | 4,8 | 1,1 | n/d (DWT 4,5) | diésel, P n/d | 30 | 320 (a vmax) / 3100 | Al + FRP | 2 waterjets | [web](https://www.damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-1905) |
| 5 | Damen Stan Pilot 2205 FRP | 22,7 | n/d | 6,1 | 1,9 | n/d | 2x MTU, 1800 kW total | 30 | 300 (a vmax) / 5000 | FRP | 2 FPP | [web](https://damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-2205-frp) |
| 6 | Kewatec Pilot 1620 | 16,2 | n/d | 5,1 | 1,2 | n/d | 2x, 600 o 1000 hp (no verificado si por motor) | 27 / 25 | n/d / 2400 | Al | 2 FPP eje recto | [web](https://nauticexpo.com/prod/oy-kewatec-aluboat-ab/product-199560-576309.html) |
| 7 | Kewatec Pilot 1630 | 16,3 | n/d | 5,1 | 1,4 | n/d | ídem | 27 / 25 | n/d / 2000 | Al | 2 FPP | [web](https://www.nauticexpo.com/prod/kewatec/product-199560-576310.html) |
| 8 | Safehaven Interceptor 48 Pilot | 15,0 | n/d | 4,4 | n/d | ~17 | 2x 500 hp (~736 kW), 13 L | 25 operativa | n/d | GRP | 2 FPP, ZF | [web](https://www.safehavenmarine.com/interceptor-48-pilot) |
| 9 | Safehaven Pilot 42 | 13,2 | n/d | 4,4 | 1,35 | 16 (rosca 14,5) | Volvo D9 425 hp | 23,5 | n/d / 1600 | GRP | n/d | [web](https://afloat.ie/resources/safehaven-marine/item/69293-youghal-s-safehaven-launches-interceptor-48-pilot-boat-for-miami) |
| 10 | Med Marine MED-P16 | 16,9 (o 16,5) | n/d | 5,06 (o 4,8) | ~1,7 | n/d | Volvo Penta, n/d | 22 | n/d | Acero + Al | n/d | [web](https://www.marinelog.com/news/video-med-marine-completes-cutting-edge-med-p16-pilot-boat/) |
| 11 | Vigor/Camarc 56 ft | 16,9 | n/d | 5,0 | n/d | 27,7 (61 000 lb) | 2x CAT C18 803 bhp (~1198 kW) | ~27 / ~24 | n/d / 2498 (fuente dice 498: error de unidades) | n/d | 2 FPP | [web](https://www.vigormarine.com/projects/56-pilot-boat) |
| 12 | BWB Pilot 15 WP | 14,95 | n/d | 4,5 | 1,34 | n/d | 736 kW | 27 crucero | n/d / 1600 | Al | inboard | [web](https://nauticexpo.com/prod/baltic-workboats/product-45410-563621.html) |
| 13 | BWB Pilot 17 WP | 16,99 | n/d | 5,6 | 1,45 | n/d | 2x Volvo Penta D16 551 kW | n/d / 25 | 250 a 25 kn / 2800 | Al | 2 FPP | [pdf](https://bwb.ee/wp-content/uploads/2018/05/BWB-datasheet-PILOT-17-WP.pdf) |
| 14 | BWB Pilot 20 WP | 20,3 | n/d | 6,0 | 1,4 | n/d | 2x Volvo Penta D16MH 478 kW | 28 / 22 (ref.) | >400 a 22 kn / 3000; 150 L/h a 22 kn | Al | 2 FPP | [pdf](https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf) |
| 15 | BWB Pilot 22 WP | 22,0 | n/d | 6,4 | 1,6 | n/d | 2x D16MH 478 kW | 25 | ~300 / 3000 | Al | 2 FPP | [pdf](https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-22-WP.pdf) |
| 16 | BWB Pilot 180 | 19,5 | n/d | 5,45 | 1,85 | n/d | 1x MTU 10V2000 900 kW | 22 | 650 / 6000 | Al | 1 FPP (incumple 4.7.1) | [web](https://bwb.ee/vessel/pilot-180) |
| 17 | BWB Pilot 160 (hielo) | 16,0 | n/d | 5,3 | 2,4 | 58 | diésel-eléctrico 600 kW | 10 | 400 / 6000 | Acero + Al | 1 FPP | [pdf](https://bwb.ee/wp-content/uploads/2018/02/pilot_160.pdf) |
| 18 | Swede Ship 17 m | 17,0 | n/d | 4,9 | 0,9 | 26 | 2x Scania DSI14, P n/d | >25 | n/d / 2200 | Al | 2 FPP D=813 mm | [pdf](https://swedeship.se/wp-content/uploads/2024/06/swede_ship-17m_fast_pilot_boat_v02.pdf) |
| 19 | Naiad Pilot 17.3 | 17,3 | 15,0 | 5,6 (Bwl 4,6) | 1,5 | 21 (rosca) | 2x CAT C18 715 hp o 2x Scania DI16 750 hp | 28 / 24 | n/d / 4000 | n/d | 2 ejes | [pdf](https://www.holyheadmarine.co.uk/wp-content/uploads/2016/08/Naiad-Pilot-17.3m-Twin-Diesel-Shaft-Drive-Spec-Sheet.pdf) |
| 20 | Hike Metal 18 m | 18,0 | n/d | 5,6 | n/d | n/d | 2x Detroit 12V2000 800 hp | 25 | n/d | Al | 2 hélices | [web](https://www.nauticexpo.com/prod/hike-metal-products/product-34732-349706.html) |
| 21-24 | Docksta AP 14,7WJ / 16,5 / 17 / 20 m | 14,7 / 16,7 / 16,8 / 19,4 | n/d | 4,65 / 5,1 / 5,2 / 5,45 | n/d | 20 / 25-30 / 32,8 / 32 | 748 / 806 / 551 / 375-551 kW | 33 / 22 / 29 / 22-29 | n/d | Al | WJ / n/d | [web](https://saab.com/products/docksta-alu-pilot-boats-ap) |
| 25 | Alnmaritec ALN 111 | 16,8 | n/d | n/d | n/d | n/d | n/d | n/d | n/d | n/d | n/d | [web](https://www.nauticexpo.com/prod/alnmaritec/product-23862-482635.html) |

## Observaciones para el análisis (Agentes 3 y 4)
- Muestra con manga y calado utilizables para regresión L-B-T: filas 1, 2, 5, 6, 7, 12-15, 18, 19 (LOA 14,95-22,7 m). Desplazamiento a plena carga publicado solo en 2, 8, 9, 11, 18, 21-24 (n pequeña; ampliar con otras fuentes o completar por regresión de LOA).
- Relación B/LOA típica 0,27-0,31; calado 0,8-1,9 m (sin quilla/hélices en algunas fuentes: no verificado si "calado" incluye hélices).
- Velocidad: la mayoría de lanchas de 16-20 m operan a 22-27 kn con 2 motores de 450-1000 kW totales: coherente con 21 kn de servicio pedido.
- Material: aluminio domina en 16-22 m (BWB, Kewatec, Hike, Docksta, Damen 1905); GRP en Holyhead, Safehaven, Damen FRP (excluido por la consigna); acero solo en MED-P16 (22 kn, casco más pesado, calado 1,7 m). Para acero/aluminio ver fila 10 y filas aluminio.
- Hélices de paso fijo con 2 líneas de ejes: BWB, Kewatec, Holyhead (waterjet opcional), Vigor/Camarc, Safehaven. Cumplen Ord. 4-17 art. 4.7.1 (2 motores). Damen 1605/1905 usan waterjets (no aplican por el requisito de FPP).
- Autonomía: BWB 17 WP da 250 MN a 25 kn con 2800 L; BWB 22 WP ~300 MN con 3000 L; BWB 20 WP 150 L/h a 22 kn (956 kW instalados) -> unos 6,8 L por MN a 22 kn (calculo del investigador con datos de la fuente).
- No se encontraron en fuentes abiertas fichas técnicas de lanchas de prácticos argentinas (Río de la Plata, Bahía Blanca, Quequén, Madryn). Uruguay: ANP bautizó una lancha de prácticos construida por Nitromar S.A. (19/10/2023) sin datos técnicos publicados: https://www.gub.uy/presidencia/comunicacion/fotos/imagenes-bautismo-lancha-practicos-astillero-nitromar-sa . Chile (fuera de rango, 29,1 m, aluminio, 8 tripulantes + 4 prácticos): lancha "Vari" de TABSA, https://mundomaritimo.cl/noticias/tabsa-inicia-pruebas-de-mar-de-innovadora-lancha-de-practicaje-que-prestara-servicios-en-el-estrecho-de-magallanes . Pendiente: pedir datos a Prácticos del Río de la Plata / Bahía Blanca (no verificado que se publiquen).
- Camarc Design (UK) es el proyectista de las 16 m de Derecktor y de la 56 ft de Vigor (fichas con datos parciales: https://pdf.nauticexpo.com/pdf/derecktor/derecktor-16m-high-speed-pilot/20474-10681.html , aluminio, casco de chine con skeg, regla Lloyd's SSC). No publican LWL/B/potencia en la ficha consultada.

## Conflictos de datos registrados
MED-P16 (LOA 16,5 vs 16,9; B 4,8 vs 5,06), Vigor 56 (498 L vs 660 gal), Docksta 16.5 (25 t vs >30 t), Damen 1605 (28,5 vs 31 kn), Holyhead 16m (hp por motor o total). Usar la fila del CSV y su nota; si se necesita precisión, consultar al astillero.
