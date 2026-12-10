#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica el cierre C4 v3.1 (ronda 4: Ord. PNA 7/94 y 3/18; registro_cambios_v14.md sec. 8; A3-225...231, A4-216...223) a las fuentes .md de
C0 y C0_version_alumna, encima de lo aplicado por refresca_c0_c4v3.py (v3). Cifras de plena carga / salida / llegada de
calculos/agente3/salida_c04/valores_finales_C0.md (A3) y calculos/agente4/c4_salida/valores_canonicos_C4.md v3.1 (A4). Cambia el cuerpo
(antes del Anexo D) y reemplaza el Anexo I por la version v3.1. Idempotente: marca 'C4 v3.1 aplicado'."""
import os, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ARCH = {'C0': os.path.join(RAIZ, 'entregables', 'C0', 'informe', 'informe_C0.md'),
        'ALUMNA': os.path.join(RAIZ, 'entregables', 'C0_version_alumna', 'informe', 'informe_C0_alumna.md')}
REEMPL = [  # (viejo v3, nuevo v3.1); orden importa (de lo especifico a lo general)
 ('34,40 × (−0,255) / 0,882 = **−8,5 cm**', '34,40 × (−0,205) / 0,882 = **−8,0 cm**'),
 ('la corrida completa de A4 con el MTC de la flotación trimada coincide: 8,5 cm; calados Tpp 1,017 m y Tpr 0,931 m', 'la corrida completa de A4 con el MTC de la flotación trimada coincide: 7,9–8,0 cm; calados Tpp 1,014 m y Tpr 0,934 m'),
 ('LCG − LCB = −1,13 % Lw = −0,26 m da un asiento de ≈ 10 cm', 'LCG − LCB = −1,05 % Lw = −0,20 m da un asiento de ≈ 8 cm'),
 ('(−1,13 / −1,22 / +0,94 %)', '(−1,05 / −1,14 / +1,03 %)'),
 ('es −1,13 / −1,22 % Lw', 'es −1,05 / −1,14 % Lw'),
 ('asiento 0,25° / 0,27° ≤ 0,5°', 'asiento 0,24° / 0,25° ≤ 0,5°'),
 ('0,25° por popa (plena), 0,27° por popa (salida) y 0,20° por proa (llegada)', '0,24° por popa (plena), 0,25° por popa (salida) y 0,21° por proa (llegada); C4 v3.1'),
 ('con el cierre C4 v3 los equipos reales suman +981 kg netos', 'con el cierre C4 v3.1 los equipos reales suman +1 042 kg netos'),
 ('+8,5 cm (0,25°) / +9,2 cm (0,27°)', '+8,0 cm (0,24°) / +8,6 cm (0,25°)'),
 ('6,7 cm (0,20°) por proa en llegada', '7,3 cm (0,21°) por proa en llegada'),
 ('+8,5 cm (0,25°)', '+8,0 cm (0,24°)'), ('8,5 cm por popa (0,25°)', '8,0 cm por popa (0,24°)'),
 ('6,7 cm por proa (0,20°)', '7,3 cm por proa (0,21°)'),
 ('8,5 cm por popa', '8,0 cm por popa'), ('9,2 cm por popa', '8,6 cm por popa'), ('6,7 cm por proa', '7,3 cm por proa'),
 ('con asiento 8,5 cm)', 'con asiento 8,0 cm)'),
 ('8,200 (0,421)', '8,215 (0,421)'), ('8,211 (0,421)', '8,226 (0,422)'), ('8,641 (0,443)', '8,697 (0,446)'),
 ('0,421 Lw', '0,422 Lw'), ('8,211 m', '8,226 m'), ('8,200 m', '8,215 m'), ('8,680 m', '8,697 m'),
 ('−1,13 % Lw', '−1,05 % Lw'), ('−1,22 % Lw', '−1,14 % Lw'), ('−1,22 %', '−1,14 %'), ('−1,13 %', '−1,05 %'), ('+0,94 % Lw', '+1,03 % Lw'), ('+0,94 %', '+1,03 %'),
 ('1,017 / 0,931 m', '1,014 / 0,934 m'), ('1,017 m y Tpr 0,931 m', '1,014 m y Tpr 0,934 m'), ('1,023 / Tpr 0,924 m', '1,014 / Tpr 0,934 m'),
 ('| 0,974 | 8,431 |', '| 0,976 | 8,431 |'), ('| 0,940 | 8,497 |', '| 0,942 | 8,497 |'),
 ('0,975 m', '0,976 m'),
 ('GM_{t} = KM_{t} − KG = 4,631 − 1,798 = **2,83 m** (plena carga; con asiento);   2,68 m sin asiento (4,476 − 1,798);   2,45 m (llegada, con asiento: 4,326 − 1,854)',
  'GM_{t} = KM_{t} − KG = 4,622 − 1,798 = **2,82 m** (plena carga; con asiento);   2,69 m sin asiento (4,488 − 1,798);   2,44 m (llegada, con asiento: 4,295 − 1,854)'),
 ('| 4,476 / 4,631 | 2,68 / 2,83 |', '| 4,488 / 4,622 | 2,69 / 2,82 |'),
 ('| 4,466 / 4,657 | 2,69 / 2,88 |', '| 4,473 / 4,623 | 2,66 / 2,81 |'),
 ('| 4,415 / 4,326 | 2,60 / 2,51 |', '| 4,424 / 4,295 | 2,57 / 2,44 |'),
 ('2,68 / 2,66 / 2,57 m', '2,69 / 2,66 / 2,57 m'), ('2,83 / 2,82 / **2,45 m**', '2,82 / 2,81 / **2,44 m**'),
 ('2,68 / 2,83', '2,69 / 2,82'), ('2,68 (2,83)', '2,69 (2,82)'), ('2,68 m (2,83 m con asiento)', '2,69 m (2,82 m con asiento)'),
 ('4,476 m (4,631 m con asiento)', '4,488 m (4,622 m con asiento)'), ('4,476 m sin asiento y 4,631 m con asiento', '4,488 m sin asiento y 4,622 m con asiento'),
 ('KMt 4,476 m − KG 1,798 m', 'KMt 4,488 m − KG 1,798 m'), ('GMt = 2,68 m', 'GMt = 2,69 m'), ('2,68 m sin asiento (2,83 m con asiento)', '2,69 m sin asiento (2,82 m con asiento)'),
 ('4,476 (4,631)', '4,488 (4,622)'), ('2,48–2,83 m', '2,48–2,82 m'), ('2,45 m (llegada, con asiento)', '2,44 m (llegada, con asiento)'), ('2,43 m (C7) / 2,45 m (llegada, con asiento)', '2,43 m (C7) / 2,44 m (llegada, con asiento)'),
 ('C5 2,34 m', 'C5 2,33 m'),
]
ANEXO = """# Anexo I. Actualización C4 v3.1: cierre de la seguridad del equipo sobre C0 v14

