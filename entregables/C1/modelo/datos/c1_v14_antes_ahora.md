# C1 v14: antes (v13) / ahora (v14)  [A4-181]

Base v14: A4-179 (`cierre_v14`, V14C con seguridad en x 16,0 por A3-193): motor+reductor real D16 MH + ZF 2050 A, tuneles (vacio en la hidrostatica), helices D 1,00, motor +0,03 m, fondeo x 18,2. Motor propio con `VacioTunel` (reproduce `CascoTunel` de A3: T 0,97413 vs 0,97414; asiento 9,58 cm; KMt 4,6489 vs 4,649).

## 1. Condiciones de carga (resumen; T a Lw/2 con asiento libre; asiento + por popa; GMc = KMt - KG - SL/Delta)
| id | Delta t (v13 -> v14) | LCG m | KG m | T m | asiento cm | Tpp / Tpr m (v14) | KMt m | GMc m | escora gr |
|---|---|---|---|---|---|---|---|---|---|
| L0 | 27.112 -> **28.608** | 8.633 -> 8.580 | 1.788 -> 1.765 | 0.884 -> 0.907 | -5.6 -> -1.5 | 0.900 / 0.914 | 4.130 -> 4.318 | 2.342 -> **2.553** | +0.00 -> +0.00 |
| C1 | 32.908 -> **34.404** | 8.193 -> 8.176 | 1.787 -> 1.768 | 0.952 -> 0.974 | +7.3 -> +9.9 | 1.023 / 0.924 | 4.520 -> 4.654 | 2.733 -> **2.886** | +0.15 -> +0.13 |
| C2 | 32.484 -> **33.980** | 8.181 -> 8.165 | 1.802 -> 1.782 | 0.946 -> 0.968 | +8.0 -> +10.6 | 1.020 / 0.915 | 4.519 -> 4.657 | 2.717 -> **2.875** | +0.11 -> +0.10 |
| C3 | 31.724 -> **33.220** | 8.155 -> 8.139 | 1.756 -> 1.738 | 0.934 -> 0.956 | +9.3 -> +11.9 | 1.016 / 0.897 | 4.520 -> 4.664 | 2.764 -> **2.927** | +0.11 -> +0.10 |
| C4 | 30.655 -> **32.151** | 8.447 -> 8.417 | 1.810 -> 1.789 | 0.930 -> 0.952 | -1.1 -> +2.0 | 0.962 / 0.942 | 4.323 -> 4.477 | 2.499 -> **2.675** | +0.08 -> +0.07 |
| C5 | 29.235 -> **30.731** | 8.684 -> 8.641 | 1.838 -> 1.814 | 0.917 -> 0.940 | -8.9 -> -5.3 | 0.913 / 0.966 | 4.160 -> 4.325 | 2.317 -> **2.506** | +0.06 -> +0.05 |
| C6 | 28.475 -> **29.971** | 8.668 -> 8.625 | 1.787 -> 1.765 | 0.905 -> 0.928 | -7.8 -> -4.1 | 0.908 / 0.949 | 4.150 -> 4.321 | 2.357 -> **2.550** | +0.06 -> +0.05 |
| C7 | 27.642 -> **29.139** | 8.726 -> 8.678 | 1.818 -> 1.794 | 0.894 -> 0.918 | -9.2 -> -5.4 | 0.891 / 0.945 | 4.098 -> 4.276 | 2.281 -> **2.482** | +0.00 -> +0.00 |
| C8 | 32.372 -> **33.868** | 8.237 -> 8.217 | 1.797 -> 1.778 | 0.946 -> 0.968 | +5.9 -> +8.6 | 1.011 / 0.925 | 4.483 -> 4.622 | 2.668 -> **2.828** | +0.09 -> +0.08 |
| E1-C1 | 32.908 -> **34.404** | 8.208 -> 8.190 | 1.786 -> 1.768 | 0.953 -> 0.974 | +6.7 -> +9.3 | 1.021 / 0.928 | 4.510 -> 4.645 | 2.724 -> **2.878** | +0.35 -> +0.32 |
| E2-C1 | 32.908 -> **34.404** | 8.264 -> 8.244 | 1.785 -> 1.766 | 0.955 -> 0.977 | +4.6 -> +7.2 | 1.013 / 0.940 | 4.476 -> 4.611 | 2.691 -> **2.845** | +0.70 -> +0.63 |
| E3-C1 | 32.908 -> **34.404** | 8.327 -> 8.304 | 1.783 -> 1.764 | 0.957 -> 0.979 | +2.1 -> +4.9 | 1.004 / 0.954 | 4.438 -> 4.573 | 2.655 -> **2.809** | +1.25 -> +1.13 |
| E1-C5 | 29.235 -> **30.731** | 8.701 -> 8.657 | 1.837 -> 1.813 | 0.917 -> 0.940 | -9.5 -> -5.9 | 0.911 / 0.970 | 4.151 -> 4.316 | 2.308 -> **2.497** | +0.34 -> +0.30 |
| E2-C5 | 29.235 -> **30.731** | 8.764 -> 8.717 | 1.835 -> 1.812 | 0.919 -> 0.942 | -11.8 -> -8.1 | 0.902 / 0.983 | 4.118 -> 4.283 | 2.277 -> **2.466** | +0.79 -> +0.70 |
| E3-C5 | 29.235 -> **30.731** | 8.835 -> 8.785 | 1.833 -> 1.809 | 0.921 -> 0.945 | -14.4 -> -10.6 | 0.892 / 0.997 | 4.082 -> 4.247 | 2.243 -> **2.431** | +1.52 -> +1.34 |
| E4-C5 | 29.235 -> **30.731** | 8.591 -> 8.552 | 1.833 -> 1.810 | 0.914 -> 0.937 | -5.5 -> -2.0 | 0.927 / 0.947 | 4.210 -> 4.375 | 2.370 -> **2.560** | +0.84 -> +0.74 |
| H1-C5 | 29.355 -> **30.851** | 8.661 -> 8.619 | 1.844 -> 1.820 | 0.918 -> 0.941 | -8.1 -> -4.6 | 0.918 / 0.964 | 4.175 -> 4.340 | 2.326 -> **2.514** | +0.38 -> +0.34 |
| I1 | 31.232 -> **32.728** | 8.427 -> 8.398 | 1.806 -> 1.785 | 0.937 -> 0.960 | -0.7 -> +2.3 | 0.971 / 0.948 | 4.347 -> 4.497 | 2.538 -> **2.709** | +2.99 -> +2.67 |

