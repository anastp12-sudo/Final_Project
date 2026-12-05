# F07 | NTUA-2: Resistance and Seakeeping Characteristics of a Systematic Series in the Pre-planing Condition (Part I), 2002

**Referencia:** Grigoropoulos, G.J. y Loukakis, T.A. (2002). *Resistance and Seakeeping Characteristics of a Systematic Series in the Pre-planing Condition (Part I)*. SNAME Transactions, Vol. 110, 2002 (cita según F08). URL: https://www.researchgate.net/publication/308141648. Copia: `contexto/material_ana/NTUA/NTUA_2_Seakeeping.pdf` (texto `contexto/texto/NTUA_2_Seakeeping.txt`).
**Consultada:** 2026-12-05.
**Aviso:** pese al nombre del archivo ("Seakeeping"), el paper **solo presenta resistencia** (Parte I). No contiene RAOs ni aceleraciones; el seakeeping está en F08. Solo cita resultados cualitativos (ensayos de laboratorio y viajes en escala real).

## Rango de validez
Igual que F06 pero con la serie completa: cinco L/B (4,00–7,00) x seis CDL (1,00; 1,61; 2,23; 3,00; 3,62; 4,23), cada combinación con modelo chico (2,29–2,92 m) y/o grande (3,82–4,86 m), Fn 0,17–1,15 (según CDL), ensayos de alta velocidad del padre en Haslar hasta Fn 1,8. Tanque Atenas 91 x 4,6 x 3,0 m; modelos libres en alteo y trim, sin estimuladores de turbulencia; fuerza de descarga por empuje con eje inclinado 6,5°. Buques objetivo: LWL 40–150 m, 25–45 kn. Un yate de 20 m a 25 kn (Fn 0,90) se menciona como límite inferior de utilidad.
- Parámetros de la serie en el rango: Fn 0,5–0,9 (pre-planeo). Quillotes: no mejoran el doble pantoque; cuñas de popa: efecto pequeño (±). Trim por proa (0,8°) reduce resistencia; trim por popa (0,5°) la aumenta (ensayos a CDL 3,00 y L/B todos).
- **Fuera de rango para nuestra lancha:** LOA/B 3,5 < 4,00; CDL 4,63 > 4,23. Los autores anuncian extender a L/B 3,25 y 2,5 (ver F08), sin datos publicados.

## Forma padre
L/B = 5,50, dos pantoques hasta 70 % de Lwl desde el espejo, proa muy fina y acampanada, espejo ancho, deadrise 10° (popa) a ~70° (proa). Lines plan: Fig. 3 del PDF; deadrise vs x/L: Fig. 4. Ángulo de entrada muy pequeño.

## Ecuaciones/coeficientes
**No hay regresión.** Método: Froude con ITTC-1957: RT = ½ρ·S·V²·(CF + CR) con CF = 0,075/(log10 Rn - 2)^2 y CR de las tablas (valores crudos). Definiciones: CDL = ∇/(0,1·Lwl)^3 (≈ M = L/∇^(1/3), M = 1,0083·CDL^(-1/3) según F08); Fn = V/sqrt(g·Lwl). Se compara con Savitsky (1964/76) en Fig. 26 (no transcripto).

## Datos numéricos relevantes (Apéndice I, pág. 32; transcripción y control contra PDF-texto)
Más cercano a nuestra lancha: **L/B = 4,00, CDL = 4,23 (modelo chico)**, CR·10^3 / trim dinámico [°] / subida CG/Lwl [%]:
| Fn | CR·10^3 | trim (°) | alteo CG/Lwl (%) |
|---|---|---|---|
| 0,603 | 7,251 | 2,222 | -0,283 |
| 0,657 | 6,374 | 2,325 | -0,118 |
| 0,713 | 5,515 | 2,345 | -0,005 |
| 0,767 | 4,807 | 2,277 | 0,106 |
| 0,821 | 4,267 | 2,211 | 0,213 |
| 0,877 | 3,803 | 2,179 | 0,336 |
Pico de CR (giba) en Fn ~0,44 (CR·10^3 = 10,40). Tabla completa de las demás combinaciones: `contexto/texto/NTUA_2_Seakeeping.txt` líneas 1814–2200 (Tablas 1–5).
Parámetros del modelo L/B 4,00 CDL 4,23 (Tabla 1 de F08, verificada en el PDF): Lwl 2,123 m; S 0,903 m2; BWL 0,494 m; Δ 40,462 kg; T 0,096 m -> CB = 0,40, B/T = 5,15, S/∇^(2/3) = 7,66; LCG = -14,4 % Lwl (a popa del medio).

### Cálculo indicativo (mío; **estimado, extrapolado, no es una predicción de diseño**)
Con Lw 19,5 m, ∇ 34,34 m3 (35,2 t, agua salada), 21 kn (V = 10,80 m/s, Fn 0,78): CR ≈ 4,67·10^-3 (interp. entre Fn 0,767 y 0,821); S ≈ 7,66·∇^(2/3) = 81 m2; Rn = 1,77·10^8, CF(ITTC-57) = 1,92·10^-3 -> R ≈ 32 kN (R/Δ ≈ 0,092), EHP ≈ 344 kW. Sin apéndices (+10–15 %), sin sobremargen de rugosidad (CA ≈ 0,4·10^-3, +6 %) ni resistencia aire. Con ηD 0,55–0,60 y +15–20 %: potencia al eje ≈ 650–750 kW a 21 kn (contraste con 930 kW del consumo adoptado y ~590 kW que implica el BWB, ver F10). La forma NTUA es de doble pantoque alabeado y bien más fina de proa; el pantoque simple de la lancha puede dar resistencia mayor.

## Aplicabilidad / tarea
C0.2.2/C0.2.4: control de orden de magnitud de R (no método base). C0.2.9 potencia. Citar siempre como "extrapolado fuera del rango de la serie".
