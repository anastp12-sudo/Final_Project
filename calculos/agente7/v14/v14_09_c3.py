"""V14-C3: presion de slamming ABS HSC 2013 3-2-2/1.1.2, n_cg (minimo de la regla y formula reconstruida con Tabla 1), chapa de fondo 3-2-3/1.3, perfiles (SM 3-2-4/1.3.1) de los 8 cambios, tunel (areas y masa), vigas de izado, peso de casco.
Entradas de A4 solo como DATO (s, l, perfiles de c3_valores/c3_abs_escantillones); la regla se lee de contexto/texto/ABS_HSC_estructura.txt. Rotulos: [REC] formula reconstruida del texto garbled, [EST], [NV]. Sin regresiones (R2 n/a). python3 -I v14_09_c3.py"""
import os, sys, math, csv, io, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7v14 as V14
M = V14.M; R = V14.R
L = []
def P(s=""): print(s); L.append(s)
# ---------- 1. cargas
Lw = 19.5; Lr = 0.97*Lw; Delta = 34404.0
cc = V14.CascoT(801); h = cc.hidro_vertical(0.9736, 0.2975)
Bw = h["bwl"]; Bw_a4 = 5.266
P(f"L ABS (3-1-1/3.1, 97 % de Lw) = {Lr:.3f} m ; Bw mi motor a T 0,9736 {Bw:.3f} m (A4 usa 5,266 de C0 v13); Delta {Delta:.0f} kg")
nmin = 2.0 if Lr <= 12 else (1.0 if Lr >= 24 else 2.0-(Lr-12)/12)
P(f"n_cg minimo de la regla (3-2-2/1.1: 2,0 g a 12 m -> 1,0 g a 24 m, interpolado) = {nmin:.4f} g (A4 1,424)")
for Vm in (21.0, 21.9):
    nmax = 1.39+0.256*Vm/math.sqrt(Lr); P(f"n_cg maximo (1,39 + kn V/sqrt(L), kn 0,256) a V {Vm} kn = {nmax:.3f} g (A4 techo 2,70 con Vmax 22,24 kn)")
def pb(n, Bw_=Bw_a4, D=Delta, FD=1.0, FV=1.0): return 0.1*D/(Lw*Bw_)*(1+n)*FD*FV
P(f"p fondo slamming = N1 Delta/(Lw Bw) (1+ncg) FD FV [REC] : Bw 5,266: {pb(nmin):.1f} kN/m2 (A4 81,2) ; Bw mio {Bw:.3f}: {pb(nmin, Bw):.1f} ; v13 con 34 000 kg: {pb(nmin, D=34000):.1f} (A4 80,3) ; cociente v14/v13 {34404/34000:.4f}")
pH = 9.8*(0.64*(0.0172*Lr+3.653)+1.10)
P(f"p fondo hidrostatica = N3 (0,64 H + d), H = 0,0172 L + 3,653 = {0.0172*Lr+3.653:.3f} m, d = T_esc 1,10: {pH:.1f} kN/m2 (<< slamming)")
psl = lambda n, Kv: 0.1*Delta/(Lw*Bw_a4)*(70-55)/(70-19.1)*(1+n*Kv)
P(f"p costado slamming [REC] bsx 55: Kv 1,0 {psl(nmin,1):.1f} (A4 23,9) ; Kv 2,0 {psl(nmin,2):.1f} (A4 38,0)")
# formula reconstruida ABS n_cg
def ncg_abs(h13, V, tau=4.0, beta=19.14, Bw_=Bw_a4, D=Delta): return 0.0078*(12*h13/Bw_+1.0)*tau*(50-beta)*V**2*Bw_**2/D
P("n_cg por la formula de la regla [REC: ncg = N2 (12 h1/3/Bw + 1,0) tau (50 - beta_cg) V^2 Bw^2/Delta, N2 0,0078; texto garbled pero con todos los terminos], tau >= 4 gr, beta_cg 19,14 gr, V = Vm 21,9 kn (3-2-2 Tabla 1):")
for lab, h13 in (("Riverine 0,5 m", 0.5), ("L/12 (nota 1) 1,576 m", Lr/12), ("Coastal 2,5 m", 2.5), ("High-speed 4 m", 4.0)):
    n = ncg_abs(h13, 21.9); nn = min(max(n, nmin), 1.39+0.256*21.9/math.sqrt(Lr))
    P(f"   {lab:24s}: formula {n:.2f} g -> n_cg efectivo {nn:.2f} g -> p fondo {pb(nn):.1f} kN/m2 ({100*(pb(nn)/pb(nmin)-1):+.0f} % vs base 1,42 g)")