Minimo GMc aprobable: v13 E3-C5 2,243 -> v14 E3-C5 2.431 (C5 2.506); maxima escora estatica E3-C5 +1.34 gr (v13 +1.52).

## 2. Criterios K1-K9 (variante A: casco hasta cubierta, sin casilla; obtenido v13 -> v14; todos CUMPLEN en v13 y v14)
| cond | K1 GM m | K2 GZ30 m | K3 GZmax gr | K4 A0-30 m.rad | K5 A30-40 | K6 A0-40 | K7 phi0 / b/a | K8 thf gr | K9 escora gr |
|---|---|---|---|---|---|---|---|---|---|
| C1 | 2.722 -> 2.886 | 0.756 -> 0.768 | 45 -> 45 | 0.240 -> 0.244 | 0.147 -> 0.149 | 0.387 -> 0.393 | 3.4/3.51 -> 3.1/3.63 | 76.4 -> 74.4 | - |
| C2 | 2.706 -> 2.875 | 0.750 -> 0.762 | 45 -> 45 | 0.238 -> 0.243 | 0.145 -> 0.148 | 0.384 -> 0.390 | 3.5/3.44 -> 3.1/3.55 | 76.8 -> 74.8 | - |
| C5 | 2.310 -> 2.506 | 0.715 -> 0.731 | 46 -> 45 | 0.224 -> 0.230 | 0.140 -> 0.143 | 0.364 -> 0.372 | 4.4/3.13 -> 3.8/3.25 | 83.9 -> 81.9 | - |
| C7 | 2.272 -> 2.483 | 0.730 -> 0.746 | 46 -> 46 | 0.227 -> 0.233 | 0.143 -> 0.146 | 0.370 -> 0.379 | 4.7/3.06 -> 4.0/3.18 | 86.1 -> 84.0 | - |
| E3-C5 | 2.235 -> 2.432 | 0.711 -> 0.727 | 46 -> 45 | 0.221 -> 0.227 | 0.139 -> 0.142 | 0.360 -> 0.369 | - | 84.8 -> 82.7 | 1.53 -> 1.34 |
| I1 | 2.530 -> 2.709 | 0.739 -> 0.753 | 46 -> 45 | 0.233 -> 0.238 | 0.144 -> 0.146 | 0.377 -> 0.385 | - | 80.0 -> 78.1 | 3.03 -> 2.72 |

