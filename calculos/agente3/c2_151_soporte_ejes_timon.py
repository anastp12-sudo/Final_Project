"""A3-151 (C2.3.1 / C2.6.2): geometria PRELIMINAR de linea de ejes, soporte (arbotante), cojinetes y timon. Sin regresiones (R2 n/a); formulas de predimensionado con fuente [NV].
Reproducir: python3 c2_151_soporte_ejes_timon.py -> salida_c2/soporte_ejes_timon_151.txt/.json. SI; x desde espejo, y + estribor, z desde linea base.
Entradas: hub (1,30; 1,75; 0,152), D 0,90, brida (6,5; 1,10; 0,8688), 551 kW @ 850 rpm (C0 v13 / A4-30), casco.py. Gerr F19: punta-timon 0,15 D; punta-skeg/soporte 0,3 D; punta-casco 0,15-0,20 D; entre helices 0,5 D."""
import os, sys, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x))
zh = lambda x, y: zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
L = []
def P(s=""): print(s); L.append(s)
H = np.array([1.30, 1.75, 0.152]); F = np.array([6.5, 1.10, 0.8688]); D = 0.90
d = F - H; L3 = float(np.linalg.norm(d)); u = d / L3; eps3 = math.degrees(math.asin(u[2]))
pt = lambda s: H + u * s
P("A3-151 | Linea de ejes, arbotante y timon (preliminar). Eje: hub %s -> brida %s; L3 %.3f m; eps 3D %.2f gr; plan (toe-out) %.2f gr" % (H.tolist(), F.tolist(), L3, eps3, math.degrees(math.atan2(abs(d[1]), d[0]))))
# salida del eje por el fondo
s_exit = None
for s in np.linspace(0, L3, 3000):
    p = pt(s)
    if p[2] >= zh(p[0], p[1]): s_exit = s; break
pe = pt(s_exit); P("Salida del eje por el fondo (eje sobre el forro): s %.3f m desde el hub, x %.2f y %.2f z %.3f (A3: x 4,50). Tramo expuesto = %.2f m = %.0f d (d 0,080)" % (s_exit, pe[0], pe[1], pe[2], s_exit, s_exit / 0.080))
# ---------------- diametro de eje (formula de sociedades de clasificacion, de memoria del agente; [NV] fuente en fuentes/)
PkW, n = 551.0, 850.0
P("\nDiametro minimo del eje de cola (predimensionado) d = F k (P/n * 560/(Rm+160))^(1/3) [mm; P kW; n rpm; Rm MPa; F 100 (diesel con reductor), k 1,0 (macizo)]  -- [NV: formula tipo IACS UR M68 / reglas de clase, NO esta en fuentes/: pedido a A2; resultado preliminar]")
for Rm in (500, 600, 700):
    for F_ in (95, 100):
        P("   Rm %d MPa, F %d: d = %.1f mm" % (Rm, F_, F_ * (PkW / n * 560.0 / (Rm + 160.0)) ** (1 / 3)))
d_sh = 0.080; T = PkW * 1e3 / (n * 2 * math.pi / 60); tau = 16 * T / (math.pi * d_sh ** 3)
P("Adoptado preliminar (propuesta): d = 80 mm (Rm >= 600 MPa, F 100: 78,1 mm). Par en la helice %.2f kN.m; tension de corte nominal %.1f MPa (Rm 600: %.0f %% de Rm/ (sin factores de concentracion)). Material: acero inox. dúplex/Aquamet [EST]." % (T / 1e3, tau / 1e6, 100 * tau / 1e6 / 600))
# ---------------- apoyos y velocidad critica lateral
E_, rho = 200e9, 7850.0; I = math.pi * d_sh ** 4 / 64; A = math.pi * d_sh ** 2 / 4; mp = rho * A
def n_crit(Ls): return (math.pi / Ls) ** 2 * math.sqrt(E_ * I / mp) * 60 / (2 * math.pi)      # apoyado-apoyado, sin masa agregada [rpm]
P("\nVelocidad critica lateral (viga apoyada-apoyada, EI %.3g N.m2, m' %.1f kg/m; sin helice ni acople: cota superior [EST]); criterio de trabajo: n_c >= 1,4 n_op = %.0f rpm [EST, sin fuente]; L max = %.2f m" % (E_ * I, mp, 1.4 * n, math.pi / math.sqrt(1.4 * n * 2 * math.pi / 60 / math.sqrt(E_ * I / mp))))
SEC = [("S0 C0 v13: arbotante x 2,40 + pasacasco x 4,50", 2.40), ("S1 arbotante pegado a la helice (0,3 D axial)", None)]
# arbotante junto a la helice: cojinete 4 d (0,32 m) con su cara de popa a 0,10 (maza) + 0,3 D de la maza
s_aft = 0.10 + 0.3 * D; s_c = s_aft + 2.0 * d_sh * 2     # centro del cojinete (4 d de largo): s_aft + 0,16
s_c = s_aft + 0.16
res = {}
for nom, x_arb in SEC:
    if x_arb is None: sa = s_c; xa = pt(sa)[0]
    else: sa = (x_arb - H[0]) / u[0]; xa = x_arb
    vano = s_exit - sa; over = sa - 0.0
    P("  %-52s: x arbotante %.2f (s %.2f); voladizo helice-cojinete %.2f m = %.1f d; vano arbotante-pasacasco %.2f m = %.0f d; n_c(vano) = %.0f rpm = %.2f n_op" % (nom, xa, sa, over, over / d_sh, vano, vano / d_sh, n_crit(vano), n_crit(vano) / n))
    res[nom] = dict(x=xa, s=sa, vano=vano, voladizo=over, nc=n_crit(vano))
