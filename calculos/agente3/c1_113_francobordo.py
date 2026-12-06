"""C1.1.3 / C1.1.4 - Parametros de francobordo y verificacion de lo verificable (Agente 3).
Corre desde calculos/agente3:  python3 c1_113_francobordo.py   (escribe salida_c1/francobordo.txt)
Entradas: casco.py + casco_params.json (v13), cierre v13 de A4 (calados Tpp/Tpr por condicion, transcriptos abajo).
NO inventa formulas de Ord. 5/03: lo [NV] queda rotulado (F32: Ap. I 2.3, 2.4.2 y def. de L de LL'66 no legibles/no en fuentes)."""
import numpy as np, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
c = Casco(); p = c.p
out = []
def P(s=""):
    print(s); out.append(s)

D = 2.45                      # puntal de trazado (casco_params.sheer_pts en x=9,75)
d85 = 0.85 * D
# ---- eslora de francobordo
x_a = float(c.x_transom(d85))                       # popa a 0,85 D (espejo inclinado)
x_f = c.x_stem(d85)                                 # roda a 0,85 D
L85 = x_f - x_a
L96 = 0.96 * L85
x_mecha = 0.40                                      # eje de mechas de timones (A3-25, arreglo_general.json)
L_rud = x_f - x_mecha
P("== C1.1.3 L de francobordo (F32 def. 5.3: 96 % de la eslora en flotacion al 85 % D) ==")
P(f"D = {D:.3f} m; 0,85 D = {d85:.4f} m (sobre la linea base)")
P(f"x popa (espejo a 0,85 D) = {x_a:.3f} m; x roda a 0,85 D = {x_f:.3f} m; L85 = {L85:.3f} m")
P(f"L = 0,96 L85 = {L96:.3f} m   (C0 usaba 19,574 m)")
P(f"[NV] LL'66 Reg. 3(1) (no esta en fuentes/; F32 solo cita el 96 %): L = el MAYOR entre 0,96 L85 y la distancia roda-eje de mechas a 0,85 D:")
P(f"     roda - mecha (x 0,40) a 0,85 D = {L_rud:.3f} m  -> {'MAYOR que 0,96 L85' if L_rud>L96 else 'menor'}; L de francobordo (LL66) = {max(L96,L_rud):.3f} m")
P("     (C0 comparo 'Ppr - mecha' = 19,10 m a la flotacion de diseno, no a 0,85 D: corregir si la definicion LL66 aplica)")
L_fb = max(L96, L_rud)
# ---- Cb a 0,85 D
B = 2 * float(c.hd(9.75))                           # manga de trazado maxima
res = c.volumen(d85, n=321)
Vf = res['V']
Cb85 = Vf / (L_fb * B * d85)
Cb85_96 = Vf / (L96 * B * d85)
P("\n== Cb a 0,85 D (LL66: Cb = nabla(0,85D)/(L B d1)) ==")
P(f"B de trazado = {B:.3f} m; nabla a d1 = {d85:.4f} m (casco sin apendices) = {Vf:.2f} m3; LCB = {res['LCB']:.2f} m")
P(f"Cb85 = {Cb85:.3f} (con L {L_fb:.3f}); {Cb85_96:.3f} (con L = 0,96 L85). Referencia: CB de diseno a T 0,98 = 0,335 (sobre Lw y bwl)")
P("     [NV] el valor entra en la tabla/correcciones de 5/03 Ap. I (no legibles). Quilla elevada: nabla desde la linea base tangente (z=0).")
# ---- puntal de francobordo
x_mid_fb = x_f - L_fb / 2          # LL66: disco a mitad de L (medida desde la roda) [NV]
x_mid_L85 = (x_a + x_f) / 2
t_stringer = 0.006                  # [EST] chapa de cubierta de Al 6 mm; ver nota
Dfb = float(c.zd(x_mid_fb))
P("\n== Puntal de francobordo y cubierta de francobordo ==")
P(f"Cubierta de francobordo = cubierta principal continua, sin borda, regala 0,10 m (arreglo_general.json); ")
P(f"punto medio de L: x = {x_mid_fb:.3f} m (medido desde la roda); punto medio de L85 = {x_mid_L85:.3f} m; cota de cubierta en el costado ahi = {Dfb:.3f} m")
P(f"D de francobordo = {Dfb:.3f} m (+ espesor de la chapa de trancanil {t_stringer*1000:.0f} mm [EST, no definido] = {Dfb+t_stringer:.3f} m) ; D de trazado de C0 = {D:.2f} m (en x = 9,75)")
P("     Nota: LL'66 mide D desde el canto superior de la quilla a media eslora; aqui la quilla en x ~ 10 m esta en z = %.3f m (0,03 m): efecto 1 %% de D, [NV]." % float(c.zk(x_mid_fb)))
# ---- numeral cubico y arqueo (para aplicabilidad)
Vtot_casco = c.volumen(3.6, n=321)['V']
V_casilla = 17.06 * (5.05 - 2.50)                    # planta_exterior * (techo - cubierta media)
Vtot = Vtot_casco + V_casilla
K1 = 0.2 + 0.02 * math.log10(Vtot)
GT = K1 * Vtot
K1c = 0.2 + 0.02 * math.log10(Vtot_casco); GTc = K1c * Vtot_casco   # sin casilla
P("\n== Aplicabilidad (F32 Sec. 3, 4.1, 4.2, 8.4; F33 Art. 8) ==")
P(f"Numeral cubico (L B D) = {L_fb:.2f} x {B:.2f} x {D:.2f} = {L_fb*B*D:.0f} m3 (> 50 m3: no exceptuada por Sec. 3; [NV] definicion exacta del numeral)")
P(f"Volumen total cerrado: casco hasta cubierta (con arrufo y combado) = {Vtot_casco:.1f} m3 + casilla {V_casilla:.1f} m3 = {Vtot:.1f} m3")
P(f"Arqueo bruto GT (Convenio 1969, GT = K1 V, K1 = 0,2 + 0,02 log10 V; formula NO esta en fuentes/ -> [NV]) = {GT:.1f}; sin casilla GT = {GTc:.1f}")
P(f"  => GT {GTc:.0f}-{GT:.0f}: INDETERMINADO respecto de 50 (Ord. 29/71 Art. 8 aplica a arqueo total >= 50, F33); se adoptan las marcas (criterio conservador y la consigna las pide)")
P("L >= 18 m -> 5/03 Sec. 4.1 no la exime; Sec. 4.2 (no carga ni pasajeros: exenta de MARCAS pero debe cumplir Sec. 7) -> interpretacion a confirmar con catedra [NV]")
# ---- altura de proa
cond = {   # calados de A4 (cierre_v13.txt [10]): Tpp / Tpr (Ppp x=0, Ppr x=19,5)
    "Plena carga": (0.989, 0.915), "Salida": (0.985, 0.906), "Llegada 10 %": (0.872, 0.961), "T media carga (C0)": (0.959, 0.959)}
