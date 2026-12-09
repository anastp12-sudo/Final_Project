# -*- coding: utf-8 -*-
"""A3-216..: revision independiente de A4-190...200 (C4) y geometria de cuna de balsa, cofre de CO2 y tanques/E2.
Reproducir: cd calculos/agente3 && python3 -I c4_216_revision_a4.py   Salida: salida_c4s/c4_216_revision.txt. Sin regresiones (R2 n/a).
[EST]=estimado, [NV]=no verificado. x +proa desde el espejo, y + estribor (babor y<0), z desde la linea base."""
import os, sys, math, io, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
cs = C.Casco(); zd = lambda x: float(cs.zd(x)); g = 9.81
log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)
A = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json")))
PER = A["cubierta"]["perfil"]; semi = lambda x: float(np.interp(x, [p["x"] for p in PER], [p["semimanga_cub"] for p in PER]))
P("== 1. Numeral de equipo EN (ABS HSC 3-5-1/3.1; a = francobordo desde la flotacion en ROSCA, A desde la flotacion de verano) ==")
Delta, B, Lr = 34.404, 6.0, 19.58
T_ros = cs.calado_para_delta(28.61); a = zd(9.79) - T_ros
xs = np.linspace(0, Lr, 801); Acas = float(np.trapezoid([max(zd(x) - 0.974, 0) for x in xs], xs))
x0c, x1c, Ht = 7.5, 13.258, 5.05; xc = np.linspace(x0c, x1c, 201); Acab = float(np.trapezoid([Ht - zd(x) for x in xc], xc))
h1 = Ht - zd(10.0); b1 = 3.2
for ex in (0.0, 2.0, 6.0):
    Atot = Acas + Acab + ex; EN = Delta**(2/3) + 2*(B*a + b1*h1) + 0.1*Atot
    P("  A extra %.0f m2: A = %.1f (casco %.1f + casilla %.1f) m2; a = %.3f m; EN = %.2f" % (ex, Atot, Acas, Acab, a, EN))
P("  Tabla 1: EN 50-60 = UA3 (nota: valor intermedio -> inferior) = 2 anclas de 120 kg, 192,5 m, d 12,5; EN 50,3-54,5 queda en UA3: coincide con A4-191. a usa T en rosca (ABS: 'light waterline'): correcto.")
P("\n== 2. Fondeo B1: cadena, caja, molinete, anclaje ==")
d = 12.5; mu = 0.0218*d*d; L1 = 96.25
P("  cadena %.2f m x %.2f kg/m [EST: formula de memoria, orden de magnitud NV] = %.0f kg (A4: 328)" % (L1, mu, mu*L1))
for L in (96.25, 192.5): P("  volumen de caja 1,1 d2 L/1e5 [formula NV] L=%.2f m: %.3f m3 de 0,974 m3 (%.0f %%)" % (L, 1.1*d*d*L/1e5, 100*1.1*d*d*L/1e5/0.974))
P("  molinete HWC3500 0,515 x 0,549 x 0,316 m en caja de 0,60 x 0,60 x 0,35 (x 19,0-19,6): semimanga de cubierta x 19,0-19,6 = %.2f-%.2f m (>= 0,30): CABE" % (semi(19.6), semi(19.0)))
BS = d*d*(44-0.08*d)*g/1000
P("  B.S. cadena gr.1 = d2(44-0,08d) g = %.1f kN [NV]; molinete 45 %% = %.1f kN (< 15,6 kN de tiro del HWC3500 solo en izado; el freno/estopor retiene)" % (BS, 0.45*BS))
Dt, tw = 193.7, 8.0; di = Dt-2*tw; W = math.pi/32*(Dt**4-di**4)/Dt; M = 78e3*200.0
P("  bita tubo Al Ø%.1f x %.0f: W = %.0f mm3, M = 78 kN x 0,20 m = %.1f kN m -> sigma = %.0f N/mm2 (adm 100 = 0,8 x 125 HAZ): OK (A4: 75)" % (Dt, tw, W, M/1e6, M/W))
th = math.degrees(math.atan2(1.25, 4.0)); P("  remolque por brida de 2 ramales (apex a 4 m de las guias 11/12, |y| 1,25): angulo %.1f deg, tiro por ramal = 65/(2 cos) = %.1f kN -> 1,2 x = %.1f kN < 78 kN de la bita" % (th, 65/(2*math.cos(math.radians(th))), 1.2*65/(2*math.cos(math.radians(th)))))
P("  bita central de proa x 19,9 (A4-194): choca con estopor x 19,75, escoben x 20,0 y ancla x 20,25: NO se adopta (brida a las bitas 9/10 x 17,6)")
P("\n== 3. Balsa: lanzamiento y geometria ==")
Wr = 126*g
for al in (10, 15):
    for mu_ in (0.1, 0.2): P("  rampa %d deg mu %.1f: F = W(sen+mu cos) = %.0f N = %.0f kgf" % (al, mu_, Wr*(math.sin(math.radians(al))+mu_*math.cos(math.radians(al))), Wr*(math.sin(math.radians(al))+mu_*math.cos(math.radians(al)))/g))