Verificaciones K (variante A) que NO cumplen: v13 0, v14 0 de 144.

## 3. Angulos de inundacion (gr; asiento libre; aberturas_c1.csv de A3 v14) v13 -> v14
| abertura | C1 | C2 | C5 | C7 |
|---|---|---|---|---|
| BORDE_CUBIERTA (trancanil) | 32.3 -> 31.7 | 32.4 -> 31.9 | 33.1 -> 32.6 | 33.7 -> 33.1 |
| TF_LLENADO_E | 76.4 -> 74.4 | 76.8 -> 74.8 | 84.8 -> 82.5 | 87.3 -> 84.9 |
| TF_VENTEO_E | 76.7 -> 74.9 | 77.1 -> 75.3 | 83.9 -> 81.9 | 86.1 -> 84.0 |
| S_LAT_E | 80.3 -> 78.7 | 80.8 -> 79.2 | 83.7 -> 81.9 | 85.6 -> 83.8 |
| S_VENT_E | 80.8 -> 79.6 | 81.2 -> 80.0 | 82.4 -> 81.2 | 83.7 -> 82.5 |
| ESC_MOT_E | 72.7 -> 70.3 | 73.4 -> 70.9 | 81.0 -> 78.0 | 84.4 -> 81.2 |
| E3_TOMA_E | 85.6 -> 84.3 | 85.9 -> 84.6 | 89.2 -> 87.8 | >90 -> 89.2 |
| HONGO_E | >90 -> 89.8 | >90 -> 90.0 | >90 -> >90 | >90 -> >90 |
| TAN_TAG_TAD_VENTEO | >90 -> 89.8 | >90 -> 90.0 | >90 -> >90 | >90 -> >90 |

## 4. Hidrostaticas (asiento 0; mar 1,025; casco moldeado, sin forro ni apendices; v14 con el vacio de los 2 tuneles)
| T m | V m3 | Delta t | LCB m | KB m | Awp m2 | LCF m | KMt m | TPC t/cm | MTC t.m/cm |
|---|---|---|---|---|---|---|---|---|---|
| 0.80 | 21.379 -> 20.950 | 21.913 -> 21.474 | 8.559 -> 8.707 | 0.567 -> 0.565 | 61.87 -> 61.87 | 8.121 -> 8.121 | 3.947 -> 4.015 | 0.634 -> 0.634 | 0.698 -> 0.698 |
| 0.90 | 27.948 -> 27.519 | 28.647 -> 28.207 | 8.436 -> 8.547 | 0.634 -> 0.634 | 69.36 -> 69.36 | 7.958 -> 7.958 | 4.270 -> 4.327 | 0.711 -> 0.711 | 0.802 -> 0.802 |
| 0.95 | 31.500 -> 31.072 | 32.288 -> 31.848 | 8.378 -> 8.476 | 0.667 -> 0.667 | 72.68 -> 72.68 | 7.886 -> 7.886 | 4.386 -> 4.438 | 0.745 -> 0.745 | 0.852 -> 0.852 |
| 1.00 | 35.212 -> 34.783 | 36.092 -> 35.653 | 8.323 -> 8.409 | 0.699 -> 0.700 | 75.73 -> 75.73 | 7.820 -> 7.820 | 4.471 -> 4.518 | 0.776 -> 0.776 | 0.902 -> 0.902 |
| 1.10 | 43.012 -> 42.584 | 44.088 -> 43.648 | 8.226 -> 8.295 | 0.763 -> 0.764 | 79.42 -> 79.42 | 7.809 -> 7.809 | 4.272 -> 4.309 | 0.814 -> 0.814 | 0.979 -> 0.979 |

