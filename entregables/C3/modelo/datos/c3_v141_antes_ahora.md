# C3 v14.1: antes (v14, n_cg 1,424 g) / ahora (v14.1, n_cg 2,496 g)  [A4-185]

Causa: A7 (V14-27) mostro que 1,42 g es la cota de la regla solo para servicio Riverine. La lancha de practico opera en el mar abierto proximo a la boya de practico (Coastal): 3-2-2/1.1 con h1/3 = 2,5 m (Tabla 1) da n_cg = 2.496 g (Vm 21.9 kn, tau 4 deg, beta 19.1 deg, Bw 5.266 m, Delta 34400 kg; tope de la regla 2.68 g). Base v14.1 = 2.496 g (+75 %); Delta, Bw, Lw sin cambio.

## 1. Presiones de diseno (kN/m2), FD = FV = 1,0 [FIG]
| presion | v14 (1,424 g) | v14.1 (2,496 g) | variacion |
|---|---|---|---|
| fondo, slamming 3-2-2/1.1.2 | 81.2 | 117.1 | +44 % |
| costado, slamming 1.3.1 (Kv 1,0) | 23.9 | 34.5 | +44 % |
| costado, slamming 1.3.1 (Kv 2,0, proa) | 38.0 | 59.2 | +56 % |
| tanque de combustible, z 0,2 (9.1) | 28.5 | 37.4 | +31 % |
| fondo, hidrostatica 1.1.3; costado hidrostatica; cubierta; mamparos estancos | 35.7; sin cambio | sin cambio | 0 |

## 2. Espesores de chapa por zona (mm): v14 -> v14.1 (5083-H116)
| zona | x (m) | fondo | costado | cubierta |
|---|---|---|---|---|
| E1 | 0.0-2.0 | 6 -> **7** | 5 -> **5** | 5 -> **5** |
| E2 | 2.0-5.5 | 6 -> **7** | 5 -> **5** | 6 -> **6** |
| E3 | 5.5-10.0 | 7 -> **8** | 7 -> **7** | 6 -> **6** |
| E4 | 10.0-14.0 | 7 -> **8** | 8 -> **8** | 6 -> **6** |
| E5a | 14.0-16.0 | 7 -> **8** | 8 -> **8** | 6 -> **6** |
| E5b | 16.0-18.0 | 7 -> **10** | 8 -> **8** | 6 -> **6** |
| E6 | 18.0-20.89 | 10 -> **12** | 7 -> **7** | 5 -> **5** |

## 3. Perfiles canonicos por zona: los que cambian (v14 -> v14.1)
| zona | miembro | v14 | v14.1 |
|---|---|---|---|
| E1 | long_fondo | FB60x6 | **T70x4+40x5** |
| E1 | long_costado | FB40x6 | **FB50x5** |
| E1 | vagra_fondo | T90x4+40x5 | **T90x6+40x5** |
| E1 | varenga | T120x5+50x5 | **T140x5+60x6** |
| E1 | cuaderna_costado | T80x4+40x6 | **T110x4+40x5** |
| E2 | long_fondo | T100x4+40x5 | **T110x5+40x6** |
| E2 | long_costado | L60x40x4 | **T60x4+40x5** |
| E2 | vagra_fondo | T140x6+50x5 | **T140x8+80x5** |
| E2 | varenga | T160x6+100x5 | **T200x8+50x8** |
| E2 | cuaderna_costado | T140x4+40x5 | **T160x5+40x5** |
| E3 | long_fondo | T100x4+40x5 | **T110x5+40x6** |
| E3 | long_costado | T60x4+40x5 | **T70x4+40x5** |
| E3 | vagra_fondo | T120x6+60x6 | **T140x8+50x8** |
| E3 | varenga | T160x6+100x5 | **T180x8+100x5** |
| E3 | cuaderna_costado | T140x4+80x5 | **T180x5+50x6** |
| E4 | long_fondo | T100x4+40x5 | **T120x5+40x5** |
| E4 | long_costado | T70x4+40x6 | **T80x4+40x6** |
| E4 | vagra_fondo | T120x6+60x6 | **T140x8+50x8** |
| E4 | varenga | T160x6+50x8 | **T200x8+50x6** |
| E4 | cuaderna_costado | T180x5+60x8 | **T200x6+100x5** |
| E5a | long_fondo | L60x40x4 | **T80x4+40x5** |
| E5a | long_costado | FB60x6 | **T70x4+40x5** |
| E5a | vagra_fondo | T90x4+40x5 | **T90x6+40x5** |
| E5a | varenga | T90x4+40x5 | **T100x5+50x5** |
| E5a | cuaderna_costado | T180x5+50x6 | **T200x6+60x8** |
| E5b | long_fondo | T70x4+40x5 | **T80x5+40x5** |
| E5b | long_costado | FB60x6 | **T70x4+40x5** |
| E5b | vagra_fondo | T90x4+40x5 | **T90x6+40x5** |
| E5b | varenga | T110x4+40x5 | **T120x5+50x5** |
| E5b | cuaderna_costado | T160x5+50x8 | **T220x6+60x5** |
| E6 | long_fondo | T80x5+40x5 | **T70x8+40x5** |
| E6 | long_costado | FB60x6 | **T70x4+40x5** |
| E6 | vagra_fondo | T90x4+40x5 | **T90x6+40x5** |
| E6 | varenga | T140x5+50x6 | **T140x6+60x8** |
| E6 | cuaderna_costado | T140x5+50x8 | **T160x6+100x5** |

