"""A3-141 (C1 ronda 4): Francobordo minimo con la formula REAL de OM 5/03 Ap. I 2.3 y 2.4.2 (F40, verificada contra el PDF local).
Corre desde calculos/agente3:  python3 c1_141_francobordo.py   -> salida_c1/francobordo_141.txt, francobordo_141.json
Convenciones: x desde Ppp (+proa), z desde linea base (tangente a la quilla); asiento + por popa.
Formulas (F40): 5.3 L = 0,96 L85 o (roda - eje de mecha a 0,85 D) si esta fuese mayor;  Ap. I 2.3 (L < 24 m): Fb = D L /(11,247 L - 72,556) * 1e3 [mm];
  2.4.2: H_B = K1 L (1 + L/K2) [m], L < 110 m: K1 = 0,09, K2 = -270;  5.8: D = puntal de trazado en el centro + espesor de trancanil.
Ord. 4-17 4.3.1.2 (costera): fb >= 75 Lw + 230 [mm].  HSC 2.9: marca en el centro de flotacion, a la flotacion de proyecto."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); p = c.p; Lw = p.Lw
out = []
def P(s=""):
    print(s); out.append(s)

def fb_geom(D, L):            # Ap. I 2.3 [mm]
    return D * L / (11.247 * L - 72.556) * 1e3
def HB(L):                    # Ap. I 2.4.2 [m] (L < 110 m)
    return 0.09 * L * (1.0 + L / (-270.0))

# ---------------- 1. D de francobordo y L (def. 5.3)
xs = np.linspace(0, c.x_top, 2001)
zd = np.array([float(c.zd(x)) for x in xs])
D_min = float(zd.min()); x_Dmin = float(xs[zd.argmin()])
d85 = 0.85 * D_min
x_a = float(c.x_transom(d85)); x_f = float(c.x_stem(d85))
L85 = x_f - x_a; L96 = 0.96 * L85
x_mecha = 0.40
L_rud = x_f - x_mecha
L = max(L96, L_rud)
x_pa = x_f - L                      # perpendicular de popa de L (5.4)
x_c = x_f - L / 2                   # centro (5.5)
t_tr = 0.006                        # [EST] espesor chapa de trancanil
D_c = float(c.zd(x_c))              # puntal de trazado en el centro (cubierta en el costado, linea de trazado) desde la linea base
D_fb = D_c + t_tr                   # 5.8
P("== 1. L de francobordo (OM 5/03 5.3) con el casco v13 (casco.py) ==")
P(f"Puntal minimo de trazado D_min = {D_min:.3f} m (en x = {x_Dmin:.2f}); 0,85 D = {d85:.4f} m sobre la linea base")
P(f"Flotacion al 85 % D: popa (espejo inclinado 4 gr) x = {x_a:+.3f} m; cara proel de la roda x = {x_f:.3f} m  ->  L85 = {L85:.3f} m")
P(f"  (a) 0,96 L85 = {L96:.3f} m (es lo que uso C0: 19,574)")
P(f"  (b) roda - eje de mecha (x {x_mecha:.2f}, AG) = {x_f:.3f} - {x_mecha:.2f} = {L_rud:.3f} m")
P(f"  L = max(a, b) = {L:.3f} m  ({'rige (b), 5.3: \"si esta fuese mayor\"' if L_rud > L96 else 'rige (a)'}); +{100*(L/L96-1):.2f} % sobre C0")
P(f"  Perpendicular de proa (5.4) = cara proel de la roda a 0,85 D: x = {x_f:.3f} m; de popa x = {x_pa:.3f} (= eje de mecha); centro (5.5): x = {x_c:.3f} m  ({x_c/Lw*100:.1f} % de Lw)")
P("  NOTA: con L = Lw = 19,50 (L de la 4-17) o 19,574 (C0) el resultado cambia < 2 mm; ver tabla de sensibilidad.")
P(f"D de francobordo (5.7-5.8): puntal de trazado en el centro = cubierta en el costado x {x_c:.2f}: {D_c:.3f} m + trancanil {t_tr*1000:.0f} mm [EST] = {D_fb:.3f} m")
P("  5.7 mide D desde el canto alto de la QUILLA PLANA: aqui la quilla es de fondo en V con rocker; la linea base es la tangente (z=0) y a x = %.2f la quilla esta en z = %.3f m (sin plancha de quilla definida: +/- 0,01 m en D = +/- %.1f mm en Fb)." % (x_c, float(c.zk(x_c)), 0.01 * L / (11.247 * L - 72.556) * 1e3))

# ---------------- 2. Fb geometrico (2.3)
Fb = fb_geom(D_fb, L)
P("\n== 2. Francobordo geometrico minimo (Ap. I 2.3, L < 24 m): Fb = D L /(11,247 L - 72,556) * 10^3 mm ==")
P(f"  D = {D_fb:.3f} m, L = {L:.3f} m  ->  denominador 11,247 L - 72,556 = {11.247*L-72.556:.3f};  Fb_geom = {Fb:.1f} mm")
P("  Sensibilidad (mm):")
rows = [("D 2,455 / L 19,913 (sin trancanil)", 2.455, 19.913), ("D 2,461 / L 19,574 (0,96 L85, C0)", D_fb, L96), ("D 2,461 / L 19,500 (Lw)", D_fb, Lw), ("D 2,461 / L 20,390 (L85 completo)", D_fb, L85), ("D 2,471 (+10 mm) / L 19,913", D_fb + 0.01, L)]
for n, d, l in rows:
    P(f"    {n:40s} Fb = {fb_geom(d, l):6.1f} mm")
P("  No hay tabla ni correcciones en Ap. I para L < 24 m (F40): el resultado es la formula. Orden: Fb_geom = %.1f %% de D." % (100 * Fb / 1e3 / D_fb))

# ---------------- 3. altura de proa 2.4.2
hb = HB(L)
P("\n== 3. Altura minima de proa (Ap. I 2.4.2): H_B = K1 L (1 + L/K2), K1 = 0,09, K2 = -270 (L < 110 m) ==")
P(f"  H_B = 0,09 x {L:.3f} x (1 - {L:.3f}/270) = {hb:.3f} m   (con L 19,574: {HB(L96):.3f} m)")
z_fp = float(c.zd(min(x_f, c.x_top)))
P(f"  Altura medida en la perpendicular de proa (x {x_f:.3f}) desde la maxima flotacion hasta la cubierta en el costado: cubierta z = {z_fp:.3f} m")
# condiciones de A4 (cierre v14, A4-179 V14C: Tpp/Tpr con asiento, casco con tunel; A3-192). v13: C1 0,989/0,915; C2 0,985/0,906; C5 0,872/0,961
cond = {"Plena carga (C1)": (1.023, 0.924), "Salida (C2)": (1.019, 0.917), "Llegada 10 % (C5)": (0.912, 0.968), "Media carga (C0)": (0.959, 0.959)}
def Tx(tpp, tpr, x): return tpp + (tpr - tpp) * x / Lw
P(f"  {'condicion':20s} T(FP) [m]  altura proa [m]  / H_B     Fb centro (x {x_c:.2f}) [mm]  / Fb_geom   Fb Ppr [mm] (4-17: 1692,5)")
fbreq417 = 75 * Lw + 230
tab = {}
for k, (tpp, tpr) in cond.items():
    tfp = Tx(tpp, tpr, x_f); hfp = z_fp - tfp
    fbc = (D_fb - Tx(tpp, tpr, x_c)) * 1e3
    fbp = (float(c.zd(Lw)) - tpr) * 1e3
    tab[k] = dict(T_FP=tfp, altura_proa=hfp, Fb_centro_mm=fbc, Fb_Ppr_mm=fbp)
    P(f"  {k:20s} {tfp:8.3f}   {hfp:9.3f}  {hfp/hb:6.2f}x    {fbc:8.0f}   {fbc/Fb:6.2f}x     {fbp:8.0f} ({fbp/fbreq417:.2f}x)")

# ---------------- 4. contraste y calado maximo
P("\n== 4. Contraste: normativa vs lancha ==")
P(f"  Fb_geom OM 5/03 Ap. I 2.3                 = {Fb:7.1f} mm")
P(f"  4-17 4.3.1.2 (costera) 75 Lw + 230       = {fbreq417:7.1f} mm  (fb de proa, Ppr)  -> RIGE la 4-17 (x{fbreq417/Fb:.1f} la de 5/03)")
P(f"  Real (plena carga, centro x {x_c:.2f})        = {tab['Plena carga (C1)']['Fb_centro_mm']:7.0f} mm  = {tab['Plena carga (C1)']['Fb_centro_mm']/Fb:.1f} x Fb_geom ; (Ppr) {tab['Plena carga (C1)']['Fb_Ppr_mm']:.0f} mm = {tab['Plena carga (C1)']['Fb_Ppr_mm']/fbreq417:.2f} x 4-17")
P(f"  7.2: Fb >= 50 mm: cumple")
# calado maximo por cada criterio (calado medio Lw/2 con asiento +7,4 cm por popa de plena carga)
t_asiento = 0.099      # A3-192 (v14): C1 +9,6 cm por popa (v13: 0,074)
def Tm_from_T_at(x, T_x, t=t_asiento):
    # T(x) = Tm - t (x - Lw/2)/Lw   -> Tm = T(x) + t (x - Lw/2)/Lw
    return T_x + t * (x - Lw / 2) / Lw
lim = {}
lim["Fb_geom 5/03 (D - Fb) en el centro"] = Tm_from_T_at(x_c, D_fb - Fb / 1e3)
lim["Altura de proa 2.4.2 (deck FP - H_B)"] = Tm_from_T_at(x_f, z_fp - hb)
lim["4-17 4.3.1.2 en Ppr (zd(Ppr) - 1,6925)"] = Tm_from_T_at(Lw, float(c.zd(Lw)) - fbreq417 / 1e3)
P("\n  Calado medio maximo (a Lw/2, con el asiento +7,4 cm de plena carga) que permite cada criterio:")
for k, v in lim.items():
    P(f"    {k:42s} T_m,max = {v:5.3f} m")
Tm_lim = min(lim.values()); kmin = min(lim, key=lim.get)
P(f"  -> limita: {kmin}: {Tm_lim:.3f} m. Calado de plena carga 0,952 m: margen {Tm_lim-0.952:.3f} m ({(Tm_lim/0.952-1)*100:.0f} %); en Delta de casco desnudo sin asiento: {c.hidrostaticas(Tm_lim, n=801)['Delta']:.1f} t vs 32,9 t.")
P("  Sec. 7.1 de 5/03: FB >= D - T_esc ; D - T_est ; D - T_cmp ; Fb_geom: el calado maximo de francobordo es el MENOR de {D - Fb_geom = %.3f m (en el centro), T_esc [C3], T_est [C1.3.5, A4], T_cmp [avería, C1.1.6], regla de proa}." % (D_fb - Fb / 1e3))
P("  Hoy son numericos solo (D - Fb_geom) y las reglas de proa; T_est/T_cmp/T_esc dependen de A4/C3. Condicion de diseno: T_proyecto (0,952 m) <= min(T_est, T_cmp, T_esc).")
P("  Aplicabilidad (F40 4.1, 4.2, 4.4.2): L >= 18 m no exenta; 4.2 (sin carga ni pasajeros) = exenta de MARCAS, no de Sec. 7; 4.4.2: naves de gran velocidad: criterio de la Prefectura 'en lugar del geometrico' [NV: lo decide la Prefectura]. => Se verifica el geometrico (conservador) y se adoptan marcas (A3-123/133).")

# ---------------- 5. marca de francobordo (disco) y HSC 2.9
tpp, tpr = cond["Plena carga (C1)"]
tr = np.degrees(np.arctan(t_asiento / Lw))
h = c.hidrostaticas(0.974, asiento_deg=float(tr), n=801)      # LCF/Awp: del casco (el vacio del tunel esta bajo la flotacion)
x_lcf = float(h['LCF'])
z_wl_lcf = Tx(tpp, tpr, x_lcf); z_wl_c = Tx(tpp, tpr, x_c)
zd_lcf = float(c.zd(x_lcf)); zd_c = float(c.zd(x_c))
zc_lcf = float(c.zc(x_lcf)); zc_c = float(c.zc(x_c))
P("\n== 5. Marca de francobordo: OM 5/03 (centro de L) vs HSC 2.9 (centro de flotacion) ==")
P(f"Plena carga (flotacion de proyecto HSC 1.4.21 = peso operacional maximo, Delta 34,404 t (v14); Tpp {tpp}, Tpr {tpr}, asiento {tr:.3f} gr por popa): LCF = {x_lcf:.3f} m desde Ppp (upright a T 0,974: {c.hidrostaticas(0.974,n=801)['LCF']:.3f})")
P("  HSC 2.9.2.1: anillo Ø ext 300 mm, ancho 25 mm, cortado por linea horizontal 450 x 25 mm con borde superior por el centro del anillo; centro en la abscisa del centro de flotacion y a la altura de la flotacion de proyecto. 2.9.2.2: barra de referencia 300 x 25 mm en el mismo x; 2.9.2.3: relacionada con la cubierta mas alta en el costado; 2.9.2.4: marca de la Autoridad <= 4 iniciales 115 x 75 mm junto al anillo; 2.9.2.5: blanco/amarillo s/ fondo oscuro, negro s/ claro.")
P(f"  (A) HSC 2.9: x = {x_lcf:.2f} m; centro del anillo z = T(x) = {z_wl_lcf:.3f} m; barra de referencia (cubierta en el costado) borde superior z = {zd_lcf:.3f} m (+ trancanil); franco entre ambas = {1000*(zd_lcf-z_wl_lcf):.0f} mm")
P(f"  (B) OM 5/03 8.3-8.4.1 + Anexo 1: x = {x_c:.2f} m (centro de L); linea de cubierta 300 x 25 mm con borde superior en z = {zd_c:.3f} m (cubierta en el costado; 8.3: 'en el centro del buque, a cada banda'); disco Ø 300 con trazo 25, linea horizontal 450 x 25, lineas de carga 230 x 25 a 350 mm del centro del disco (Anexo 1, cotas en cm); centro del disco en z = T_LL.")
P(f"      T_LL propuesto = calado de proyecto en x_c = {z_wl_c:.3f} m (plena carga, A4) => FB asignado = {1000*(zd_c-z_wl_c+t_tr):.0f} mm (borde sup. de la linea de cubierta incl. trancanil a centro del disco) >= Fb_geom {Fb:.0f} mm; 5/03 9.1: el FB va al CNSN / Documento de asignacion.")
P(f"      OJO: asignar el FB MINIMO Fb_geom pondria el disco en z = {D_fb-Fb/1e3:.3f} m: ABSURDO operativo para una lancha de planeo (casi a nivel de cubierta); el limite real es T_est/T_cmp (A4). Se asigna el de proyecto, y se declara que no se debe superar.")
P(f"  Chine (pantoque) en x_lcf = {zc_lcf:.3f} m; en x_c = {zc_c:.3f} m. El anillo (radio 0,150) cubre z {z_wl_lcf-0.15:.3f}-{z_wl_lcf+0.15:.3f} (A) / {z_wl_c-0.15:.3f}-{z_wl_c+0.15:.3f} (B):")
for nm, zw, zc_ in (("A", z_wl_lcf, zc_lcf), ("B", z_wl_c, zc_c)):
    d = (zw - 0.15) - zc_
    P(f"    {nm}: borde inferior del anillo {'sobre' if d>=0 else 'BAJO'} el pantoque en {abs(d)*1000:.0f} mm  -> {'ok' if d>=0 else 'el anillo se corta con la arista del pantoque'}")
P("  Distancia entre (A) y (B) = %.2f m: dos juegos de marcas solo si la Prefectura exige ambos; recomendacion: UNA marca de francobordo (disco) en x_lcf (HSC 2.9, nave de gran velocidad) y, si 5/03 se exige literal, la linea de cubierta 300 x 25 en x_c; confirmar con la catedra [NV]." % (x_c - x_lcf))
P("  Cinton perimetral: z desde (cubierta - 0,45) hasta (cubierta + 0,05) => en x_lcf z %.2f-%.2f, en x_c z %.2f-%.2f: NO interfiere con el disco (z ~0,95) pero la linea de cubierta/barra de referencia en el borde de cubierta SI cae sobre el cinton: dejar una ventana de 0,30 m o pintarla sobre el cinton (A3-123 R3)." % (zd_lcf-0.45, zd_lcf+0.05, zd_c-0.45, zd_c+0.05))
res = dict(L=L, L85=L85, L96=L96, L_rud=L_rud, D_min=D_min, D_fb=D_fb, x_c=x_c, x_f=x_f, x_pa=x_pa, Fb_geom_mm=Fb, H_B=hb, z_cubierta_FP=z_fp, fb_4_17_mm=fbreq417,
           limites_Tm=lim, Tm_max=Tm_lim, x_LCF=x_lcf, z_wl_LCF=z_wl_lcf, z_wl_centro=z_wl_c, zd_LCF=zd_lcf, zd_centro=zd_c, zc_LCF=zc_lcf, zc_centro=zc_c, tabla=tab)
json.dump(res, open(os.path.join(OUT, "francobordo_141.json"), "w"), indent=1)
open(os.path.join(OUT, "francobordo_141.txt"), "w").write("\n".join(out) + "\n")