Este anexo registra la aplicación del cierre C4 v3.1 (`equipo/registro_cambios_v14.md` secciones 7 y 8; A3-216…231 ratificadas con A4-208…223) al proyecto básico. La **ronda 4** incorporó los textos locales de las Ordenanzas PNA 7/94 (fondeo, amarre y remolque) y 3/18 (salvamento) y cambió el equipo de fondeo, remolque, escalas, EPIRB y lanzamiento de la balsa. Los valores de la entrega C4 están en `entregables/C4/` (informe, planos y modelo). **C4 v3.1 aplicado:** las cifras de plena carga, salida y llegada del cuerpo del informe se actualizaron a las de `valores_finales_C0.md` (A3) y `c4_k1k9_v3.txt` (A4); el Δ no cambia (34,404 t): el margen de 3,73 t absorbe **+1 042 kg netos (28 %)**, y quedan 2,69 t = **10,8 %** de la rosca sin margen (criterio interno 15 %: decide la alumna).

TABLA|Cambios del cierre C4 v3.1 respecto de la v14 (valores canónicos de A4, `valores_canonicos_C4.md` v3.1)
| Magnitud | v14 antes de C4 | C4 v3.1 | Fuente |
|---|---|---|---|
| Peso neto del equipo de seguridad | 0,275 t de seguridad + 0,4 t de fondeo [EST] | **+1 042 kg netos** (fondeo/amarre +325, salvamento −6, incendio +693, mástil/luces +30); v3: +981 kg | C4-30; A4-219 |
| LCG plena carga / salida / llegada | 8,176 / 8,164 / 8,641 m | **8,226 / 8,215 / 8,697 m** | A3 `valores_finales_C0.md` |
| KG plena carga / salida / llegada | 1,768 / 1,782 / 1,814 m | **1,798 / 1,813 / 1,854 m** | idem |
| Asiento plena / salida / llegada | +9,9 / +10,6 por popa / −5,3 cm por proa | **+8,0 / +8,6 cm por popa / 7,3 cm por proa** (A4, motor de C1: 7,9 cm en plena carga) | idem; C4-32 |
| GMt con asiento (plena / salida / llegada) | 2,89 / 2,88 / 2,51 m | **2,82 / 2,81 / 2,44 m**; GMc de C1 2,824 m; mínimo operativo C7 2,43 m; E3-C5 2,368 m | C4-33 |
| Ancla, cadena y molinete | 1 ancla de 60 kg y 40 m de cadena [EST] (no cumplía ABS 3-5-1) | **1 ancla HHP 90 kg + 96,25 m de cadena Ø12,5 mm grado 2** (3,7 kg/m, rotura 92 kN; Ord. 7/94 2.2.3), Maxwell HWC3500 con **certificado o ≥ 2 kW** (7/94 3.1.4); condicionado a Prefectura (una sola línea de fondeo) | C4-01…03, 52 |
| Remolque y amarre | 65 kN, 70 m; 4 × 40 m | **poliamida Ø24 mm, B.S. ≥ 104 kN, 72 m** (k = 1,6, 7/94 4.1.2 a); **4 estachas Ø20 mm de 72 m**; bitón de popa Ø219,1 × 10 (125 kN); bitas de proa 65,4 kN por ramal | C4-05, 06, 53 |
| Balsa | cuna en crujía | **cuna elevada 0,25 m a babor con rampa de 15° y portillo/tobogán a ambas bandas** (3/18 8.6.8); puesto de reunión de 3,90 m² en crujía. **Propuesta, a confirmar por la alumna** (decisión de la coordinación de la sesión, no de la alumna; alternativa: 2.ª balsa, +126 kg) | C4-17/18, A3-226 |
| EPIRB | en el techo de la cabina | **gabinete en la cara externa del mamparo lateral de estribor de la timonera** (x 8,8–9,0 m, z 4,45–4,85 m; 3/18 1.3.2) | C4-21 |
| Escalas de embarco | 2 m | **2 × 3,2 m** (11 peldaños; 3/18 8.4.5 con calado mínimo) | C4-19, A4-222 |
| Caja de cadenas | sin tratar | BH5 y tapa de ESC_CAD estancos; drenaje por gravedad con retención (7/94 3.6); chicote con desenganche fuera de la caja | A3-228 |
| CO_{2} fijo | botellas en E2 | **cofre de cubierta en popa a babor** (x 4,30–5,10 m, fuera de E2); 2 cilindros de 45 kg | C4-11/12 |
| Aislación A-60 / A-30 | – | **75,5 m²** (45,6 + 29,9) y 385 kg [EST] | C4-10; A4-223 |
| Mástil y luces | tope 8,05 m (no cumplía COLREG) | **tubo Ø193,7 × 5 mm, tope z 9,25 m**; **L6 z 3,75 y L7 z 5,75 m** (el cofre no condiciona: A3-229) | C4-08, C4-41 |
| K1–K9 (18 condiciones) | cumplen | **cumplen**; K7 +0,193 (C7) | C4-35 |
| Autonomía a 21 kn [REF / orden de magnitud] | 367 / 306 MN | 367 / **306 MN** (+1,9 % sobre 360 MN; si el margen no absorbiera, 356 MN y reserva 18,6 %) | C4-37 |

