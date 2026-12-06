# F51 - Serie B de Wageningen: coeficientes KT (39) y KQ (47) transcriptos y verificados

Fecha de consulta: 2026-12-06. Complementa F45 (forma y rango). Datos: `F51_Wageningen_B_coeficientes_KT_KQ.csv` (columnas coef, n, C, s_J, t_PD, u_AeAo, v_Z, fuente; 39 filas KT + 47 KQ).

## Fuentes (descarga por curl a raw.githubusercontent.com; el host SÍ responde, GitHub web no)
1. https://raw.githubusercontent.com/aliozdenisik/kcs-resistance-propulsion/main/wageningen.py - tabla (C,s,t,u,v), 39 y 47 filas, atribuida a Oosterveld y van Oossanen (1975) / Carlton (2007) Tabla 6.6. **Es la fuente del CSV.**
2. https://raw.githubusercontent.com/GijsB/propy/master/src/propy/wageningen_b.py - mismos polinomios reordenados por potencias de J (Bernitsas, Ray y Kinley 1981, U. Michigan). Usada solo de contraste: conjuntos (s,t,u,v) idénticos; diferencia máx. KT 0; KQ 2,3E-07 (redondeo de un coeficiente).
- Primeras filas coinciden con las leídas en la Tabla A1 del DTIC (F45): KT 8,80496E-03 y -2,04554E-01; KQ 3,79368E-03 y 8,86523E-03.
- No se ejecutó código descargado: las tablas se extrajeron como texto con script propio.

## Verificación (cálculo propio con el CSV)
| Caso | Resultado | Referencia |
|---|---|---|
| B4-55, P/D 1,0, J 0,5 | KT 0,265; 10KQ 0,418; η0 0,505 | **El "KT≈0,2" del pedido no se reproduce: da 0,265.** Curva publicada (Troost) [NV: no se tiene el valor leído; coherente con el orden de 0,27] |
| B4-55, P/D 1,0, J 0,7 / 0,8 | η0 0,652 / 0,697 | - |
| B5-75, P/D 1,0, KT/J² = 0,544 | J 0,638; η0 0,607 | MIT 2.611 (F45): J 0,64, η0 ≈ 0,61 **OK** |
| B5-75, P/D 1,0, KT/J⁴ = 0,544 | J 0,745; η0 0,668 | MIT: J 0,74, η0 ≈ 0,67 **OK** |
Dos puntos independientes de MIT coinciden a 3 cifras: transcripción considerada válida. Re = 2×10⁶ (sin corrección de Reynolds). Rango: Z 2-7; Ae/Ao 0,30-1,05; P/D 0,5-1,4 (F45). R² no informado [NV]; el uso queda como cálculo de referencia sobre una serie de ensayos de modelo, no como regresión de proyecto.

## Uso
C2.4/C2.8 (A4). Sin cavitación fuerte (ver F52 para criterios). Fórmula: K = Σ C·J^s·(P/D)^t·(Ae/Ao)^u·Z^v.
