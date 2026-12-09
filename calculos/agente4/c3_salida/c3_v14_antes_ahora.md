# C3 v14: antes (v13, A4-169) / ahora (v14)  [A4-182]

## 1. Presiones de diseno (kN/m2) con Delta 34,0 -> 34,4 t (n_cg base 1,424 g; techo 2,70 g)
| presion | v13 (34,0 t) | v14 (34,4 t) | variacion |
|---|---|---|---|
| fondo, slamming 3-2-2/1.1.2, n_cg base (FD = FV = 1) | 80.3 | 81.2 | +1.2 % |
| fondo, slamming, n_cg techo | 122.5 | 123.9 | +1.2 % |
| costado, slamming 3-2-2/1.3.1 (Kv 1,0, n_cg base) | 23.6 | 23.9 | +1.2 % |
| costado, slamming (Kv 2,0, proa, n_cg base) | 37.5 | 38.0 | +1.2 % |
| fondo, hidrostatica 1.1.3; costado hidrostatica; cubierta; tanques; mamparos | sin cambio (no dependen de Delta) | sin cambio | 0 |

## 2. Escantillones canonicos por zona (n_cg 1,42 g, margen SM >= 1,05): miembros que CAMBIAN
| zona | miembro | v13 | v14 |
|---|---|---|---|
| E1 | varenga | T110x5+60x5 | T120x5+50x5 |
| E2 | vagra_fondo | T140x5+50x6 | T140x6+50x5 |
| E2 | varenga | T160x6+80x6 | T160x6+100x5 |
| E3 | vagra_fondo | T140x5+50x6 | T120x6+60x6 |
| E3 | varenga | T160x6+80x6 | T160x6+100x5 |
| E4 | vagra_fondo | T140x5+50x6 | T120x6+60x6 |
| E5a | cuaderna_costado | T160x5+50x8 | T180x5+50x6 |
| E5b | varenga | T100x4+40x6 | T110x4+40x5 |

(8 cambios de perfil; ningun espesor de chapa comercial cambia. Son reselecciones de MINIMA MASA a la presion +1,2 %: las fuerzan el margen interno SM >= 1,05 o el corte de alma, no la regla desnuda. Ej.: vagra de fondo E3/E4 T140x5+50x6 (2,62 kg/m) deja de cumplir el corte de alma (tw_req 5,04 > 5 mm a 81,2 kPa; a 80,3 kPa 4,98) y pasa a T120x6+60x6 (2,82 kg/m); varenga E1 T110x5+60x5: SM prov 48,7 < 1,05 x 46,6 = 48,9 cm3. Varios cambios son de ~1 % de capacidad; para la vagra E3/E4 el perfil v13 queda 0,8 % sobre el limite de corte (no se conserva); para los demas A3 puede conservar el dibujo v13 solo si acepta SM_prov/SM_req < 1,05.)

## 3. Pesos estructurales (kg; central [bajo-alto])
| pieza | v13 | v14 |
|---|---|---|
| MODELO POR ZONAS (sin reserva/porcentajes) | 8157 [8157-8157] | 8173 [8173-8173] |
| Bancadas D16 MH (alma 8 + ala 100x10, cartelas, asientos) menos vagras ya contadas y menos reserva 0,25 t | -122 [-169--71] | -115 [-164--60] |
| Vagras de cubierta y +-1,6 (netas de LC4) | 231 [139-266] | 231 [139-266] |
| Escotillas de motor 2x: marco + tapas - corte de cubierta - baos cortados | 76 [61-95] | 76 [61-95] |
| Vigas de izado (4) + cancamos (4) | 45 [40-54] | 45 [40-54] |
| Primarios verticales BH2 y BH3 (4 c/u) | 75 [60-98] | 75 [60-98] |
| Apoyo de ejes P1b: bocina + VL9, anillos BH2, arbotante (2), zapatas (2) | 143 [71-214] | 128 [64-192] |
| Tuneles de helice v14 (techo, perfiles curvos, largueros, rails, doblador de boca, limera, BH1) netos del fondo quitado, sin arbotante | - | 183 [163-210] |
| Soldadura: metal depositado (filetes + juntas a tope) | 93 [74-130] | 93 [74-130] |
| Collares y refuerzos de aberturas (cruces long.-cuaderna) | 109 [87-164] | 109 [87-164] |
| CASCO ESTRUCTURAL REAL | 8806 [8521-9106] | 8999 [8698-9322] |
| CASILLA | 1035 [1035-1035] | 1035 [1035-1035] |
| CASCO + CASILLA | 9841 [9556-10141] | 10033 [9733-10356] |

## 4. Comparacion con la banda de C0 (casco 10,9-14,3 t; valor 12,5 t [EST/NV], sin regla)
- Casco estructural real v13 8.81 t -> v14 **9.00 t** (incluye tuneles 183 kg, bancadas con motor +0,03 m, P1b v14, presion +1,1 %); sin tuneles 8.82 t. Banda C0 10,9-14,3 t: queda 1.9 t BAJO el limite inferior (v13: 2.1 t); 3.5 t bajo los 12,5 t de C0 (-28 %).
- Casco + casilla v14: 10.03 t (v13 9.84 t). C0 v14 lleva el casco en 12,5 t y el tunel/refuerzo aparte (+0,161 t): la comparacion homogenea es casco SIN tuneles 8.82 t vs 12,5 t, y tuneles 183 kg (+16 kg de arbotante ya en P1b = 199 kg) vs 161 kg de C0 [EST +-30 %: 113-209 kg] -> DENTRO de la banda de A3.
- La banda de C0 viene de una estimacion por proporciones (no de la regla): NO se rellena con peso (A4-168); se informa el peso real y los margenes. Peso real y banda siguen sin coincidir: el casco por regla es ~28 % mas liviano que 12,5 t.