(Para T < 0,77 m el cielo del tunel asoma de la flotacion: Awp/KMt/MTC de esas filas incluyen el tunel como aire [A3-196 (8): aproximado; todas las condiciones de servicio estan sobre 0,88 m].)

## 5. KG critico (K1-K7; rige K7) y angulos limite por desplazamiento
| Delta t | T m | thcubierta gr | thf gr | KGv max m (rige) |
|---|---|---|---|---|
| 26 | 0.862 -> 0.8684 | 34.7 -> 34.5 | 86.7 -> 87.4 | 2.47 -> 2.462 (K7) |
| 30 | 0.9189 -> 0.9249 | 33.1 -> 33.0 | 81.4 -> 82.0 | 2.545 -> 2.539 (K7) |
| 34 | 0.9728 -> 0.9785 | 31.7 -> 31.6 | 76.2 -> 76.9 | 2.602 -> 2.6 (K7) |
| 35 | - -> 0.9916 | - -> 31.2 | - -> 75.5 | - -> 2.613 (K7) |
| 36 | 0.9988 -> 1.0045 | 31.0 -> 30.9 | 73.6 -> 74.3 | 2.625 -> 2.625 (K7) |

## 6. Regla operativa GMc / KGv (A4-118 R01; mar y agua dulce)
- v13: Con resguardo de 0,10 m: GMc >= 2.134 m  => regla de un solo numero, SEGURA para todo nodo de la tabla 9.2 (KGv = KMt - GMc <= KMt - GMmin - 0,10 <= KGlim - 0,10).
- v14: Con resguardo de 0,10 m: GMc >= 2.244 m  => regla de un solo numero, SEGURA para todo nodo de la tabla 9.2 (KGv = KMt - GMc <= KMt - GMmin - 0,10 <= KGlim - 0,10).
- REGLA SEGURA PARA LA TRIPULACION (A4-118, v14): (a) KGv <= KGlim seguro(Delta) - 0,10 m (tabla 8.1 nueva), o (b) GMc >= 2.25 m (= 2.244 m: maximo requerido en toda la tabla 9.2 (26-35 t) en mar y agua dulce, +0,10 m de resguardo, redondeado hacia arriba; v13: 2,15 m). Cualquiera de las dos basta (cada una es suficiente por si sola); la regla anterior 'GMc >= 1,95 m' NO era segura. Validas para Delta 26-35 t y LCG 8,0-8,8 m.

| Delta t | KGlim seguro v13 | KGlim seguro v14 | KGv max operativo v14 (= seguro - 0,10) |
|---|---|---|---|
| 24 | 2.401 | 2.403 | 2.303 |
| 26 | 2.447 | 2.447 | 2.347 |
| 27 | 2.468 | 2.467 | 2.367 |
| 28 | 2.487 | 2.486 | 2.386 |
| 29 | 2.504 | 2.503 | 2.403 |
| 30 | 2.52 | 2.519 | 2.419 |
| 31 | 2.536 | 2.535 | 2.435 |
| 32 | 2.55 | 2.55 | 2.45 |
| 33 | 2.563 | 2.563 | 2.463 |
| 34 | 2.575 | 2.576 | 2.476 |
| 35 | - | 2.588 | 2.488 |
| 36 | 2.597 | 2.6 | 2.5 |

