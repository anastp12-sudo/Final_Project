"""c4_225_ratificacion.py - A3 (A3-225...): revision/recalculo de A4-216...223 (C4 ronda 4: Ord. PNA 7/94 y 3/18; valores_canonicos_C4.md v3.1).
Verifica: NE2, pesos netos (+1 042 kg) y corrimientos; bitas/biton (tension), brida; escalas 3,2 m; rampa/portillo a ambas bandas (fuerza de arrastre);
cabinete EPIRB (pasillo, altura); caja de cadenas (BH5, tapa, drenaje); L6/L7 (marcaciones del cofre, correccion de un error de rotulo de A3-222);
volumen de estiba de cabos; cargas para C3. Sin regresiones (R2 n/a): normativa, geometria y resistencia de materiales [EST +-30 % donde se rotula].
Reproducir: python3 -I c4_225_ratificacion.py  -> salida_c4s/c4_225_ratificacion.txt"""
import os, sys, json, math, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
import c0_v14 as V14
cs = C.Casco(); zd = lambda x: float(cs.zd(x)); hd = lambda x: float(cs.hd(x))
OUT = os.path.join(HERE, "salida_c4s"); log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)

# ---------------------------------------------------------------- 1. NE2 (Ord. 7/94 Parte C 1.2)
P("== 1. NE2 de la Ord. 7/94 (A4-216) ==")
L, B, D, A = (21.00 + 19.50) / 2, 6.00, 2.45, 48.15
NE2 = 10.76 * L * (B / 2 + D) + 5.38 * A
P("L = %.2f m, B/2 + D = %.2f m, A = %.2f m2 -> NE2 = %.0f (A4 1 447). Sensibilidad: +-6 m2 de A -> %.0f..%.0f" % (L, B / 2 + D, A, NE2, NE2 - 5.38 * 6, NE2 + 5.38 * 6))
P("90 kg HHP cumple 7/94 2.3.1 b) (84,5 kg = 1,4 x 60,3) mientras NE2 <= 1 526 (A4): holgura %.0f = %.1f m2 de A" % (1526 - NE2, (1526 - NE2) / 5.38))
P("84,5 kg = 1,4 x 0,75 x 80,4 = %.1f kg: coincide; ABS rige (90 kg, +%.1f %%)." % (1.4 * 0.75 * 80.4, 100 * (90 / 84.5 - 1)))
P("Cadena gr. 2 Ø12,5: 96,25 m x 3,7 kg/m (Tabla B2) = %.1f kg (A4 356) vs gr.1 con 3,41 = %.1f: +%.0f kg" % (96.25 * 3.7, 96.25 * 3.41, 96.25 * (3.7 - 3.41)))
P("Cargas de soporte (ABS 11.3.1) con rotura 92 kN gr.2: estopor 80 %% = %.1f kN (antes 52,7 con 66 kN); molinete/freno 45 %% = %.1f kN. Izado 41,7 Dc2 = %.2f kN, P = F v = %.0f W" % (0.8 * 92, 0.45 * 92, 41.7 * 12.5 ** 2 / 1000, 41.7 * 12.5 ** 2 * 0.15))

# ---------------------------------------------------------------- 2. pesos
P("\n== 2. Pesos netos C4 v3.1 vs C0 v14 (items de A4, recalculados) ==")
J = json.load(open(os.path.join(HERE, "..", "agente4", "c4_salida", "c4_pesos_v3.json")))
DELTA, LCG0, KG0 = 34.404, 8.176, 1.768
m = np.array([i["m"] for i in J["items"]]); x = np.array([i["x"] for i in J["items"]]); z = np.array([i["z"] for i in J["items"]]); y = np.array([i["y"] for i in J["items"]])
M = m.sum(); P("suma de items: %+.1f kg (A4 +1 042)" % (1000 * M))
P("fondeo/amarre (ancla, molinete, estopor, cadena, cabos, bitas, bitas abatibles, -C0 ancla/cadena/estachas): %+.1f kg (A4 +325)" % (1000 * sum(m[i] for i in (0, 1, 2, 3, 4, 5, 22, 23, 24, 30))))
dL = (m * (x - LCG0)).sum() / DELTA; dK = (m * (z - KG0)).sum() / DELTA; dT = (m * y).sum() / DELTA
P("Delta fijo (margen 3,73 t absorbe): dLCG %+.2f cm (A4 +5,03 con margen en x 8,78); dKG %+.2f cm (A4 +3,01); dTCG %+.2f cm (A4 -2,85/-2,19 con condicion)" % (100 * dL, 100 * dK, 100 * dT))
P("Con el margen consumido descontado de su centro (A3-222): dLCG(A4) = %+.2f cm; margen consumido %.0f kg -> queda %.2f t (%.1f %% del margen usado; %.1f %% de la rosca 24,88 t)" % (100 * J["dLCG"], 1000 * M, 3.73 - M, 100 * M / 3.73, 100 * (3.73 - M) / 24.88))
P("Cifras canonicas adoptadas (motor C1 de A4, c4_k1k9_v3.txt): LCG 8,176 -> 8,226 m; KG 1,768 -> 1,798 m; asiento 9,9 -> %.1f cm por popa (dtrim %+.2f cm proa); GMc C1 2,824 m (min. E3-C5 2,368 m >= 2,25-2,30)" % (9.9 - J["dtrim_cm_proa"], J["dtrim_cm_proa"]))

