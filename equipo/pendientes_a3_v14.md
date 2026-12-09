# Pendientes para el Agente 3 — C0 v14 (redactado por A4; A4 NO edita archivos de A3)

**Hallazgo (A5):** `calculos/agente3/salida_c04/valores_finales_C0.md` dice LCG 8,184 m / asiento +9,6 cm; el cierre canónico V14C de A4 (seg. en x 16,0, A3-193) da **LCG 8,176 m / asiento +9,9 cm**.
**Causa verificada:** el .md es del 8-dic 22:15, anterior a la regeneración de `calculos/agente4/cierre_v14/salida/condiciones_v14.json` (9-dic 00:51); el .md coincide con la copia previa `cierre_v14/salida/seg17_v14a/` (seguridad en x 17,0: 8,1835 m / 9,60 cm). El script `c04_valores_finales.py` ya lee el JSON correcto, de modo que **volver a correrlo** corrige las tablas; además hay un texto fijo en la línea 109 del script.

## Qué corregir (valores canónicos = `condiciones_v14.json`, escenario V14C; Lw 19,50 m)
| Concepto | dice ahora | debe decir | fuente |
|---|---|---|---|
| LCG plena carga (C1) | 8,184 m (0,4197 Lw) | **8,176 m (0,4193 Lw)** | V14C C1 8,1756 |
| LCG salida (C2) | 8,173 m (0,4191 Lw) | **8,165 m (0,4187 Lw)** | V14C C2 8,1645 |
| LCG llegada (C5) | 8,650 m (0,4436 Lw) | **8,641 m (0,4431 Lw)** | V14C C5 8,6407 |
| LCG − LCB plena / salida | −0,25 m = −1,27 % Lw / −0,27 m = −1,36 % Lw | **−0,25 m = −1,31 % Lw / −0,27 m = −1,40 % Lw** | dif_pctLw −1,3066 / −1,4008 |
| LCG − LCB llegada | 0,15 m = 0,79 % Lw | **0,14 m = 0,74 % Lw** | +0,7394 |
| Asiento plena / salida | +9,6 / +10,3 cm por popa | **+9,9 / +10,6 cm** | 9,913 / 10,564 |
| Asiento llegada | 5,6 cm por proa | **5,3 cm por proa** | −5,299 |
| Tpp/Tpr plena carga | 1,022 / 0,926 m | **1,023 / 0,924 m** | 1,0234 / 0,9242 |
| T proa/popa salida | 0,917 / 1,019 m | **0,915 / 1,020 m** | Tpr 0,9148 / Tpp 1,0204 |
| Texto fijo, línea 109 de `c04_valores_finales.py` («Versión v14») | LCG 8,184 m, asiento +9,6 cm, GMc 2,88 m | **LCG 8,176 m, asiento +9,9 cm, GMc 2,89 m (2,886)** | C1 |

Sin cambio (ya coinciden): Δ 34,404 / 33,980 / 30,731 t, KG 1,768 / 1,782 / 1,814 m, T 0,974 m (0,9738), llegada T 0,940 m, GMc 2,886 / 2,875 / 2,506 m, C0 del informe (+9,9 / +10,6 / −5,3 cm ya correcto en `entregables/C0/informe/informe_C0.md` l. 326).
Verificar en la fila «KB / BMt / KMt» (4,490 m a T 0,98 m sin asiento) que el rótulo aclare que no es el KMt con asiento del cierre (4,654 m).

## Pasos para A3
1. Editar la línea 109 de `c04_valores_finales.py`; 2. correr `python3 -I calculos/agente3/c04_valores_finales.py`; 3. comprobar contra la tabla de arriba; 4. avisar a A5 para recopiar a `entregables/C0/modelo/arreglo/valores_finales_C0.md` (copia idéntica a la actual desactualizada, y revisar `LEEME`/informe C0 por «8,184»/«+9,6»).
Además (A4-189, C3): A3 debe ratificar los anillos T140×6+50×8 del túnel (+2,7 kg) y las alternativas ≤ 8 mm (`calculos/agente4/c3_salida/c3_valores_canonicos_v142.md`).
