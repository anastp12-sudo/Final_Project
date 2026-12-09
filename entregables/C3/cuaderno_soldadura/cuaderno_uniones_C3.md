CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Base: C0 v14, C1 v14 y C2 v14 (ejes paralelos, túnel parcial, motor D16 MH real); C3 v14.2 con n_{cg} = 2,496 g (servicio costero)|Estado: propuesta preliminar (versión C3 v14.2, 2026-12-09); el entregable C3 es independiente de los de C0, C1 y C2

# Índice

INDICE

# Simbología y unidades

Se aplica la simbología de soldadura de la regla ABS HSC 2013 Part 3, 3-2-13, Fig. 1: w es la pierna del filete, t (o a) la garganta (a = 0,7 w), s el paso y ℓ el largo de cada tramo en soldadura intermitente. El símbolo ISO 2553 equivalente se indica con z (pierna), a (garganta) y n × ℓ (e). AWS A2.4 [NV]. Las dimensiones están en mm.

TABLA|Simbología
| Símbolo | Significado |
|---|---|
| w, z | pierna del filete [mm] |
| a, t | garganta del filete = 0,7 w [mm] |
| t_{p} | espesor de la pieza más delgada [mm] |
| C | coeficiente de la Tabla 1 de 3-2-13 |
| s, ℓ | paso y largo de tramo de la soldadura intermitente [mm] |
| DC | doble continuo |
| FP | penetración completa |
| [NV], [EST] | no verificado en fuentes; estimado |

# 1. Criterios de la regla y del proceso

## 1.1 Tamaño de filete

EQ|1|w = t_{p} · C · (s/ℓ) + 1,5 mm  (3-2-13/1.5; continuo: s/ℓ = 1)

- **Mínimos:** w ≥ máx(0,3 t_{p}; 3,5 mm) y garganta a ≥ 0,7 w (3-2-13/1.3).
- **Abertura entre piezas** mayor de 1,0 mm: w + (abertura − 2,0) mm (1.1.2).
- **Chapas delgadas** (≤ 6,5 mm): la fórmula 1.7 no se usa (conservador).
- **Intermitente:** ℓ ≥ 75 mm (t_{p} ≥ 7 mm) o 65 mm; sin soldar ≤ 32 t_{p}; escalonado si t_{p} < 7 mm (1.9 y 1.5). Se adopta solo para baos y longitudinales de cubierta interiores (ℓ 65, s 130).
- **Extremos sin cartela:** DC en longitud ≥ altura del miembro y ≥ 0,125 de la luz o 100 mm (1.11.2).
- **Prohibido:** lapados > 6 mm (1.11.4); soldaduras de tapón o ranura sin aprobación (1.11.5).
- **Pieza más delgada t_{p}:** la regla usa la pieza más delgada de la unión; en U3, U5 y U15 la columna indica el espesor del miembro y el resultado no cambia, pues rige el mínimo de 3,5 mm.
- **Zona de proa (U1):** «proa L/4» es la zona a proa de 0,75 L = 0,75 · 18,91 = 14,18 m ≈ 14,2 m medidos desde el extremo popel de L (x = 0 de C0), es decir 0,25 L = 4,73 m hacia popa desde la roda.
- **Cáncamo de izado (U20):** la fórmula de la regla con C = 0,50 DC daría w = 8 · 0,50 + 1,5 = 5,5 mm, pero la tensión de garganta del cáncamo (33 ≤ 36 N/mm^{2} con base de 150 mm; informe 10.3) exige **w ≥ 8 mm** (a = 5,6 mm): se adopta w = 8 mm.

## 1.2 Proceso y consumibles

GMAW pulsado (131) en argón 100 % y TIG (141) para raíces y reparaciones; ER5183 para 5083–5083 y tanques; ER5356 para 6082–6082 y 5083–6082; ER5654 [NV] si T > 65 °C; sin ER4043 sobre 5xxx; calificación ISO 15614-2 y ISO 9606-2; precalentamiento ≤ 66 °C. En la ZAT rigen σ_{yw} de 125 N/mm^{2} (5083) y 115 N/mm^{2} (6082-T6).

# 2. Tabla de uniones U1 a U24

