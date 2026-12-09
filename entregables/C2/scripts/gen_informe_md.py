#!/usr/bin/env python3
"""Arma entregables/C2/informe/informe_C2.md (v14). Texto nuevo en scripts/v14/*.md; capitulos 3, 4 y 8 y anexos A-C, E-G salen de las plantillas
hist_tpl_0x.md con parches explicitos (cada parche verifica que la cadena existe). Tablas: CSV de A4 (c2_salida: base de metodo; resistencia con Δ 32,908 t) y los
CSV v14 de perf_v14.py (entregables/C2/modelo/datos). Renumera las ecuaciones por orden de aparicion."""
import os, re, csv, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
S = os.path.join(RAIZ, 'calculos', 'agente4', 'c2_salida'); D14 = os.path.join(RAIZ, 'entregables', 'C2', 'modelo', 'datos')
def rd(f, base=S):
    with open(os.path.join(base, f)) as fh: return list(csv.DictReader(fh))
def n(x, d=1): return f'{float(x):,.{d}f}'.replace(',', ' ').replace('.', ',')
def tab(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows])
def T(f): return open(os.path.join(HERE, f), encoding='utf-8').read()
def patch(s, old, new, count=1):
    assert old in s, 'parche sin ancla: ' + old[:70]
    return s.replace(old, new, count)