TABLA|Fondeo y amarre: Ord. 7/94 (texto local) vs ABS HSC 3-5-1 vs equipo adoptado (resumen; detalle en `informe_C4`, sección 7)
| Componente | Ord. 7/94 (NE_{2} 1 447) | ABS HSC 3-5-1 (EN 50,6) | Adoptado |
|---|---|---|---|
| Ancla | 1 APA ≥ 84,5 kg (2.3.1 b); una línea a criterio de Prefectura | 1 HHP 90 kg (UA3: 2 × 120 kg) | **1 HHP 90 kg** (cumple ambas) |
| Cadena | 92,8 m, Ø12,5 mm, grado 2 con APA (2.2.3) | 96,25 m, Ø12,5 mm grado 1 | **96,25 m Ø12,5 mm grado 2**, 356 kg |
| Remolque | 65,0 kN; poliamida 104,0 kN; 71,2 m | Tabla 2 no aplica | **Ø24 mm, ≥ 104 kN, 72 m** |
| Estachas | ≥ 2; 24,4 kN (poliamida 39,0 kN); 71,2 m | +1 por A/EN 0,95 | **4 × Ø20 mm, 72 m** |
| Molinete | 6,52 kN × 30 min a 9 m/min (977 W); freno 41,4 kN | certificado del fabricante | HWC3500 de 1,2 kW: **abierto** (certificar o ≥ 2 kW) |