## 7. Averia (HSC 2.6 / 2.15 y Anexo 8 sec. 2; casco con vacio, permeables con el tunel restado)
- v13: mayor escora de equilibrio: C1 E2+E3: phi_eq = 0.194
- v13: mayor inclinacion total: C5 E4+E5+E6: psi = 4.581
- v13: menor GZmax residual: C5 E2+E3: gzmax = 0.665
- v13: menor rango: C1 E1+E2: rango = 44.573
- v13: menor margen A*: C5 E4+E5+E6: marg_A = 0.870
- v13: menor margen B (con escotillas): C5 E4+E5+E6: marg_min = 0.834
- v13: menor francobordo de borde: C1 E1+E2: fb_borde = 0.827
- Hs post-averia (peor caso C5 E4+E5+E6; 2 x margen): v13 1,74 (A*) / 1,67 (B) m [A4-113] -> v14 1.68 (A*) / 1.61 (B) m [c1_hs_postaveria.py]. Decision y palanca: ver hs_postaveria.txt y A4-181.
- v13: casos que NO cumplen algun criterio (2.15, gama, area, GZ, fb): 0 lineas con NO.
- v14: casos que NO cumplen algun criterio (2.15, gama, area, GZ, fb): 0 lineas con NO.

## 8. Agua dulce, francobordo y marcas
- v13: Control: con el mismo Delta 32.908 t en agua dulce el calado medio sube 1.13 cm (T 0.952 -> 0.963); el volumen desplazado sube 2,5 % (1,025/1,000), el calado ~1,1 cm porque Awp ~ 74 m2 (TPC 0.754). Coincide con FWA 10.9 mm: OK. A la linea 'D' (T_LL + FWA) se puede cargar el MISMO Delta 32,9 t de servicio: no hay perdida de carga util en agua dulce.
- v13: Linea 'D' (OM 5/03 6.2 y 8.5.5): corrimiento = Delta/(40*Tcm) [cm], Delta y Tcm en agua salada a la linea de carga. En C1 (T en x 10,36 = 0,9495 = T_LL): Delta 32.908 t (= Delta de C1; casco moldeado, igual criterio que la tabla 9.1), TPC 0.754 t/cm => 1.09 cm = 10.9 mm  -> adoptar FWA = 11 mm (borde superior de 'D' a 11 mm SOBRE el borde superior de la linea FB, z = 0,950 + 0.011 = 0.961 m).
- v13: Ejemplo 6.5 en agua dulce: mismas lecturas d_a 0,900 / d_f 0,950 => Tpp 0,900, Tpr 0.961, T 0.930, asiento -6.1 cm. El Delta de la tabla 9.1 (agua de mar) corregido por asiento = 30,446 t es el desplazamiento si el agua fuera de mar; en agua dulce el MISMO volumen pesa 1,000/1,025: Delta = 30,446 x 
- v14: Control: con el mismo Delta 34.404 t en agua dulce el calado medio sube 1.16 cm (T 0.974 -> 0.985); el volumen desplazado sube 2,5 % (1,025/1,000), el calado ~1,1 cm porque Awp ~ 75 m2 (TPC 0.771). Coincide con FWA 11.2 mm: OK. A la linea 'D' (T_LL + FWA) se puede cargar el MISMO Delta 34.4 t de servicio: no hay perdida de carga util en agua dulce.
- v14: Linea 'D' (OM 5/03 6.2 y 8.5.5): corrimiento = Delta/(40*Tcm) [cm], Delta y Tcm en agua salada a la linea de carga. En C1 (plena carga trimada, T medio 0.974 m; A4-185: la frase 'T en x 10,36 = 0,9495 = T_LL' era de v13): Delta 34.404 t (= Delta de C1; casco moldeado, igual criterio que la tabla 9.1), TPC 0.771 t/cm => 1.12 cm = 11.2 mm  -> adoptar FWA = 11 mm (borde superior de 'D' a 11 mm SOBRE el borde superior de la linea FB, z = 0,950 + 0.011 = 0.961 m).
- v14: Ejemplo 6.5 en agua dulce: mismas lecturas d_a 0,900 / d_f 0,950 => Tpp 0,900, Tpr 0.961, T 0.930, asiento -6.1 cm. El Delta de la tabla 9.1 (agua de mar) corregido por asiento = 30,446 t es el desplazamiento si el agua fuera de mar; en agua dulce el MISMO volumen pesa 1,000/1,025: Delta = 30,446 x 