# ---------- 2. chapa de fondo
K = [(1.0, .308), (1.1, .348), (1.2, .383), (1.3, .412), (1.4, .436), (1.5, .454), (1.6, .468), (1.7, .479), (1.8, .487), (1.9, .493), (2.0, .497)]
def kk(r): return 0.5 if r >= 2 else (0.308 if r <= 1 else float(np.interp(r, [a for a, b in K], [b for a, b in K])))
zonas = [("E1", 313, 500), ("E2", 316, 1000), ("E3", 320, 1000), ("E4", 333, 1000), ("E5a", 360, 500), ("E5b", 453, 500)]
sy_w = 125.0   # 5083-H116 soldado, de A4/F57 [NV Part 2]
qa = 115.0/min(215.0, 0.7*275.0); tmin = max(0.70*math.sqrt(Lr*qa)+1.0, 4.0)
P(f"\nChapa de fondo 3-2-3/1.3.1: t = s sqrt(k p /(1000 sigma_a)); sigma_a = sigma_y soldado 125 N/mm2 (fuera de 0,4L, Tabla 2 nota 2) [NV Part 2]; minimo 1.3.3(a) {tmin:.2f} mm; rigidez 0,012 s")
P(f"{'zona':5s} {'s':>5s} {'l':>5s} {'k':>5s} | {'t pres 1,42g':>12s} {'0,012s':>7s} {'req':>5s} -> com | {'t pres 2,70g':>12s} -> com | A4 req / adoptado")
A4t = {"E1": (5.46, 6), "E2": (5.69, 6), "E3": (6.07, 7), "E4": (6.32, 7), "E5a": (6.04, 7), "E5b": (6.83, 7)}
com = lambda t: math.ceil(t-1e-9) if t <= 8 else math.ceil(t)
for z, s, l in zonas:
    k = kk(l/s); out = []
    fsig = 0.9 if z in ("E3", "E4") else 1.0     # Tabla 2: 0,90 sigma_y dentro de 0,4L central (x 5,7-13,2 m: E3, E4); sigma_y fuera (nota 2)
    for n in (nmin, 2.70):
        p = pb(n); tp = s*math.sqrt(k*p/(1000*sy_w*fsig)); req = max(tp, 0.012*s, tmin); out.append((tp, req, com(req)))
    P(f"{z:5s} {s:5d} {l:5d} {k:5.3f} | {out[0][0]:12.2f} {0.012*s:7.2f} {out[0][1]:5.2f} -> {out[0][2]:3d} | {out[1][0]:12.2f} -> {out[1][2]:3d} | {A4t[z][0]} / {A4t[z][1]} mm")
# ---------- 3. perfiles (SM 3-2-4/1.3.1) de los 8 cambios
def smT(hw, tw, bf, tf, tp, b):
    A = [b*tp, hw*tw, bf*tf]; z = [tp/2, tp+hw/2, tp+hw+tf/2]; At = sum(A); zc = sum(a*zz for a, zz in zip(A, z))/At
    I = b*tp**3/12+hw**3*tw/12+bf*tf**3/12+sum(a*(zz-zc)**2 for a, zz in zip(A, z)); return min(I/(tp+hw+tf-zc), I/zc)/1e3
def parse(n):
    a, b = n[1:].split("+"); hw, tw = [float(v) for v in a.split("x")]; bf, tf = [float(v) for v in b.split("x")]; return hw, tw, bf, tf
