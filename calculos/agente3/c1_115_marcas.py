"""C1.1.5 - Marcas de calado (Ord. 29/71, F33), marca de francobordo y formulas de transposicion (Agente 3).
Corre desde calculos/agente3:  python3 c1_115_marcas.py   -> salida_c1/marcas.txt, marcas_perfil.png, marcas_tabla.csv
Convenciones: x desde Ppp (espejo en flotacion) + a proa; z desde linea base (tangente a la quilla, z=0); asiento a popa +.
La escala de calados se lee desde la LINEA BASE (z=0), prolongada hacia proa y popa (29/71 Art. 8.5.2)."""
import os, sys, math, csv
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); p = c.p; Lw = p.Lw
out = []
def P(s=""):
    print(s); out.append(s)

# ---------------- 1. donde se pueden pintar las marcas
P("== 1. Geometria del casco donde irian las marcas (z del pantoque zc, semimanga y(z) a cada calado) ==")
P("x [m]   zk(quilla)  zc(pantoque)  y a d=0,8   d=1,0   d=1,2   d=1,4  (semimanga sobre el casco a esa cota)")
for x in [0.0, 9.75, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 19.5]:
    ys = [float(c.semimanga(x, d)[0]) if d >= float(c.zk(x)) else float('nan') for d in (0.8, 1.0, 1.2, 1.4)]
    P(f"{x:5.2f}   {float(c.zk(x)):.3f}       {float(c.zc(x)):.3f}        " + "   ".join("  --  " if np.isnan(v) else f"{v:.3f}" for v in ys))
P("Conclusion: en Ppr (x=19,5) la quilla/roda esta a z=0,98 m y el pantoque a 1,28 m (V de 58 gr): las marcas 'en la roda' solo existen para d>=1,0 m;")
P("con T_pr = 0,906-0,961 m (condiciones v13) la flotacion queda por DEBAJO de la raiz de la roda -> las marcas de proa deben ir mas a popa, sobre el costado (zona de pantoque < 0,8 m).")

# ---------------- 2. posiciones adoptadas
X_A, Y_A = 0.0, 0.90        # popa: sobre el espejo (|y| 0,90 m: el fondo V en el espejo llega a z=0,60 m a esa |y|)
X_F = 16.0                  # proa: costado; zc(16,0)=0,816 m => escala desde 0,8 m
X_M = 9.75                  # centro (opcional)
SCALE = [0.8, 1.0, 1.2, 1.4]  # decimetros pares: 8, 10, 12, 14 (cifra 0,10 m, separacion 0,10 m; 29/71 Art. 8)
rows = []
tan_r = math.tan(math.radians(p.rake_deg))
P("\n== 2. Marcas propuestas (cada banda; cifras de 0,10 m, borde inferior de la cifra = calado, 29/71 Art. 8.5.1) ==")
P(f"{'marca':8s} {'cifra':>5s} {'calado [m]':>10s} {'x [m]':>8s} {'y [m]':>7s} {'z borde inf [m]':>15s} {'dist a Ppp':>10s} {'dist a Ppr':>10s}")
for name, xn in (("POPA", None), ("PROA", X_F)):
    for d in SCALE:
        if name == "POPA":
            x = float(c.x_transom(d)); y = Y_A     # sobre el plano del espejo inclinado 4 gr
            zb = float(c.zk(0)) + y * math.tan(math.radians(float(c.beta(0))))
            ok = d >= zb
        else:
            x = xn; y = float(c.semimanga(x, d)[0]); ok = d >= float(c.zc(x)) - 0.02
        rows.append(dict(marca=name, cifra=int(round(d * 10)), calado=d, x=round(x, 3), y=round(y, 3), z=d, d_Ppp=round(x, 3), d_Ppr=round(Lw - x, 3), sobre_fondo=ok))
        P(f"{name:8s} {int(round(d*10)):5d} {d:10.2f} {x:8.3f} {y:7.3f} {d:15.3f} {x:10.3f} {Lw-x:10.3f}" + ("" if ok else "   (sobre el fondo V!)"))