| cond | Fb en Ppr (mm) v13 -> v14 | exigido 4-17 4.3.1.2: 75 Lw + 230 = 1 692,5 mm |
|---|---|---|
| C1 | 2132 -> 2126 | cumple |
| C2 | 2142 -> 2135 | cumple |
| C5 | 2087 -> 2084 | cumple |
| C7 | 2108 -> 2105 | cumple |
| C4 | 2113 -> 2108 | cumple |

Franbordo/marcas: Fb_geom 323.7 mm; H_B 1.660 m; 4-17 1692.5 mm; zd(Ppr) 3.050 m

Revision A4-117 con v14:
```
Fb_geom 323.7 mm; H_B 1.660 m; 4-17 1692.5 mm; zd(Ppr) 3.050 m
C1 plena carga v14 (Tm .9738, asiento .099 popa): T(Ppr) 0.924; fb Ppr 2126 mm (1.26x 4-17); Fb centro 1487 mm
T_LL 1,10 (A4-113, asiento 0): T(Ppr) 1.100; fb Ppr 1950 mm (1.15x 4-17); Fb centro 1361 mm
T_LL 1,10 con asiento .099 popa (v14): T(Ppr) 1.050; fb Ppr 1999 mm (1.18x 4-17); Fb centro 1361 mm
Tm max 4-17: asiento 0 -> 1.357 m; asiento 0,074 popa -> 1.394 m; asiento 0,099 popa (v14) -> 1.407 m
HSC 2.2.7.6: borde inf. >= T+1,0: T_LL 1,10 -> 2.10 m (VENT_FIJA 3,55; parabrisas 3,80): margen 1.45 m
```

## 9. Prueba de inclinacion virtual (OM 2/16; L0 v14 = rosca con margen 15 %: 28,609 t)
- v13: peso de prueba w1 (inicial)                                  0.687   3.00  -1.00   2.79 | peso de prueba w2 (inicial)                                  0.687  14.30  -2.00   2.92 | peso de prueba w3 (inicial)                                  0.687   3.00  +2.00   2.79 | peso de prueba w4 (inicial)                                  0.687  14.30  +1.00   2.92 | Condicion de prueba: Delta 30.420 t | LCG 8.667 | KG 1.920 | TCG -0.0018 | T(Lw/2) 0.9333 m | asiento -9.6 cm (- = por proa) | KMt 4.188 | GM 2.268 m (IACS >= 0,20: OK) | LCB 8.667 (LCG-LCB -0.0000) | ATENCION: la 'rosca' L0 incluye el margen de diseno 15 % (3,54 t = 27,112 - 23,57 t sin margen; C0 v13) de C0 como si fuera peso real; en una prueba real la rosca medida reemplaza al margen (el KG real puede diferir). | Calados en las marcas (A3-123; plano de flotacion, sin correccion de pantoque): popa x 0,0: 0.885 m | proa x 16,0: 0.96
- v14: peso de prueba w1 (inicial)                                  0.687   3.00  -1.00   2.79 | peso de prueba w2 (inicial)                                  0.687  14.30  -2.00   2.92 | peso de prueba w3 (inicial)                                  0.687   3.00  +2.00   2.79 | peso de prueba w4 (inicial)                                  0.687  14.30  +1.00   2.92 | Condicion de prueba: Delta 31.917 t | LCG 8.618 | KG 1.893 | TCG -0.0017 | T(Lw/2) 0.9559 m | asiento -5.4 cm (- = por proa) | KMt 4.357 | GM 2.464 m (IACS >= 0,20: OK) | LCB 8.618 (LCG-LCB +0.0000) | ATENCION: la 'rosca' L0 incluye el margen de diseno 15 % (3,73 t = 28,609 - 24,88 t sin margen; C0 v14) de C0 como si fuera peso real; en una prueba real la rosca medida reemplaza al margen (el KG real puede diferir). | Calados en las marcas (A3-123; plano de flotacion, sin correccion de pantoque): popa x 0,0: 0.929 m | proa x 16,0: 0.97