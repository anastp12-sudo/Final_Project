#!/usr/bin/env python3
"""Arma entregables/C2/informe/informe_C2.md desde tpl_01..04.md y las tablas generadas a partir de los CSV canonicos de A4."""
import os, csv, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
S = os.path.join(RAIZ, 'calculos', 'agente4', 'c2_salida')
def rd(f):
    with open(os.path.join(S, f)) as fh: return list(csv.DictReader(fh))
def n(x, d=1):
    s = f'{float(x):,.{d}f}'.replace(',', ' ').replace('.', ','); return s
def tab(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows])
P = {r['V']: r for r in rd('c2_cierre_performance.csv')}
def Pv(v): return [r for k, r in P.items() if abs(float(k) - v) < 1e-9][0]
# --- TAB_RV
rows = []; rr = [r for r in rd('c2_R_V.csv') if r['cond'] == 'C1 plena']
for V in (6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    r = [x for x in rr if abs(float(x['V']) - V) < 1e-9][0]; p = Pv(V)
    f = lambda k, v: n(r[k]) + ('' if r[v] == 'True' else '*')
    rows.append([str(V), n(r['Fn'], 2), n(r['Cv'], 2), f('R1', 'v1'), f('R2', 'v2'), f('R3', 'v3'), n(p['R_calma']), n(p['R_serv']), n(p['R_sev']), n(float(p['R_calma']) * V * 0.514444, 0)])
TAB_RV = 'TABLA#rv|Resistencia de C1 plena: casco desnudo por tres métodos (M1 Savitsky acotado, M2 Mercier-Savitsky, M3 NTUA; * = fuera del rango de validez del método) y resistencia total canónica (apéndices 12 %, aire, peso real) en calma, servicio y severo\n' + tab(
    ['V [kn]', 'Fn', 'C_{v}', 'M1 [kN]', 'M2 [kN]', 'M3 [kN]', 'R_{tot} calma [kN]', 'R_{tot} +15 % [kN]', 'R_{tot} severo [kN]', 'P_{E} calma [kW]'], rows)
# --- TAB_PROP
rows = []
for r in rd('c2_propulsivos.csv'):
    V = float(r['V'])
    if V in (6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
        rows.append([n(V, 0), n(r['Fn'], 2), n(r['wN'], 3), n(r['tN'], 3), n(r['nH_N'], 3), n(r['nR_N'], 3), n(r['PN'], 3), n(r['wH'], 3), n(r['tH'], 3), n(r['nR_H'], 3), n(r['PH'], 3)])
TAB_PROP = 'TABLA|Estela, deducción de empuje y rendimientos en función de la velocidad: NPL (N) y Holtrop con P/D 1,2 (H). Por debajo de 10,8 kn (Fn < 0,4) NPL está extrapolado\n' + tab(
    ['V [kn]', 'Fn', 'w_{N}', 't_{N}', 'η_{H,N}', 'η_{R,N}', 'P_{N}', 'w_{H}', 't_{H}', 'η_{R,H}', 'P_{H}'], rows)
# --- TAB_CAND
rows = []
for r in rd('c2_cierre_candidatos.csv'):
    nm = r['cand']; pd_ = n(r['PD'], 3); M = 577.0 if 'C18' in nm else 551.0
    rows.append([nm.replace('>', '→'), pd_, n(r['eta0_prueba'], 3), f"{n(r['rpm_prueba'])} / {n(r['PB_prueba'], 0)} / {n(float(r['PB_prueba'])/M*100, 0)}",
                 f"{n(r['rpm_serv'])} / {n(r['PB_serv'], 0)} / {n(float(r['PB_serv'])/M*100, 0)}", f"{n(r['rpm_sev'], 0)} / {n(r['PB_sev'], 0)} / {n(float(r['PB_sev'])/M*100, 0)}",
                 f"{n(r['V_libre_calma'], 2)} / {n(r['V_libre_serv'], 2)} / {n(r['V_libre_sev'], 2)}", f"{n(r['MCR_req_total'], 0)} frente a {n(r['instalada'], 0)} ({n(r['cobertura_pct'], 1)} %)"])
TAB_CAND = 'TABLA#cand|Candidatos de motor y reductor con hélice B5-100 (D 0,90 m, Z 5) diseñada al servicio severo a 100 % rpm; columnas de régimen = % rpm / kW por motor / % MCR (porcentaje sobre la MCR de cada motor: 551 kW el D16 MH y 577 kW el C18) (A4-139)\n' + tab(
    ['Candidato', 'P/D', 'η_{0} prueba', 'Prueba', 'Servicio', 'Severo', 'V_{max} libre calma / +15 % / sucio [kn]', 'MCR requerida frente a instalada [kW]'], rows)
# --- TAB_ENV
rows = []
for nn in (800, 1000, 1200, 1500, 1700, 1900):
    Q = 3267.0 if nn <= 1200 else 3267.0 - (3267.0 - 2769.0) * (nn - 1200) / 700.0
    Pk = Q * 2 * np.pi * nn / 60 / 1e3
    rows.append([str(nn), n(Q, 0), n(Pk, 0), n(0.3111 * nn, 0), n(0.3771 * nn, 0), n(0.9 * Pk, 0)])
TAB_ENV = 'TABLA|Envolvente de plena carga del D16 MH [EST: lineal entre los dos puntos de la ficha] y límites de la caja ZF 2050 A por rpm del motor\n' + tab(
    ['n_{motor} [rpm]', 'Q_{max} [N·m]', 'P_{max} [kW]', 'ZF continuo [kW]', 'ZF medio [kW]', '90 % de P_{max} [kW]'], rows)
# --- TAB_PERF
rows = []
for V in (0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    p = Pv(V)
    rows.append([n(V, 0), n(p['n_hel'], 0), n(p['J'], 2), n(p['T_hel_kN']), n(p['T_neto_kN']), n(p['Q_mot'], 0), n(p['P_B'], 0), n(p['pct_MCR'], 0), n(p['R_calma']), n(p['R_sev']), p['limite'].replace('par (envolvente [EST])', 'par').replace('rpm (100 %)', '100 % rpm')])
TAB_PERF = 'TABLA#perf|Performance de las dos hélices B5-100 con D16 MH + ZF 2050 A, plena admisión, C1 plena (A4-139; resistencia R_{tot} canónica; V < 14 kn de la resistencia: referencia)\n' + tab(
    ['V [kn]', 'n_{hélice} [rpm]', 'J', 'T por hélice [kN]', 'T_{n} neto [kN]', 'Q_{motor} [N·m]', 'P_{B} por motor [kW]', '% MCR', 'R calma [kN]', 'R severo [kN]', 'Límite activo'], rows)
# --- TAB_COND
rows = []; rd_ = rd('c2_R_V_diseno.csv')
for V in (6, 10, 14, 18, 21, 24, 26):
    row = [str(V)]
    for c in ('C1 plena', 'C5 llegada', 'C7 ligera'):
        r = [x for x in rd_ if x['cond'] == c and abs(float(x['V']) - V) < 1e-9][0]; row += [n(r['R_tot']), n(r['PE'], 0)]
    rows.append(row)
TAB_COND = tab(['V [kn]', 'C1: R_{tot} [kN]', 'C1: P_{E} [kW]', 'C5: R_{tot} [kN]', 'C5: P_{E} [kW]', 'C7: R_{tot} [kN]', 'C7: P_{E} [kW]'], rows)
txt = ''.join(open(os.path.join(HERE, f'tpl_0{i}.md'), encoding='utf-8').read() + '\n' for i in (1, 2, 3, 4))
for k, v in (('TAB_RV', TAB_RV), ('TAB_PROP', TAB_PROP), ('TAB_CAND', TAB_CAND), ('TAB_ENV', TAB_ENV), ('TAB_PERF', TAB_PERF), ('TAB_COND', TAB_COND)):
    txt = txt.replace('{{' + k + '}}', v)
assert '{{' not in txt
out = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'informe_C2.md'); open(out, 'w', encoding='utf-8').write(txt); print('md OK', out, len(txt.split('\n')), 'lineas')
