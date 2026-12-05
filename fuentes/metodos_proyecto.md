# Métodos de proyecto para lanchas rápidas (Consigna C0, tarea C0.2.2)

Fecha de consulta: 2026-12-05. Estado de cada ficha: "consultada" = abierta en línea en esta sesión; "bibliográfica" = referencia clásica citada desde conocimiento del investigador, NO abierta en línea (verificar edición/páginas antes de citar en el informe).

## 1. Régimen de navegación (criterio de selección)
Radojčić et al. (2026), FME Transactions 54(2) 281-295, doi 10.5937/fme2602281R (consultada): https://simlab.mas.bg.ac.rs/_media/istrazivanje/fme/vol54/2/8_d._radojcic_et_al.pdf
- Desplazamiento: Fn_L < 0,40; semi-desplazamiento: 0,40-0,65; semiplaneo: Fn_L > 0,65 y Fn_nabla < 3,0; planeo: Fn_nabla > 3,0.
- Cita las series NPL de casco redondo, VTT, SKLAD, Mercier-Savitsky y el método de Savitsky, y modelos de regresión/RNA para R_T y trimado.
- Uso: clasificar el régimen a 21 kn con Lw y desplazamiento preliminares. Indicación del investigador (no de la fuente): con Lw ~ 16-18 m y 21 kn, Fn_L ~ 0,85-0,95, es decir semiplaneo.

