"""Muestra combinada (Ana + fuentes/buques_modelo.csv) para regresiones C0.2.3. Agente 3.
Unidades SI: m, t, kW, kn, MN, L."""
import csv, os
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ANA = os.path.join(ROOT, 'contexto/material_ana/Datos_Proyecto_Final_hoja_Datos.csv')
F01 = os.path.join(ROOT, 'fuentes/buques_modelo.csv')

def f(x):
    try: return float(x)
    except Exception: return np.nan

# Filas del CSV de F01 que ya estan en la base de Ana (se omiten) o se excluyen
F01_DUP = {1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 25}      # duplicadas de Ana (o sin datos: 25)
F01_EXCL = {9: 'LOA<14 m', 17: 'atipico: casco para hielo, 1 helice, 58 t'}
# Exclusiones de la base de Ana (atipicos): motivo
ANA_EXCL = {'Kitset Pilot boat': 'LOA 12 m, waterjet, planeo puro (fuera de rango)',
            'Rubani 1': 'acero 50 t, 20 kn (desplazamiento)',
            'Pilot 19m': 'acero, 18 kn (desplazamiento)',
            'HD 200 F': 'acero, 16 kn (desplazamiento)',
            'NASAI P14': 'T 1,95 y D 2,95 incoherentes (waterjet)'}
# Se excluye el calado (T) por dato inconsistente en estas filas
ANA_T_BAD = {'Pilot crew 17m', 'Vigor 56', 'Megalodon 16.5'}

def load():
    # NOTA: la columna Combustible_lts del Excel de Ana NO se usa (origen desconocido, decision de la alumna).
    rows = []
    for r in csv.DictReader(open(ANA, encoding='utf-8')):
        if not r['Nombre'] or r['Nombre'].startswith('Cantidad'): continue
        d = dict(name=r['Nombre'], src='Ana', LOA=f(r['LOA']), LWL=f(r['LWL']), B=f(r['BOA']),
                 Bmold=f(r['B_mold']), D=f(r['Puntal']), T=f(r['Calado']), vs=f(r['V_servicio']),
                 vmax=f(r['V_maxima']), P=f(r['KW_instalada']), aut=f(r['Autonomia_MN']),
                 comb=np.nan, crew=f(r['Tripulantes']), pil=f(r['Pilotos_pasajeros']),
                 disp=f(r['Desplazamiento'])/1000 if r['Desplazamiento'] else np.nan, mat=r['Material'])
        if d['T'] == 0 or d['name'] in ANA_T_BAD: d['T'] = np.nan
        if r['Desplazamiento'] == '' and r['LSW']: d['lsw'] = f(r['LSW'])/1000
        d['excl'] = ANA_EXCL.get(d['name'], '')
        rows.append(d)
    for r in csv.DictReader(open(F01, encoding='utf-8')):
        i = int(r['id'])
        if i in F01_DUP: continue
        d = dict(name=r['nombre'], src='F01', LOA=f(r['LOA_m']), LWL=f(r['LWL_m']), B=f(r['B_m']),
                 Bmold=np.nan, D=f(r['D_m']), T=f(r['T_m']), vs=f(r['vserv_kn']), vmax=f(r['vmax_kn']),
                 P=f(r['P_total_kW']), aut=f(r['autonomia_MN']), comb=f(r['comb_L']),
                 crew=f(r['tripul']), pil=f(r['pilotos']), disp=f(r['despl_t']), mat=r['material'])
        d['excl'] = F01_EXCL.get(i, '')
        if i == 16: d['excl'] = 'un solo motor (no cumple 4.7.1): se usa solo para dimensiones'
        rows.append(d)
    return rows

if __name__ == '__main__':
    R = load()
    print(len(R), 'filas;', sum(1 for r in R if r['excl'] and not r['excl'].startswith('un solo')), 'excluidas')
    for r in R: print(f"{r['src']:4s} {r['name'][:32]:32s} LOA={r['LOA']:5.1f} B={r['B']:4.2f} T={r['T']:4.2f} D={r['D']:4.2f} Dsp={r['disp']:5.1f} P={r['P']:6.0f} {r['excl']}")


def fuel_f01():
    """Datos de combustible/autonomia SOLO de fichas de fabricante (fuentes/buques_modelo.csv, F01)."""
    out = []
    for r in csv.DictReader(open(F01, encoding='utf-8')):
        i = int(r['id'])
        if i in F01_EXCL or i in (29,): continue   # 9: <14 m; 17: hielo; 29: patrullera semidesplazamiento
        d = dict(id=i, name=r['nombre'], LOA=f(r['LOA_m']), comb=f(r['comb_L']), aut=f(r['autonomia_MN']), P=f(r['P_total_kW']))
        if d['comb'] == d['comb']: out.append(d)
    return out
