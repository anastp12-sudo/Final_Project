# F46 - Criterios de cavitación (Burrill / Carmichael, Keller) y recomendaciones

Fecha de consulta: 2026-12-06. WebFetch (resumen de la página; sin PDF descargado). **No se obtuvieron**: el diagrama de Burrill (τc vs σ0,7R), la fórmula de Keller con sus constantes, ni Gawn-Burrill. Se registran solo las expresiones leídas en los apuntes.

## Fuentes leídas
1. MIT OCW 2.611, *Cavitation* (apunte): https://ocw.mit.edu/courses/2-611-marine-power-and-propulsion-fall-2006/b5483b7eff2776524737db0929227a26_04cavitation.pdf (texto con OCR defectuoso; fórmulas reconstruidas, [NV] hasta cotejar con el original). Cita a PNA (Principles of Naval Architecture) fig. 45, p. 182.
2. ITU (Takinaci), *Advanced Propulsion Systems, Week 07*: https://web.itu.edu.tr/takinaci/dersler/advpropsys/week_07/Week_07.pdf (menciona verificación tipo Keller; fórmula ilegible).

## Datos (con unidades)
| Dato | Valor | Fuente |
|---|---|---|
| Número de cavitación al 0,7R | σ0,7 = (p0 + ρ g h - p_v) / [½ ρ (V_A² + (0,7 π n D)²)] | MIT 04cavitation |
| Coef. de carga de empuje (Burrill) | τc = T / (A_P · ½ ρ V_R²), V_R² = V_A² + (0,7πnD)² | MIT |
| Correlación de Carmichael | τc = C·(0,0305 σ0,2 - 0,0174) + 0,523 σ0,2 - 0,3064 ; C = % de cavitación (válida C ≤ 25 %; a 30 % sobreestima frente a PNA fig. 45) | MIT (no es la curva de Burrill original; es un ajuste del apunte, R² y n [NV]) |
| Área proyectada / de disco | A_P/A_D = 1,067 - 0,229 (P/D) (palas elípticas, P/D 0,6-2,0, cubo 0,2 D); A_E ≈ A_P/(1,067 - 0,229 P/D) | MIT |
| Presión de inmersión (Barnaby) | 76,7 kN/m² (10,8 psi) por 11 in de inmersión de punta; PNA (1967) 11,25 psi | MIT |
| Ejemplo | Para P/D 0,8, σ0,7 = 0,179: A_E mín. ≈ 23,0 m² (C = 5 %) y 11,6 m² (C = 25 %) en un caso de hélice grande | MIT |
| Keller (verificación) | Ejemplo de embarcación rápida: Z = 5, T = 22,90 kN, D = 1,0 m, inmersión 1,0 m -> EAR_mín = 0,591; EAR elegido 0,75 resulta excesivo | ITU Week_07 [fórmula NV] |
| Hélice de lancha rápida con baja carga | Z = 5, EAR 0,75, 440 kW, 720 rpm, V_A = 14,42 m/s: P/D 1,4 óptimo, D ≈ 1 m, η_o ≈ 0,75 (alta η por baja carga; no extrapolar los diagramas) | ITU Week_07 |

## Pendiente (no encontrado)
- Fórmula de Keller (A_E/A_o en función de T, D, p0-p_v, Z): NO obtenida en forma verificable [NV]; no se transcribe de memoria.
- Diagrama de Burrill (σ0,7R vs τc para 5 %, 10 %, 15 %, 20 % de cavitación) y Gawn-Burrill: no hallados en línea abierta. Fuentes que los contienen: *Principles of Naval Architecture* (SNAME), cap. VI (Lewis, ed. 1988); Carlton, *Marine Propellers and Propulsion* [NV, no consultados].
- Recomendaciones de Ae/Ao y velocidad de punta para lanchas rápidas: pedirlas al fabricante de hélices (Michigan Wheel, etc.) [NV].

## Para qué tarea
C2.4 (relación de áreas contra cavitación). El Agente 4 debe cotejar la fórmula de Keller con su texto de cátedra antes de adoptarla.
