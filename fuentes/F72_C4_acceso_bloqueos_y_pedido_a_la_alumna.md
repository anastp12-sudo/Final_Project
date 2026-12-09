# F72 - C4: registro de acceso (2026-12-09) y pedido a la alumna
Agente 2. Estilo F37.

## 1. Qué pasó con el acceso
- **curl a TODOS los hosts**: `CONNECT tunnel failed, response 403` del proxy (probado: www.argentina.gob.ar/sites/default/files/1-1994-7-2025.pdf; wwwcdn.imo.org/.../A_1116_30.pdf y A.23_Res.952.pdf; www.navcen.uscg.gov/.../Rules20-31.pdf; www.directemar.cl/...). No se pudo descargar ningún PDF.
- **WebFetch SÍ accedió** a varios de esos sitios (incluso argentina.gob.ar, imo.org, navcen) pero **devuelve solo un resumen/paráfrasis** hecho por un modelo (límite de citas literales ≤ 125 caracteres; tablas con columnas desalineadas). Resultado: se pueden leer estructura, fórmulas y la mayoría de los números, **no se puede garantizar transcripción literal**. Todo lo así obtenido está rotulado **V-web-parafraseo** y debe confirmarse con el PDF antes de usarse como "valor adoptado".
- Sitios que fallaron: kidde-fenwal.com (redirige a error 404), Plastimo/Crewsaver/Muir/Vetus (no se leyeron las hojas).
- El texto del repo (HSC, ABS, Ord. 4-17) sí se leyó entero en lo pedido: HSC cap. 4.7-4.8, 6, 7, 8, 12.7, 13; ABS HSC 3-4-1 y 3-5-1; Ord. 4-17 4.4-4.9, 6, Ag. 2-4.

## 2. Qué debe aportar la alumna (caso límite; no hay otra vía)
| # | Documento | Para qué | Estado |
|---|---|---|---|
| 1 | **Ord. PNA 7/94 completa vigente** (PDF), con Tablas B1-B5, **C1 y C4**, y Parte C 2.2 | C4.1: confirmar numeral NE2, anclas, cadena, cabos (F63 solo paráfrasis) | NV literal |
| 2 | **Ord. PNA 3/05 (incendio)** | C4.3: reemplaza el "Lucha Contra Incendio" derogado de Ord. 4-17 Ag. 3; define extintores/sistemas fijos exigibles | NO obtenida |
| 3 | **Ord. PNA 3/18** (PDF completo), **Ord. 3/01** (balsas) y **Ord. 2/87** (pirotecnia) | C4.4: confirmar cantidades; la 3/18 4.6 remite a Ord. 4-17 | 3/18 paráfrasis; 3/01 y 2/87 NO |
| 4 | **COLREG 72** consolidado (IMO) con Anexo I y Reglas 20-31, o la Ord. del Convenio vigente | C4.2: verificar altura 6 m/12 m, separaciones, sectores (discrepancia 33 CFR vs internacional: F65) | V-web (3 fuentes) |
| 5 | **A.1116(30) y A.952(23)** en PDF con símbolos dibujados (ISO 17631 / ISO 7010 si la cátedra los provee) | C4.3/C4.4: dibujar los símbolos en DXF; de la web solo salieron códigos y nombres | figuras NV |
| 6 | **SOLAS II-2 (reg. 9, 10), FSS Code (cap. 4, 5, 9), SOLAS III y LSA Code, MSC.1/Circ.1275** | C4.3/C4.4 si el docente exige analogía SOLAS (la lancha < 500 GT no está bajo SOLAS) | NO obtenidos |
| 7 | **HSC Code cuadros 7.4-1 y 7.4-2** (págs. 65-67; son imágenes en el PDF) | tiempos de protección entre categorías A-F | NO en .txt |
| 8 | Decisión de **navegación aplicable (Ord. 7/94 2.2: ≤ 10 millas de puerto/fondeadero abrigado)** y de **si la lancha es "buque de pasaje" o "de carga"** a efectos HSC/SOLAS/Ord. 3/18 | elegir norma de fondeo y tablas | abierto |
| 9 | Tabla de **masa lineal y carga de rotura de la cadena** (DIN 766 / ISO 4565 / contrete grado 2-3) del proveedor elegido | pesos (A4) y soporte del molinete | NO obtenida |
| 10 | Hojas de fabricante de **luces de tope 5 MN, de práctico (blanca sobre roja), SART, VHF portátil, bengalas, botiquín, dispositivo articulado de recuperación y detectores** | C4.2, C4.3, C4.4 especificaciones | NO obtenidas |

## 3. Advertencias para A3/A4/A5/A7 (hallazgos que contradicen o precisan datos existentes)
1. **Ord. 4-17 Ag. 3: "Amarre y Fondeo" suprimido y "Lucha contra incendio" derogado**; las normas vigentes son Ord. 7/94 y Ord. 3/05 (esta última NV).
2. **Ord. 3/18 4.6 remite a Ord. 4-17 para embarcaciones de prácticos**: la lista de salvamento de Ag. 3 manda (balsa 100 %, chalecos 100 %, 4 aros -2 simples-, VHF con equipo independiente, dispositivo de rescate articulado). La Ord. 3/18 es analogía.
3. **COLREG Regla 22 para 20 m ≤ L < 50 m: tope 5 MN** (no 3 MN como dice C4.2.1 de `equipo/lista_de_tareas.md`); 3 MN es para 12-20 m.
4. **Luz de tope ≥ 6 m sobre el casco** (Anexo I 2(a), L ≥ 20 m) y luces de práctico separadas ≥ 2 m y la inferior ≥ 4 m sobre el casco (2(i)(i)): comprobar contra el mástil de C0.
5. **Fondeo**: ABS Tabla 1 da ~192,5 m de cadena para EN 40 (o la mitad con un solo ancla); la Ord. 7/94 NE2 1000 da 110 m; C0 tiene 40 m [EST]. **HSC 6.1.1 solo exige un ancla con cadena o cadena y espía**; ABS 5.3/5.5 y Ord. 7/94 2.2.6 permiten sintético/cable. Elegir y justificar (propuesta -> debate A3-A4).
6. **Balsa**: HSC 8.10.1.1 pide ≥ 2 balsas de 100 % (analogía); Ord. 4-17: 1 balsa de zafa hidrostática; C0 tiene 1 de 12 personas.
7. **Una balsa SOLAS de 12 personas pesa 85-126 kg según hojas** (F70); la masa de C0 de "equipos de seguridad removibles 0,275 t" [EST] debe revisarse.
8. **HSC 7.7.3.3.9 prohíbe la descarga automática del agente**: el CO2/clean agent fijo de C0 debe ser de accionamiento manual remoto.
