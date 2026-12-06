# F48 - Estela (w), deducción de empuje (t) y rendimiento rotativo relativo (ηR): bihélice y semiplaneadoras

Fecha de consulta: 2026-12-06. WebFetch (resúmenes; OCR parcialmente corrupto). Sin PDF descargado.

## Fuentes
1. Holtrop, J.; Mennen, G.G.J. (1982), *An approximate power prediction method*, Int. Shipbuilding Progress 29, sección 3 (copia: https://moodle2.units.it/pluginfile.php/493107/mod_resource/content/0/Holtrop%20calcolo%20statistico%20resistenza.pdf). Revisión: Holtrop (1984), ISP 31 (rehízo solo el monohélice con 168 datos de pruebas a escala real; mantuvo ηR; **no leída**).
2. Rana, R.K.; Damodaran, K.A.; Kang, H.S. (1992), *Powering Characteristics of a Semi-Planing Ship*, Defence Science Journal 42(1): https://publications.drdo.gov.in/ojs/index.php/dsj/article/download/4344/2544 . Reproduce Holtrop para bihélice y usa gráficos de Blount-Fox para planeadoras (gráficos, sin ecuaciones).
3. Molloy, S. (2001), tesis MEng, Memorial Univ. of Newfoundland (https://research.library.mun.ca/9315/1/Molloy_Susan.pdf): definiciones (w_T de Taylor = 1 - J_self/J_open; t por R = T(1-t), atribuido a Harvald 1983 p. 180; ηR = K_Q(open)/K_Q(self)); **no trae fórmulas de Holtrop ni de Harvald**. Datos de un ensayo R-Class: t = 0,163 a 0,211 (no es planeadora).
4. Radojčić, Morabito, Simić, Kalajdžić (2026), FME Transactions 54, 281-295 (https://simlab.mas.bg.ac.rs/_media/istrazivanje/fme/vol54/2/8_d._radojcic_et_al.pdf): descompone η_D en η_o, η_G, η_S, η_R, η_H; **en el texto leído no hay ecuaciones de w, t ni ηR** (remite a refs. [46-49] y a Radojčić et al. 2019); coeficientes [NV].

## Fórmulas leídas (Holtrop-Mennen 1982, bihélice; idénticas en Rana 1992)
- w = 0,3095 C_B + 10 C_V C_B - 0,23 D/sqrt(B T)   (C_B coeficiente de bloque; C_V coef. viscoso; D diámetro; B manga; T calado)
- t = 0,325 C_B - 0,1885 D/sqrt(B T)
- ηR = 0,9737 + 0,111 (C_P - 0,0225 lcb) - 0,06325 P/D   (lcb en % L desde sección media; Rana imprime "0,2251 C_B": errata de OCR; el texto de Holtrop dice C_P - 0,0225 lcb)
- Monohélice (no aplica a 2 ejes): ηR = 0,9922 - 0,05908 A_E/A_0 + 0,07424 (C_P - 0,0225 lcb).
- Popa abierta, monohélice (tentativo, "muy pocos datos"): w = 0,3 C_P + 10 C_V C_P - 0,1; t = 0,10; ηR = 0,98.

## Validez, R², n
- **R² y n: no informados** en el texto leído [NV]. Rango: "formas parecidas al buque medio" de la muestra (buques de desplazamiento; Rana et al. y la muestra de Holtrop no incluyen planeadoras). Rana et al. advierten: "parece más aplicable a buques de desplazamiento" y no dan rangos.
- **Conclusión**: no hay regresión verificada con R² ≥ 0,8 para w y t de lanchas semiplaneadoras con ejes inclinados. Por la regla de regresiones del proyecto, estas fórmulas sirven solo como **referencia / orden de magnitud**. El supuesto de A4 (w ≈ t, ηH ≈ 1) es plausible pero no está respaldado por una fuente en este conjunto; el único respaldo parcial es F20 (NPL, ηH·ηR y t en redonda de pantoque, ejes 5-12,5°, curvas sin digitalizar) y F03.
- No se evaluó numéricamente para la lancha (C_B, D, C_V son datos de A3/A4); con D/sqrt(BT) grande los términos negativos pueden dar w y t próximos a 0 o negativos: verificar antes de usar, y rotular como orden de magnitud.

## Faltantes (para completar C2.2 con "dos métodos")
- Harvald (*Resistance and Propulsion of Ships*, 1983, tablas de w y t) y Taylor (fórmulas de w de monohélice y bihélice) [NV: no leídas, no se transcriben].
- Datos de ensayos de autopropulsión de series planeantes (Series 62/65, NPL, NTUA): no hallados; F20 y F26 solo cualitativos. Alternativa con base física (hélice en flujo casi libre bajo el fondo planeante): sin fuente en este conjunto [NV].

## Para qué tarea
C2.2.