P13 = {r['V']: r for r in rd('c2_cierre_performance.csv')}
P14 = rd('c2_v14_performance.csv', D14); REG = rd('c2_v14_regimen.csv', D14)
def p14(v): return [r for r in P14 if abs(float(r['V']) - v) < 1e-9][0]
# ---------------- tablas
rows = []; rr = [r for r in rd('c2_R_V.csv') if r['cond'] == 'C1 plena']
for V in (6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    r = [x for x in rr if abs(float(x['V']) - V) < 1e-9][0]; p = p14(V); f = lambda k, v: n(r[k]) + ('' if r[v] == 'True' else '*')
    rows.append([str(V), n(r['Fn'], 2), n(r['Cv'], 2), f('R1', 'v1'), f('R2', 'v2'), f('R3', 'v3'), n(p['R_calma']), n(p['R_serv']), n(p['R_sev']), n(float(p['R_calma']) * V * 0.514444, 0)])
TAB_RV = 'TABLA#rv|Resistencia de C1 plena: casco desnudo por tres métodos (base de método, Δ 32,908 t; M1 Savitsky acotado, M2 Mercier-Savitsky, M3 NTUA; * = fuera del rango de validez) y resistencia total v14 (Δ 34,404 t, apéndices 12 %, aire, túnel) en calma, servicio y severo\n' + tab(
    ['V [kn]', 'Fn', 'C_{v}', 'M1 [kN]', 'M2 [kN]', 'M3 [kN]', 'R_{tot} v14 calma [kN]', 'R_{tot} +15 % [kN]', 'R_{tot} severo [kN]', 'P_{E} calma [kW]'], rows)
rows = []
for r in rd('c2_propulsivos.csv'):
    V = float(r['V'])
    if V in (6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
        rows.append([n(V, 0), n(r['Fn'], 2), n(r['wN'], 3), n(r['tN'], 3), n(r['nH_N'], 3), n(r['nR_N'], 3), n(r['PN'], 3), n(r['wH'], 3), n(r['tH'], 3), n(r['nR_H'], 3), n(r['PH'], 3)])
TAB_PROP = 'TABLA|Estela, deducción de empuje y rendimientos en función de la velocidad: NPL (N) y Holtrop con P/D 1,2 (H); base de método (casco y D 0,90 m de la emisión anterior; D 1,00 m cambia w y t en −0,010 y −0,009, dentro de la lectura ±0,03). Por debajo de 10,8 kn (Fn < 0,4) NPL está extrapolado\n' + tab(
    ['V [kn]', 'Fn', 'w_{N}', 't_{N}', 'η_{H,N}', 'η_{R,N}', 'P_{N}', 'w_{H}', 't_{H}', 'η_{R,H}', 'P_{H}'], rows)
rows = []
for nn in (800, 1000, 1200, 1500, 1700, 1900):
    Q = 3267.0 if nn <= 1200 else 3267.0 - (3267.0 - 2769.0) * (nn - 1200) / 700.0; Pk = Q * 2 * np.pi * nn / 60 / 1e3
    rows.append([str(nn), n(Q, 0), n(Pk, 0), n(0.3111 * nn, 0), n(0.3771 * nn, 0), n(0.9 * Pk, 0)])
TAB_ENV = 'TABLA|Envolvente de plena carga del D16 MH [EST: lineal entre los dos puntos de la ficha] y límites de la caja ZF 2050 A por rpm del motor\n' + tab(['n_{motor} [rpm]', 'Q_{max} [N·m]', 'P_{max} [kW]', 'ZF continuo [kW]', 'ZF medio [kW]', '90 % de P_{max} [kW]'], rows)
rows = []
for r in REG:
    rows.append([r['cond'], n(r['R']), n(r['T']), f"{n(r['n_mot'], 0)} [{n(r['pct_rpm'])}]", n(r['n_hel'], 0), n(r['P_B'], 0), n(r['pct_MCR'], 0), n(r['Q'], 0), n(100 * float(r['Q']) / 2971, 0), n(r['eta0'], 3)])
TAB_REG = tab(['Condición a 21 kn', 'R_{tot} [kN]', 'T por hélice [kN]', 'rpm del motor [% de 1 900]', 'rpm de hélice', 'P_{B} por motor [kW]', '% MCR (551 kW)', 'Par del motor [N·m]', '% límite continuo ZF (2 971)', 'η_{0} con ψ'], rows)
rows = []
for V in (0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    p = p14(V); rows.append([n(V, 0), n(p['n_hel'], 0), n(p['J'], 2), n(p['T_hel_kN']), n(p['T_neto_kN']), n(p['Q_mot'], 0), n(p['P_B'], 0), n(p['pct_MCR'], 0), n(p['R_calma']), n(p['R_sev']), p['limite']])
TAB_PERF = 'TABLA#perf|Performance de las dos hélices B5-90 (D 1,00 m, P/D 1,076) con D16 MH + ZF 2050 A, plena admisión, C1 plena v14 (resistencia R_{tot} v14; V < 14 kn de la resistencia: referencia)\n' + tab(
    ['V [kn]', 'n_{hélice} [rpm]', 'J', 'T por hélice [kN]', 'T_{n} neto [kN]', 'Q_{motor} [N·m]', 'P_{B} por motor [kW]', '% MCR', 'R calma [kN]', 'R severo [kN]', 'Límite activo'], rows)
def vc(k):
    a = [float(r['V']) for r in P14]; Vs = np.linspace(14, 26, 2401)
    vals = [np.interp(v, a, [float(r['T_neto_kN']) - float(r[k]) for r in P14]) for v in Vs]
    return next(float(Vs[j]) for j in range(len(Vs) - 1) if vals[j] > 0 >= vals[j + 1])
VMAX = f"{n(vc('R_calma'), 2)} kn en calma y casco limpio; {n(vc('R_serv'), 2)} kn con +15 % de mar; {n(vc('R_sev'), 2)} kn con +15 % y sucio (A4-175: 21,91 kn en calma)"
b = P14[0]; Tb = float(b['T_hel_kN']); KT0 = n(0.531, 3); KQ0 = n(0.847, 3)
BOLL = f"n_{{hélice}} = {n(b['n_hel'], 0)} rpm y cada hélice entrega T = {n(Tb)} kN; el empuje neto es {n(2 * Tb * 0.84, 0)}-{n(2 * Tb, 0)} kN ({n(2 * Tb * 0.84 / 9.80665, 1)}-{n(2 * Tb / 9.80665, 1)} tf) con t_{{0}} de 0,16 a 0 [NV]."
# historicas v13
rows = []
for r in rd('c2_cierre_candidatos.csv'):
    nm = r['cand']; M = 577.0 if 'C18' in nm else 551.0
    rows.append([nm.replace('>', '→'), n(r['PD'], 3), n(r['eta0_prueba'], 3), f"{n(r['rpm_prueba'])} / {n(r['PB_prueba'], 0)} / {n(float(r['PB_prueba'])/M*100, 0)}", f"{n(r['rpm_serv'])} / {n(r['PB_serv'], 0)} / {n(float(r['PB_serv'])/M*100, 0)}",
                 f"{n(r['rpm_sev'], 0)} / {n(r['PB_sev'], 0)} / {n(float(r['PB_sev'])/M*100, 0)}", f"{n(r['V_libre_calma'], 2)} / {n(r['V_libre_serv'], 2)} / {n(r['V_libre_sev'], 2)}", f"{n(r['MCR_req_total'], 0)} frente a {n(r['instalada'], 0)} ({n(r['cobertura_pct'], 1)} %)"])
TAB_CAND = 'TABLA#cand|Candidatos de motor y reductor con hélice B5-100 (D 0,90 m, Z 5) de la emisión anterior (histórico); columnas de régimen = % rpm / kW por motor / % MCR (A4-139)\n' + tab(
    ['Candidato', 'P/D', 'η_{0} prueba', 'Prueba', 'Servicio', 'Severo', 'V_{max} libre calma / +15 % / sucio [kn]', 'MCR requerida frente a instalada [kW]'], rows)
rows = []
for V in (0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    p = P13[str(V)] if str(V) in P13 else [r for k, r in P13.items() if abs(float(k) - V) < 1e-9][0]
    rows.append([n(V, 0), n(p['n_hel'], 0), n(p['J'], 2), n(p['T_hel_kN']), n(p['T_neto_kN']), n(p['Q_mot'], 0), n(p['P_B'], 0), n(p['pct_MCR'], 0), n(p['R_calma']), n(p['R_sev']), p['limite']])
TAB_PERF_V13 = 'TABLA|Performance de la hélice B5-100 D 0,90 m de la emisión anterior (histórico, C1 plena Δ 32,908 t)\n' + tab(['V [kn]', 'n_{hélice} [rpm]', 'J', 'T por hélice [kN]', 'T_{n} neto [kN]', 'Q_{motor} [N·m]', 'P_{B} por motor [kW]', '% MCR', 'R calma [kN]', 'R severo [kN]', 'Límite activo'], rows)
rows = []; rd_ = rd('c2_R_V_diseno.csv')
for V in (6, 10, 14, 18, 21, 24, 26):
    row = [str(V)]
    for c in ('C1 plena', 'C5 llegada', 'C7 ligera'):
        r = [x for x in rd_ if x['cond'] == c and abs(float(x['V']) - V) < 1e-9][0]; row += [n(r['R_tot']), n(r['PE'], 0)]
    rows.append(row)
TAB_COND = tab(['V [kn]', 'C1: R_{tot} [kN]', 'C1: P_{E} [kW]', 'C5: R_{tot} [kN]', 'C5: P_{E} [kW]', 'C7: R_{tot} [kN]', 'C7: P_{E} [kW]'], rows)
Tn14 = p14(14); R14 = float(Tn14['R_calma']); Tn14v = float(Tn14['T_neto_kN'])
# ---------------- capitulo 3 (hist_tpl_01) con parches
t1 = T('hist_tpl_01.md'); c3 = t1[t1.index('# 3. Resultado esperado 1'):]
c3 = patch(c3, '## 3.1 Planteo y condiciones\n', '## 3.1 Planteo y condiciones\n\n3.1.0 **Alcance de los valores de este capítulo.** Los métodos M1 a M3 (apartados 3.2 a 3.5) se desarrollaron sobre la condición C1 de la emisión anterior de C0 (Δ 32,908 t, sin túnel): son la **base de método**. El casco exterior no cambió, pero sí Δ, LCG, KG y el túnel; la resistencia vigente es la del apartado 3.13. Donde una cifra corresponde a la base de método se rotula "(Δ 32,908 t)".\n')
c3 = patch(c3, 'resulta Fn = 0,78 (Ec. 1), Fn_{∇} = 1,94 (Ec. 2)', 'resulta Fn = 0,78 (Ec. 1), Fn_{∇} = 1,94 (Ec. 2; con Δ 34,404 t, ∇ = 33,57 m^{3}: 1,92)')
c3 = patch(c3, 'El eje de 105 mm expuesto de 3,25 m suma solo +0,2 kN (A3-157).', 'Con ejes paralelos y túnel el tramo expuesto del eje de 105 mm es 2,38 m a ψ = 11,32° (A4-175; en la base de método: 3,25 m a ψ 13,8°, +0,2 kN, A3-157).')
i = c3.index('3.6.3 El peso real'); j = c3.index('## 3.7 Curva de resistencia')
c3 = c3[:i] + '''3.6.3 En v14 el desplazamiento de plena carga sube de 32,908 a 34,404 t (+4,5 %: grupo motor-reductor real +1,10 t, túnel 0,161 t, hélices 0,040 t y margen de pesos 0,195 t, A4-174), lo que aumenta la resistencia 4,68 % (método de Savitsky acotado con Δ, LCG y KG de v14: R_{tot} 38,53 → 40,33 kN a 21 kn, τ = 3,99°; A4-175 §1, reproducido por A7, V14-16). El peso se cuenta una sola vez:

EQ|10|R_{tot,v14} = R_{tot}·1,0468 = 38,53 kN × 1,0468 = 40,33 kN ,  P_{E} = R_{tot,v14}·V = 40,33 kN × 10,80 m/s = 436 kW

La banda de P_{E} a 21 kn, sin la penalidad del túnel, es de 433 kW (margen de pesos fijo, Δ 34,209 t) a 436 kW. El túnel agrega +0,53 kN [EST] (apartado 3.13): P_{E} = 442 kW. Los valores son "referencia / orden de magnitud" (±20-30 % absoluto).

''' + c3[j:]
c3 = patch(c3, 'La curva incluye apéndices, aire y peso real, y la de servicio', 'La curva incluye apéndices, aire y los efectos de v14 (Δ y túnel, apartado 3.13), y la de servicio')
c3 = patch(c3, 'FIG|entregables/C2/informe/figuras/c2_f_R_PE_curva.png|16|Resistencia total y potencia efectiva de C1 plena entre 0 y 26 kn: calma y limpio (prueba), servicio +15 % y severo.', 'FIG|entregables/C2/informe/figuras/c2v14_R_PE.png|15|Resistencia total y potencia efectiva v14 de C1 plena entre 0 y 26 kn: calma y limpio (prueba), servicio +15 % y severo (con túnel y Δ 34,404 t).')
c3 = patch(c3, 'Resistencia total (sin el +3,1 % de peso) por condición de carga C1, C5 y C7 (A4-119; c2_R_V_diseno.csv).', 'Resistencia total de la base de método (Δ de la emisión anterior; sin los efectos de v14) por condición de carga C1, C5 y C7 (A4-119; c2_R_V_diseno.csv).')
i = c3.index('- Prueba (carga completa'); j = c3.index('3.8.2 Régimen de potencia')
c3 = c3[:i] + '''- Prueba (carga completa, mar calmo, casco limpio): 40,9 kN (40,33 kN + 0,53 kN del túnel) y P_{E} = 442 kW. Es la condición del punto 4.11 de la Ordenanza.
- Servicio (+15 % de mar): 47,0 kN. El margen de 15 % de C0 es el margen de mar de servicio.
- Severo (+15 % de mar y casco sucio): 48,9 kN. El ensuciamiento es un aumento de la correlación C_{A} de +0,0004, equivalente a +1,9 kN a 21 kn en la base de método (+1,9 kN × 1,06 en v14).

''' + c3[j:]
c3 = patch(c3, 'El servicio severo a 21 kn llega a 91 % MCR (> 90 %): no es la prueba de la Ordenanza.', 'El servicio severo a 21 kn llega a 89 % MCR (apartado 9.2): no es la prueba de la Ordenanza.')
c3 = patch(c3, 'con el tope de 95 % la MCR requerida sería 1 037 kW (1 094 × 0,90/0,95), que no es el valor central (ver 7.1.2).', 'con el tope de 95 % la MCR requerida sería 1 059 kW (1 118 × 0,90/0,95), que no es el valor central (ver 7.1.2).')
c3 = patch(c3, '3.9.2 Resultado:', '3.9.2 Referencia local: la carta H-5099 aportada por Ana (F62; lectura visual de imagen, fuente, período y percentil [NV]) da bandas de H_{s} de 1,0 a 1,5 m en el Río de la Plata y de 1,0 a 1,25 m frente a Bahía Blanca: referencia / orden de magnitud. Resultado:')
c3 = re.sub(r'el empuje neto a 14 kn es de 57 kN contra una resistencia de 34-41 kN\.', f'el empuje neto v14 a 14 kn es de {n(Tn14v, 0)} kN contra una resistencia de {n(R14, 0)} kN (calma) a {n(float(Tn14["R_sev"]), 0)} kN (severo).', c3)
c3 = patch(c3, 'peso real +3,1 %;', 'Δ y túnel +4,7 % (túnel 0…+2,5 % [EST]);')
c3 = patch(c3, '## 3.12 Incertidumbre de la resistencia', '''## 3.12 Incertidumbre de la resistencia''')
c3 += '''
## 3.13 Resistencia v14: efecto del desplazamiento y del túnel

3.13.1 **Peso.** Con Δ, LCG y KG de v14 el método de Savitsky acotado da R_{tot} (21 kn, C1) = 40,33 kN (+4,68 % sobre 38,53 kN), P_{E} 436 kW, τ 3,99° (apartado 3.6.3). El LCG no cambia R en el modelo acotado.

3.13.2 **Túnel (A4-33 [EST], A4-175 §4).** El túnel quita área de planta a la sustentación del fondo (A_{plan} = 3,98 m^{2}, 2 túneles): pérdida de sustentación f = 0,5·A_{plan}/84,7 = 2,35 % ⇒ +0,996 kN (1,05·f·R). El eje expuesto es más corto que sin túnel (2,38 m a ψ 11,32° contra 3,11 m a 13,8°): crédito −0,463 kN (Morison 1,1 y C_{F} ITTC-57; d_{eje} 0,105 m [NV]). Neto: +0,533 kN = +1,32 % de R.

EQ|40|ΔR_{túnel} = 1,05·f·R_{tot} − [D_{eje}(ψ, L_{exp}) − D_{eje}(13,8°; 3,11 m)] = 0,996 − 0,463 = +0,533 kN ,  f = 0,5·A_{plan}/84,7

3.13.3 Banda del costo del túnel [EST]: 0 % (sin costo) a +2,47 % (cota superior sin crédito de eje expuesto); la lectura central +1,32 %. El modelo de Ellis y Borda (+21 a +43 %) corresponde a cascos de desplazamiento rápido y no aplica (Fn_{V} 1,92 a 21 kn; casco de planeo). La resistencia vigente a 21 kn en prueba es **R_{tot} = 40,33 + 0,53 = 40,86 kN (P_{E} = 442 kW)** [referencia / orden de magnitud]; en servicio 47,0 kN y en severo 48,9 kN.
'''
# ---------------- capitulo 4 (hist_tpl_02) con parches
t2 = T('hist_tpl_02.md'); c4 = t2[:t2.index('# 5. Resultado esperado 3')]
c4 = patch(c4, '4.2.2 Datos de entrada de los métodos:', '4.2.2 Datos de entrada de los métodos (base de método: casco y D 0,90 m de la emisión anterior; con D 1,00 m w y t de Holtrop cambian −0,010 y −0,009, dentro de la lectura ±0,03; el valor canónico P 0,85 no cambia, A4-175):')
k = c4.index('Se conserva el factor de inclinación de eje'); k2 = c4.index('.', c4.index('es prudente', k)) + 1
c4 = c4[:k] + 'El factor de inclinación de eje de v14 es f_{ψ} = 1 − 0,0025·ψ = 0,972 (ψ = 11,32°, 0,25 % por grado [EST A4-30]); como el NPL ya incluye ejes de hasta 12,5°, es prudente (declarado).' + c4[k2:]
c4 = patch(c4, 'M1 (C0, A4-07): η_{S} = 0,98', 'M1 (A4-07): η_{S} = 0,98')
# ---------------- capitulo 8 (hist_tpl_03) con parches
t3 = T('hist_tpl_03.md'); c8 = t3[:t3.index('# 9. Resultado esperado 7')]
i = c8.index('8.1.1 Por motor'); j = c8.index('## 8.2')
c8 = c8[:i] + '8.1.1 La MCR requerida total es 1 118 kW (banda 1 103-1 130 kW, apartado 7.1), es decir 559 kW por motor, a un régimen de entre 1 800 y 2 300 rpm compatible con un reductor angular de relación estándar que lleve la hélice a unas 770 rpm. El motor de 551 kW instalado queda 1,4 % por debajo de la requerida central (margen de servicio 13,4 % en lugar de 15 %); cualquier motor de menor potencia no cubre el punto 4.11 con holgura. El reductor debe tener ángulo de salida hacia abajo (los ejes inclinan ε = 7,33°) y capacidad para el par y las revoluciones de la línea. El peso y el volumen importan (apartado 8.6).\n\n' + c8[j:]
c8 = patch(c8, '(igual a lo instalado en C0 v13)', '(igual a lo instalado en C0)')
c8 = patch(c8, 'que es el óptimo de la serie B para D = 0,90 m (apartado 6.3)', 'que es el óptimo de la serie B para D = 1,00 m (apartado 6.3)')
c8 = patch(c8, 'El Cat C18 D tiene 4,7 % de reserva en potencia', 'La evaluación del Cat C18 D se hizo en la emisión anterior (sin cambio de conclusión): tiene 4,7 % de reserva en potencia')
c8 = c8.replace('FIG|entregables/C2/informe/figuras/c2_grafico_envolvente.png|13.5|Envolvente de plena carga del D16 MH [EST], límite continuo de la caja ZF 2050 A (0,3111 kW/rpm) y las curvas de carga de la hélice con los puntos de 21 kn (A4-139).\n', '')
c8 = patch(c8, '| Par de servicio a 21 kn | 2 519 N·m (severo); peor caso con P 0,82: 2 611 N·m | 85 % / 88 % del continuo |', '| Par de servicio a 21 kn | 2 457 N·m (severo, v14) | 83 % del continuo |')
c8 = patch(c8, '| Ángulo del reductor frente al eje | 10° frente a ε = 7,85° | motor 2,15° proa abajo [NV límite del D16 MH] |', '| Ángulo del reductor frente al eje | 10° frente a ε = 7,33° | motor 2,67° proa abajo [NV límite del D16 MH] |')
c8 = patch(c8, '| Izado y mantenimiento | motor solo hasta 1,75 t (×1,25 = 2,19 t) | SWL ≥ 2,5 t por línea (C0: 2 t no alcanza) |', '| Izado y mantenimiento | motor + reductor 1,97-2,10 t; con fluidos 2,42 t | cáncamo ≥ 2,5 t por línea (A4-164) |')
c8 = patch(c8, '| Carter del motor | semiancho hasta 0,535 m (C0: 0,30 m) | a verificar |', '| Cárter del motor | semiancho hasta 0,535 m (C0: 0,30 m); huelgo cárter-forro −0,007 m sin elevar el motor | motor +0,03 m recupera el huelgo (A3-190); ancho real [NV] |')
i = c8.index('8.5.1 Ángulo del eje.'); j = c8.index('## 8.6')
c8 = c8[:i] + '8.5.1 Ángulo del eje. El reductor da 10° entre el eje de entrada y el de salida; con ε = 7,33° el motor va inclinado 2,67° proa abajo. Un motor horizontal obligaría a ε = 10° (la brida sube 0,20 m y la luz entre la tapa del motor y la viga de cubierta cae a 0,012 m: inviable; ψ = 15,6° supera el 15° de Gerr [NV]). Se adopta el motor y reductor elevados 0,03 m (brida z 0,899 m), que recupera el huelgo del cárter con el forro y deja 0,216 m entre la tapa y la viga (A3-190). El descenso real del ZF 2050 A no figura en la hoja (estimado 0,38 m [EST A3-88]). El plano C2_02 muestra la línea de ejes y la sala de máquinas con el grupo real (figura siguiente).\n\n' + c8[j:]
i = c8.index('TABLA|Peso del grupo motor'); j = c8.index('8.6.1')
c8 = c8[:i] + '''TABLA|Peso del grupo motor y reductor frente a C0 anterior (pesos secos [NV]; dos líneas; A4-174, A4-177)
| Grupo | Peso [t] | Diferencia con C0 anterior [t] | Δ de C1 plena [t] | Efecto |
|---|---|---|---|---|
| C0 anterior: 2,4 + 0,45 kg/kW × 1 038 kW | 2,958 | - | 32,908 | histórico |
| D16 MH + ZF 2050 A (adoptado) | 4,058 (3,95-4,20) | +1,10 (+0,99 a +1,24) | 34,404 (con túnel 0,161 t, hélices 0,040 t y margen de pesos) | LCG −0,011 m (motor); KG −0,016 m (motor, bajo) |
| Banda: motor 1,00-1,24 t y túnel 0,112-0,209 t | - | - | 34,23-34,62 | KG 1,764-1,771 m |

''' + c8[j:]
c8 = patch(c8, '8.6.1 C0 usaba 2,4 kg/kW (tomado del Scania DI13)', '8.6.1 C0 anterior usaba 2,4 kg/kW (tomado del Scania DI13)')
c8 = c8[:c8.index('PLANOREAL|')]
c8 += '\nPLANOREAL|entregables/C2/planos/C2_02_linea_ejes_sala_maquinas.png|Plano C2_02 - Línea de ejes paralela con túnel y sala de máquinas, con escala humana y niveles de piso (A3, 1:50). Hoja real del plano a tamaño 1:1 (imprimir al 100 %, sin reducción); escala gráfica en el rótulo.\n\nVERTICAL\n'
# ---------------- anexos
t4 = T('hist_tpl_04.md')
def sec(s, a, b=None):
    i = s.index(a); j = s.index(b) if b else len(s); return s[i:j]
AA = sec(t4, '# Anexo A.', '# Anexo B.'); AB = sec(t4, '# Anexo B.', '# Anexo C.'); AC = sec(t4, '# Anexo C.', '# Anexo D.'); AE = sec(t4, '# Anexo E.', '# Anexo F.'); AF = sec(t4, '# Anexo F.', '# Anexo G.'); AG = sec(t4, '# Anexo G.')
AA = patch(AA, '| - | Informes C0 v13 y C1; `calculos/agente3/casco.py`; `entregables/C0/modelo/arreglo/arreglo_general.json` | datos de partida | propuesta v14 no aplicada |', '''| F16, F17, F24, F25 | Gerr (túneles y huelgos); Blount, "Design of Propeller Tunnels for High-Speed Craft" (F17); Borda (1982); Ellis y Alder (1977) | diseño del túnel (apartados 5.1 a 5.5) | F17 leída completa; F16/F25 [NV texto] |
| F62 | Ana: carta H-5099 (isolíneas de H_{s}) y rosas de viento frente a Santa Cruz | referencia de mar local (apartado 3.9) | lectura visual de imagen; percentil y período [NV]; referencia / orden de magnitud |
| - | Informes C0 v14 y C1 v14; `calculos/agente3/casco.py`, `c0_v14.py`; `entregables/C0/modelo/arreglo/arreglo_general.json`; esquemas de A3 `calculos/agente3/salida_c2/C2_0x_*_v14` | datos de partida y planos | v14 aplicada por autorización de Ana |
| - | `equipo/decisiones_agente3.md` (A3-179 a A3-199) y `equipo/decisiones_agente4.md` (A4-172 a A4-188) | decisiones del cierre v14 | ratificadas entre A3 y A4 |''')
AC = patch(AC, 'TABLA|Resistencia total (sin el +3,1 % de peso real) en tres condiciones', 'TABLA|Resistencia total de la base de método (Δ de la emisión anterior; sin los efectos de v14) en tres condiciones')
AE = patch(AE, '| Schlichting-Lackenby', '''| Penalidad del túnel (A4-33) y pérdida por inclinación 0,25 %/° (A4-30) | estimaciones sin regresión (R² n/a) | - | túnel 3-4 %; ψ ≤ 15° | [EST]: referencia / orden de magnitud |
| Schlichting-Lackenby''')
AF = AF.replace('# Anexo F. Verificación independiente del Agente 7 (C2-V01 a C2-V36)', '# Anexo F. Verificación independiente del Agente 7 (v14 y emisión anterior C2-V01 a C2-V36)')
AF = patch(AF, 'TABLA|Resumen de la verificación de C2 por el Agente 7 (tolerancias propias de cada ítem)', 'TABLA|Resumen de la verificación de C2 por el Agente 7 en la emisión anterior (histórico; tolerancias propias de cada ítem)')
AF = AF.rstrip() + '\n' + T('v14/anexoF_nuevo.md')
AG = '''# Anexo G. Reproducción y archivos

G.1 Los cálculos fuente son los programas de `calculos/agente4/` (`cierre_v14/a4_172` a `a4_185`, `c2_cierre.py`, `c2_resistencia.py`, `c2_propulsivos.py`, `c2_cavitacion.py`, `c2_performance.py`, `c2_serieB.py`) y `calculos/agente3/` (`c2_179` a `c2_192`, `c0_v14.py`); los resultados están copiados en `entregables/C2/modelo/datos/` y los programas, en `entregables/C2/modelo/programas/`. Los gráficos se regeneran con `entregables/C2/scripts/gen_graficos.py` y `gen_graficos_v14.py`, la performance y el régimen v14 con `perf_v14.py`, los planos con `gen_plano_C2_01.py`, `gen_plano_C2_02.py` y `gen_plano_C2_03.py` y el informe con `gen_informe_md.py` y `genera_informe_c2.py`.

G.2 Planos entregados (carpeta `entregables/C2/planos/`, DXF para AutoCAD con capas normalizadas, PDF y PNG): C2_01 esquema dimensional de la hélice con túnel (A2, 1:25); C2_02 línea de ejes paralela con túnel y sala de máquinas (A3, 1:50, con persona de 1,75 m como escala humana y niveles de piso); C2_03 secciones del túnel (A3, 1:40). El régimen motor-hélice está en la figura del apartado 9.2. Geometría de los planos: esquemas de A3 `c2_192_esquemas_v14.py` (en `calculos/agente3/salida_c2/`, serie v14 sobre la v5 del túnel).
'''
ANX = AA + AB + AC + T('v14/anexos_nuevos.md') + '\n' + AE + AF + AG + T('v14/anexos_HI.md')
txt = T('v14/front.md') + c3 + '\n' + c4 + '\n' + T('v14/diseno.md') + c8 + '\n' + T('v14/resultados.md') + '\n' + ANX
for k, v in (('TAB_RV', TAB_RV), ('TAB_PROP', TAB_PROP), ('TAB_CAND', TAB_CAND), ('TAB_ENV', TAB_ENV), ('TAB_PERF_V13', TAB_PERF_V13), ('TAB_PERF', TAB_PERF), ('TAB_COND', TAB_COND), ('TAB_REG', TAB_REG), ('VMAX', VMAX), ('KT0', KT0), ('KQ0', KQ0), ('BOLLARD', BOLL)):
    txt = txt.replace('{{' + k + '}}', v)
assert '{{' not in txt
# renumerar ecuaciones por orden de aparicion
orden = []
for m in re.finditer(r'^EQ\|(\w+)\|', txt, re.M):
    if m.group(1) not in orden: orden.append(m.group(1))
mp = {t: str(i + 1) for i, t in enumerate(orden)}
txt = re.sub(r'^EQ\|(\w+)\|', lambda m: f'EQ|{mp[m.group(1)]}|', txt, flags=re.M)
def ref(m):
    a = mp.get(m.group(2), m.group(2)); s = m.group(1) + a
    if m.group(3): s += m.group(3) + mp.get(m.group(4), m.group(4))
    return s
txt = re.sub(r'(Ecs?\. )(\w+)(?:( y | a |-)(\w+))?', ref, txt)
# figuras no usadas -> se borran de figuras/
FIG = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'figuras')
usadas = set(re.findall(r'figuras/([\w\.\-]+\.png)', txt))
for f in os.listdir(FIG):
    if f not in usadas and f.endswith('.png'): os.remove(os.path.join(FIG, f))
out = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'informe_C2.md'); open(out, 'w', encoding='utf-8').write(txt); print('md OK', len(txt.split('\n')), 'lineas', 'ecuaciones', len(orden))
