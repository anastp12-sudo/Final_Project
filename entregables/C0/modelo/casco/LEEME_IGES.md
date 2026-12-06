# casco_C0_v13.igs - casco C0 v13 como superficies NURBS (Maxsurf)

Generado por `entregables/C0/scripts/casco/genera_iges_casco.py` desde `calculos/agente3/casco.py` + `casco_params.json` (v13, p_c 1,3). No son polilineas: son superficies B-spline (IGES 128), sin recortes (sin entidades 144/142).

## Ejes y unidades
Metros. x desde la perpendicular de popa (Ppp, espejo en la flotacion), positivo a proa; y positivo a estribor, 0 en crujia; z desde la linea base, positivo arriba. Perpendicular de proa en x = 19,50 m; calado de diseno T = 0,98 m. La unidad esta declarada en el IGES (metros).

## Que incluye (10 superficies; sufijo _E = estribor, _B = babor)
| Nombre | Zona | Notas |
|---|---|---|
| FONDO_E/B | fondo, quilla -> pantoque | cubico en x, lineal en transversal (regla); hasta x = 20,28 m (fin del pantoque en la roda) |
| COSTA_E/B | costado, pantoque -> trancanil | idem, hasta x = 20,28 m |
| PROA_E/B | costado de proa, roda -> trancanil | x = 20,28 a 20,89 m (tope de roda) |
| CUBIE_E/B | cubierta, trancanil -> crujia (combado) | |
| ESPEJO_E/B | espejo inclinado 4 deg | plano, parche bilineal |

Aristas vivas (quilla, pantoque, trancanil) = bordes entre superficies; las superficies comparten curvas de borde exactas (misma B-spline). No se incluyen apendices, timon ni superestructura.

## Importar en Maxsurf
1. Maxsurf Modeler: *File > New Design*; *Data > Units*: metros / toneladas.
2. *File > Import > IGES* (Maxsurf Modeler: *File > Import > IGES...*), elegir `casco_C0_v13.igs`; unidades: metros (no escalar).
3. Cada superficie queda con su nombre. Verificar *Display > Normals* (flecha hacia afuera del casco; el archivo ya esta orientado asi, normal = Su x Sv). Si alguna sale invertida: *Surface > Flip Normals*.
4. *Data > Frame of Reference*: AP en x = 0, FP en x = 19,50 m, Baseline z = 0. Si Maxsurf desplaza el origen al importar, fijar el origen con Frame of Reference.
5. Recomendado: *Analysis > Hydrostatics* a T = 0,98 m, agua de mar 1,025 t/m3.

## Valores de control a T = 0,98 m (sin asiento)
Volumen 33,708 m3, area mojada 81,96 m2 (sin espejo), Awp 74,54 m2, desplazamiento 34,55 t (`hidrostaticas_mar_1025.csv`). Maxsurf puede diferir levemente (~0,3 %) en area mojada por su teselado.

## Verificacion (`verificacion_iges_C0_v13.txt`)
Reimportando el IGES con `calculos/agente3/c08_iges.py`: error de secciones vs offsets <= 2,2 mm; semimangas y(z) <= 0,33 mm; V +0,001 %; S +0,32 %; huecos entre bordes <= 0,25 mm (limite de muestreo); normales hacia afuera (volumen por divergencia invariante al origen).

Limitaciones: no probado en Maxsurf (no disponible en el equipo); se verifico contra el parser propio y el formato del IGES de Ana. Si Maxsurf rechaza algo, avisar para ajustar (por ej. exportar con superficies racionales o grado distinto).
