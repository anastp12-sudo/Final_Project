# F59 - C3.5 Soldadura de aluminio y simbología (2026-12-07)
V-extracto. Hay copia Scribd de AWS D3.7:2004 (https://es.scribd.com/doc/282740852/AWS-D3-7-2004-Guide-for-Aluminum-Hull-Welding-pdf, 87 pp.; ed. no oficial; leídos ~100 000 car.).
## AWS D3.7:2004 (Guide for Aluminum Hull Welding)
- **Tabla 7 (p.9)** (lectura de columnas dudosa): para 5083/5456 los rellenos admitidos son **5183, 5356, 5554, 5556, 5654** con calificaciones A-D de soldabilidad, resistencia, ductilidad, corrosión y temperatura. **6082 no figura** => relleno para 5083+6082 [NV en D3.7].
- **Tabla 8 (pp.10-11)**: 6061-T6 soldado Rm 24 ksi (165 MPa), Rp 20 ksi (138 MPa); 5456-H116/H321 soldado Rm 42 ksi (290 MPa), Rp 26 ksi (179 MPa).
- **3.8 (pp.16-17)**: precalentamiento "tibio a la mano" <= 150 °F (66 °C); **máximo 250 °F (121 °C), <= 15 min a temperatura**.
- **4.2 (pp.17-18)**: GMAW en transferencia spray; pulsado para baja corriente/chapa fina; **argón puro hasta ≈ 19 mm (3/4")**, mezclas con 50-75 % He para espesores mayores/fuera de posición. **Corrientes, tensiones, diámetros de alambre: NO en el extracto** [NV].
## Alambres (Lincoln SuperGlaze, CA11.20, https://ch-delivery.lincolnelectric.com/api/public/content/19ceefbf1e6a4576ba5a3aa1c95e6fbe)
ER5183: para 5083 y 5654 (p.9); ER5356: 5xxx cuando no se exigen 40 000 psi (276 MPa) de Rm (p.10); ER5556: 5083 y 5654 (p.12); polaridad DC+; gas Ar 100 % o Ar/He, 30-50 CFH (14-24 L/min) (p.13); tabla de procedimiento de ranura p.14 (sin parámetros pulsados). **Sin tabla mecánica de alambres** [NV]. DNV: f1 soldada 0,60 con 5183 vs 0,53 con 5356 (F57): **ER5183 (o 5556) da más resistencia que 5356 en 5083**; 5356 es aceptable para 6082 (6xxx con 4043 no recomendado en 5xxx).
UK MGN 628: consumibles 5356 para 5083, 4043 para 6082 (4.1.5-4.1.6; solo <= 15 m).
## Simbología
- **ISO 2553** (TWI, https://www.twi-global.com/technical-knowledge/job-knowledge/weld-symbols): línea de referencia + línea discontinua para "otro lado"; filete **a** = garganta, **z** = cateto; **s** penetración; soldadura intermitente: n × L (e); "Z" = alternado; procesos ISO 4063 (131 MIG, 135 MAG, 141 TIG). **AWS A2.4** coloca símbolo bajo la línea = lado de la flecha, sobre = otro lado: notación de A2.4 NO obtenida [NV]. Normas ISO 2553:2019 (vista previa https://webstore.ansi.org/preview-pages/ISO/preview_ISO+2553-2019.pdf, no leída) pagas.
- **Mínimos de regla**: LR (Guidance Note 2014): garganta continua mínima en aluminio **2,5 mm** (Parte 7 Cap.2 Tabla 2.4.4); doble continua (DCW) en zona de slamming; ABS HSC Cap.2 Secc.13 (p.182 ed. 2013; p.222 ed. 2022): **no leída**.
## Uso
C3.5 y C3.13 (cuaderno de uniones). El símbolo/espesor de garganta debe salir de la regla elegida (ABS Secc.13/DNV Pt.3 Ch.3 Secc.9/LR Parte 7 Cap.2).