- **Certificados requeridos (Ord. 7/94 Parte A 4, 1.1.5, 1.3, 2.3, 3.1.6; Ord. 3/18 7.1):** del fabricante para ancla, cadena, molinete y cabos; de Sociedad Clasificadora (o ensayos de fondeadero) para el ancla APA; ensayos de la cadena por largo de 27,5 m; marcado de SWL y plano de remolque y amarre; aprobación tipo SOLAS de los dispositivos de salvamento. Ninguno está en el repositorio (`informe_C4`, tabla 7.2).
- **Inventario para el Certificado de Seguridad de la Navegación (3/18 9.1):** 1 balsa de 12 personas, 17 chalecos, 4 aros, pirotecnia 6/6/2, 1 EPIRB, 2 SART, 2 VHF portátiles, dispositivo de recuperación, 2 escalas de 3,2 m; 7 extintores y CO_{2} fijo de 2 × 45 kg; 2 motobombas y 3 bocas; ancla, cadena, remolque y 4 estachas; 10 luces y 3 marcas (`informe_C4`, tabla 7.4).
- **Pendientes de la ronda 4:** certificado de ancla y cadena; molinete (≥ 2 kW o certificado); poliamida Ø24 con B.S. ≥ 104 kN [NV]; consultas a Prefectura (línea única, k = 1,6, vigencia de la Ord. 2/87, escala 8.4.5); margen remanente 10,8 % < 15 % (`informe_C4`, sección 8).

NOTA|Las tablas de los anexos históricos (D a H) conservan los valores de las versiones previas, rotulados como tales. Las cifras de C1 (cuadernillo de estabilidad) se calcularon con los pesos de la v14 antes de C4; las de C4 v3.1 son las de `c4_k1k9_v3.csv`. KMt con asiento = KG + GMt de `valores_finales_C0.md`.
"""
def patch(path, pref):
    t = open(path, encoding='utf-8').read()
    if 'C4 v3.1 aplicado' in t: print(pref, 'ya aplicado'); return
    L = t.split('\n')
    cut = next(i for i, l in enumerate(L) if l.startswith('# Anexo D'))
    anx = next(i for i, l in enumerate(L) if l.startswith('# Anexo I.'))
    cnt = {a: 0 for a, b in REEMPL}
    for i in range(cut):
        l = L[i]
        if l.startswith(('VISTA|', 'FIG|')): continue
        for a, b in REEMPL:
            if a in l: cnt[a] += l.count(a); l = l.replace(a, b)
        L[i] = l
    nulos = [a for a, n in cnt.items() if n == 0]
    out = '\n'.join(L[:anx]).rstrip('\n') + '\n\n' + ANEXO
    open(path, 'w', encoding='utf-8').write(out); print(pref, 'ok; sin coincidencias:', nulos)
for k, p in ARCH.items(): patch(p, k)