# apoyo intermedio: un 2do arbotante/chumacera en el vano
sa = s_c
for k_ in (2, 3):
    vano = (s_exit - sa) / k_
    P("  Con %d vanos iguales entre el arbotante (s %.2f) y el pasacasco: vano %.2f m = %.0f d; n_c %.0f rpm = %.2f n_op -> %s" % (k_, sa, vano, vano / d_sh, n_crit(vano), n_crit(vano) / n, "cumple 1,4 n_op" if n_crit(vano) >= 1.4 * n else "no cumple"))
# frecuencia del voladizo con masa de la helice
mh = 55.0
Lv = s_c - 0.0
f_v = math.sqrt(3 * E_ * I / (Lv ** 3 * (mh + 0.236 * mp * Lv))) * 60 / (2 * math.pi)
P("  Voladizo helice-cojinete %.2f m con helice %.0f kg [EST, sin ficha; bronce 5 palas Ø 0,90] y apoyo rigido: n_c %.0f rpm = %.1f n_op (cota alta: el apoyo no es rigido; A4/C5 con el peso real)" % (Lv, mh, f_v, f_v / n))
# ---------------- geometria del arbotante (pata unica "I")
ps = pt(s_c)
zfs = zh(ps[0], ps[1]); P("\nArbotante S1: centro del cojinete en x %.2f y %.2f z %.3f; fondo del casco sobre el eje z %.3f -> altura del brazo (eje-fondo) %.3f m = %.2f D; barrel largo 4 d = 0.32 m, OD 0.15 m [EST, A4: 0,15]; espesor del brazo 0,15 [EST], cuerda >= 0,40 m (t/c 0,12-0,15 hacia el casco)" % (ps[0], ps[1], ps[2], zfs, zfs - ps[2], (zfs - ps[2]) / D))
P("  (ancla estructural: refuerzo de fondo en la cuaderna 2-4 -> C3 [NV]; 2 pernos + brida de fundicion/soldado: C3). Distancia del arbotante al plano de la helice: axial %.2f m = %.2f D (Gerr F19 0,3 D: lectura axial)" % (s_c - 0.10 - 0.0, (s_c - 0.10) / D))
# ---------------- timon
P("\nTimones (1 por linea, detras de cada helice, en el chorro): C0 x mecha 0,40 m, y +-1,75.")
x_top_disc = H[0] - (D / 2) * math.sin(math.radians(eps3))                 # punta de pala superior = punto del disco mas a popa
zb_r = H[2] - D / 2                        # fondo del timon = punta inferior de la helice (no mas calado que la helice)
for xs, cch in ((0.40, 0.40), (0.75, 0.40)):
    z_hull = zh(xs, 1.75); span = z_hull - zb_r; A_r = span * cch
    xLE = xs + 0.25 * cch; xTE = xs - 0.75 * cch
    gap = x_top_disc - xLE
    P("  mecha x %.2f, cuerda %.2f m (compensacion 25 %% [EST]): borde de ataque x %.2f, de fuga x %.2f; fondo del casco en la mecha z %.3f, fondo del timon z %.3f -> envergadura %.2f m (%.2f D), area %.3f m2 (%.1f %% de Lw*T = %.1f m2), alargamiento %.1f; huelgo punta de pala-borde de ataque %.2f m = %.2f D (Gerr 0,15 D = %.3f m: %s)" % (xs, cch, xLE, xTE, z_hull, zb_r, span, span / D, A_r, 100 * A_r / (19.5 * 0.98), 19.5 * 0.98, span / cch, gap, gap / D, 0.15 * D, "cumple" if gap >= 0.15 * D else "NO cumple"))
P("  Referencia de area: 1,5-2,5 %% de Lw*T = %.2f-%.2f m2 por timon [orden de magnitud; sin fuente en fuentes/: pedido A2]; 2 timones: cada uno en el chorro de su helice (envergadura ~ D)." % (0.015 * 19.5 * 0.98, 0.025 * 19.5 * 0.98))
P("  Espejo (rake 4 gr): en z 0 esta en x %.3f; TE de la opcion x 0,40 con cuerda 0,40: %.2f (a ras del espejo)." % (0.98 * math.tan(math.radians(4)), 0.40 - 0.75 * 0.40))
# distancias entre helices y a la quilla
P("\nOtras claras: punta-punta entre helices %.2f m = %.1f D (Gerr 0,5 D = %.2f m: cumple); eje a eje %.2f m; punta interior-crujia %.2f m = %.2f D; punta exterior - pantoque (y chine %.2f en x %.2f): %.2f m" % (2 * H[1] - D, (2 * H[1] - D) / D, 0.5 * D, 2 * H[1], H[1] - D / 2, (H[1] - D / 2) / D, hc(H[0]), H[0], hc(H[0]) - (H[1] + D / 2)))
P("  Skeg/quilla central: no hay (V a crujia): la 'clara a skeg/soporte 0,3 D' de Gerr se aplica al arbotante; hay 1,30 m a crujia (1,44 D).")
json.dump(dict(s_exit=s_exit, exit=pe.tolist(), eps3=eps3, s_c=s_c, strut=ps.tolist(), x_disc_top=x_top_disc, res=res, d_sh=d_sh, T=T), open(os.path.join(OUT, "soporte_ejes_timon_151.json"), "w"), indent=1)
open(os.path.join(OUT, "soporte_ejes_timon_151.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
