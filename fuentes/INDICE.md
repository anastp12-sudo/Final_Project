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
| N01 | Ordenanza 4-17 PNA (local: `contexto/normativa/`) y copia oficial https://www.argentina.gob.ar/sites/default/files/2019/03/1-2017-4.pdf | Normativa | C0.1.1, C0.2.5, C0.2.13 |

Resumen de hallazgos: ver respuesta final del Agente 2. Fecha de última actualización: 2026-12-05 (F06–F18 agregadas).
