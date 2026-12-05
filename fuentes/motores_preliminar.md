# Motores diésel candidatos (preliminar) para 2 x 400-900 kW (Consigna C0, apoyo a C0.2.9)

Fecha de consulta: 2026-12-05. Solo datos leídos en hojas de datos/páginas de fabricante; celdas vacías = no verificado. "Pleasure craft" es la clase de servicio menos exigente: para una lancha de prácticos (servicio comercial intensivo, > 3000 h/año [estimado]) se debe usar rating de servicio continuo/intermitente (IFN/ICFN/patrol craft) y pedir al fabricante la curva de la hélice. Los pesos de Scania excluyen aceite y refrigerante.

| Motor | Rating / servicio | Potencia kW @ rpm | Peso kg | Cilindrada L | Cons. esp. plena carga g/kWh | Observación | Fuente |
|---|---|---|---|---|---|---|---|
| Scania DI13 304M (662 kW) | Pleasure | 662 @ 2300 | 1285 | 12,7 | 217 (171 L/h curva hélice) | 6 cil. en línea | https://scania.com/content/dam/scanianoe/market/us/experience-scania/news-and-events/DI13304M_662kW.PDF |
| Scania DI13 503M-509M | ICFN/IFN/patrol | 331-772 según rating, 1800-2300 rpm | ~1295 (excluye aceite y refrigerante) | 13 | no verificado | Rangos por rating; ver tabla en el folleto | https://www.scania.com/content/dam/group/press-and-media/exhibitions---events/smm-2024/scania-marine-power-solutions-product-range.pdf |
| Scania DI16 076M / 304M | IFN/Patrol 2300 rpm; 304M pleasure | 662-846 @ 2300 | 1660 | 16,4 | 225 (227 L/h curva hélice, 846 kW) | 8 cil. V | https://www.scania.com/content/dam/scanianoe/market/us/experience-scania/news-and-events/DI16-304M_846kW.pdf |
| Scania DI16 072M | IFN 2100 / Patrol 2300 | 477-662 | 1670 | 16 | no verificado | | folleto Scania (idem DI13) |
| MTU 12V 2000 M72 | Alta carga (1B) | 1080 @ 2250 | 3680 [según ficha, no verificado: parece alto para 12V2000] | 26,8 | 208 | Sobre 900 kW; 10V2000 M72 existe (tdxltd.co.nz/app_docs/MTU 8V&10V2000M72.pdf, no leído) | https://pdf.nauticexpo.com/pdf/mtu/mtu-diesel-engines-12v-16v-2000-m72-vessels-high-load-factors-1b/31379-19412.html |
| MAN D2862 LE44x | Comercial (ICFN) | 735 @ 1800 | 2270 | 24,24 | 192,3 (mín., a plena carga y par máx.) | V12, GL/LR/DNV/BV...; EU Stage V, EPA Tier 3, IMO II | https://man.eu/engines/en/products/marine/engines-for-commercial-shipping/man-motor-d2862-le44x.html |
| CAT C18 (Tier 3 comercial) | Comercial | 339-847 @ 1800-2100 | 1814 (mín.) | 18,1 | no listado | Usado por Vigor 56 (803 bhp) y Naiad 17.3 | https://www.cat.com/en_US/products/new/power-systems/marine-power-systems/commercial-propulsion-engines/18493267.html |
| Volvo Penta D13 | Comercial | no leída (por referencias: 500 hp) | no verificado | 12,8 | no verificado | Usado en Safehaven | https://volvopenta.com/marine/all-marine-engines/d13 |
| Volvo Penta D16MH | Comercial, usada en BWB | 478 y 551 (según fichas de BWB) | no verificado | 16 | no verificado | Pesos/consumos por pedir | https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf |

## Notas para el Agente 4
- Banda de potencia instalada en la muestra: 2 x 380-600 kW para 16-22 m a 22-28 kn (ver `buques_modelo.csv`). Con 21 kn de servicio y Ordenanza 4.11 (90 % de la potencia máxima continua) hay margen para motores en la gama 400-600 kW por línea.
- Ratios motor-peso: Scania 1,7-2,0 kg/kW (DI13: 1,94; DI16 a 846 kW: 1,96); CAT C18 hasta 2,1 kg/kW a 847 kW (cálculo del investigador, con pesos de ficha).
- Pedir al fabricante: curva de consumo a cargas parciales (50-100 %), curva de hélice, reductores (ZF 665/ZF IRM 350 usados en la muestra) y peso con fluidos.
- Pendientes: ficha de datos de Volvo Penta D13/D16 y Caterpillar C18 con g/kWh; MAN D2862 LE447/LE448 con rating de alta velocidad (verificar existencia de rating a 2100 rpm).