TABLA|Uniones por soldadura (`c3_cuaderno_uniones.csv`)
| Id | Unión | tp [mm] | C (Tabla 1) | Soldadura adoptada | w [mm] | a [mm] | Referencia de la regla |
|---|---|---|---|---|---|---|---|
| U1 | refuerzo longitudinal de fondo a forro, proa L/4 (x >= 14,2; V 21 kn <= 25) | 4 | 0.18 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Longitudinals to Shell, bottom & side fwd L/4 V<=25: 0.18 DC |
| U2 | refuerzo longitudinal a forro, resto del casco (elsewhere): fondo y costado | 4 | 0.14 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Longitudinals to Shell elsewhere: 0.14 (intermitente permitido por la tabla) |
| U3 | refuerzo longitudinal a forro en zona de helices/arbotante (x <= 2,5) | 6 | 0.25 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Longitudinals to Shell, in way of propellers and shaft struts: 0.25 DC |
| U4 | varenga (piso) a forro, sala de maquinas (E3) | 8 | 0.2 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Floors... to Shell, In machinery space: 0.20 |
| U5 | varenga a forro, proa L/4 y zona de helices | 7.0 | 0.25 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Floors... to Shell: at bottom fwd L/4 0.18 DC / in way of propellers 0.25 DC |
| U6 | vagra de fondo (LF2, LF5, quillote) a forro, resto | 8 | 0.16 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Floors/Bottom Long. Girders to Shell, elsewhere: 0.16 |
| U7 | varenga a vagra de fondo y vagra a mamparo/bulcarcama (bottom girders) | 8 | 0.3 | doble continuo (DC) | 4.0 | 2.80 | 3-2-13/Tabla 1 Floors and Bottom Transv. to Bottom Girders 0.30 DC; Girders to Bulkheads and Deep Transv. 0.30 DC |
| U8 | bancada (vagra de bancada) a forro y a ala (engine foundations to plating and face bar) | 8 | 0.5 | doble continuo (DC) | 5.5 | 3.85 | 3-2-13/Tabla 1 Engine Foundations to Plating and Face Bar: 0.50 DC |
| U9 | extremos de miembros (end attachments): cuaderna a vagra/BU, cartelas, collares | 5 | 0.5 | doble continuo (DC) | 4.0 | 2.80 | 3-2-13/Tabla 1 End Attachments 0.50 DC; 1.11.2 longitud >= profundidad del miembro y >= 0,125 luz o 100 mm |
| U10 | cuaderna de costado a forro, proa L/4 / resto | 5 | 0.18 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Longitudinals to Shell (incl. frames on transversely framed craft): fwd L/4 V<=25 0.18 DC; elsewhere 0.14 |
| U11 | baos y longitudinales de cubierta a cubierta (interior, fuera de tanque) | 5 | 0.14 | intermitente escalonado l 65 - s 130 (s/l 2), DC en extremos y en cada transversal | 3.5 | 2.45 | 3-2-13/Tabla 1 Beams, Longitudinals and Stiffeners to Deck: 0.14; 1.5 s/l; 1.9 l >= 65 mm (tp < 7), no soldado <= 32 tp; tp < 7 mm: ESCALONADO; 1.3.3 par enfrentado en cada transversal |
| U12 | vagra de cubierta / bao central / vagra de escotilla a cubierta | 6 | 0.16 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Side, Deck and Bulkhead Girders... To Deck and Bulkheads Clear of Tanks 0.16 (en tanque 0.18 DC) |
| U13 | refuerzo de mamparo estanco (BH1-BH5) a la chapa del mamparo | 4 | 0.14 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Beams, Longitudinals and Stiffeners To Watertight Bulkheads 0.14; extremos DC 1.11.2 |
| U14 | mamparo estanco / perimetro al forro y a cubierta (BH1-BH5) | 5 | 0.38 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Bulkheads: Watertight, weathertight or exposed 0.38 DC |
| U15 | tanque integral: pared al forro/cubierta/mamparos | 7.0 | 0.4 | doble continuo (DC) | 4.5 | 3.15 | 3-2-13/Tabla 1 Bulkheads and Tank Boundaries: Tank 0.40 DC |
| U16 | refuerzo de pared de tanque / mamparo de tanque | 4 | 0.14 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Beams... To Tank Boundaries and House Fronts 0.14 |
| U17 | cubierta-costado (periferia de cubierta, trancanil) | 6 | 0.38 | doble continuo (DC) | 4.0 | 2.80 | 3-2-13/Tabla 1 Deck Peripheries: weathertight / strength deck 0.38 DC |
| U18 | casilla a cubierta (paredes) y coamings/marco de escotilla a cubierta | 5 | 0.38 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 Deck Peripheries weathertight 0.38 DC |
| U19 | cartela/doblador de bocina y prensaestopa (anillos BH2) | 5 | 0.38 | doble continuo (DC) | 3.5 | 2.45 | 3-2-13/Tabla 1 (in way of propellers and shaft struts 0.25 DC; BH watertight 0.38 DC) |
| U20 | cancamo de izado a viga desmontable / viga de izado | 8 | 0.5 | doble continuo (DC), w 8 mm (exige la tensión de garganta; la fórmula de la regla da 5,5 mm) | 8 | 5.6 | [no tratado por la regla]: 3-2-13/Tabla 1 End Attachments 0.50 DC (w 5.5 mm) como cota inferior; verificado por tension de garganta (informe, 10.3) |
| U21 | chapa-chapa a tope (forro, cubierta, mamparos): juntas longitudinales y transversales | – | – | penetracion completa | – | – | Part 3 no da dimensiones de ranura (solo filetes): AWS D3.7 / ISO 9692-3 [NV, F59]; abertura > 1,0 mm entre piezas de filete: ver 1.1.2 |
| U22 | pantoque (chine): union fondo-costado | – | – | penetracion completa | – | – | La regla no tabula; 3-2-13/5 permite alternativas aprobadas; en slamming: penetracion completa + ensayo (3-7-1) |
| U23 | espejo (transom) a fondo y costados; roda a forro | – | – | penetracion completa | – | – | idem [NV dimensiones de ranura] |
| U24 | arbotante (pata unica) a boss y doblador; zapata/skeg a forro | – | – | penetracion completa | – | – | regla |