sy_pf = 125.0   # varengas/vagras armadas de chapa 5083 soldada (A4: lock 5083-H116)
cambios = [("E1 varenga", "T110x5+60x5", "T120x5+50x5", 81.2, 0.500, 1.173, 0.8, 6), ("E2 vagra fondo", "T140x5+50x6", "T140x6+50x5", 81.2, 0.900, 1.000, 0.8, 6), ("E2 varenga", "T160x6+80x6", "T160x6+100x5", 81.2, 1.000, 1.237, 0.8, 6),
           ("E3 vagra fondo", "T140x5+50x6", "T120x6+60x6", 81.2, 0.900, 1.000, 0.8, 7), ("E3 varenga", "T160x6+80x6", "T160x6+100x5", 81.2, 1.000, 1.238, 0.8, 7), ("E4 vagra fondo", "T140x5+50x6", "T120x6+60x6", 81.2, 0.900, 1.000, 0.8, 7)]
P(f"\nPerfiles (3-2-4/1.3.1: SM = 83,3 p s l^2 / sigma_a ; transversales/vagras de fondo slamming 0,80 sigma_y, sigma_y soldado 115 N/mm2 [NV Part 2]). SM_prov con chapa asociada b = 30 tp [EST]; corte de alma tw >= ...")
P(f"{'miembro':16s} {'SMreq':>6s} {'1,05x':>6s} | v13 SMprov | v14 SMprov | v13/req v14/req (A7, b_ef 30t) | v13 cumple 1,05? v14?")
for nm, old, new, p, s, l, f, tp in cambios:
    req = 83.3*p*s*l**2/(f*sy_pf); a = smT(*parse(old), tp, 30*tp); b = smT(*parse(new), tp, 30*tp)
    P(f"{nm:16s} {req:6.1f} {1.05*req:6.1f} | {old:12s} {a:6.1f} | {new:12s} {b:6.1f} | {a/req:5.3f} {b/req:5.3f} | {'SI' if a >= 1.05*req else 'NO'} {'SI' if b >= 1.05*req else 'NO'}")
# corte de alma (3-2-4/1.9.1; texto garbled -> forma de A4 [REC]: t = 1000 p s l /(2 dw tau_a), tau_a = 0,75 tau_yw fondo primario, tau_yw = syw/sqrt(3))
tau_a = 0.75*sy_pf/math.sqrt(3)
for nm, hw, tf_, tw, p_ in (("vagra E3/E4 T140x5+50x6 (v13) con p 80,3", 140, 6, 5, 80.3), ("vagra E3/E4 T140x5+50x6 (v13) con p 81,2", 140, 6, 5, 81.2), ("vagra E3/E4 T120x6+60x6 (v14) con p 81,2", 120, 6, 6, 81.2)):
    t_req = 1000*p_*0.9*1.0/(2*(hw-tf_)*tau_a)
    P(f"  corte de alma {nm}: dw {hw-tf_} mm, tau_a {tau_a:.1f} N/mm2 -> tw_req {t_req:.2f} mm vs tw {tw} ({'cumple' if tw >= t_req else 'NO cumple'}, margen {100*(tw/t_req-1):+.1f} %) (A4: 5,04 > 5 a 81,2 kPa; 4,98 a 80,3)")