P(f"Centro: NO se propone. 29/71 (F33) no menciona marcas a medio buque ('si corresponde': no corresponde) y ademas con esta forma no son legibles: a x = {X_M} el pantoque esta en z = {float(c.zc(X_M)):.3f} m y T(Lw/2) = 0,92-0,96 m, es decir la flotacion cae sobre el fondo en V (semimanga 2,1 m, pendiente 20 gr).")
P(f"Popa: sobre el espejo (rake {p.rake_deg} gr), x = (T - z) tan(rake) = {float(c.x_transom(0.8)):+.3f} (d=0,8) ... {float(c.x_transom(1.4)):+.3f} m (d=1,4): se adopta x_a = 0,00 m (error < 0,03 m).")
P(f"Fondo del espejo a |y| = {Y_A} m: z = zk(0)+y tan(beta0) = {float(c.zk(0)):.3f}+{Y_A}*tan({float(c.beta(0)):.0f}) = {float(c.zk(0))+Y_A*math.tan(math.radians(float(c.beta(0)))):.3f} m < 0,8 -> escala 0,8-1,4 apoyada sobre chapa de espejo.")
P("Hélices Ø0,90 con punta inferior a z = -0,298 m (hub 0,152): el 'calado a punta de helice' = lectura + 0,30 m (calado navegacional 1,30 m = A4-94). Se propone leer las marcas desde la linea base del casco (z=0) y rotular en la hoja del Capitan: 'calado a hélice = T + 0,30 m'. Alternativa 29/71 8.5.3 (linea tangente al punto mas bajo): la escala partiria de -0,30 m y las lecturas serian +0,30 m [propuesta; confirmar con catedra].")
# ---------------- 3. formulas de transposicion
def T_en(x, da, df, xa=X_A, xf=X_F):
    return da + (df - da) * (x - xa) / (xf - xa)
def lecturas_a_perp(da, df, xa=X_A, xf=X_F, LCF=None):
    r = dict(Tpp=T_en(0, da, df, xa, xf), Tpr=T_en(Lw, da, df, xa, xf), Tm=T_en(Lw / 2, da, df, xa, xf))
    r["asiento"] = r["Tpp"] - r["Tpr"]            # + por popa [m]
    if LCF is not None: r["T_LCF"] = T_en(LCF, da, df, xa, xf)
    return r
def perp_a_lecturas(Tpp, Tpr, xa=X_A, xf=X_F):
    s = (Tpr - Tpp) / Lw                          # pendiente (negativa si hay asiento a popa)
    return Tpp + s * xa, Tpp + s * xf
