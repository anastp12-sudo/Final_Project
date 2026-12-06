# F50 - Reductores con ángulo de descenso (ZF, Twin Disc, Reintjes) para 2 x ~550 kW

Fecha de consulta: 2026-12-06. Hojas técnicas leídas por WebFetch (resumen de la hoja; sin PDF descargado). Capacidad a otro régimen = (kW/rpm) x rpm de entrada (lo indica ZF). [NV] = no figura.

## ZF Marine (hojas "tds": https://marine.zf.com/Matran_WS/data/file/tds/<n>)
| Modelo (tds) | Ángulo | Relaciones (* = especial) | kW/rpm Medio / Continuo | rpm máx. entrada | Peso kg |
|---|---|---|---|---|---|
| **ZF 2050 A** (197) | **10°** | 1,267*; 1,512*; 1,763; 2,029; 2,250*; 2,467 | 0,3771 / 0,3111 | 2 600 (Cont.: 2 100) | 350 |
| **ZF 3055 A** (23) | **10°** | 1,351*; 1,486*; 1,750*; 2,034; 2,259*; 2,520; 2,750*; 3,000*; 3,280*; 3,444* | Medio 0,5513 (hasta 2,750); 0,5331 (3,000); Continuo [NV: la tabla leída no lo trae] | 2 600 | 490 |
| ZF 3050 (19) | no indicado (3 ejes horizontal; la versión V "3050 V" **no se encontró**) | 1,5; 2,037; 2,5 (std) y 1,093-2,952 (especiales) | Medio 0,5153 / Continuo 0,4664 | 2 600 (Cont.: 2 100) | 482 |
| ZF 3070 (83) | no indicado | 1,5; 2,037; 2,5 std | solo Pleasure 0,7920 | 2 450 | 487 |
| ZF 5050 (187) | no indicado | 1,526; 2,031; 2,500; 2,963 std | Medio 0,7466 / Cont. 0,6319 | 2 600 (Cont.: 2 000) | 740 |
| ZF 325-1 A (1) | 7° | 1,485; 1,733; 2,037 | Medio 0,1776 / Cont. 0,1556 | 3 000 | 130 (potencia insuficiente) |
Nota: tds/197 = ZF 2050 A, tds/23 = ZF 3055 A, tds/19 = ZF 3050, tds/83 = ZF 3070, tds/187 = ZF 5050, tds/259 = ZF 305-3, tds/182 = ZF 5300, tds/33 = ZF 286, tds/1 = ZF 325-1 A. Dimensiones (L x B x H) de ZF 2050 A: 589 x 640 x 575 mm (L, B1+B2, H2); ZF 3055 A: 668 x 730 x 665 mm. El empuje máximo no figura en las hojas [NV].
Capacidades calculadas (kW/rpm x rpm; cálculo del investigador):
- ZF 2050 A, Medio @ 2 100 rpm = 792 kW (hoja); Continuo @ 2 100 = 653 kW (hoja); a 1 900 rpm: Medio 716 kW, Continuo 591 kW. **Cubre 551-577 kW en servicio continuo** (margen 7-18 %).
- ZF 3055 A, Medio @ 2 100 = 1 158 kW (hoja): holgado, +140 kg (490 vs 350) [más pesado que lo necesario].
- Relación para 850 rpm de hélice: 2 100/2,467 = 851 rpm (ZF 2050 A, estándar); 1 900/2,250* = 844 rpm (D16 MH; 2,250 es "special order"); ZF 3055 A: 2 100/2,520 = 833 rpm; 2 100/2,034 = 1 032 rpm. Los cocientes son cálculo del investigador.

## Twin Disc (Boletín 2102, MGX-5114: https://twindisc.com/downloads/2102_Bulletin_MGX-5114_Series.pdf)
- MGX-5114 SC (offset vertical, ángulo NV; peso 216 kg), **IV: 14°** (269 kg), **RV: 7°** (240 kg). Relaciones SC 0,93; 1,02; 1,12; 1,50; 1,74; 2,04; 2,54; 3,00. IV 1,05; 1,23; 1,52; 1,80; 1,98; 2,57. RV 1,03; 1,20; 1,48; 1,75; 1,92; 2,04; 2,50.
- Potencia (kW a rpm) para relaciones intermedias: Pleasure 673 @ 2 300; Light 629 @ 2 300; Intermedio 466-504 @ 2 100; Medio 357-394 @ 1 800; Continuo 347-358 @ 1 800. Entrada 450-3 000 rpm.
- **No cubre 551 kW en servicio comercial** (Intermedio 504 kW @ 2 100 máx.); solo sirve en Pleasure/Light (no apto para el uso). Para 551 kW habría que ir a MG-5135/5136 [NV: MG-5135/5111 no están en el catálogo leído; solo MGX-5136 aparece, sin datos]. Catálogo: https://twindisc.com/downloads/Marine_Product_Guide_2018.pdf (lectura parcial; sin pesos ni ángulos).

## Reintjes
- WAF/LAF 164-573 (250-1 200 kW; vertical offset; Medio 4 000 h/año; Continuo ilimitado): https://www.reintjes-gears.de/sites/default/files/2018-08/WAF_LAF-164-573_GB.pdf . Pesos WAF: 164 = 525 kg; 244 = 455; 264 = 700; 344 = 730; 444 = 760 kg (no vinculantes). **Ángulo, relaciones y potencias: [NV]** (selección en diagrama gráfico).
- Ángulo de descenso WVSA/WVSFA (https://reintjes-gears.de/sites/default/files/2022-08/Down%20Angle%20WVSA_WVSFA_0.pdf): WVSA 1542/1942 = 8°; WVSFA 442 U = 10°; WVSFA 742/942/1542/1942 U = 8° (tabla confusa, [NV parcial]). Son modelos para potencias grandes (no 551 kW).

## Observaciones
- Los ejes de 6° de C0 son menores que los 10° de ZF 2050 A / 3055 A (7° ZF 325-1 A; 7° Twin Disc RV; 14° IV). **Si se usa un reductor de 10°, el ángulo de eje de C0 (6°) no coincide**: A3 debe decidir inclinación del motor o del eje [observación del investigador]. Gerr: máx. de 15° de eje (F19, no verificado).
- Los límites de par/rpm de la consigna C2.6 se pueden armar con kW/rpm x rpm; el par de entrada de 551 kW a 2 100 rpm es 2 506 N·m y a 1 900 rpm 2 770 N·m [cálculo]; par de salida a 850 rpm: 6 190 N·m [cálculo].
- Falta: curva de par del motor (Cat C18, D16 MH) y límites de par de la caja (la hoja ZF da kW/rpm, no N·m).

## Para qué tarea
C2.6, C2.7.
