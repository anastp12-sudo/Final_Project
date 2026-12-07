# -*- coding: utf-8 -*-
"""C3.1 (A4) - Matriz multicriterio para la regla de construccion + sensibilidad a los pesos.
Los puntajes (1-5) son JUICIO de ingenieria con la evidencia de fuentes/F55, F56, F59 (no regresion).
Reproducir: python3 -I c3_criterios_regla.py"""
import math, random, io
out=io.StringIO()
def P(*a): print(*a,file=out); print(*a)
# criterio verificable: nave de gran velocidad (HSC 2000, 1.4.30; F43)
nabla = 32.91/1.025                      # m3 a la flotacion de proyecto (plena carga v13)
Vmin = 3.7*nabla**(1/6)                  # m/s
V = 21*0.514444
P(f'HSC 1.4.30: V >= 3,7 nabla^(1/6) = 3,7*{nabla:.2f}^(1/6) = {Vmin:.2f} m/s = {Vmin/0.514444:.1f} kn ; V servicio {V:.2f} m/s ({21} kn) -> {"ES" if V>=Vmin else "NO es"} nave de gran velocidad (cumple por {V/Vmin:.2f}x)')
P(f'Eslora 21 m < 24 m (limite superior de ISO 12215-5 [F55]); Lw {19.5} m >= 16 (4-17).')
crit = [  # nombre, peso base
 ('C1 Alcance: lancha rapida semiplaneadora Al, 21 kn, 21 m, servicio comercial', 0.20),
 ('C2 Cobertura: planchaje+refuerzos+primarios+mamparos+cubierta+superestr.+uniones', 0.20),
 ('C3 Cargas de impacto/slamming y navegacion Hs 4 m (n_cg, zonas de presion)', 0.15),
 ('C4 Soldadura: tension en ZAT, simbologia y minimos de garganta (R9)', 0.10),
 ('C5 Accesibilidad del texto (adjuntar la norma; formulas legibles)', 0.15),
 ('C6 Reconocimiento PNA (4.1.1 regla reconocida) y antecedente de lanchas de practico', 0.10),
 ('C7 Trazabilidad/verificacion independiente (A7) y modo de calculo manual', 0.10),
]
cand = {   # puntajes 1-5 por criterio (justificacion en decisiones_agente4.md A4-142)
 'ABS HSC (Part 3, ed.2013/2022)':   [5,5,5,4,3,4,4],
 'DNV HSLC (Pt.3 Ch.3 Al)':          [5,5,5,4,2,4,4],
 'LR SSC (Parte 7)':                 [5,5,5,5,1,5,3],
 'ISO 12215-5/6 (+8)':               [3,4,3,3,1,2,4],
 'RINA HSC':                         [5,4,4,3,2,3,3],
 'BV NR 500/467':                    [4,4,4,3,1,3,3],
}
w0=[c[1] for c in crit]
def score(w): 
    s=sum(w); return {k:sum(wi*x for wi,x in zip(w,v))/s for k,v in cand.items()}
P('\nPuntajes (1-5):'); 
for k,v in cand.items(): P(f'  {k:34s}',v)
sc=score(w0); P('\nPuntaje ponderado (pesos base):')
for k,v in sorted(sc.items(), key=lambda x:-x[1]): P(f'  {k:34s} {v:.2f}')
random.seed(1); N=20000; wins={k:0 for k in cand}; top2={k:0 for k in cand}
for _ in range(N):
    w=[random.random() for _ in crit]   # pesos aleatorios Dirichlet(1): barrido total
    s=sorted(score(w).items(), key=lambda x:-x[1]); wins[s[0][0]]+=1; top2[s[1][0]]+=1
P(f'\nSensibilidad a pesos (Dirichlet uniforme, {N} sorteos): primero / segundo')
for k in cand: P(f'  {k:34s} {wins[k]/N*100:5.1f} % / {top2[k]/N*100:5.1f} %')
# sin C5 (accesibilidad): si la alumna aporta TODOS los textos
w=[x for x in w0]; w[4]=0
sc2=score(w); P('\nSi todos los textos fueran accesibles (peso C5 = 0):')
for k,v in sorted(sc2.items(), key=lambda x:-x[1]): P(f'  {k:34s} {v:.2f}')
open('c3_salida/c3_criterios_regla.txt','w').write(out.getvalue())