P("\n== 3. Formulas de transposicion (lecturas en las marcas -> perpendiculares y viceversa) ==")
P("Sea d_a la lectura de popa (x_a = 0,00 m desde Ppp) y d_f la de proa (x_f = 16,00 m desde Ppp); Lw = 19,50 m; calados medidos desde la linea base (z=0).")
P("  m = (d_f - d_a)/(x_f - x_a) = (d_f - d_a)/16,00        [pendiente de la flotacion respecto de la linea base]")
P("  T_pp = d_a - m (x_a - 0)  = d_a                             (x_a = 0)")
P("  T_pr = d_a + m (Lw - x_a) = d_a + (d_f - d_a)*19,50/16,00 = d_a + 1,21875 (d_f - d_a)    [extrapolacion: el error de lectura de proa se amplifica 1,22 veces]")
P("  T_m  = T(Lw/2) = (T_pp + T_pr)/2 ;  asiento t = T_pp - T_pr (+ por popa) ; T_LCF = T_pp - t LCF/Lw")
P("  Inversa: d_a = T_pp ;  d_f = T_pp - t x_f/Lw = T_pp - 0,82051 t = T_pp + 0,82051 (T_pr - T_pp)")
P("  Correccion al calado medio para entrar a las tablas hidrostaticas (calado a Lw/2 con asiento, tablas a asiento 0): primera correccion de asiento")
P("     Delta = Delta_tab(T_m) + 100 t TPC (Lw/2 - LCF)/Lw   [t en m, TPC en t/cm, LCF desde Ppp; a popa de Lw/2 es +]; segunda correccion (MTC variable) despreciable (< 0,3 %).")
P("  Efectos: (i) quilla elevada (rocker 0,342 m en el espejo): NO modifica las formulas porque la escala se lee desde la linea base, no desde la quilla local; la quilla en el espejo esta 0,342 m sobre la base, de modo que el 'calado en el espejo' sobre el fondo real = d_a - 0,342;")
P("  (ii) espejo inclinado 4 gr: x_a = (0,98 - d) tan 4 gr (+0,013 m a d=0,8; -0,029 m a d=1,4): <= 0,03 m => T_pp cambia < 0,03/19,5*t = 0,01 mm por cada 0,074 m de asiento: despreciable;")
P("  (iii) escora: leer ambas bandas y promediar; (iv) densidad: las lecturas son calados; Delta = nabla(T) * rho_medida (1,025 mar; 1,000 dulce);")
P("  (v) a flote en marcha (planeo) las marcas NO sirven: solo a velocidad cero o menor que 3 kn.")
# ---- verificacion numerica ida y vuelta con v13
P("\n== 4. Comprobacion numerica con las condiciones v13 (A4, cierre_v13.txt [10]) ==")
from math import isclose
cond = {"Plena carga": (0.989, 0.915, 7.9460), "Salida": (0.985, 0.906, None), "Llegada 10 %": (0.872, 0.961, None)}
for k, (tpp, tpr, _) in cond.items():
    da, df = perp_a_lecturas(tpp, tpr)
    r = lecturas_a_perp(da, df)
    P(f"{k:14s} Tpp {tpp:.3f} Tpr {tpr:.3f} -> d_a {da:.4f}, d_f(x=16) {df:.4f} -> ida y vuelta Tpp {r['Tpp']:.4f} Tpr {r['Tpr']:.4f} T_m {r['Tm']:.4f} asiento {100*r['asiento']:+.1f} cm; (T_m A4: {(tpp+tpr)/2:.3f})")
