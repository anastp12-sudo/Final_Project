"""A7 C4-V05: (a) volumen bruto de E3/E2 y CO2 (HSC 7.7.3.4: 40 %, 0,56 m3/kg, 2 descargas); (b) geometria de luces: altura de L1, separaciones, sector de popa vs cofre de CO2 (A4-209), cuña;
(c) mastil: f1 de Rayleigh y tension de viento. No importa modulos de A3/A4. Sin regresiones (R2 n/a)."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c4_common as C
M = C.M; V14 = C.V14
c = V14.CascoT(801, void=False)
L = []
def P(s=""): print(s); L.append(s)
def vol(x0, x1, z_piso=None):
    xs = np.linspace(x0, x1, 901); A = []
    for xx in xs:
        i = int(np.argmin(abs(c.x - xx)))
        pts = c.V[i]; y = pts[:, 0]; z = pts[:, 1]
        a = 0.5*np.sum(y*np.roll(z, -1) - np.roll(y, -1)*z); A.append(abs(a))
    return float(np.trapezoid(A, xs))
P("== 1. CO2 fijo (HSC 7.7.3.4) ==")
VE3 = vol(5.5, 10.0); VE2 = vol(2.0, 5.5)
P(f"  volumen bruto del casco (hexagono hasta cubierta, sin descontar maquinas): E3 (x 5,5-10,0) {VE3:.1f} m3 (A4 48,2) ; E2 (x 2,0-5,5, sin descontar tuneles/TF) {VE2:.1f} m3")
for nm, V in (("E3 A7", VE3), ("E3 A4", 48.2)):
    kg = 0.40*V/0.56
    P(f"  {nm}: 40 % x {V:.1f} / 0,56 = {kg:.1f} kg por descarga ; 2 descargas {2*kg:.1f} kg ; cilindros: 2 x 45 = 90 kg -> {90/(2*kg):.2f}x ; un cilindro (45 kg) cubre {45/kg:.2f} descarga")
P(f"  35 % (incluido guardacalor): {0.35*VE3/0.56:.1f} kg ; con 30 %/35 % de GT<2000 (7.7.3.4.2, ambiguo): {0.30*VE3/0.56:.1f} kg")
P(f"  Sensibilidad: V maximo para que 1 cilindro de 45 kg sea una descarga: {45*0.56/0.40:.1f} m3 ; E3 con el 20 % mas de volumen: {0.4*1.2*VE3/0.56:.1f} kg")
P(f"  Aislacion A-60 5,3 kg/m2 + A-30 4,0 kg/m2: 54 m2 -> {54*5.3:.0f} kg (todo A-60) / {54*4.0:.0f} kg (todo A-30): A4 385 kg es {385/54:.2f} kg/m2 prom. (consistente 4,0-5,3); [EST]")
# --- 2. luces
P("\n== 2. Luces COLREG (Anexo I) ==")
zcc83 = float(c.itp["zcc"](8.30)); zd83 = float(c.itp["zd"](8.30))
for nm, z in (("trancanil", zd83), ("crujia (cubierta continua mas alta)", zcc83)):
    P(f"  cubierta bajo el mastil x 8,30: {nm} z {z:.3f} -> L1 z 9,15: {9.15-z:.3f} m (>= max(6; BOA 6,55) = 6,55 ; con B 6,00: 6,00) {'OK' if 9.15-z >= 6.55 else 'NO'}")
P(f"  L3 z 6,55: {6.55-zcc83:.3f} m >= 4,0 | L2-L3 {8.65-6.55:.2f} >= 2,0 | L1-L8 {9.15-7.10:.2f} >= 2,0 | L4/L5 z 6,30: {6.30-zcc83:.3f} m <= 0,75 x {9.15-zcc83:.3f} = {0.75*(9.15-zcc83):.3f}")
# sector de popa: L6 en (0,40; 0; z), sector = +-67,5 gr del eje de popa (direccion -x). El cofre esta en x 4,30-5,10 (a PROA de L6)
xL6 = 0.40
cof = [(4.30, 2.35), (4.30, 2.85), (5.10, 2.35), (5.10, 2.85)]
P("  Cofre de CO2 (x 4,30-5,10, |y| 2,35-2,85; tope z 3,97) respecto de L6 (x 0,40): marcaciones desde el eje de POPA (-x):")
for (xx, yy) in cof:
    dx = xx - xL6
    brg_popa = np.degrees(np.arctan2(abs(yy), -dx))      # 0 = hacia popa; 180 = hacia proa
    brg_proa = np.degrees(np.arctan2(abs(yy), dx))
    P(f"    esquina ({xx:.2f}; {yy:.2f}): dx = {dx:+.2f} m (a PROA de la luz) ; angulo desde el eje de proa {brg_proa:.1f} gr ; desde el eje de popa {brg_popa:.1f} gr -> sector de popa +-67,5: {'DENTRO' if brg_popa <= 67.5 else 'FUERA'}")
P("  => A4-209/A3-222/V14b: '26,6-36,2 gr del eje de popa' es el angulo medido desde el eje de PROA (atan(dy/dx), dx > 0); el cofre queda a 143,8-153,4 gr del eje de popa, FUERA de los 135 gr (+-67,5): la luz de popa no ve el cofre.")
P("  Chequeo de costados L4/L5 (x 8,00; sectores de proa 0-112,5 gr): el cofre (x 4,3-5,1) esta a popa de la luz: marcacion desde proa > 112,5 -> fuera; y z luz 6,30 >> tope 3,97.")
P("  Otras obstrucciones a popa de L6 (x < 0,40): ninguna (pasamanos x >= 0,30 a 0,9 m; L6 a z 3,75 queda 0,6 m sobre la baranda z 2,5+0,9 = 3,4).")
# remolque
P("  L7: separacion con L6 = 2,00 m: Anexo I 2(i) (F65 l.27) trata 2-3 luces todo horizonte en linea vertical (L >= 20 m: >= 2 m); aplicada por analogia a luz de remolque/popa [NV literal]. Con L6 z 3,75: L7 z 5,75 (separacion 2,00 igual).")
P("  Regla 24(a)(i) (F65 l.10): remolque > 200 m exige 3 luces de tope en vertical; el cuadro de A3 (c4_luces_cuadros.csv) lista L1 + L8 tambien para > 200 m (cabo de 70 m: el caso > 200 m no se da; falta la 3.a luz o la restriccion operativa).")
# --- 3. mastil
P("\n== 3. Mastil Ø193,7 x 5 Al sin riostras, voladizo de 4,20 m ==")
E_ = 70e9; Do, t = 0.1937, 0.005; Di = Do - 2*t
I = np.pi/64*(Do**4 - Di**4); mu = 2700*np.pi/4*(Do**2 - Di**2); Lm = 4.20
P(f"  I {I*1e8:.0f} cm4 ; m' {mu:.2f} kg/m ; masa del tubo {mu*Lm:.1f} kg (A4: +30 kg totales con luces y cable, incremental sobre el mastil de C0)")
for Mt in (12, 20, 31.5):
    k = 3*E_*I/Lm**3; me = Mt + 0.2357*mu*Lm
    f1 = np.sqrt(k/me)/(2*np.pi)
    P(f"  masa en punta {Mt} kg: f1 (Rayleigh, empotrado) = {f1:.1f} Hz  (A3 6,9 con 12 kg; A4 FE 4,9) ; eje 770 rpm = 12,8 Hz (ventana 10,0-15,4) ; paso de pala 5 x 9,96 Hz = 49,8 Hz")
V = 50*0.5144; q = 0.5*1.225*V**2; F = q*1.2*Do*Lm; Mb = F*Lm/2 + q*1.2*0.3*(Lm - 0.3)   # + radar 0,3 m2 en la parte alta
Zm = I/(Do/2)
P(f"  viento 50 kn: q {q:.0f} Pa ; F tubo {F:.0f} N + radar/antenas 0,3 m2 ; M base {Mb/1e3:.2f} kN m ; sigma = {Mb/Zm/1e6:.1f} N/mm2 (A3 5 ; A4 < 27 ; admisible HAZ 5083 ~ 75-100)")
P(f"  Area de viento del mastil: tubo {Do*Lm:.2f} m2 + radar/antenas [EST] -> 1,6 m2 de A4 a z 7,0 [EST]; sustituye 1,0 m2 a z 6,2 de v14: efecto K7 ya incluido en V03")
open(os.path.join(H, "salida", "c4_05_incendio_luces.txt"), "w").write("\n".join(L))
