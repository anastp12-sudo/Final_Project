# F54 - Eje (IACS UR M68) y área de timón

Fecha: 2026-12-06.
## Eje
Fuente: IACS UR M68 Rev.2, https://www.turkloydu.org/pdf-files/iacs-karar-ve-csr-degisimleri/iacs-es-gereklilikleri/UR_M68_Rev2_TR_EN.pdf (texto con fórmula ilegible; **reconstrucción vía WebFetch, verificar con el original**).
d [mm] = F·k·[(P/n0)·560/(σB+160)]^(1/3)·[1/(1−(di/do)⁴)]^(1/4); P kW, n0 rpm, σB N/mm². Término de agujero = 1 si di ≤ 0,40·do.
F = 95 (intermedios con acople hidráulico, turbina, eléctrico); **100 resto diésel y todos los ejes portahélice**. k (M68.6; mapeo de columnas incierto): 1,0 intermedio con brida integral; 1,10 calado/chavetero/ranura; 1,15 hélice con chaveta y tramo entre cojinete de popa y sello; 1,20 agujero radial; 1,22 en cojinete de rodillos; 1,26 hélice con brida o cono sin chaveta. σB: ≥400 (500 si vibraciones cerca del límite); tope 600 para eje portahélice, 760 acero C/C-Mn, 800 aleado. Tramo cojinete de popa-sello: no menor que 2,5·d.
**Consecuencia para A3-151:** el 78→80 mm de A3 equivale a k = 1,0 (eje intermedio). Para el tramo de hélice k 1,15-1,26 ⇒ ≈ 90-98 mm (cálculo mío, escalado lineal de 78 mm; confirmar k). Reglas de apoyos/arbotante: UR M68 no da separación de cojinetes; ABS HSC Part 3 Cap. 2 Sec. 7 (arbotantes) y Apéndice 3, Lloyd's e ISO 22090: **no obtenidos [NV]** (el PDF de ABS HSC 2012 está en https://ww2.eagle.org/content/dam/eagle/rules-and-guides/archives/special_service/61_hsc_2012/hsc_part_3_e-july12.pdf; texto truncado, Sec. 7 pág. 122 sin leer; se puede releer con offset 100000).
## Timón
- Wärtsilä Encyclopedia (https://wartsila.com/encyclopedia/term/rudder-blade-area): ≈ 1,5 % de L×T (área lateral sumergida), "no hay reglamento", método empírico, mayor para buques anchos. **Orden de magnitud**, no valor adoptable (CLAUDE.md). La relación DNV A = (L·T/100)(1+25(B/L)²) no se pudo verificar [NV].