Lw = p.Lw
fb_req = 75 * Lw + 230
zdpr = float(c.zd(Lw))
P("\n== C1.1.4 Francobordo de proa Ord. 4-17 4.3.1.2 (verificable; F32 y PDF local) ==")
P(f"Costera (R. de la Plata / maritima): fb >= 75 Lw + 230 = {fb_req:.1f} mm (Lw = {Lw} m). Aguas protegidas: 52,5 Lw + 190 = {52.5*Lw+190:.1f} mm")
P(f"Cubierta en Ppr: z = {zdpr:.3f} m")
for k, (tpp, tpr) in cond.items():
    fb = (zdpr - tpr) * 1000
    P(f"  {k:20s} Tpr {tpr:.3f} m -> fb Ppr = {fb:7.0f} mm  ({fb/fb_req:.2f} x req.) {'CUMPLE' if fb>=fb_req else 'NO CUMPLE'}")
Tpr_max = zdpr - fb_req / 1000
P(f"  Tpr maximo admitido por 4.3.1.2 = {zdpr:.3f} - {fb_req/1000:.4f} = {Tpr_max:.3f} m (calado en Ppr)")
# calado medio maximo por la regla de proa con el asiento de plena carga (0,074 m por popa -> T_pr = Tm - 0,037)
Tm_max = Tpr_max + 0.074 / 2
P(f"  -> calado medio (Lw/2) maximo por altura de proa con asiento +7,4 cm: {Tm_max:.3f} m (plena carga: 0,952 m; margen {Tm_max-0.952:.3f} m)")
# Delta correspondiente
from scipy.optimize import brentq
Dm = c.hidrostaticas(Tm_max, n=801)['Delta']
P(f"     (Delta de casco sin asiento a T = {Tm_max:.3f} m: {Dm:.1f} t, vs 32,91 t plena carga: +{(Dm/32.908-1)*100:.0f} %)")
P("\n== Francobordo en el medio (disco) por condicion ==")
for k, (tpp, tpr) in cond.items():
    tm = (tpp + tpr) / 2
    P(f"  {k:20s} T(Lw/2) = {tm:.3f} m -> FB en x={x_mid_fb:.2f}: {1000*(Dfb - (tpp+(tpr-tpp)*x_mid_fb/Lw)):.0f} mm")
P("\n== Condiciones de 5/03 Sec. 7 (F32): FB >= D - T_esc ; D - T_est ; D - T_cmp ; FB_geom ; >= 50 mm ==")
P("  Sec. 7.2: FB >= 50 mm: CUMPLE (FB medio ~1,5 m).")
P("  FB >= D - T_esc: T_esc = calado de escantillonado = dato de C3 [NV hasta C3]; condicion de diseno: T_esc >= calado maximo operativo.")
P("  FB >= D - T_est: T_est = calado maximo con criterios de estabilidad OK = salida de C1.3.5 (A4) [pendiente].")
P("  FB >= D - T_cmp: compartimentado: pendiente del Debate 5 (C1.1.6).")
P("  FB >= FB_geom (Ap. I 2.3, L < 24 m: formula con D, L y espesor de chapa): [NV] NO LEGIBLE en F32 -> pedir a la alumna el PDF 5/03 (Ap. I 2.3 y 2.4.2).")
P("  Referencia SOLO de rango (no valor de diseno; otra zona): Ap. II RdlP/lacustre tipo B L<=30 m = 285 mm (F32). FB disponible ~1 500 mm = 5x esa referencia.")
P("\n== Calado maximo de francobordo (provisional) = min(D - FB_geom [NV], T_esc [C3], T_est [C1.3.5], T_pr-regla de proa) ==")
P(f"  Cota verificada hoy: la regla de proa limita el calado medio a {Tm_max:.2f} m; el resto [NV]. Se adopta T_LL provisional 1,10 m SOLO para el croquis (T plena + 0,15 m; no normativo).")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida_c1", "francobordo.txt"), "w").write("\n".join(out) + "\n")