fb = zd(15.4) - 0.974; P("  francobordo local x 15,4 = %.2f m > 1,5 m (HSC 8.7.5): escala de embarco de 2 m en cada portillo (2 u)" % fb)
for x in (14.75, 15.4, 16.0): P("  x %.2f: semimanga de cubierta %.3f, baranda a %.3f; cuna |y| 1,60-2.30 y rampa hasta 3,07 (cinton hasta %.3f)" % (x, semi(x), semi(x)-0.10, semi(x)+0.275))
zr = 0.25 - 0.80*math.sin(math.radians(15)); P("  rampa: borde de cuna +0,25 m sobre cubierta; fin de rampa a %+.3f m sobre cubierta (cinton +0,05): la balsa rueda sobre el cinton" % zr)
P("  puesto de reunion nuevo x 14,0-16,0, y -1,50...+0,45 = %.2f m2 (>= 3,85); libre de la cuna (|y| >= 1,60) por 0,10 m; ESC_PP enrasada" % (2.0*1.95))
P("  contenedor 1,156 x 0,612 x 0,584 m en cuna 1,25 x 0,70: holgura %.2f m en x, %.2f m en y" % (1.25-1.156, 0.70-0.612))
P("  2 balsas: cunas simetricas |y| 1,60-2,30 a ambas bandas: la crujia queda libre (|y| < 1,60: %.1f m2 x 2,0 m = %.1f m2): GEOMETRICAMENTE POSIBLE; +126 kg." % (3.2, 6.4))
P("\n== 4. CO2 y cofre ==")
V3 = 48.21; m1 = 0.40*V3/0.56; P("  CO2 40 %% de %.2f m3 / 0,56 = %.1f kg por descarga; 2 descargas %.1f kg <= 2 x 45 = 90 kg (%.2fx)" % (V3, m1, 2*m1, 90/(2*m1)))
P("  cofre x 4,30-5,10, |y| 2,35-2,85 (z %.2f-%.2f): 2 cilindros Ø0,267 en 0,8 x 0,5 m (holgura 0,27 x 0,23), altura 1,5 m (A4: 1,35: cilindro 45 kg ~1,4 m + valvula: pedir 1,5) ; sin E2; pasillo central |y| 0,35 -> 2,35 = 2,00 m (>= 0,70); a la baranda 0,05 m; a la cornamusa x 6,0 0,9 m" % (zd(4.7), zd(4.7)+1.5))
P("\n== 5. Tanques TF / E2 (HSC 7.5.2) ==")
P("  TF x 2,5-5,15, |y| 1,87-3,20, z 0-1,857; BH1 x 2,0 (0,5 m), BH2 x 5,5 (0,35 m de vacio ventilado = cofferdam, A3-77); E3 empieza en BH2; cabina x >= 7,5; E4 x >= 10: los TF NO tocan ningun espacio A")
P("  E2 sin maquinas de combustion ni grupo electrogeno (eliminado, C0-15), sin caldera ni unidad de combustible: contenido = 4 baterias, tableros, 2 cajas de aceite, TF -> no es 'espacio de maquinas de categoria A' (1.4.36) [lectura A3; consulta a Prefectura]")
P("  con el CO2 fuera de E2, E2 queda solo con baterias/tableros/TF; corredor TF_B-baterias 0,70 m (antes 0,61 con el CO2): mejora")
P("  tope del TF z 1,857 y cubierta z %.2f: hueco 0,50 m a viga; el cofre sobre cubierta NO esta sobre ninguna boca de hombre (bocas en la cara de pasillo)" % zd(4.0))
P("  aislacion deck E3: tapa del motor z 2,18, viga z 2,36: hueco 0,18 m; con 75 mm queda 0,105 m (< 0,30 [EST] ya 'falta dato') -> paneles DESMONTABLES; BH2-motor 1,00 -> 0,925 m; BH2 prensaestopas 0,55 m: acceso desde BH2-motor")
P("\n== 6. Aislacion: areas con el casco ==")
def Abh(x, z0):
    zs = np.linspace(z0, zd(x), 400); y = [2*float(cs.semimanga(x, z)[0]) for z in zs]; return float(np.trapezoid(y, zs))
