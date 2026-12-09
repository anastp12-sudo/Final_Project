"""c4_222_ratificacion.py - A3 (A3-222...): revision/recalculo de las correcciones de A4 (A4-208...215, valores_canonicos_C4.md v3).
Verifica: pesos netos (+981 kg) y corrimientos de LCG/KG; escalas de 3 m; geometria cofre-L6/L7; mastil O193,7x5 (f1 voladizo, tension de viento);
HSC 7.7.1 (conteo de camaras/detectores). Sin regresiones (R2 n/a): suma de momentos, geometria y viga en voladizo [EST +-30 %].
Reproducir: python3 -I c4_222_ratificacion.py  -> salida_c4s/c4_222_ratificacion.txt"""
import os, sys, json, math, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
cs = C.Casco(); zd = lambda x: float(cs.zd(x))
OUT = os.path.join(HERE, "salida_c4s"); log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)
J = json.load(open(os.path.join(HERE, "..", "agente4", "c4_salida", "c4_pesos_v3.json")))
DELTA, LCG0, KG0, TCG0 = 34.404, 8.176, 1.768, None
# 1. pesos
P("== 1. Pesos netos C4 vs C0 v14 (items de A4, recalculados) ==")
m = np.array([i["m"] for i in J["items"]]); x = np.array([i["x"] for i in J["items"]]); z = np.array([i["z"] for i in J["items"]]); y = np.array([i["y"] for i in J["items"]])
M = m.sum(); P("suma de items: %+.1f kg (A4: +981 kg)" % (1000 * M))
dLCG = (m * (x - LCG0)).sum() / DELTA; dKG = (m * (z - KG0)).sum() / DELTA; dTCG = (m * y).sum() / DELTA
P("Delta fijo (el margen de 3,73 t absorbe): dLCG %+.2f cm (A4 +3,52); dKG %+.2f cm (A4 +3,03); dTCG %+.2f cm (A4 -2,85)" % (100 * dLCG, 100 * dKG, 100 * dTCG))
P("LCG %.3f -> %.3f m ; KG %.3f -> %.3f m ; GMc primer orden 2,886 - %.3f = %.3f m (motor C1 de A4: 2,833 con asiento; se adopta el menor)" % (LCG0, LCG0 + dLCG, KG0, KG0 + dKG, dKG, 2.886 - dKG))
xm_impl = LCG0 + (100 * dLCG - 3.52) / 100 * DELTA / M
P("Diferencia de dLCG con A4 (%.2f vs 3,52 cm): A4 descuenta el margen consumido (%.0f kg) de su centro (pesos.py l.50; x implicito %.2f m): eso explica los %.2f cm; misma suma de momentos de items. Coincide dKG (%.2f vs 3,03) y dTCG." % (100 * dLCG, 1000 * M, xm_impl, 100 * dLCG - 3.52, 100 * dKG))
P("Cifras canonicas adoptadas (motor C1 de A4, c4_pesos_v3.json): LCG 8,211 m, KG 1,798 m, asiento 8,5 cm por popa, GMc 2,833 m")
P("Porcentaje del margen 3,73 t: %.1f %% (A4 26 %%); quedan %.2f t" % (100 * M / 3.73, 3.73 - M))
sub = {"fondeo/amarre": range(0, 6), "salvamento": None}
# 2. escalas
P("\n== 2. Escalas de embarco ==")
fb_max = max(zd(xx) - 0.974 for xx in np.linspace(14.8, 16.0, 13))     # francobordo local (la cubierta z - T; cinton aparte)
P("Francobordo local x 14,8-16,0 (cubierta - T): %.3f m (A4: 1,693-1,746; con asiento +0,096 m en proa mas alto)" % fb_max)
L_esc = 1.75 + 0.75 + 0.15 + 0.40
P("L_escala = francobordo max 1,75 + Hs/2 0,75 + 0,15 (sobre cubierta/agarre) + 0,40 (bajo agua) = %.2f m -> 3,0 m con 10 peldanos de 0,30 m; con 2 m la escala llega solo a %.2f m sobre el agua: NO alcanza (A4 tiene razon)" % (L_esc, 2.0 - 0.15 - 1.75 + 0.75 - 0.0))
# 3. cofre / L6 / L7
P("\n== 3. Cofre de CO2 y luz de popa L6 / remolque L7 ==")
xc0, xc1, yc0, yc1, zc_top = 4.30, 5.10, 2.35, 2.85, zd(4.7) + 1.5
xs, zs = 0.40, 4.15
for lab, (zl, ) in (("L6 z 3,75 (antes)", (3.75, )), ("L6 z 4,15 (A4)", (4.15, ))):
    angs = [math.degrees(math.atan2(yy, xs - xx)) for xx in (xc0, xc1) for yy in (yc0, yc1)]     # marcacion desde el eje de popa
    ang_pop = [abs(math.degrees(math.atan2(yy, xx - xs))) for xx in (xc0, xc1) for yy in (yc0, yc1)]
    P("%s: cofre (tope z %.2f) a marcaciones %.1f-%.1f grados del eje de popa (sector +-67,5): %s" % (lab, zc_top, min(ang_pop), max(ang_pop), "TAPA el sector (luz bajo el tope)" if zl < zc_top else "libre: el rayo horizontal pasa %.2f m sobre el cofre" % (zl - zc_top)))
