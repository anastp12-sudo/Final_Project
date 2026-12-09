#!/usr/bin/env python3
"""Actualiza entregables/C0/modelo/ (v14 FINAL) copiando (solo lectura de calculos/) casco, arreglo y fuentes; los tanques los genera tanques_dxf_c0.py.
Los DXF de planos se copian a modelo/arreglo despues de correr planos_*.py."""
import os, shutil
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); M = os.path.join(R, 'entregables', 'C0', 'modelo')
def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(os.path.join(R, src), os.path.join(M, dst))
for f in ('casco_3d.dxf', 'offsets_puntos.csv', 'offsets_semimangas.csv', 'hidrostaticas_dulce_1000.csv', 'hidrostaticas_mar_1025.csv'):
    cp('calculos/agente3/salida_c03/' + f, 'casco/' + f)
for f in ('arreglo_general.json', 'mamparos_espacios.csv', 'verificaciones_c04.csv', 'evacuacion_c04.csv', 'circulacion_c06.csv', 'circulacion_c06_evac.csv', 'circulacion_c06_R1_detalle.csv', 'valores_finales_C0.md'):
    cp('calculos/agente3/salida_c04/' + f, 'arreglo/' + f)
cp('calculos/agente3/salida_c03/tunel_secciones_v14.csv', 'casco/tunel_secciones_v14.csv')
for f in ('hidrostaticas_mar_1025_sin_tunel.csv', 'hidrostaticas_dulce_1000_sin_tunel.csv'):
    cp('calculos/agente3/salida_c03/' + f, 'casco/' + f)
cp('calculos/agente3/c0_v14.py', 'scripts_fuente/c0_v14.py')
for f in ('casco.py', 'casco_params.json'):
    cp('calculos/agente3/' + f, 'scripts_fuente/' + f)
cp('calculos/agente4/tanques/tanques.py', 'scripts_fuente/tanques.py')
for f in ('C0_plano_lineas.dxf', 'C0_secciones_arreglo.dxf', 'C0_arreglo_general.dxf', 'C0_plano_circulacion.dxf'):
    p = os.path.join(R, 'entregables', 'C0', 'planos', f)
    if os.path.exists(p): shutil.copy(p, os.path.join(M, 'arreglo', f))
print('modelo actualizado')
