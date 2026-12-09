#!/usr/bin/env python3
"""Aplica el cierre C4 v3 (registro_cambios_v14.md sec. 7; A3-222...224, A4-208...215) a las fuentes .md de C0 y C0_version_alumna:
cifras de plena carga / salida / llegada (LCG, KG, asiento, GMt) tomadas de calculos/agente3/salida_c04/valores_finales_C0.md y de
calculos/agente4/c4_salida/valores_canonicos_C4.md, mastil nuevo, equipo de seguridad (cuna, cofre, balsa) y anexo de actualizacion.
Actua solo sobre el cuerpo (antes del Anexo D); los anexos historicos (v7-v14) no se tocan. Idempotente: marca la nota con 'C4 v3 aplicado'."""
import os, re, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ARCH = {'C0': os.path.join(RAIZ, 'entregables', 'C0', 'informe', 'informe_C0.md'),
        'ALUMNA': os.path.join(RAIZ, 'entregables', 'C0_version_alumna', 'informe', 'informe_C0_alumna.md')}
REEMPL = [  # (viejo, nuevo) en orden; solo texto exacto
 ('−5,3 cm (−0,15°) por proa en llegada', '6,7 cm (0,20°) por proa en llegada'),
 ('+9,9 cm (0,29°) / +10,6 cm (0,31°)', '+8,5 cm (0,25°) / +9,2 cm (0,27°)'),
 ('+9,9 cm (0,29°)', '+8,5 cm (0,25°)'), ('9,9 cm por popa (0,29°)', '8,5 cm por popa (0,25°)'),
 ('−5,3 cm por proa (0,15°)', '6,7 cm por proa (0,20°)'), ('-5,3 cm', '6,7 cm por proa'),
 ('9,9 cm por popa', '8,5 cm por popa'), ('10,6 cm por popa', '9,2 cm por popa'), ('+10,6 cm', '+9,2 cm'),
 ('9,9 cm', '8,5 cm'), ('10,6 cm', '9,2 cm'), ('5,3 cm por proa', '6,7 cm por proa'), ('+9,9', '+8,5'),
 ('8,176 m', '8,211 m'), ('8,176 (0,419)', '8,211 (0,421)'), ('0,419 Lw', '0,421 Lw'), ('8,164 (0,419)', '8,200 (0,421)'),
 ('8,164 m', '8,200 m'), ('8,641 m', '8,680 m'),
 ('−1,31 % Lw', '−1,13 % Lw'), ('−1,40 % Lw', '−1,22 % Lw'), ('−1,40 %', '−1,22 %'), ('−1,31 %', '−1,13 %'), ('+0,74 %', '+0,94 %'),
 ('1,768', '1,798'), ('1,782', '1,813'), ('1,814', '1,854'),
 ('2,71 / 2,69 / 2,60 m', '2,68 / 2,66 / 2,57 m'), ('2,89 / 2,88 / **2,51 m**', '2,83 / 2,82 / **2,45 m**'),
 ('2,71 / 2,89', '2,68 / 2,83'), ('2,71 m (2,89 m con asiento)', '2,68 m (2,83 m con asiento)'),
 ('2,71 m sin asiento (4,476 − 1,798)', '2,68 m sin asiento (4,476 − 1,798)'), ('4,654 − 1,798 = **2,89 m**', '4,631 − 1,798 = **2,83 m**'),
 ('4,654', '4,631'), ('2,89 m', '2,83 m'), ('2,71 m', '2,68 m'), ('2,51 m', '2,45 m'), ('2,48 m (C7)', '2,43 m (C7)'), ('2,48 m', '2,43 m'),
 ('C5 2,39 m', 'C5 2,34 m'), ('1,023 / 0,924 m', '1,017 / 0,931 m'), ('1,023 m y Tpr 0,924 m', '1,017 m y Tpr 0,931 m'), ('0,974 m', '0,975 m'),
 ('hasta 8,05 m (7,07 m sobre la flotación) [EST]', 'hasta z = 9,25 m (8,28 m sobre la flotación); tubo de Al Ø193,7 × 5 mm sin riostras, luz de tope a 6,70 m sobre la cubierta (C4.2, A3-222)'),
 ('mástil abatible (x = 8,30 m, Ø 0,30 m,', 'mástil abatible (x = 8,30 m, Ø 0,19 m (C4 v3),'),
 ('**equipos de seguridad 0,275 t a x 16,0 m** (A3-193; A4 proponía 17,0)', '**equipos de seguridad a x 16,0 m** (A3-193; con el cierre C4 v3 los equipos reales suman +981 kg netos, absorbidos por el margen)'),
]
EXCL = ('8,188', '1,761')   # lineas del cierre propio de A3: se dejan (historicas)
NOTA = """

# Anexo I. Actualización C4 v3: cierre de la seguridad del equipo sobre C0 v14

Este anexo registra la aplicación del cierre C4 v3 (`equipo/registro_cambios_v14.md` sección 7; A3-216…224 ratificadas con A4-208…215) al proyecto básico. Los valores de la entrega C4 están en `entregables/C4/` (informe, planos y modelo). **C4 v3 aplicado:** las cifras de plena carga, salida y llegada del cuerpo del informe se actualizaron a las de `valores_finales_C0.md` (A3) y `c4_k1k9_v3.txt` (A4); el Δ no cambia (34,404 t: el margen de 3,73 t absorbe +981 kg netos, 26 % del margen).

TABLA|Cambios del cierre C4 v3 respecto de la v14 (valores canónicos de A4, `valores_canonicos_C4.md`)
| Magnitud | v14 antes de C4 | C4 v3 | Fuente |
|---|---|---|---|
| Peso neto del equipo de seguridad | 0,275 t de seguridad + 0,4 t de fondeo [EST] | **+981 kg netos** (fondeo/amarre +264, salvamento −7, incendio +693, mástil/luces +30) | C4-30 |
| LCG plena carga / salida / llegada | 8,176 / 8,164 / 8,641 m | **8,211 / 8,200 / 8,680 m** | C4-32; A3 `valores_finales_C0.md` |
| KG plena carga / salida / llegada | 1,768 / 1,782 / 1,814 m | **1,798 / 1,813 / 1,854 m** | idem |
| Asiento plena / salida / llegada | +9,9 / +10,6 por popa / −5,3 cm por proa | **+8,5 / +9,2 cm por popa / 6,7 cm por proa** | idem |
| GMt con asiento (plena / salida / llegada) | 2,89 / 2,88 / 2,51 m | **2,83 / 2,82 / 2,45 m**; mínimo operativo C7 2,43 m | C4-33 |
| Equipo de fondeo | 1 ancla de 60 kg y 40 m de cadena [EST] (no cumplía ABS 3-5-1) | **1 ancla HHP 90 kg + 96,25 m de cadena Ø12,5 mm**, Maxwell HWC3500 (condicionado a Prefectura) | C4-01…03 |
| Balsa | cuna en crujía | **cuna elevada 0,25 m a babor con rampa de 15° y portillos**; puesto de reunión de 3,90 m² en crujía | C4-17/18, A3-217 |
| CO_{2} fijo | botellas en E2 | **cofre de cubierta en popa a babor** (x 4,30–5,10 m, fuera de E2); 2 cilindros de 45 kg | C4-11/12 |
| Mástil | tope 8,05 m (no cumplía COLREG) | **tubo Ø193,7 × 5 mm, tope z 9,25 m**, L1 a 6,70 m sobre la cubierta | C4-08, C4-40 |
| Escalas de embarco | 2 m | **2 × 3,0 m** | C4-19 |
| K1–K9 (18 condiciones) | cumplen | **cumplen**; K7 +0,193 (C7) | C4-35 |
| Autonomía a 21 kn [REF / orden de magnitud] | 367 / 306 MN | 367 / **306 MN** (+1,9 % sobre 360 MN) | C4-37 |

NOTA|Las tablas de los anexos históricos (D a H) conservan los valores de las versiones previas, rotulados como tales. Las cifras de C1 (cuadernillo de estabilidad) se calcularon con los pesos de la v14 antes de C4; las de C4 v3 son las de `c4_k1k9_v3.csv`.
"""
def patch(path, pref):
    t = open(path, encoding='utf-8').read()
    if 'C4 v3 aplicado' in t: print(pref, 'ya aplicado'); return
    L = t.split('\n')
    cut = next(i for i, l in enumerate(L) if l.startswith('# Anexo D'))
    for i in range(cut):
        l = L[i]
        if any(x in l for x in EXCL) or l.startswith(('VISTA|', 'FIG|')): continue
        for a, b in REEMPL: l = l.replace(a, b)
        L[i] = l
    out = '\n'.join(L).rstrip('\n') + NOTA
    open(path, 'w', encoding='utf-8').write(out); print(pref, 'ok', cut)
for k, p in ARCH.items(): patch(p, k)