(35 perfiles cambian de 56; el margen de seleccion SM >= 1,05 se mantiene.)

## 4. Verificacion 6.1-6.5 en #14 (S1, x 7,0 E3), #30 (S2, x 15,0 E5a) y BH3 (x 10,0)
**S1 #14 (E3)**

| miembro | p v14 -> v14.1 (kPa) | requerido v14 -> v14.1 | adoptado v14 -> v14.1 | margen v14.1 |
|---|---|---|---|---|
| chapa fondo | 81.2 -> 117.1 | 6.07 mm -> 7.29 mm | 7 mm -> **8 mm** | +10 % |
| chapa costado | 25.8 -> 25.8 | 6.21 mm -> 6.21 mm | 7 mm -> **7 mm** | +13 % |
| chapa cubierta | 11.4 -> 11.4 | 4.80 mm -> 4.80 mm | 6 mm -> **6 mm** | +25 % |
| long. fondo | 81.2 -> 117.1 | SM 26.6 cm3 -> SM 38.4 cm3 | T100x4+40x5 -> **T110x5+40x6** | +11 % |
| long. costado | 23.9 -> 34.5 | SM 14.4 cm3 -> SM 17.4 cm3 | T60x4+40x5 -> **T70x4+40x5** | +11 % |
| long. cubierta | 11.4 -> 11.4 | SM 10.0 cm3 -> SM 10.0 cm3 | L60x40x4 -> **L60x40x4** | +36 % |
| varenga (piso) | 81.2 -> 117.1 | SM 103.7 cm3 -> SM 149.5 cm3 | T160x6+100x5 -> **T180x8+100x5** | +6 % |
| vagra de fondo | 81.2 -> 117.1 | SM 60.9 cm3 -> SM 87.8 cm3 | T120x6+60x6 -> **T140x8+50x8** | +6 % |
| cuaderna de costado | 19.9 -> 34.5 | SM 72.6 cm3 -> SM 94.5 cm3 | T140x4+80x5 -> **T180x5+50x6** | +5 % |
| bao lateral | 11.4 -> 11.4 | SM 22.8 cm3 -> SM 22.8 cm3 | T80x4+40x6 -> **T80x4+40x6** | +11 % |
| bao central (3,2 m sin puntales) | 11.4 -> 11.4 | SM 103.6 cm3 -> SM 103.6 cm3 | T200x6+70x8 -> **T200x6+70x8** | +67 % |

**S2 #30 (E5a)**

