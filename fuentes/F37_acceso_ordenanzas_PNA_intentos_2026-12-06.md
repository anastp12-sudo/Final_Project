# F37 - Intento de acceso a ordenanzas PNA (registro de errores)
Consulta: 2026-12-06 (Agente 2). Pedido de la alumna Ana. Carpeta de PDF: no se creó (no se pudo descargar ninguno).

## Método y limitación técnica
- `curl`/Bash: TODO host externo da `curl: (56) CONNECT tunnel failed, response 403` / `403 Forbidden (agent proxy: no rule or network setting allows this host)` (probados: www.argentina.gob.ar, servicios.infoleg.gob.ar, www.boletinoficial.gob.ar, web.archive.org, capitanesdepesca.org.ar, pescare.com.ar, google.com). Política del proxy; no se eludió. => no hay PDF descargado ni `pdftotext` posible.
- Único canal: WebFetch (resume con un modelo chico; NO devuelve texto literal, se niega a reproducir "verbatim"). Todo lo extraído es **V-extracto (parafraseo de la herramienta)**; cifras a confirmar contra el PDF oficial.
- WebFetch solo abre URL que aparecieron en resultados de búsqueda; las URL "adivinadas" de argentina.gob.ar fallan con `robots_disallowed` (1-2016-2.pdf, 1-2003-5.pdf, 1-2016-1.pdf, 2-2015-3.pdf).

## Resultado por documento
| Objetivo | Resultado | Error exacto / fuente |
|---|---|---|
| Ord. 2/16 (Ag. 1 y Anexo 1, prueba de inclinación) | **NO obtenido** | boletinoficial `/detalleAviso/primera/142660/20160328` solo trae la Disp. 5/2016 (5 artículos, sin agregados; art. 3 cita punto 1.5 del Ag. 1 = prueba de estabilidad en servicio para buques extranjeros); `/pdf/aviso/primera/142660/20160328` -> `client_error`; ecofield `.../TOMO1/or1-2016-2.pdf` -> devuelve portada del sitio (no existe); argentina.gob.ar `1-2016-2.pdf` -> `robots_disallowed`; infoleg `verNorma.do?id=259767` (Ord. 1-16) -> `SERVER_ERROR` |
| Ord. 5/03 (Ap. I, 2.3, 2.4.2, 5.3, fórmula L<24 m) | **Parcial** (ya en F32) | ecofield `.../TOMO1/1-2003-5.pdf` abre; la fórmula L<24 m, 2.4.2 y valores quedan ilegibles en el extracto. 5.3: L = 96 % de la eslora en flotación al 85 % del puntal. 5.14: "Buque de Pasajeros" = más de 12 pasajeros |
| OM 29/71 | **Parcial** (ya en F33) | ecofield `.../TOMO2/2-1971-29.pdf` abre; resumen art. 8 (marcas de calado, >= 50 GT, calado desde cara inferior de quilla, decímetros). Texto literal completo: no |
| Ord. 1/16 (texto) | Parcial (ya F29) | ecofield `.../TOMO1/or1-2016-1.pdf` (120 129 car.; leídos los primeros 100 000 + resto) |
| Ord. 4-17 | **Sí, local** | `contexto/normativa/Ordenanza_4-17_PNA_Practicaje.pdf`, leída con pdftotext |
| HSC 2000 | Parcial | IMO MSC.97(73) abre (cap. 1 y 2 hasta car. 100 000) |
| Índice oficial PNA (argentina.gob.ar/prefecturanaval/reglamentacion/ordenanzas) | no accesible | curl 403; página dinámica |
| web.archive.org | no accesible | curl 403 proxy |

## Otros hallazgos útiles
- Patrón de nombres en argentina.gob.ar: `1-AAAA-N[-mes-AAAA].pdf` = Tomo 1, año, Ordenanza N (p. ej. `1-2014-5-2025.pdf` = Ord. 5-14; `1-2002-3-2025.pdf` = Ord. 3-02, actualizada 6-10-2025). Solo abren los que aparecen en búsquedas.
- Ord. 3-02 (construcción) y Ord. 5-14 (construcciones flotantes), Ord. 7/02 (libretas de prácticos): NO definen "pasajero" ni "buque de pasaje" (V-extracto).
- Ord. 1-19 DPSN (francobordo de pesqueros; capitanesdepesca.org.ar/imagenes/2019/pna-1-2019-1.pdf): fórmula L<24 m es de pesqueros, NO aplicable a lanchas de prácticos (referencia solamente; texto ilegible parcialmente).
- Instructivo PNA de elementos técnicos (ETJ): https://www.argentina.gob.ar/sites/default/files/2018/03/instructivo_present_elem_tecnicos_buques-embarcaciones_mayores.pdf -> exige para construcción/incorporación: prueba de inclinación (A1.FA.05), "cuadernillo de estabilidad transversal con planillas de condiciones de carga" (A1.FA.07) y "cuadernillo de estabilidad/manual de carga con instrucciones al capitán" (A1.FA.17); cita Ord. 2/92 para la prueba (instructivo antiguo, posiblemente desactualizado respecto de la Ord. 2/16). Estado: V-extracto.
- Disp. 5/2016 art. 3: foráneos pueden evitar verificar la rosca si no cambió la disposición general; alternativa: "prueba de estabilidad en servicio" (Ag. 1, 1.5).
- HSC 2000 (MSC.97(73)) 2.7.1: "toda nave debe ser inclinada al terminar su construcción"; si es impracticable, determinación de rosca y c.g. por pesaje/cálculo preciso (V-extracto).

## Uso
C1.4 (rosca/inclinación), C1.1-C1.2 (francobordo/marcas). Faltante crítico para A3/A4: umbral de eslora, pesos y tolerancias de la Ord. 2/16; pedir copia a la alumna o a la PNA (Dpto. Técnica Naval) o usar IACS Rec. 31 (F31) como respaldo rotulado.
