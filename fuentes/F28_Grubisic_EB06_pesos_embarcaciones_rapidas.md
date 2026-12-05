# F28 - Grubišić, "Reliability of weight prediction in the small craft concept design" (PAPER-EB-06)

## Referencia
- Izvor Grubišić (Univ. de Zagreb, Croacia), *Reliability of Weight Prediction in the Small Craft Concept Design*, págs. 215-226 (numeración del original). Trabajo de conferencia; revista/congreso, año y editor NO figuran en la copia (NV; la bibliografía interna cita FAST 2003 y Lloyd's SSC 1996; probablemente Proc. FAST/IMAM ca. 2005-2006: **no verificado**).
- Copia: cátedra Embarcaciones Veloces (Ing. M. D'Elia), "PAPER-EB-06", ed. enero 2020, rev. 00/2020. Archivo aportado por la alumna: `contexto/material_ana/pesos/Grubisic_EB06_metodo_pesos.pdf` (14 págs.; texto OCR en `contexto/texto/Grubisic_EB06.txt`). Consulta: 2026-12-05.
- Verificación: todas las ecuaciones/tablas se leyeron en las imágenes del PDF (págs. 3-14), no solo del OCR. Donde el OCR difería, se adoptó la imagen.
- URL: ninguna (documento local). Fuente distinta y NO leída: Grubišić y Begović, IMAM 2009 (ver `metodos_ampliacion.md`, F05).

## Alcance y rango de validez
- Embarcaciones pequeñas y rápidas, hasta ~60 m LOA (Lm de la base: ~10-60 m en DB1, ~10-55 m en DB2; la mayoría de DB2 entre 10 y 30 m, Fig. 3). Semidesplazamiento y planeo pleno (definición HSC, ec. 1-4). Solo cascos con espejo (transom stern).
- DB1: 34 buques con desglose de pesos por grupo (se usa para generar las ecuaciones): 12 MIL, 8 PATROL, 5 MY, 3 PAX, 3 SAR, 2 WORK, 1 FIRE; material: 7 acero dulce (MS), 12 acero alta resistencia (HTS), 7 PRFV (FRP), **8 aluminio (AL)**.
- DB2: 143 buques solo con peso rosca (se usa para ENSAYAR el método): incluye **19 PILOT** (lanchas de práctico), 56 PATROL, 14 MY, 12 SAR, etc.; material: 75 AL, 41 FRP, 21 MS, 3 HTS, 3 madera laminada.
- Desplazamiento/velocidad: sin rango numérico explícito; solo ejes de gráficos: LBD hasta ~3 600 m³ (DB1) y ~1 250 m³ (DB2, Fig. 4); WLS hasta ~150 t (DB2). Una lancha de ~20 m (LBD ~200 m³) cae en la zona densa de la base.
- Los pesos de DB1 son parcialmente sintetizados (WLS = WFL - variables, ec. 7; D de GT, ec. 5; BX ≈ 0,897 BM, ec. 6): fuente de error declarada por el autor.
- La superestructura NO se trata por separado: está dentro de W100 ("se asume proporciones medias de superestructura"; §7.2). El material HTS refleja casco acero + superestructura Al/PRFV (§5.2).

## Datos de entrada que pide
LOA, LWL, LPP (usada en S1 como L_P: NV su definición exacta, no figura en la nomenclatura), BM (manga máx. moldeada), DX (puntal), TX (calado), Δ_FL (desplazamiento a plena carga, t) y ∇ (m³), N_WTB (cantidad de mamparos estancos; no definido en la nomenclatura: NV), N_LR (área de servicio 1-6 de LR SSC), tipo de servicio, material, potencia de freno total ΣP_B (kW), potencia eléctrica instalada P_EG (kW), D_P y A_E/A_0 (hélice), P_S (potencia en el propulsor, kW; ec. 44-45: unidad NV, se asume kW). L para las ecuaciones de grupo: opciones ec. 22-25 (LPP; 0,96 LWL; (LOA+LWL)/2; (LOA+2LWL)/3); el paper no dice cuál usa en cada regresión (NV; Fig. 1 usa ec. 24).

## Desglose (Fig. 5, tipo SWBS)
WLS = W100 casco + W200 propulsión + W300 eléctrico + W400 electrónica + W500 auxiliares + W600 armamento/habilitación (outfit) + W700 sistemas especiales (+ W_U, ec. 62). W800 = pesos variables (carga útil, combustible, agua, tripulación). WFL = WLS + WDWT; WDWT = WPL + WFO + WFW + WCR (ec. 9-10). WCR = 0,125·N_CR t (8); WPAX = 0,105·N_PAX t (incluye equipaje). Densidad de combustible supuesta 860 kg/m³.

## Ecuaciones (verificadas contra el PDF; unidades t, m, m², kW)
### Casco (W100 = W_S), método de superficies (Grubišić y Begović 2003)
| Ec. | Expresión |
|---|---|
| (30) fondo | S1 = 2,825 · sqrt(Δ_FL · L_P) [m²] |
| (31) costados | S2 = 1,09 · (2·LOA + BM) · (DX - TX) |
| (32) cubierta | S3 = 0,823 · ((LOA + LWL)/2) · BM |
| (33) mamparos | S4 = 0,6 · N_WTB · BM · DX |
| (34) superficie reducida | S_R = S1 + 0,73·S2 + 0,69·S3 + 0,65·S4 |
| (35) | Δ_LR = 0,125·L_LR² - 15,8 t (desplazamiento estándar LR) |
| (36) | f_DIS = 0,7 + 2,4 · ∇ / (LWL² - 15,8) |
| (37) | C_T/D = 1,144 · (TX/DX)^0,244 |
| (38) | E_S = f_DIS · C_T/D · S_R [m²] |
| (39) | W_K = K0 · E_S^1,33; K0 = 0,0112 (ajuste: y = 0,0112 x^1,3318, **R² = 0,9535**, Fig. 7, n = 34 DB1, E_S hasta ~1 700 m²) |
| (40) | **W_S = K_S · f_SAR · f_SRV · f_MAT · E_S^1,33**; K_S = 1 en el caso general (se calibra con un prototipo) |
| (41) | f_SAR = 0,7202 + 0,0628 · N_LR |
- Rangos en DB1: f_DIS 0,906-1,274; C_T/D 0,828-1,042 (Tabla 7).
- Reproducción de la base: y = 0,989 x, **R² = 0,996** (Fig. 8; es un ajuste de la misma base, no validación independiente).
- Tabla 8 (LR SSC): G1 N=1 aguas protegidas, Hs 0,6 m, factor presión 0,60; G2 N=2, 20 MN, 1,0 m, 0,75; G3 N=3, 150 MN, 2,0 m, 0,85; G4 N=4, 250 MN, 4,0 m, 1,00; G5 N=5, >250 MN, >4,0 m, 1,20; G6 N=6, ilimitado, >4,0 m, 1,25. (N_LR "mejor estimación" por el autor, no por clasificación real.)
- Tabla 9, f_SRV: MIL 1,007; MY 1,013; PATROL 1,089; WORK 1,384; SAR 1,439. **No hay valor para PILOT** (las 19 PILOT están solo en DB2).
- Tabla 10, f_MAT: acero dulce 17,28; HTS 11,03; **AL 7,86**; **FRP 11,36**; FRPS 7,00 (no definido: probable sándwich, NV); madera laminada 9,00. "Tentativos". 
- **Nota de unidades (inferido, no explícito en el paper)**: con f_MAT tal cual (7,86...) la ec. (40) da pesos ~1 000 veces mayores. Como K0 = 0,0112 ≈ f_SAR·f_SRV·f_MAT típicos (≈ 0,011), los f_MAT de la Tabla 10 deben multiplicarse por **10^-3**. Verificado: E_S = 1 500 m² da 187 t con K0 (consistente con Fig. 7, ~200 t). Esta lectura es del Agente 2; confirmar con el paper de IMAM 2009 si es posible.
- Otros métodos presentados para comparar (descartados por el autor): Watson-Gilfillan W_S = K·E^1,36 con E = L(B+T) + 0,85 L(D-T) + ... (26-27); Karayannis Em = L(B+T) + 0,85 L(D-T) (28), con Eo = L·B·D equivalente (29) (R² = 0,9999, Fig. 6); coeficientes K en DB1 (Tabla 6): AL 0,0082-0,0169; FRP 0,0084-0,0169; MS 0,0197-0,0283; HTS 0,0135-0,0213 (variabilidad "alta": no usar K único). Fórmulas genéricas (13)-(21) sin coeficientes.

### Superestructura / casillaje
- **No tiene ecuación propia.** Está incluida en W100 vía S3 (cubierta) y f_MAT (el HTS es casco acero + superestructura Al/PRFV). El autor lo reconoce como debilidad (§7.2). No hay fórmula con áreas, espesores ni volumen de casillaje. Para el casillaje de una lancha de aluminio no hay método en este paper: usar otra fuente o cálculo de escantillones.

### Maquinaria y sistemas
| Grupo | Ec. | Expresión | R² / nota |
|---|---|---|---|
| Motor húmedo/seco | (42) | W_WET/W_DRY ≈ 1,066 | promedio diésel alta performance |
| Hélice+eje+soporte (FPP) | (43; en el original rotulada "(42)") | W_FPP ≈ 1,1 · D_P³ · (A_E/A_0) [t] | sin R²; D_P en m |
| Propulsor de superficie (LDU) | (44) | W_SPP ≈ P_S^1,271 / 8375 [t] | sin R² |
| Waterjet (incl. agua arrastrada) | (45) | W_WJW ≈ P_S^1,286 / 8771 [t] | sin R² |
| W200 propulsión | (46) | W200 = (L·B·D·ΣP_B)^0,45 / 31,45 | **R² = 0,933** (Fig. 9: y = 0,0318x, 31,45 = 1/0,0318); n = NV (~25 puntos), rango (LBD·Pb)^0,45 hasta ~2 300 |
| W300 eléctrico | (47) | W300 = (L·B·D)^1,24 / 592 | R² = 0,919 (Fig. 10: 0,00169 x^1,23854); n ≈ 18; LBD hasta ~2 400 |
| W300 con P generador | (48) | W300 = 0,232 · P_EG^0,716 | R² = 0,910; n ≈ 8; P_EG 5-160 kW |
| W300 alternativa | (49) | W300 = 0,036 · (L·B·D·ΣP_EG)^0,466 | R² = 0,948; n ≈ 8 ("pocos datos") |
| W400 electrónica | (50) | W400 = 0,00053 · L^2,254 | R² = 0,884; n ≈ 11; L 9-36 m |
| W400 alternativa | (51) | W400 = 0,0365 + 0,0015·L·B·D | **R² = 0,75 (< 0,8: no usar)** |
| W500 auxiliares | (52) | W500 = 0,000772 · (L·B)^1,784 | R² = 0,918; n ≈ 14; LB hasta ~530 m² |
| W600 outfit | (53) | W600 = 0,0097 · L^2,132 (la figura dice 0,00976) | R² = 0,841; n ≈ 28; L 9-59 m; dispersión alta |
| W700 especiales | (54) | W700 = 0,000168 · L^2,936 | **R² = 0,784 (< 0,8: no usar)** |
| W700 alternativa | (55) | W700 = 0,000333 · (L·B·D)^1,422 | **R² = 0,793 (< 0,8: no usar)** |
| Variables | (56) | W_FL = 1,256 · W_LS | R² = 0,995 (DB2, ~140 puntos, W_LS hasta ~700 t) |
| | (57)(58) | W800 = 0,204 · W_FL = 0,256 · W_LS | consecuencia de (56) |
| | (59) | W800 = 0,00369 · (L·B)^1,67 | R² = 0,983 |
| | (60) | W800 = 0,01042 · (L·B·D)^1,197 | R² = 0,968 |
| Peso "no explicado" | (61) | W_U = 0,036 · W_FL | residuo medio hallado en DB2 |
| **Rosca total** | (62) | W_LS = W100 + W200 + W300 + W400 + W500 + W600 + W700 + W_U | |
- Tabla 11 (Caterpillar): rating A 100 % de tiempo a potencia nominal (remolcadores, arrastreros, 5 000-8 000 h/año); B 85 % (10/12 h; lanchas de tripulación, apoyo; 3 000-5 000 h); C 50 % (6/12 h; ferries, offshore, yates de desplazamiento; 2 000-4 000 h); D 16 % (2/12 h; ferries rápidos, patrulleras, planeo; 1 000-3 000 h); E 8 % (1/2 h cada 6 h; recreo, **lanchas de práctico**, puerto; 250-1 000 h/año). Útil para elegir el rating del motor.

## Incertidumbre y errores declarados
- **Rosca total (DB2, n = 143, ec. 62)**: media del error 0,285 %; **desviación estándar 13,22 %** (error estándar 1,105 %; intervalo de confianza 95 % = 2,185; varianza 174,77). El paper habla de "≈ 13 %" (resumen y conclusiones). Distribución Fig. 22: entre -25 % y +25 %.
- **Los valores ±6,6 % (PRFV) y ±10,3 % (aluminio) NO están en este paper.** Provienen del resumen de Grubišić y Begović, IMAM 2009 (ver F05, `metodos_ampliacion.md`, "V sólo el resumen"). Este EB06 da solo 13,22 % global; no desglosa por material.
- Margen recomendado: una desviación estándar (§6.1). Márgenes tentativos (Tabla 13): estructura acero 12 %; **aluminio 10 %**; compuesto 15 %; propulsión 10 %; eléctrico 10 %; electrónica 50 %; auxiliares 10 %; outfit 12 %; especiales 5 %; variables 6 %.
- σ = (W_MAX - W_MIN)/5 (63, método subjetivo); σ_total = sqrt(σ1² + σ2² + σ3²) (64); σ_M = σ0/sqrt(n) (65). Ejemplo Tabla 14: casco 40 t, potencia 25 t, outfit 18 t (σ 10 % cada uno, es decir 4,0/2,5/1,8 t): σ_total = sqrt(16 + 6,25 + 3,24) = 5,049 t = 6,083 % de 83 t (verificado); margen 88,049 t vs 91,3 t con 10 % global. Nota del Agente 2: (65) daría 5,77 % para tres grupos iguales; el 6,083 % sale de los pesos desiguales del ejemplo.
- R² de las ecuaciones de grupo: ver tabla. Regla del proyecto (R² < 0,8 no se usa como dato): excluir (51), (54), (55). Todas las regresiones de grupo usan pocos puntos (n ≈ 8-30), con R² internos de la misma muestra de ajuste (sin validación cruzada). Con la regla de "~30 % de error = orden de magnitud", el σ de 13 % de la rosca total sí cumple, pero los grupos individuales (p. ej. W600 con puntos a ±50 %) no están cuantificados.

## Ejemplos numéricos del paper
- No hay ejemplo completo de una embarcación. Los únicos números de validación son: Tabla 14 (arriba), K0 = 0,0112 con E_S = 1 500 → ~190-200 t (Fig. 7), y f_DIS/C_T/D de la Tabla 7.
- **Cálculo ilustrativo del Agente 2 (no es del paper)** con dimensiones de tipo Damen Stan Pilot 1905 (F27): LOA 19,3; LWL 17,5 (supuesto); BM 4,8; DX 2,1; TX 1,1; L_P = LWL; Δ_FL 38 t (supuesto); N_WTB 5 (supuesto); L = (LOA+LWL)/2 = 18,4 m; ΣP_B 1 324 kW; P_EG 9,5 kW; N_LR = 3. Resultados: S1 72,8; S2 47,3; S3 72,7; S4 30,2; S_R 177,2 m²; f_DIS 1,006; C_T/D 0,977; E_S 174,2 m²; E_S^1,33 = 956.
  - W100 aluminio, PATROL: 7,4 t; MY: 6,9 t; FRP PATROL 10,8 t (f_MAT·10^-3, ver nota).
  - W200 (46) = 8,5 t; W300 (47) 1,10 t / (49) 1,17 t / (48) 1,16 t; W400 (50) 0,38 t; W500 (52) 2,29 t; W600 (53) 4,82 t; W700 (54) 0,87 t (R² < 0,8, solo referencia). Con W_U = 0,036·W_FL = 1,4 t. Suma ≈ 26-27 t de rosca estimada, orden de magnitud para una lancha de 19 m; sirve solo como chequeo de coherencia con F01/F27.

## Uso en el proyecto
- A4 (pesos): contraste del W100 de aluminio con otra estimación independiente; margen 10 % para casco de aluminio; ec. (46) para W200 (R² 0,93); (52) W500; (47)/(49) W300; (53) W600 (R² 0,84, "orden de magnitud").
- A3: E_S y S1-S4 dependen de Δ_FL, LOA, LWL, BM, DX, TX (los resultados cambian con el desplazamiento: iterar).
- Limitaciones: sin tratamiento de casillaje; sin f_SRV para PILOT; unidades de f_MAT inferidas; L_P y N_WTB no definidos; coeficientes de DB1 con solo 8 puntos de aluminio.
