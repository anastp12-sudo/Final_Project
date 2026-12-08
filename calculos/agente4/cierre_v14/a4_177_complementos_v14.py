"""A4-177  CIERRE v14 (parte 4): descomposicion de Delta/LCG/KG (paso a paso), bandas de motor y tunel, corrimientos de equipos, escora peor combinacion, izado.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_177_complementos_v14.py -> salida/a4_177.txt  (solo sumas de pesos: segundos). Importa funciones de a4_174 (sin ejecutar su main)."""
import os, sys, itertools, math, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a4_174_pesos_condiciones_v14 as M
import numpy as np
from scipy.optimize import fsolve
L = []
def P(s=""): print(s); L.append(s)
def suma(op, fc=1.0, fr=1.0, **kw):
    it = M.items_carga(op, fc, fr, **kw); W = sum(i[1] for i in it); return W, sum(i[1]*i[2] for i in it)/W, sum(i[1]*i[3] for i in it)/W, sum(i[1]*i[4] for i in it)/W, sum(i[5] for i in it)
base = M.V13
pasos = [("v13 (control)", dict(base)),
         ("+ motor+reductor reales +1,10 t (x 7,75; z 1,299)", dict(base, dM=1.10)),
         ("+ motor elevado 0,03 m", dict(base, dM=1.10, dz_mot=0.03)),
         ("+ tunel 0,161 t (x 1,38; z 0,66)", dict(base, dM=1.10, dz_mot=0.03, tun_w=0.161)),
         ("+ helices D 1,00 Z 5 +0,040 t (x 1,30; z 0,230)", dict(base, dM=1.10, dz_mot=0.03, tun_w=0.161, hel_w=0.040)),
         ("(margen 15 % SUMA ya incluido arriba en cada paso)", None),
         ("+ corrimiento ancla/cadena 16,0 -> 18,2 (centro fisico A3-118)", dict(M.V14, ancla_x=18.2)),
         ("+ equipos de seguridad 15,0 -> 17,0 (A3-116)", M.V14C)]
P("A4-177 (1) Descomposicion de C1 (plena carga), SOLO sumas de pesos (la hidrostatica con tunel esta en a4_174):")
P(f"{'paso':66s}{'Delta':>8s}{'dDelta':>8s}{'LCG':>8s}{'dLCG':>8s}{'KG':>8s}{'dKG':>8s}")
prev = None
for nm, op in pasos:
    if op is None: P("   " + nm); continue
    W, LCG, TCG, KG, FS = suma(op)
    P(f"{nm:66s}{W:8.3f}{(W-prev[0]) if prev else 0:+8.3f}{LCG:8.3f}{(LCG-prev[1]) if prev else 0:+8.3f}{KG:8.3f}{(KG-prev[3]) if prev else 0:+8.4f}"); prev = (W, LCG, TCG, KG)
mg14 = [x for x in M.items_base(M.V14C) if x[0] == "margen_15"][0][1]; mg13 = [x for x in M.items_base(M.V13) if x[0] == "margen_15"][0][1]
P(f"   margen de diseno 15 % (SUMA): v13 {mg13:.3f} t -> v14 {mg14:.3f} t (+{mg14-mg13:.3f} t sobre motor+tunel+helices 1,30 t); alternativa FIJO (margen v13 3,536 t sin crecer): Delta C1 {suma(M.V14F)[0]:.3f} t")
P("\nA4-177 (2) Bandas (C1 plena, modo SUMA, con corrimientos de equipos):")
for nm, kw in (("motor 1,00 t", dict(dM=1.00)), ("motor 1,24 t (HE 1 750 + ZF)", dict(dM=1.24)), ("motor 1,00 t + tunel 0,112 t", dict(dM=1.00, tun_w=0.112)), ("motor 1,24 t + tunel 0,209 t (extremo)", dict(dM=1.24, tun_w=0.209))):
    op = dict(M.V14C, **kw); W, LCG, TCG, KG, FS = suma(op); P(f"   {nm:44s} Delta {W:.3f} LCG {LCG:.3f} KG {KG:.3f}")
P("\nA4-177 (3) Corrimientos de equipos (efecto sobre LCG de C1; sin lastre): ancla/cadena 0,4 t 16,0 -> 18,2: %+.3f m; seguridad 0,275 t 15,0 -> 17,0: %+.3f m; TAD 0,21 t 10,7 -> 14,5 (NO adoptado, A4-93): %+.3f m" % (
    suma(dict(M.V14, ancla_x=18.2))[1] - suma(M.V14)[1], suma(dict(M.V14, seg_x=17.0))[1] - suma(M.V14)[1], 0.21*(14.5 - 10.7)/34.4))
P(f"   Momento corrido total = {0.4*2.2 + 0.275*2.0:.2f} t.m de 2,73 t.m (vacio del tunel, A3-189) + 0,5 t.m (peso del tunel/helices a popa); asiento C1: v13 +6,7 cm; v14 sin corr. +11,5; con corr. +9,6 cm (0,28 gr <= 0,5 gr).")
# (4) escora peor combinacion (aprox.: GMc de C1 / C5 de a4_174)
RES = json.load(open(os.path.join(H, "salida", "condiciones_v14.json")))["V14C"]
worst = (0, None)
for sani in itertools.product((0.0, 0.5, 1.0), repeat=3):
    for fc in (1.0, 0.10):
        fr = 1.0 if sani[1] > 0 else 0.0
        W, LCG, TCG, KG, FS = suma(M.V14C, fc, fr, fracs=dict(AGUA_DULCE=sani[0], AGUAS_NEGRAS=sani[1], AGUAS_GRISES=sani[2]))
        KM = RES["C1"]["KMt"] if fc == 1.0 else RES["C5"]["KMt"]; GMc = KM - KG - FS/W; esc = math.degrees(math.atan(TCG/GMc))
        if abs(esc) > abs(worst[0]): worst = (esc, (sani, fc, TCG, GMc))
P(f"\nA4-177 (4) Escora estatica: plena carga (C1) {RES['C1']['escora_deg']:+.2f} gr (v13 +0,15); peor de 54 combinaciones (TAD,TAN,TAG; comb 100/10 %): {worst[0]:+.2f} gr con {worst[1][0]}, comb {worst[1][1]:.2f}, TCG {worst[1][2]:+.4f} m, GMc {worst[1][3]:.2f} (aprox.: KMt de C1/C5) (v13 +0,30; criterio <= 1 gr [EST A4]); combustible 100/10 %: I1 {RES['I1']['escora_deg']:+.2f} gr (v13 +3,0) -> consumo alternado obligatorio, sin cambio.")
# (5) izado
P("\nA4-177 (5) Izado (A4-164: cancamo >= 2,5 t): D16 MH 1 624-1 750 kg (RC 1 945) + ZF 2050 A 350 kg = 1,97-2,10 t (RC 2,30 t); +5 % de fluidos [EST] = 2,07-2,42 t < 2,5 t: la cota de A4-164 sigue cubriendo (margen >= 3 % con RC). El motor elevado 0,03 m y el tunel no cambian la carga de izado ni la luz de la viga (1,30 m); la tapa-viga libre pasa de 0,259 (sin elevar) a 0,216 m [A3-190].")
open(os.path.join(H, "salida", "a4_177.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