## 2. Resistencia y potencia
| Método | Referencia | Estado | Uso / rango |
|---|---|---|---|
| Savitsky (planeo prismático) | D. Savitsky, "Hydrodynamic design of planing hulls", Marine Technology 1(1), SNAME, 1964 | bibliográfica (el método fue resumido en https://core.ac.uk/download/196576513.pdf ; ahí: válido para trimado <~4 grados y deadrise <= 50 grados; C_Lbeta = Delta/(0,5 rho V^2 b^2), C_L0 = C_Lbeta + 0,0065 beta C_Lbeta^0,60, rugosidad ATTC 0,0004) | Planeo con Fn_B > ~1,0-1,5. Fuera de rango en semiplaneo bajo. |
| Savitsky y Brown (mar agitado) | D. Savitsky, P. Brown, "Procedures for hydrodynamic evaluation of planing hulls in smooth and rough water", Marine Technology 13(4), 1976. https://trid.trb.org/View/44038 | ficha de índice consultada | Aceleraciones verticales (CG y proa); útil para el criterio RMS 0,275 g de la Ord. 4-17 4.3.3 |
| Mercier-Savitsky | R. Mercier, D. Savitsky, "Resistance of transom-stern craft in the pre-planing regime", Stevens ETT Report 1667, 1973 | bibliográfica | Zona de joroba (hump) y preplaneo |
| Blount y Fox | D. Blount, R. Fox, "Small craft power prediction", Marine Technology 13(1), 1976 | bibliográfica | Estimación rápida de potencia para planeantes y semiplaneantes |
| Blount y Bartee | D. Blount, R. Bartee, "Design of propulsion systems for high-speed craft", Marine Technology 34(4), 1997 | bibliográfica | Selección de potencia/hélices en alta velocidad |
| Series 62 / 65 | Clement y Blount, "Resistance tests of a systematic series of planing hull forms", SNAME Trans. 71, 1963 (S62); Series 65: Hubble, DTNSRDC, 1974 [no verificado] | bibliográfica | Cascos duros planeantes; datos para cruces de método |
| Serie NPL | J. Bailey, "The NPL high speed round bilge displacement hull series", RINA Maritime Technology Monograph 4, 1976 | bibliográfica | Casco de pantoque redondo, Fn_L 0,5-1,5, L/B 3,3-7,5 [rangos exactos no verificados] |
| Compton | R. Compton, "Resistance of a systematic series of semi-planing transom-stern hulls", Marine Technology 23(4), 1986 | bibliográfica | Semiplaneo de popa de espejo; adecuado a Lw 16-20 m |
| Lewis (ed.) | Principles of Naval Architecture, vol. II, SNAME 1988 (cap. Resistencia, alta velocidad) | bibliográfica | Compendio y ejemplos |
| Holtrop-Mennen | n/a | NO APLICA | Desplazamiento, Fn < 0,45; descartar salvo para comparación |
| Series 62 y regresión | Radojčić et al. 2026 (ver arriba) | consultada | Modelos estadísticos para R_T y trimado de semi-desplazamiento/semiplaneo/planeo |

Datos para el cálculo: viscosidad y densidad del agua según ITTC; coeficiente de fricción ITTC-57 o ATTC con allowance C_A según tamaño; apéndices (ejes, soportes, timones) estimados 8-15 % de R_T [estimado del investigador, no verificado].

## 3. Pesos y dimensiones
- Regresiones de peso en rosca (por material): usar la muestra de `buques_modelo.csv` (despl. y rosca de filas 2, 8, 9, 11, 18, 19, 21-24). No se encontró en línea una regresión publicada de peso en rosca de lanchas de aluminio de 15-22 m; se propone ajustarla con la muestra (marcado "ajuste propio").
- Estimación de pesos por grupos: Parsons (cap. "Parametric design", en Ship Design and Construction, SNAME) y Watson (Practical Ship Design) como método general [bibliográfico]. El "método tipo Grubisic" pedido: no se verificó la referencia específica; no usar sin cotejar el artículo (Grubišić, I. y otros, estimación de pesos en embarcaciones rápidas [no verificado]).
- Larsson y Eliasson, Principles of Yacht Design [bibliográfico]: relaciones de fineza y LCB para planeantes.

## 4. Consumo específico y combustible (datos verificados de fichas de motores; ver `motores_preliminar.md`)
- Diésel marino de alta velocidad a plena carga: 192-225 g/kWh (MAN D2862 LE44x 192,3; MTU 12V2000 M72 208; Scania DI13 217; Scania DI16 225). A cargas parciales sube (MTU: "rising slightly").
- Densidad del gasoil marino: ~0,84-0,86 kg/L [valor estándar, no verificado en fuente].
- Verificación cruzada con buque modelo: BWB Pilot 20 WP, 150 L/h a 22 kn con 2x478 kW (https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf) equivale a unos 126 kg/h, o ~132 g/kWh sobre la potencia instalada (≈ 0,66 de carga a ~190 g/kWh).

## 5. Software libre
| Herramienta | Uso | Estado/licencia | Fuente |
|---|---|---|---|
| Python (numpy, scipy, matplotlib) | Hidrostáticas por integración de secciones, Savitsky, regresiones | libre | – |
| ezdxf | Planos DXF programáticos (compatibles con AutoCAD) | MIT [no verificado en la sesión] | https://pypi.org/project/ezdxf/ |
| python-docx | Informes .docx | MIT [no verificado] | https://pypi.org/project/python-docx/ |
| Free!Ship | Modelado de casco por superficies de subdivisión, hidrostáticas por paneles, desarrollo de chapas | GPLv2, última actualización 2016-01-31, Win32 (funciona con WINE) | https://sourceforge.net/projects/freeship/ |
| DELFTship Free | Continuación de Free!Ship; "sin limitaciones de funcionalidad ni tiempo" en la versión gratuita; solo en Pro: hidrostática con trimado, import/export IGES, despliegue de planchas, cascos asimétricos | licencia: no verificada | https://delftship.net/ |
| FreeCAD (Ship workbench) | Casco paramétrico, hidrostáticas | no consultada | https://www.freecad.org |
| OpenFOAM | Verificación CFD de resistencia (opcional, esfuerzo alto) | no consultada | https://www.openfoam.com |
Observación: la exportación IGES de DELFTship Free está restringida a la versión Pro; usar DXF o tabla de offsets propia para importar a Maxsurf.