# ---------------------------------------------------------------- 3. bitas
P("\n== 3. Bitas: tension por flexion del tubo (Al; admisible 100 N/mm2 [EST/C3]) ==")
def W_tubo(D_, t_):
    d_ = D_ - 2 * t_; return math.pi / 32 * (D_ ** 4 - d_ ** 4) / D_      # mm3
brazo = 0.20          # m, de la base al punto de aplicacion del cabo (A4-218)
for nom, F in (("biton popa 125 kN", 125.0),):
    for D_, t_ in ((193.7, 10), (219.1, 10), (219.1, 12.5)):
        W = W_tubo(D_, t_); s = F * 1e3 * brazo * 1e3 / W
        kg = math.pi / 4 * (D_ ** 2 - (D_ - 2 * t_) ** 2) * 2.7e-6 * 1000 * (0.30 + brazo - 0.20)   # masa del tubo de 0,30 m [EST]
        P("%s: Ø%.1f x %.1f: W = %.0f cm3, sigma = %.0f N/mm2 (%s)" % (nom, D_, t_, W / 1e3, s, "CUMPLE" if s <= 100 else "NO"))
F_cabo = 104.0; th = math.radians(17.4); ram = F_cabo / (2 * math.cos(th)); P("Brida de 2 ramales a 17,4 grados: %.1f kN/ramal x 1,2 = %.1f kN (A4 54,5 / 65,4); bitas 9/10 de proa tubo Ø168,3 x 8: sigma = %.0f N/mm2 (A4 85); capacidad de diseno de bita 78 kN > 65,4" % (ram, 1.2 * ram, 1.2 * ram * 1e3 * brazo * 1e3 / W_tubo(168.3, 8)))
P("Masa extra del biton Ø219,1x10 vs Ø193,7x8 (tubo de 0,30 m): %.1f kg [EST] (dentro de los 55 kg de 'cornamusas + bitas' +-30 %%)" % (math.pi / 4 * ((219.1 ** 2 - 199.1 ** 2) - (193.7 ** 2 - 177.7 ** 2)) * 2.7e-6 * 300 * 1000 / 1000))
P("4.1.5: altura util >= 140 mm = 4 vueltas Ø20 (80 mm) + 60: bitas abatibles desplegadas con 0,20 m (brazo de calculo) >= 0,14; plegadas < 25 mm: mecanismo con pasador (3 tubos de bisagra) = proveedor [NV]")

# ---------------------------------------------------------------- 4. escalas
P("\n== 4. Escalas de embarco 3,2 m (3/18 8.4.5, calado minimo) ==")
lo, hi = 0.7, 1.0
for _ in range(40):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if V14.hid(mid, 0.0)["Delta"] < 24.88 else (lo, mid)
T_ros = (lo + hi) / 2
fb = [zd(xx) - T_ros for xx in np.linspace(14.8, 16.0, 13)]
P("Rosca sin margen 24,88 t -> T medio %.3f m (A4 0,845; sin asiento); francobordo en portillo x 14,8-16,0: %.2f-%.2f m (A4 1,82 en x 15,3)" % (T_ros, min(fb), max(fb)))
Lesc = max(fb) + 0.15 + 0.40 + 0.75
P("L = fb %.2f + 0,15 + 0,40 + 0,75 = %.2f m <= 3,20 (margen %.2f m): 2 x 3,2 m (11 peldanos de 0,30 m: %.1f m) CUMPLE; 3,0 m no (%.2f > 3,0). Literal con asiento 10 y escora 20: fb + 1,31 + 0,96 = %.2f m: inalcanzable -> equivalencia (Parte A 5/8.4.5 2.a frase), consulta a Prefectura" % (max(fb), Lesc, 3.2 - Lesc, 11 * 0.30, Lesc, max(fb) + 1.31 + 0.96))