| miembro | p v14 -> v14.1 (kPa) | requerido v14 -> v14.1 | adoptado v14 -> v14.1 | margen v14.1 |
|---|---|---|---|---|
| chapa fondo | 81.2 -> 117.1 | 6.04 mm -> 7.26 mm | 7 mm -> **8 mm** | +10 % |
| chapa costado | 26.6 -> 59.2 | 7.27 mm -> 7.71 mm | 8 mm -> **8 mm** | +4 % |
| chapa cubierta | 11.4 -> 11.4 | 4.80 mm -> 4.80 mm | 6 mm -> **6 mm** | +25 % |
| long. fondo | 81.2 -> 117.1 | SM 8.2 cm3 -> SM 10.8 cm3 | L60x40x4 -> **T80x4+40x5** | +115 % |
| long. costado | 38.0 -> 59.2 | SM 6.9 cm3 -> SM 9.9 cm3 | FB60x6 -> **T70x4+40x5** | +98 % |
| long. cubierta | 11.4 -> 11.4 | SM 2.5 cm3 -> SM 2.5 cm3 | FB40x5 -> **FB40x5** | +27 % |
| varenga (piso) | 81.2 -> 117.1 | SM 25.2 cm3 -> SM 36.3 cm3 | T90x4+40x5 -> **T100x5+50x5** | +6 % |
| vagra de fondo | 81.2 -> 117.1 | SM 15.2 cm3 -> SM 22.0 cm3 | T90x4+40x5 -> **T90x6+40x5** | +38 % |
| cuaderna de costado | 38.0 -> 59.2 | SM 92.8 cm3 -> SM 144.6 cm3 | T180x5+50x6 -> **T200x6+60x8** | +9 % |
| bao lateral | 11.4 -> 11.4 | SM 11.4 cm3 -> SM 11.4 cm3 | T60x4+40x5 -> **T60x4+40x5** | +37 % |
| bao central (3,2 m sin puntales) | 11.4 -> 11.4 | SM 51.8 cm3 -> SM 51.8 cm3 | T120x4+60x6 -> **T120x4+60x6** | +11 % |

