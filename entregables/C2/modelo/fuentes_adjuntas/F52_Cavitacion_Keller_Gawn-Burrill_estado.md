# F52 - Keller y Gawn-Burrill: estado

Fecha: 2026-12-06. Complementa F46.
- **Keller** (Ae/Ao)min = K + (1,3 + 0,3·Z)·T / ((p0 − pv)·D²); p0 = p_atm + ρ·g·h (h = inmersión del eje); K = 0,20 monohélice. Fuente: docstring de https://raw.githubusercontent.com/aliozdenisik/kcs-resistance-propulsion/main/wageningen.py, que cita Holtrop-Mennen 1982 y Carlton 2007 §9.3 ec. 9.10 (**secundaria, texto del código; verificar contra libro**). K para bihélice: no verificado [NV] (no usar valor de memoria sin fuente).
- **Burrill** (τc, Carmichael, A_P/A_D): ver F46 (MIT 2.611 04cavitation: τc = T/(A_P·½ρV_R²); A_P/A_D = 1,067 − 0,229·P/D; Carmichael τc = C(0,0305σ − 0,0174) + 0,523σ − 0,3064, C ≤ 25 %).
- **Gawn-Burrill (coeficientes) y diagrama de Burrill digitalizado: NO obtenidos [NV]. Pedir a la alumna** (Carlton, "Marine Propellers and Propulsion", cap. 9, o apunte de cátedra).