# ---------------------------------------------------------------- 5. rampa/portillo a ambas bandas
P("\n== 5. Lanzamiento por una u otra banda (3/18 8.6.8): rampa/portillo a ambas bandas (decision A3 para Ana, 1 balsa) ==")
Wb = 126.0; ang = math.radians(15.0)
P("Cuna babor x 14,75-16,0, |y| 1,60-2,30, +0,25 m. Hacia babor: rampa 0,80 m a 15 grados (A3-217): %.0f-%.0f kgf [mu 0,1-0,2]" % (Wb * (math.sin(ang) + 0.1 * math.cos(ang)), Wb * (math.sin(ang) + 0.2 * math.cos(ang))))
P("Hacia estribor: baja por la rampa interior de la cuna (0,25/sen 15 = %.2f m, retener %.0f kgf) y se arrastra sobre cubierta a lo ancho (mu 0,3-0,5 antideslizante, sobre 2 patines/rodillos mu <= 0,15): %.0f-%.0f kgf = 2 personas; recorrido de y -1,60 a +2,90 = 4,5 m" % (0.25 / math.sin(ang), Wb * math.sin(ang), Wb * 0.15, Wb * 0.5))
P("Portillo estribor x 14,8-16,0 (1,20 m) vs contenedor 1,156 m: holgura 0,044 m (justa, igual que babor) ; en estribor la balsa sale por un tobogan abatible de 0,80 m a 15 grados con tope a la altura del cinturon (+0,05) y cae al agua (las balsas se ensayan con caida de estiba [NV: SOLAS LSA 4.1.1.2: 18 m]); masa +8 kg [EST], eje y +2,9 (efecto en TCG %.3f mm)" % (1000 * 0.008 * 2.9 / (DELTA * 1000) * 1000))
P("El recorrido de arrastre cruza el puesto de reunion (x 14-16, y -1,50...+0,45): se usa solo en el momento del lanzamiento; zafa hidrostatica (4-17) es el medio principal. Con 3 tripulantes (8.3.3: 1 encargado de la balsa). 2.a balsa: +126 kg (+12 % de +1 042; 3,4 % del margen) NO adoptada: Ana decide, esta alternativa queda como opcion registrada")

# ---------------------------------------------------------------- 6. EPIRB
P("\n== 6. EPIRB en gabinete externo del mamparo lateral de la timonera (3/18 1.3.2) ==")
xe, ye, ze0, ze1 = 8.90, 1.60, 4.45, 4.85
zc = zd(xe); pasillo = (hd(xe) - 0.10) - 1.60
P("Mamparo lateral estribor y = +1,60 (planta x 7,5-12,1); gabinete 0,20 x 0,40 x 0,20 m en x %.2f (a popa de S_LAT_E x 10,2-10,9 y de S_VENT x 11,5-12,1), z %.2f-%.2f = %.2f-%.2f m sobre la cubierta (z %.2f): libre de cabezas (>= 2,0 m), 0,20 m bajo el techo (z 5,05) sin voladizo: zafa hacia arriba libre; pasillo lateral %.2f m (el gabinete a >= 2 m de altura no lo reduce)" % (xe, ze0, ze1, ze0 - zc, ze1 - zc, zc, pasillo))
P("Masa/centro del bloque 'EPIRB+zafa+SART+VHF' (8,4 kg): el EPIRB (~2 kg) pasa de (11,0; 0; 5,0) a (8,9; +1,7; 4,65): dLCG %.3f mm, dTCG %.3f mm: nulo" % (1000 * 0.002 * (8.9 - 11.0) / 34.4 / 1000, 1000 * 0.002 * 1.7 / 34.4 / 1000))

# ---------------------------------------------------------------- 7. caja de cadenas
P("\n== 7. Caja de cadenas, BH5, tapa ESC_CAD, drenaje (7/94 3.5/3.6) ==")
def hy(xx, zz):
    (_, k), (h1, z1), (h2, z2), _ = cs.seccion(xx)
    if zz <= k: return 0.0
    return h1 * (zz - k) / (z1 - k) if zz <= z1 else (h1 + (h2 - h1) * (zz - z1) / (z2 - z1) if zz <= z2 else h2)
P("BH5 (x 18,0) estanco sin aberturas bajo cubierta (C0 v14); caja de cadenas x 18,2-19,06 en E6 (a proa de BH5), piso z 1,40; tubo de cadena en x 18,96 baja de cubierta a la caja; ESC_CAD x 18,20-18,80 enrasada y estanca sin brazola (A3-96): CUMPLE lo pedido (A4-219); falta: junta/6 tornillos o cierre rapido con retenes y pasa-mamparos estancos de los cables del molinete (C5)")
Tpr = 0.92          # calado de proa en plena carga (C1 v14: Tpr 0,924)
y14 = hy(18.5, 1.40)
P("Drenaje de la caja: piso z 1,40 a %.2f m sobre la flotacion de proa (T %.2f); semimanga del casco a z 1,40 en x 18,5: %.3f m -> escora de inmersion de la boca ~ %.0f grados (valvula de retencion: no cuenta como abertura de inundacion; A7 la incluye en la lista de C1)" % (1.40 - Tpr, Tpr, y14, math.degrees(math.atan2(1.40 - Tpr, y14))))
P("Volumen de caja requerido 1,1 d2 L / 1e5 = %.3f m3 (Ø12,5; igual con gr. 2) de 0,974 m3: %.0f %%" % (1.1 * 12.5 ** 2 * 96.25 / 1e5, 100 * 1.1 * 12.5 ** 2 * 96.25 / 1e5 / 0.974))