**BH3 (#20)**: sin cambio: la carga es hidrostatica (3-2-2/9.3), no depende de n_cg.

| miembro | p (kPa) | requerido | adoptado |
|---|---|---|---|
| mamparo estanco chapa | 23.7 (v14 23.7) | 4.80 (v14 4.80) | 5.0 (v14 5.0) |
| mamparo estanco refuerzo inferior | 16.7 (v14 16.7) | 11.66 (v14 11.66) | L60x40x4 (v14 L60x40x4) |
| mamparo estanco refuerzo superior | 4.9 (v14 4.9) | 1.64 (v14 1.64) | FB30x5 (v14 FB30x5) |
| mamparo estanco trabe | 9.7 (v14 9.7) | 20.80 (v14 20.80) | T80x4+40x5 (v14 T80x4+40x5) |

6.1 material (5083-H116 chapa, 6082-T6 perfiles livianos): sin cambio; 6.2 global SM_prov/SM_req y corte: ver c3_abs_verificacion.txt (cumple, relacion >= 2,5); 6.3 continuidad: saltos de chapa de fondo E5b 10 mm -> E6 12 mm y E5a 8 -> E5b 10 mm (salto <= 2 mm: sin bisel especial); 6.4 pandeo: chapa de cubierta 6 mm y longitudinales OK; 6.5 corrosion: la regla no fija margen (sin cambio).

## 5. Pesos estructurales (kg; central [bajo-alto])
| pieza | v14 | v14.1 |
|---|---|---|
| MODELO POR ZONAS (sin reserva/porcentajes) | 8173 [8173-8173] | 8829 [8829-8829] |
| Bancadas D16 MH (alma 8 + ala 100x10, cartelas, asientos) menos vagras ya contadas y menos reserva 0,25 t | -115 [-164--60] | -135 [-184--80] |
| Vagras de cubierta y +-1,6 (netas de LC4) | 231 [139-266] | 231 [139-266] |
| Escotillas de motor 2x: marco + tapas - corte de cubierta - baos cortados | 76 [61-95] | 76 [61-95] |
| Vigas de izado (4) + cancamos (4) | 45 [40-54] | 55 [50-66] |
| Primarios verticales BH2 y BH3 (4 c/u) | 75 [60-98] | 75 [60-98] |
| Apoyo de ejes P1b: bocina + VL #8, anillos BH2, arbotante (2), zapatas (2) | 128 [64-192] | 121 [60-181] |
| Tuneles de helice v14 (techo, perfiles curvos, largueros, rails, doblador de boca, limera, BH1) netos del fond | 183 [163-210] | 221 [171-254] |
| Soldadura: metal depositado (filetes + juntas a tope) | 93 [74-130] | 93 [74-130] |
| Collares y refuerzos de aberturas (cruces long.-cuaderna) | 109 [87-164] | 109 [87-164] |
| CASCO ESTRUCTURAL REAL | 8999 [8698-9322] | 9675 [9348-10002] |
| CASILLA | 1035 [1035-1035] | 1033 [1033-1033] |
| CASCO + CASILLA | 10033 [9733-10356] | 10708 [10381-11035] |

## 6. Comparacion con la banda de C0 (casco + casilla 10,9-14,3 t; valor 12,5 t casco + 1,4 t casilla [EST/NV])
- Casco estructural real: v14 9.00 t -> **v14.1 9.68 t** (+0.68 t, +7.5 %). Casco + casilla: v14 10.03 t -> **10.71 t** [10.38 ... 11.04].
- Banda C0 10,9-14,3 t: v14.1 queda 0.19 t BAJO el limite inferior (v14: 0.87 t); el extremo alto del rango propio (11.04 t) ya entra en la banda. Respecto de los 12,5 + 1,4 = 13,9 t de C0: -3.2 t (-23 %). Solo el casco: 9.68 t vs 12,5 t: -23 % (v14 -28 %).
- El peso real sigue por debajo de lo que usa C0: Delta de C1 (34,4 t) y la presion de slamming son conservadores; NO se modifica C0 (decision pendiente de Ana, A4-155/168). Con n_cg costero se reduce la distancia a la banda a 0,2 t (casco + casilla).
- El tunel de helice (adoptado con pulsos x 1,5 [NV]: techo 10 mm) pesa 221 kg + 16 kg de arbotante = 237 kg vs 161 kg de C0 [EST +-30 %: 113-209 kg]: +47 %, FUERA de la banda por 28 kg (v14: 199 kg, +24 %); efecto en Delta +0,04 t (dentro del margen de 15 %).

## 7. Sensibilidad a n_cg (modelo por zonas, FD = FV = 1; Delta casco modelado vs v14)
| caso | n_cg (g) | p fondo (kPa) | fondo E1/E3/E5b/E6 (mm) | costado E3/E4/E5a | varenga E3 | casco modelado (t) | delta vs v14 (t) |
|---|---|---|---|---|---|---|---|
| v14 minimo regla (Riverine) 1,42 g | 1.424 | 81.2 | 6/7/7/10 | 7/8/8 | T160x6+100x5 | 8.831 | +0.000 |
| Riverine con L/12 (1,71 g) | 1.712 | 90.8 | 6/7/8/10 | 7/8/8 | T140x8+120x5 | 8.999 | +0.168 |
| 2,00 g | 2.000 | 100.5 | 7/7/8/12 | 7/8/8 | T180x8+50x8 | 9.181 | +0.350 |
| COSTERO h 2,5 m (BASE v14.1) | 2.496 | 117.1 | 7/8/10/12 | 7/8/8 | T180x8+100x5 | 9.513 | +0.682 |
| tope regla (alta velocidad) | 2.679 | 123.2 | 7/8/10/12 | 7/8/8 | T200x8+80x5 | 9.631 | +0.800 |

Con FD del piso de la Tabla 2 (3-2-2; las figuras 3 y 5 no son legibles): casco modelado B 8.915 t, D 9.035 t (escenarios B y D): la cota FD = 1 es conservadora en ~0,6 t.