# 3. Símbolos de soldadura por unión

TABLA|Símbolo de la regla (3-2-13 Fig. 1) e ISO 2553 por unión
| Id | Símbolo de la regla (3-2-13 Fig. 1) | Símbolo ISO 2553 | Observación |
|---|---|---|---|
| U1 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC en todo el largo (zona de slamming) |
| U2 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | se adopta DC: la presion de slamming de fondo es la misma en toda la eslora (v14.1: presion de slamming de fondo) y 1.3.3 exige DC en los extremos y en cada transversal (longitud = altura del longitudinal) |
| U3 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo |  |
| U4 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC adoptado (continuo) por slamming y bancada |
| U5 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | se usa 0.25 DC (cota) |
| U6 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC adoptado |
| U7 | w 4.0 (t = 2.80), ambos lados, DC | z4.0 (a2.8) ambos lados, continuo |  |
| U8 | w 5.5 (t = 3.85), ambos lados, DC | z5.5 (a3.9) ambos lados, continuo | cordon DC en TODA la longitud |
| U9 | w 4.0 (t = 2.80), ambos lados, DC | z4.0 (a2.8) ambos lados, continuo | collar: soldadura continua en todo el contorno |
| U10 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | resto: 0.14 -> w 3,5 igual |
| U11 | w 3.5 (t = 2.45), ambos lados, intermitente escalonado | z3.5 (a2.5) ambos lados, Z 65 - (130), alternado | unico caso con intermitente: l 65 / paso s 130 mm (s/l = 2): w = 5 x 0,14 x 2 + 1,5 = 2,9 -> 3,5 mm (minimo); DC en extremos y cruces |
| U12 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC adoptado |
| U13 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | extremos DC en longitud >= altura del miembro |
| U14 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC perimetral; prueba 3-7-1 item 11a |
| U15 | w 4.5 (t = 3.15), ambos lados, DC | z4.5 (a3.1) ambos lados, continuo | prueba hidrostatica 3-7-1 |
| U16 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | DC adoptado por estanqueidad |
| U17 | w 4.0 (t = 2.80), ambos lados, DC | z4.0 (a2.8) ambos lados, continuo | junta a tope con barra de trancanil (FB/extrusion) o filete DC con barra; DC |
| U18 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | frentes de casilla: refuerzos 0.14 con DC en extremos (1.11.2) |
| U19 | w 3.5 (t = 2.45), ambos lados, DC | z3.5 (a2.5) ambos lados, continuo | contorno continuo; soldaduras de tapon/ranura solo con aprobacion (1.11.5) |
| U20 | w 8 (t = 5.6), ambos lados, DC | z8 (a5.6) ambos lados, continuo | w >= 8 mm adoptado (tension de garganta 33 <= 36 N/mm2 con base 150 mm; informe 10.3); el minimo de la formula (5,5 mm) no alcanza |
| U21 | full penetration | V (ISO 9692-3) / doble V |  |
| U22 | full penetration | V (ISO 9692-3) / doble V |  |
| U23 | full penetration | V (ISO 9692-3) / doble V |  |
| U24 | full penetration | V (ISO 9692-3) / doble V |  |

# 4. Detalles típicos

El plano C3_07 reúne 12 detalles típicos: refuerzo a forro (D1), varenga y vagra a forro (D2), varenga a vagra (D3), bancada del motor (D4), collar y extremos (D5), intermitente escalonado de cubierta (D6), mamparo estanco (D7), junta a tope de penetración completa (D8), trancanil (D9), tanque (D10), orejeta de izado (D11) y arbotante (D12). Cada uno indica la fórmula con valores y el artículo de la regla.

A3APAISADO

VISTA|entregables/C3/planos/C3_07_cuaderno_detalles_soldadura.png|Detalles típicos de uniones soldadas con símbolo de la regla (C3_07).

VERTICAL

# 5. Límites

- La Parte 3 de la regla no da dimensiones de ranura para juntas a tope: se usa ISO 9692-3 / AWS D3.7 [NV].
- **Preparación de ranura típica [NV; ISO 9692-3 / AWS D3.7]** para U21 a U24 (juntas a tope de penetración completa): ranura en V simple de 60° de ángulo incluido, talón de 2 mm y abertura de raíz de 2 a 3 mm para chapas de 6 a 8 mm; doble V (60°/60°, talón 2 mm) para espesores mayores; contra-soldadura de raíz con TIG. Son valores usuales del oficio, no de la regla.
- Parámetros de soldadura (corriente, tensión, alambre) [NV]; cáncamo de izado [EST] fuera de la regla.
- Las uniones de zonas con espesores > 8 mm dependen del catálogo de chapa, aún no cotizado [NV].
- El cuaderno es de propuesta; los detalles son esquemáticos [PH] y no reemplazan la especificación de procedimiento de soldadura (WPS) del astillero.
