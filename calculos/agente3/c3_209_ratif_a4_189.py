"""A3-210: ratificacion de A4-189 (C3 v14.2). Recalcula con MI geometria (c3_200: arco maximo del tunel 0,95 m, anillos c/0,5 m, techo 10 mm, p fondo 117,1 kPa x pulsos 1,5 [NV];
BH3: p 9,7 kPa, s 1,211 m, l 1,50/1,30 m). Reproducir: python3 -I c3_209_ratif_a4_189.py. Sin regresiones (R2 n/a). [NV] = no verificable en fuentes."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "agente4"))
import c3_abs_regla as R
def T(H, tw, bf, tf): return dict(tipo="T", H=H, tw=tw, bf=bf, tf=tf)
out = []
def P(s): print(s); out.append(s)
syw = 125.0  # N/mm2 (81,2 = 0,65 syw en A3-200)
P("A. TRABE BH3 (#20): p 9,7 kPa, s 1,211 m; chapa 5 mm, w colaborante 400 mm [A4: 400 s/ mismo criterio]")
for l, sa_f, nm in ((1.50, 0.85, "l 1,50 sin primarios"), (1.30, 0.85, "l 1,30 con primarios")):
    for sf in (0.65, 0.80, 0.85):
        req = R.SM_req(9.7, 1.211, l, sf * syw)
        for perf, pn in ((T(80, 4, 40, 5), "T80x4+40x5"), (T(70, 4, 40, 6), "T70x4+40x6")):
            sm = R.seccion(perf, 5, 400)["SM_ala"]
            P(f"  {nm}, sigma_a {sf:.2f} syw = {sf*syw:.1f}: SM_req {req:.1f} cm3; {pn}: SM {sm:.1f} -> {100*(sm/req-1):+.1f} %")
P("  (A4: req 20,80 con sigma_a 105,8 N/mm2 [= 0,85 syw 125]; T80x4+40x5 SM 22,48: +8,0 %; con l 1,30: req 15,63, +43 %)")
P("B. ANILLOS DEL TUNEL (s 0,5 m, arco max 0,95 m, chapa de techo 10 mm w 500, p 117,1 kPa x 1,5 [NV])")
for perf, pn in ((T(140, 6, 50, 6), "T140x6+50x6"), (T(140, 6, 50, 8), "T140x6+50x8"), (T(140, 6, 60, 6), "T140x6+60x6")):
    sm = R.seccion(perf, 10, 500)["SM_ala"]; kg = R.seccion(perf, 10, 500)["masa_kgm"]
    for sf in (0.65, 0.80):
        for fp in (1.0, 1.5):
            req = R.SM_req(117.1 * fp, 0.5, 0.95, sf * syw)
            P(f"  {pn} (SM {sm:.1f} cm3, {kg:.2f} kg/m) sigma_a {sf:.2f} syw, pulsos {fp}: SM_req {req:.1f} -> {100*(sm/req-1):+.1f} %")
# masa: anillos T140x6+50x6 = 30 kg (A3-204, incluye +10 %) con 2,98 kg/m -> longitud total L = 30/(2,98 x 1,10)
mm = {k: R.seccion(T(140, 6, bf, tf), 10, 500)["masa_kgm"] for k, (bf, tf) in (("a", (50, 6)), ("b", (50, 8)))}
L_tot = 30.0 / (mm["a"] * 1.10); dm = (mm["b"] - mm["a"]) * L_tot * 1.10
P(f"  Masa: longitud total de anillos {L_tot:.1f} m (2 tuneles); +{dm:.1f} kg por pasar a ala 50x8 (A4: +2,7 kg) -> tunel {237+dm:.0f} kg con mi modelo (A4 223: ver A3-204 por la diferencia de modelo)")
open(os.path.join(HERE, "salida_c3", "c3_209_ratif_a4_189.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