# ---------------------------------------------------------------- 8. cabos: estiba
P("\n== 8. Estiba de cabos en el panol E5 (7/94 4; A4-218) ==")
Vc = lambda d, Lc: math.pi / 4 * (d / 1000) ** 2 * Lc
Vtot = 4 * Vc(20, 72) + Vc(24, 72); fill = 0.5
P("Poliamida 3 cordones: 4 x Ø20 x 72 m + Ø24 x 72 m = %.3f m3 neto; adujado (llenado 50 %% [EST]) %.2f m3; masa 4 x 72 x 0,21 + 72 x 0,35 = %.0f kg (A4 88 con 60+27)" % (Vtot, Vtot / fill, 4 * 72 * 0.21 + 72 * 0.35))
P("Panol E5 x 14,0-18,0, piso z 1,0, 3 modulos (A3-96): volumen bruto util ~ %.0f m3 [EST: 4,0 x 2,2 x 1,5 x 50 %%] >> %.2f m3: CABE" % (4.0 * 2.2 * 1.5 * 0.5, Vtot / fill))
P("Cable/BS: poliamida Ø24 con BS >= 104 kN [NV catalogo: ~90-105 kN]: ratifico CONDICIONADO al certificado del fabricante (Parte A 4); si < 104 kN, Ø26 (+4 kg [EST], sin efecto en pesos)")

# ---------------------------------------------------------------- 9. L6 / L7
P("\n== 9. L6/L7 y cofre de CO2: correccion de A3-222 ==")
xc0, xc1, yc0, yc1, zc_top = 4.30, 5.10, 2.35, 2.85, zd(4.7) + 1.5
xs = 0.40
from_fwd = [abs(math.degrees(math.atan2(yy, xx - xs))) for xx in (xc0, xc1) for yy in (yc0, yc1)]
from_aft = [180.0 - a for a in from_fwd]
P("Cofre x %.2f-%.2f, |y| %.2f-%.2f, tope z %.2f. Angulo desde el eje de PROA %.1f-%.1f grados => desde el eje de POPA %.1f-%.1f grados; el sector de L6/L7 es +-67,5 grados del eje de popa: el cofre queda FUERA (A4-223 tiene razon)." % (xc0, xc1, yc0, yc1, zc_top, min(from_fwd), max(from_fwd), min(from_aft), max(from_aft)))
P("Error de A3-222 (revision c4_222_ratificacion.py y V14b de c4_luces.py): calculo atan2(y, x - x_L6) = angulo desde la proa y lo rotulo 'desde el eje de popa': por eso conclui que el cofre estaba 'dentro de +-67,5'. Retiro esa justificacion. Cualquier objeto a proa de L6 (x > 0,40) esta a >= 90 grados del eje de popa: nada obstruye el sector.")
P("Decision: L6 z 3,75 (%.2f m sobre cubierta; %.2f m sobre el pasamanos de 0,90 m), L7 z 5,75 (2,00 m sobre L6, Anexo I 2(i) [NV literal]). El poste de popa baja 0,40 m (menos viento y masa), sin efecto en pesos ni K1-K9." % (3.75 - zd(0.40), 3.75 - zd(0.40) - 0.90))

# ---------------------------------------------------------------- 10. C3
P("\n== 10. Cargas para C3 (no se rehace C3: solo lista) ==")
P("Estopor/escoben/chapa bajo molinete: 0,80 x 92 = 73,6 kN (antes 52,7 con gr.1 66 kN); molinete 0,45 x 92 = 41,4 kN; bitas de proa 9/10: 65,4 kN por ramal (antes 41 kN; bita 78 kN OK); biton de popa abatible: 125 kN (antes 78) con Ø219,1x10; guias/pasacabos SWL <= 80 %% de 125 = 100 kN. Refuerzo local de cubierta/cuadernas bajo cada uno: recalcular en C3 (chapa insertada 10 mm de 0,9 x 0,9 m y 4 pernos M16 8.8 para 52,7 kN: relacion de carga %.2f)" % (73.6 / 52.7))

open(os.path.join(OUT, "c4_225_ratificacion.txt"), "w", encoding="utf-8").write(log.getvalue())