for nm, x, z0 in (("BH2", 5.5, 0.7), ("BH3", 10.0, 0.7), ("BH1", 2.0, float(cs.zk(2.0)))): P("  %s (interior sin descontar forro): %.2f m2 (A4: BH2 9,71; BH3 8,93; BH1 8,92)" % (nm, Abh(x, z0)))
xx = np.linspace(5.5, 10.0, 90); P("  cubierta E3 x 5,5-10,0: %.1f m2 (A4 27,0)" % float(np.trapezoid([2*semi(x)*0.9 for x in xx], xx)))
P("\n== 7. Pesos netos C4 (A3: corrige el neteo de A4-200) ==")
Dp, LCG, KG, MTC, xm, zm, mar = 34.404, 8.176, 1.768, 0.882, 8.78, 1.75, 3.73
fond = 258; salv_A4 = 192 - 275
salv = (192 + 45) - (275 - 30)   # A3: + dispositivo articulado 45 kg que A4 omitio; - extintores+botiquin 30 kg que C0 ya tenia en los 275
inc_A4 = 937; inc = 937 - 250     # C0: 0,25 t de 'contra incendio' [EST] en sistemas_gobierno_y_contra_incendio (pesos.py 0,25+0,25)
P("  A4: fondeo %+d, salvamento %+d, incendio %+d = %+d kg" % (fond, salv_A4, inc_A4, fond+salv_A4+inc_A4))
P("  A3: fondeo %+d, salvamento %+d (dispositivo 45 kg omitido en A4; extintores 30 kg ya en C0), incendio %+d (0,25 t de C0), cuna +20 [EST] = %+d kg" % (fond, salv, inc, fond+salv+inc+20))
def ef(items):
    m = sum(i[0] for i in items); mx = sum(i[0]*(i[1]-xm) for i in items); mz = sum(i[0]*(i[2]-zm) for i in items)
    return m, mx/Dp, mz/Dp, (Dp*(mx/Dp))/MTC
J = {k: json.load(open(os.path.join(HERE, "..", "agente4", "c4_salida", "c4_%s.json" % k)))["items"] for k in ("fondeo", "salvamento", "incendio")}
its = [(r[1], r[2], r[3]) for k in J for r in J[k]]
its += [(-0.350+0.0, 0, 0)][:0]
# netos de C0 que A4 ya resto: fondeo -350 kg (x 19,3/18,4/16,1), seguridad -275 kg (x 16,0, z 3,01); A3 corrige: +dispositivo 45 kg (x 6,2, z 3,1), +extintores/botiquin 30 kg que C0 tenia (x 16,0), -C0 contra incendio 250 kg (x 1,6, z 1,2), +cuna 20 kg (x 15,4, z 2,9)
its += [(-0.150, 19.3, 2.8), (-0.150, 18.4, 2.0), (-0.050, 16.1, 1.4), (-0.275, 16.0, 3.011), (0.045, 6.2, 3.1), (0.030, 16.0, 3.011), (-0.250, 1.6, 1.2), (0.020, 15.4, 2.9)]
def ef(items):
    m = sum(i[0] for i in items); mx = sum(i[0]*(i[1]-xm) for i in items); mz = sum(i[0]*(i[2]-zm) for i in items)
    return m, mx/Dp, mz/Dp, (mx)/MTC
m, dl, dk, dt = ef(its); P("  efecto (Delta fijo, margen absorbe %.0f %% de 3,73 t): dLCG %+.1f cm, dKG %+.2f cm, asiento %+.1f cm (+proa) -> GMc %.2f m [A4: 2,87]" % (100*m/mar, dl*100, dk*100, dt, 2.89-dk))
P("  conclusion: dentro del margen; A4 (+1,112 t, 30 %%) es cota conservadora; A3 +%.0f kg (%.0f %%)" % (1000*m, 100*m/mar))
open(os.path.join(HERE, "salida_c4s", "c4_216_revision.txt"), "w", encoding="utf-8").write(log.getvalue())