# ---------- 3b. viga de izado I216 (alma 200x6 + 2 alas 80x8, luz 1,30 m, 2,5 t, factor 1,5 [EST])
Pz = 2.5*9.80665*1.5; Mz = Pz*1.30/4; I = 6*200**3/12+2*(80*8**3/12+80*8*104.0**2); SMz = I/108.0/1e3
P(f"\nViga de izado I216: P {Pz:.1f} kN, M = P L/4 = {Mz:.2f} kN.m ; SM_prov {SMz:.1f} cm3 ; sigma = {1000*Mz/SMz:.1f} N/mm2 ; SM_req con 0,75 syw (93,75): {1000*Mz/93.75:.0f} cm3 ; con 0,60 syw (75): {1000*Mz/75.0:.0f} cm3 (A4 SM_req 145; prov 165; sigma 83) ; masa {4*1.5*(200*6+2*640)*2.7e-3:.1f} kg + 5 kg ancamos")
Tz = lambda hw, tw, bf, tf: (lambda A, zc: min((tw*hw**3/12+hw*tw*(hw/2-zc)**2+bf*tf**3/12+bf*tf*(hw+tf/2-zc)**2)/zc, (tw*hw**3/12+hw*tw*(hw/2-zc)**2+bf*tf**3/12+bf*tf*(hw+tf/2-zc)**2)/(hw+tf-zc))/1e3)(hw*tw+bf*tf, (hw*tw*hw/2+bf*tf*(hw+tf/2))/(hw*tw+bf*tf))
P(f"  T220x8+100x10 (A3): SM minimo {Tz(220,8,100,10):.0f} cm3 (A4 94) -> {'NO cumple' if Tz(220,8,100,10) < 1000*Mz/93.75 else 'cumple'} (req {1000*Mz/93.75:.0f}-{1000*Mz/75.0:.0f})")
# ---------- 4. tunel
tx, tp_ = V14.cargar_tunel(); xs = tx
xo, co = M.cargar_offsets()
from scipy.interpolate import PchipInterpolator as _Pc
_zk = _Pc(xo, co['zk']); _hc = _Pc(xo, co['hc']); _zc = _Pc(xo, co['zc'])
def zf(x, y): return float(_zk(x)) + (float(_zc(x))-float(_zk(x)))*abs(y)/float(_hc(x))
arc = []; cho = []
cy, cz, Rr = 1.10, 0.2299, 0.54
for q in tp_:
    q = np.array(q); n = len(q); a_ = c_ = 0.0; xk = xs[len(arc)] if len(arc) < len(xs) else xs[-1]
    for i in range(n):
        p0, p1 = q[i], q[(i+1) % n]; d = math.hypot(*(p1-p0))
        on = not (abs(p0[1]-zf(xk, p0[0])) < 2.5e-3 and abs(p1[1]-zf(xk, p1[0])) < 2.5e-3)
        if on: a_ += d
        else: c_ += d
    arc.append(a_); cho.append(c_)
xx = np.concatenate([[0.0], xs]); arc = np.array([arc[0]]+arc); cho = np.array([cho[0]]+cho)
Aarc = np.trapezoid(arc, xx); Acho = np.trapezoid(cho, xx)
P(f"\nTunel (por tunel, poligonos A3): superficie del techo (arco) {Aarc:.3f} m2 ; 'cuerda'/fondo quitado {Acho:.3f} m2 (A3/A4: 4,48 techo; 4,06-4,16 fondo ambos tuneles); 2 tuneles: techo {2*Aarc:.2f} m2, fondo quitado {2*Acho:.2f} m2")
for t_arc, f_ in ((7.0, 1.35), (7.0, 1.0)):
    m_arc = 2*Aarc*t_arc*2.70*f_; m_fon = 2*Acho*6.0*2.70*f_
    P(f"  techo {t_arc:.0f} mm x factor {f_}: {m_arc:.0f} kg ; fondo quitado 6 mm: {m_fon:.0f} kg ; neto {m_arc-m_fon:.0f} kg (A4: 114 - 89 = 25 kg)")
P("  Resto de la estructura del tunel (anillos cada 0,5 m, 2 largueros T100x6+50x8 por tunel, rails 2x60x8, doblador 10 mm, limera, BH1, soldadura): A4 183 kg netos total [163-210]; el aporte de A3 EST 161 kg (113-209). 183 + arbotante 16 kg (ya en P1b) = 199 kg: aritmetica OK; 199/161 = +24 % (dentro de la banda +-30 %).")
# aritmetica del total de peso
P("\nPeso de casco (A4 c3_cierre_pesos.csv): suma de partidas")
rows = list(csv.reader(open(os.path.join(R, "agente4", "c3_salida", "c3_cierre_pesos.csv"))))
P(" | ".join(rows[0][:5]))
tot = 0
for r in rows[1:]:
    P(" | ".join(r[:5]))
open(os.path.join(H, "salida", "v14_09_c3.txt"), "w").write("\n".join(L))