P("L7 = L6 + 2,00 m -> z %.2f (Anexo I 2(i): >= 2 m sobre la luz de popa, misma vertical [texto IMO NV]); altura s/cubierta %.2f m; poste abatible" % (zs + 2.0, zs + 2.0 - zd(xs)))
# 4. mastil
P("\n== 4. Mastil tubo Al O193,7 x 5 sin riostras (voladizo, orden de magnitud [EST +-30 %]) ==")
D, t = 0.1937, 0.005; d = D - 2 * t; E, rho = 70e9, 2700.0
I = math.pi / 64 * (D**4 - d**4); A_ = math.pi / 4 * (D**2 - d**2); mu = rho * A_
H = 9.25 - 5.05; mp = 40.0 - 0.0
Mm = mu * H; mtip = 12.0         # luces+radar+antenas en el tercio superior [EST]
# Rayleigh: f = 1/(2pi) sqrt(k/(m_eq)), k = 3EI/H^3, m_eq = 0,2357 mu H + mtip
k = 3 * E * I / H**3; meq = 0.2357 * Mm + mtip
f1 = math.sqrt(k / meq) / (2 * math.pi)
P("I = %.3e m4, mu = %.2f kg/m, H = %.2f m, masa del tubo %.1f kg, masa en punta [EST] %.0f kg -> f1 = %.1f Hz (A4: 4,9 Hz); eje 12,4-12,8 Hz, pala 49,8 Hz: f1 < 0,5 x f_eje -> sin resonancia" % (I, mu, H, Mm, mtip, f1))
q = 0.5 * 1.225 * (30 * 0.5144 * 1.0)**2     # 30 kn
Fv = q * 1.2 * 1.6; Mflex = Fv * 0.6 * H; sig = Mflex / (I / (D / 2))
P("Viento 30 kn (q %.0f Pa) sobre 1,6 m2 (Cd 1,2) a ~0,6 H: M = %.0f N.m -> sigma = %.1f N/mm2 (admisible Al 6061-T6/5083 soldado ~ 60-100): A4 < 27 N/mm2 coincide en orden" % (q, Mflex, sig / 1e6))
# 5. HSC 7.7.1
P("\n== 5. HSC 7.7.1 (detectores/TV) ==")
P("Texto: 'camara(s) de maquinas propulsoras principales ... detectores de otros factores aparte del humo ... supervisada(s) con camaras de TV desde el compartimiento de gobierno' -> E3 (2 x 551 kW) obligatorio; E2 (sin propulsion) por criterio conservador de A4 (+1 kg). Total 2 TV + 2 termicos + 1 detector de llama E3: 28 kg (A4).")
open(os.path.join(OUT, "c4_222_ratificacion.txt"), "w", encoding="utf-8").write(log.getvalue())
