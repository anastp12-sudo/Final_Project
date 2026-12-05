# Índice de fuentes (dueño: Agente 2 – Researcher)

| ID | Título | Tipo | Usada en |
|---|---|---|---|
| F01 | `buques_modelo.md` / `buques_modelo.csv`: 30 lanchas 13-23 m (filas 26-30 nuevas: ZEYA LP 21 m Unidelta AR, Safehaven Interceptor 60, Aresa 2200, Couach 2200 FPB, Camarc 55 ft LA) con datos de astilleros (Holyhead, Damen, Kewatec, Safehaven, BWB, Swede Ship, Naiad, Hike, Docksta, Vigor/Camarc, Med Marine, Alnmaritec) | Base de datos de buques modelo (URL por fila) | C0.1.3, C0.2.1, C0.2.3 |
| F02 | `perfil_operacional_local.md`: Agregado 2 Ord. 4-17 por zona, contexto del servicio de practicaje, distancias (sección 6 verifica Recalada ≈ 130 MN de Buenos Aires, Hs de 13 años de boya), prestadores y lancha ZEYA LP, puerto de asiento sugerido | Ficha operacional (parte "estimado/no verificado") | C0.1.2, C0.1.4, C0.1.5 |
| F03 | `metodos_proyecto.md`: Savitsky 1964, Savitsky-Brown 1976, Mercier-Savitsky, Blount-Fox, Series 62/65, NPL, Compton, Radojčić et al. 2026; software libre (Free!Ship, DELFTship Free, ezdxf) | Bibliografía de métodos (consultadas vs bibliográficas) | C0.2.2, C0.2.4, C0.2.9 |
| F04 | `motores_preliminar.md`: Scania DI13/DI16, MAN D2862, MTU 12V2000, CAT C18, Volvo D13/D16 con potencia, peso y g/kWh verificables | Catálogo preliminar de motores | C0.2.8, C0.2.9, C0.2.10 |
| F05 | `metodos_ampliacion.md`: masa por persona (75 kg), balsas Agregado 3, Savitsky (V1, C_L0), Lahtiharju/Mercier-Savitsky (coeficientes en Varda 2012), Radojčić 2026, Grubišić-Begović, aceleración vertical (openplaning, Fridsma, Roper) | Respuesta a pedidos A3/A4 (V/S/NV marcados) | C0.2.2, C0.2.4, C0.2.9, 4.3.3 |
| F06 | `F06_NTUA_1_Resistencia_doble_pantoque_1999.md`: Grigoropoulos y Loukakis 1999, serie NTUA doble pantoque (rango, formas padre; **sin regresión**, CR solo en gráficos) | Ficha de paper (de la alumna) | C0.2.2, C0.2.4 |
| F07 | `F07_NTUA_2_Resistencia_Parte_I_2002.md`: SNAME Trans. 110, 2002; tablas CR (L/B 4,00 CDL 4,23 transcripto), cálculo indicativo R y potencia **extrapolado fuera de rango** (no incluye seakeeping pese al nombre del archivo) | Ficha de paper | C0.2.2, C0.2.9 |
| F08 | `F08_NTUA_3_Olas_regulares_2010.md`: RAOs de heave, cabeceo y aceleración (CG y proa) Fn 0,34 y 0,68, Tabla 1 con BWL/CB/B/T/LCG; relación con art. 4.3.3.2 Ord. 4-17 | Ficha de paper | 4.3.3, C0.2.2 |
| F09 | `F09_BWB_Pilot_20_22_WP.md`: datos BWB Pilot 20 WP / 22 WP / Patrol 22 WP (desplazamiento ~33 y ~40 t, calado 1,4 y 1,6–1,75 m, consumo 150 L/h a 22 kn verificado como dato de astillero sin condición), GA solo en PDF (pp. 18–21, 32–35) | Ficha de buque modelo (URLs) | C0.1.3, C0.1.6, A3-31..34 |
| F10 | `F10_consumos_lanchas_practicos.md`: consumos de 10 lanchas 15–23 m (6,4–8,6 L/MN) vs 11,2 L/MN adoptado | Contraste de consumo | C0.2.9, A3-34 |
| F11 | `F11_HSC_Code_cap4_escape.md`: HSC 2000 cap. 4.7.x (2 salidas, pasajes >= 900/700/600 mm, sala de máquinas < 5 m una salida) | Normativa (analogía; V-extracto) | auditoría N-10/11/15/21/31 |
| F12 | `F12_SOLAS_II2_reg13_escape.md`: SOLAS II-2/13.4 (escalas 800x800, 5 m, < 1000 GT dispensa) | Normativa (analogía; V-extracto) | N-10, N-11, N-36 |
| F13 | `F13_ISO_14122-3_9094_15085_parcial.md`: g+2h 600-660 verificado; ángulos/ancho/pasamanos/escotilla 9094 NV | Normas ISO (parcial) | N-02..N-09, N-12, N-13 |
| F14 | `F14_PNA_ordenanzas_busqueda.md`: Ord. 3-19, 3-02 sin cifras; Anexos 16/17 de 3-19 pendientes | Normativa PNA | N-19, N-21 |
| F15 | `F15_Workboat_Code_3_pendiente.md`: no se pudo leer cap. 6 y 15 | Pendiente | N-09..N-11, N-19 |
| F16 | `F16_Gerr_tuneles_huelgos.md`: Gerr (Boat Mechanical Systems Handbook 2009; Propeller Handbook 2001 Cap. 7 / Tabla 7-1 "Minimum Tip Clearance"); **texto no accesible, valores no verificados**; solo rules of thumb de foros marcados | Ficha (pendiente de página de la alumna) | túnel/huelgos |
| F17 | `F17_Blount_Propeller_Tunnels.md`: Blount, Design of Propeller Tunnels for High-Speed Craft (techo <= 15° a Fn_V <= 2,5; X/D 0,5–0,6; d/D 0,5–3 %; túnel <= 40 %; Figs. 3-8) | Ficha de paper (de la alumna) | túnel/huelgos |
| F18 | `F18_huelgos_otras_fuentes.md`: huelgos Wärtsilä (15–30 % D), ABS/DNV/Barnaby/Blount-Bartee no verificados | Ficha comparativa | huelgos |
| F19 | `F19_Gerr_huelgos_captura.md`: Gerr (captura): huelgos punta-casco 0,15-0,20 D, punta-timón 0,15 D, entre hélices 0,5 D, a skeg/soporte 0,3 D (leídos); 15° máx. de eje (dicho por la alumna, no verificado); fuente primaria desconocida | Ficha (captura de la alumna) | A4 huelgos/túnel |
| F20 | `F20_NPL_Round_Bilge_Bailey_1976.md`: serie NPL (L/B 3,33-7,5; CB 0,397; LCB 43,6 % LWL desde espejo; Fn hasta 1,19); LCB óptimo ~6 % a popa, t, ηH·ηR, ejes 5-12,5°; escaneo sin OCR, curvas no digitalizadas | Ficha de paper | A3 formas, A4 propulsión |
| F21 | `F21_Art4808_Motor_Yacht_Hull_Form_2009.md`: van Oossanen et al. FAST 2009; casco duro para Fn_L > 0,75, interceptor -7 %, A_T/A_X, Fn_T; cualitativo | Ficha de paper | A3 |
| F22 | `F22_vanOossanen_Resistencia_Pequenas_Rapidas_1979.md` + `F22_Tabla4_Mercier_Savitsky.csv`: rangos de series, Eq. 18 y Tabla 4 Mercier-Savitsky (Fn∇ 1,0-2,0) transcriptos de imagen; cálculo indicativo R_T/Δ ≈ 0,10 a Fn∇ 1,9 | Ficha de paper | A3 resistencia |
| F23 | `F23_Fung_High_Speed_Parametric_1986.md`: Tabla 2.0-1 (patrulleras CB 0,33-0,51), CP/LCB/A_T/A_X vs Fn_L (a 0,78: CP 0,646, LCB 4,1 % aft, A_T/A_X 0,29) | Ficha de paper | A3 formas |
| F24 | `F24_Borda_1982_Tunel_40pct_posicion_helice.md`: túnel 40 % D, ángulo techo 12°, posición de hélice, sideplates (+13-24 % potencia) | Ficha de informe DTNSRDC | A4 túnel |
| F25 | `F25_Ellis_Alder_1977_Tunel_profundo.md`: túneles 40/65/100 % D; 100 % = +43 % potencia, +50 % resistencia | Ficha de informe DTNSRDC | A4 túnel |
| F26 | `F26_Mercier_Savitsky_1973_preplaneo.md`: método R_T/Δ pre-planeo (Fn∇ 1,0-2,0; coeficientes ilegibles en OCR, ver F22) | Ficha de informe | A3 resistencia |
| F27 | `F27_Damen_Stan_Pilot_1905.md` (F-1905): 19,3 x 4,8 x 2,1 m, T 1,1 m, 30 kn, 210 MN, 2 x Hamilton HJ 364 **WATERJET (no FPP)**, 1 324 kW, fuel 3,6 m³; sin GA ni desplazamiento | Ficha de buque modelo | A3, A4, C0 |
| F28 | `F28_Grubisic_EB06_pesos_embarcaciones_rapidas.md`: Grubišić, método de pesos EB06 (n 34/143; W_S = K_S·f_SAR·f_SRV·f_MAT·E_S^1,33, E_S por áreas S1-S4, R² 0,95; W200/W300/W500/W600 con R² 0,84-0,93; σ rosca 13,22 %; márgenes Al 10 %); **sin ecuación de casillaje; ±6,6/10,3 % NO están en este paper (son IMAM 2009)**; f_MAT inferido x10^-3 | Ficha de paper (de la alumna) | A4 pesos, A3 |
| N01 | Ordenanza 4-17 PNA (local: `contexto/normativa/`) y copia oficial https://www.argentina.gob.ar/sites/default/files/2019/03/1-2017-4.pdf | Normativa | C0.1.1, C0.2.5, C0.2.13 |

Resumen de hallazgos: ver respuesta final del Agente 2. Fecha de última actualización: 2026-12-05 (F06–F28 agregadas).