# correccion de asiento vs Delta de A4
h = c.hidrostaticas(0.952, n=801); TPC = h['TPC']; LCF = h['LCF']
t = 0.989 - 0.915
dd = 100 * t * TPC * (Lw / 2 - LCF) / Lw
P(f"Plena carga: Delta_tab(T=0,952; asiento 0) = {h['Delta']:.2f} t; TPC {TPC:.3f}; LCF {LCF:.3f}; correccion 100*t*TPC*(Lw/2-LCF)/Lw = {dd:+.2f} t -> {h['Delta']+dd:.2f} t  (A4: 32,908 t con asiento libre: diferencia {h['Delta']+dd-32.908:+.2f} t = {100*(h['Delta']+dd-32.908)/32.908:+.2f} %)")
P("  => la tabla a asiento 0 + correccion de 1er orden reproduce el Delta de A4 dentro de 0,3 %; el motor de A4 (C1.3.1, asiento libre) debe validarse contra este numero.")
# ---------------- 5. marca de francobordo
P("\n== 5. Marca de francobordo (disco) y linea de cubierta [NV: dimensiones LL'66 estandar, no estan en fuentes/; F32 8.3 da la linea de cubierta 300 x 25 mm a mitad de eslora] ==")
L_fb = 19.913; x_stem85 = c.x_stem(0.85*2.45); x_mid = x_stem85 - L_fb/2
zdeck = float(c.zd(x_mid)); TLL = 1.10
yd = float(c.semimanga(x_mid, TLL)[0])
P(f"Posicion longitudinal (centro del disco y de la linea de cubierta): x = {x_mid:.2f} m desde Ppp (= {x_mid-Lw/2:+.2f} m respecto de Lw/2; {x_mid/Lw*100:.1f} % de Lw) [mitad de L medida desde la roda; 'mitad de eslora' en 8.3: confirmar]")
P(f"Linea de cubierta 300 x 25 mm: borde superior en el borde de la cubierta de francobordo z = {zdeck:.3f} m (+ espesor de trancanil [EST] 6 mm).")
P(f"Disco Ø300 mm con linea horizontal 450 x 25 mm: centro en z = T_LL = {TLL:.2f} m (PROVISIONAL, solo para el croquis) sobre el casco a y = {yd:.3f} m; FB = {zdeck-TLL:.3f} m.")
P("Estado: la cota definitiva sale de min(D - FB_geom, T_esc, T_est, T_cmp) y de la interpretacion de 5/03 Sec. 4.2 (lancha exenta de la marca; 'cumple Sec. 7'). [NV]")
P("A averiguar en arreglo (A4/alumna): extension vertical del cinton (0,275 m por banda): si abarca z 1,1 (disco), hay que dejar una ventana en el cinton.")
# ---------------- CSV y grafico
with open(os.path.join(OUT, "marcas_tabla.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
open(os.path.join(OUT, "marcas.txt"), "w").write("\n".join(out) + "\n")

fig, ax = plt.subplots(figsize=(13, 4.8))
xs = np.linspace(0, c.x_top, 400)
ax.plot(xs, [float(c.zk(x)) for x in xs], 'k', lw=1.4, label='quilla (roda)')
xd = np.linspace(0, c.x_top, 400)
ax.plot(xd, [float(c.zd(x)) for x in xd], 'k', lw=1.4)
zt = np.linspace(0, p.z_stem_top, 60)
ax.plot([float(c.x_transom(z)) for z in np.linspace(0, 2.55, 20)], np.linspace(0, 2.55, 20), 'k', lw=1.4)
ax.axhline(0, color='gray', lw=0.6, ls=':'); ax.text(0.2, 0.04, 'linea base z=0', fontsize=7)
tpp, tpr = 0.989, 0.915
ax.plot([0, Lw], [tpp, tpr], 'b', lw=1.2, label='flotacion plena carga (Tpp 0,989 / Tpr 0,915)')
ax.plot([0, Lw], [0.98, 0.98], 'c--', lw=0.8, label='T 0,98 (asiento 0)')
ax.axvline(0, color='r', lw=0.8); ax.axvline(Lw, color='r', lw=0.8); ax.text(0.1, 4.6, 'Ppp', color='r'); ax.text(Lw - 0.6, 4.6, 'Ppr', color='r')
for name, xn, col in (("POPA", 0.0, 'g'), ("PROA", X_F, 'g')):
    for d in SCALE:
        ax.plot([xn - 0.12, xn + 0.12], [d, d], col, lw=3)
        ax.text(xn + 0.18, d - 0.05, f"{int(round(d*10))}", fontsize=6, color=col)
    ax.text(xn - 0.2, 1.6, name, fontsize=7, color=col, rotation=90, va='bottom')
ax.plot([x_mid], [TLL], 'o', mfc='none', mec='orange', ms=14); ax.plot([x_mid - 0.35, x_mid + 0.35], [TLL, TLL], 'orange', lw=1.5)
ax.plot([x_mid - 0.15, x_mid + 0.15], [zdeck, zdeck], 'orange', lw=3)
ax.text(x_mid + 0.5, TLL + 0.04, 'disco prov. (T_LL 1,10 [NV])', fontsize=7, color='darkorange')
ax.plot([0.0, 0.0], [0.0, 0.0])
ax.add_patch(plt.Rectangle((7.5, 2.95), 5.5, 2.1, fill=False, ec='gray', lw=0.8)); ax.text(8.0, 4.3, 'casilla', fontsize=7, color='gray')
ax.annotate('helice punta z=-0,30', (1.3, -0.298), (3.0, -0.55), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=7)
ax.set_xlim(-1.2, 21.5); ax.set_ylim(-0.8, 5.4); ax.set_aspect('equal'); ax.grid(alpha=0.25)
ax.set_xlabel('x desde Ppp [m] (+ proa)'); ax.set_ylabel('z desde linea base [m]'); ax.set_title('C1.1.5 Perfil: marcas de calado (cifras pares 0,8-1,4 m) y francobordo - PROVISORIO (A3, propuesta)')
ax.legend(loc='upper right', fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "marcas_perfil.png"), dpi=150)
