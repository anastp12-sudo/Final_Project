"""A4-79 Auditoria Grubisic (F28): W100 por E_S, validacion de escala, casillaje fisico, sensibilidad con cierre v12.
Reproducir: cd calculos/agente4/grubisic_a79 && python3 -I grubisic_a79.py > salida.txt"""
import os, sys, io, contextlib, math
H = os.path.dirname(os.path.abspath(__file__))
# ---------------- 1. Metodo Grubisic (ec. 30-41) ----------------
def ES(D_t, LP, LOA, LWL, BM, DX, TX, NWTB):
    S1 = 2.825*math.sqrt(D_t*LP); S2 = 1.09*(2*LOA+BM)*(DX-TX); S3 = 0.823*(LOA+LWL)/2*BM; S4 = 0.6*NWTB*BM*DX
    SR = S1+0.73*S2+0.69*S3+0.65*S4
    fdis = 0.7+2.4*(D_t/1.025)/(LWL**2-15.8); ctd = 1.144*(TX/DX)**0.244
    return dict(S1=S1,S2=S2,S3=S3,S4=S4,SR=SR,fdis=fdis,ctd=ctd,ES=fdis*ctd*SR)
fSAR = lambda N: 0.7202+0.0628*N
FMAT = dict(MS=17.28, HTS=11.03, AL=7.86, FRP=11.36, FRPS=7.00, WLAM=9.00)   # x1e-3 (inferido)
FSRV = dict(MIL=1.007, MY=1.013, PATROL=1.089, WORK=1.384, SAR=1.439)
def WS(es, N, srv, mat, KS=1.0, esc=1e-3): return KS*fSAR(N)*FSRV[srv]*FMAT[mat]*esc*es**1.33
print("== 0. Validacion de escala f_MAT x1e-3 ==")
print("K0*1500^1.3318 =", round(0.0112*1500**1.3318,1), "t (Fig.7 ~190-200 t)")
n = dict(MS=7,HTS=12,FRP=7,AL=8); fm = sum(n[k]*FMAT[k] for k in n)/34
print("f_MAT medio ponderado DB1 =", round(fm,2), "-> x1e-3 x f_SAR(N=3) x f_SRV(1,05) =", round(fm*1e-3*fSAR(3)*1.05,4), "vs K0 0,0112 (", round(100*(fm*1e-3*fSAR(3)*1.05/0.0112-1),1), "%)")
print("Sin escala daria", round(0.0112*1500**1.3318*1000/1000), "-> W100 x1000 (absurdo): la escala 1e-3 es la unica coherente. Paper NO trae ejemplo de buque con W_S: NV formal, coherente.")
# ejemplo A2 (Damen-like) reproducido
e = ES(38,17.5,19.3,17.5,4.8,2.1,1.1,5); print("Ejemplo A2: SR %.1f ES %.1f ES^1.33 %.0f W100 AL PATROL N=3 %.2f t"%(e['SR'],e['ES'],e['ES']**1.33,WS(e['ES'],3,'PATROL','AL')))
# ---------------- 2. Nuestro casco ----------------
LOA,LWL,BM,DX,TX,D = 21.0,19.5,6.0,2.45,0.98,34.67
print("\n== 1. Nuestro casco (v12: LOA 21; Lw 19,5; BM 6,0; DX 2,45; TX 0,98; D 34,67 t; LP=Lw) ==")
res = {}
for nw in (5,6):
    e = ES(D,LWL,LOA,LWL,BM,DX,TX,nw); res[nw]=e
    print("NWTB",nw,{k:round(v,3) for k,v in e.items()})
e = res[5]
print("Areas reales A3 (fondo 86,5; costado 71,8; cubierta 107,8; mamparos 9,9..4,6) vs S1..S4:", round(e['S1'],1), round(e['S2'],1), round(e['S3'],1), round(e['S4'],1))
for srv in ("MIL","PATROL","WORK","SAR"):
    print(srv, [round(WS(res[nw]['ES'],3,srv,'AL'),2) for nw in (5,6)])
W0 = WS(e['ES'],3,'PATROL','AL')
print("Central: N_LR 3, PATROL, NWTB 5 ->", round(W0,2), "t")
lo = WS(res[5]['ES'],2,'MIL','AL'); hi = WS(res[6]['ES'],4,'WORK','AL')
print("Banda parametrica (N 2-4, MIL..WORK, NWTB 5-6):", round(lo,2), "-", round(hi,2))
print("Con sigma 10,3 % (IMAM 2009, F05) sobre central:", round(W0*.897,2), round(W0*1.103,2), "; con 13,22 %:", round(W0*(1-.1322),2), round(W0*1.1322,2))
print("Rango de uso del E_S: DB1 hasta ~1700 m2; nuestro", round(e['ES'],0), "m2 (dentro).")
# ---------------- 3. Casillaje fisico ----------------
print("\n== 2. Casillaje (cabina x 7,5-13,0; y +-1,6; z piso 2,95 -> techo 5,05) ==")
RHO=2700.0
per = 2*4.6+2*math.hypot(0.9,0.6)+2.0+3.2   # laterales, chaflanes, frente, popa
h = 2.0; A_par = per*h; A_techo = 5.5*3.2-2*0.5*0.9*0.6
print("perimetro %.2f m; paredes %.1f m2; techo %.1f m2"%(per,A_par,A_techo))
def casillaje(tp,tt,apert,ref,puertas,otros):
    chapa = (A_par*(1-apert)*tp + A_techo*tt)*1e-3*RHO   # kg
    return chapa, chapa*(1+ref)/1000+puertas+otros          # total en t
cases = {"bajo":(3,3,0.35,0.30,0.08,0.10),"central":(4,4,0.30,0.40,0.12,0.18),"alto":(5,5,0.20,0.50,0.16,0.30)}
for k,v in cases.items():
    c,t = casillaje(*v); print(k, "t_par/techo", v[0],v[1],"mm; aperturas",v[2],"; ref",v[3],"-> chapa %.0f kg; total %.2f t"%(c,t))
print("Otros = trunks de escaleras (2), consola/timonera, base de mastil y radar (0,25 t del vigente en parte); puertas 4 x 30 kg central. Vidrio: parabrisas 12+12 contado aparte; vidrios laterales ~6-8 m2 x 8 mm (0,12-0,16 t) NV en que grupo estan.")
print("Vigente (pesos.py): 25 kg/m2 x a_sup x 1,35 + 0,25 = 2,935 t; implica ~", round((2.935-0.25)/1.35*1000/ (A_par+A_techo),1), "kg/m2 sobre A_par+A_techo =", round(A_par+A_techo,1), "m2 (chapa 4 mm = 10,8 kg/m2).")
# ---------------- 4. Sensibilidad con cierre v12 ----------------
src = open(os.path.join(H,"..","cierre_v12","cierre_v12.py"),encoding="utf-8").read().split("# ---------- 0. Control")[0]
ns = {"__file__": os.path.join(H,"..","cierre_v12","cierre_v12.py"), "__name__":"cv12"}
with contextlib.redirect_stdout(io.StringIO()):
    os.chdir(os.path.join(H,"..","cierre_v12")); exec(compile(src,"cierre_v12","exec"), ns)
cierre, pot, CP = ns["cierre"], ns["pot"], ns["CP_NEW"]
sup0 = CP["superestructura"]["peso_t"]
def corre(nm, mc, sup):
    CP["superestructura"]["peso_t"] = sup; r = cierre(mc); p = pot(r); CP["superestructura"]["peso_t"] = sup0
    print("%-34s casco %.2f sup %.2f | D %.2f T %.3f LCG %.3f KG %.3f GM %.2f MCR %4.0f L/MN %.2f aut %.0f MN res %.1f%% | asiento %.1f cm (LCG-LCB %.2f%% Lw)"%(nm,mc,sup,r['W'],r['T'],r['LCG'],r['KG'],r['GM0'],p['MCR'],p['q'],p['aut'],p['res'],r['asiento_cm'],100*r['dif']/ns['Lw']))
    return r,p
print("\n== 3. Sensibilidad (cierre v12, modo SUMA, margen 15 %) ==")
corre("v12 vigente",12.5,sup0)
cc = {k:casillaje(*v)[1] for k,v in cases.items()}
corre("casco 12,5 + casillaje PROPUESTO 1,1",12.5,1.1)
corre("casco 12,5 + casillaje 0,7 (banda baja)",12.5,0.7)
corre("casco 12,5 + casillaje fisico 1,2",12.5,1.2)
corre("casco 12,5 + casillaje fisico 0,9",12.5,0.9)
corre("casco 12,5 + casillaje fisico 1,5",12.5,1.5)
corre("Grubisic W100 total (sup 0,25)",W0,0.25)
corre("Grubisic W100 banda alta (sup 0,25)",hi,0.25)
corre("Grubisic W100 banda baja (sup 0,25)",lo,0.25)

# iteracion de punto fijo: Delta de Grubisic depende de W100 (S1, f_DIS usan Delta)
print("\n== 4. Iteracion D <-> W100 (central, N 3, PATROL, NWTB 5) ==")
Dk = 34.67
for i in range(6):
    r,_ = corre("iter %d"%i, 0,0) if False else (None,None)
    Wg = WS(ES(Dk,LWL,LOA,LWL,BM,DX,TX,5)['ES'],3,'PATROL','AL')
    CP["superestructura"]["peso_t"]=0.25; rr = cierre(Wg); CP["superestructura"]["peso_t"]=sup0
    print(i, "D_in %.2f -> W100 %.3f -> D_cierre %.2f"%(Dk,Wg,rr['W'])); Dk = rr['W']

# ---------------- 5. Grupos de Grubisic (R2 >= 0,8) vs vigentes ----------------
print("\n== 5. Contraste por grupos (L=(LOA+LWL)/2=%.2f; B=6,0; D=2,45; SPB=1102 kW; R2>=0,8) =="%((LOA+LWL)/2))
L=(LOA+LWL)/2; B=6.0; Dd=2.45; PB=1102.0
g = {"W200 (46) R2 0,933": (L*B*Dd*PB)**0.45/31.45, "W300 (47) R2 0,919": (L*B*Dd)**1.24/592, "W400 (50) R2 0,884": 0.00053*L**2.254,
     "W500 (52) R2 0,918": 0.000772*(L*B)**1.784, "W600 (53) R2 0,841": 0.0097*L**2.132}
for k,v in g.items(): print("%-22s %.2f t"%(k,v))
WU = 0.036*34.67; sg = sum(g.values())
print("W700 (54,55): NO usar (R2<0,8); W_U = 0,036 W_FL = %.2f t"%WU)
for nm,W100 in (("W100 G central",W0),("W100 G iterado",7.29),("W100 propio 12,5+1,1",13.6)):
    print("%-22s rosca = %.2f t (sin W700)"%(nm,W100+sg+WU))
print("Vigente: rosca sin margen 25,11 t; con margen 15 %% 28,88 t. W200 vigente (motor+reductor+lineas+tuberias) = %.2f t"%(2.958+0.904+0.462))
print("Karayannis W=K*Em^1,36 con Em=L(B+T)+0,85L(D-T)=%.1f: K 0,0082-0,0169 (Al DB1) -> %.1f-%.1f t (solo rango, sin R2)"%(19.5*(6+0.98)+0.85*19.5*(2.45-0.98), 0.0082*(19.5*(6.98)+0.85*19.5*1.47)**1.36, 0.0169*(19.5*(6.98)+0.85*19.5*1.47)**1.36))
# ---------------- 6. Banda de rosca total vs sigma 13,22 % ----------------
print("\n== 6. Banda de rosca total ==")
Rs=28.88; Rsm=25.11
for sg_ in (0.1322,0.103):
    print("sigma %.2f%%: sobre rosca sin margen %.2f t = %.2f t; margen 15%% (%.2f t) = %.2f sigma"%(100*sg_,Rsm,sg_*Rsm,0.15*Rsm,0.15/sg_))
print("Banda actual del cierre: casco 10,9-14,3 -> rosca 27,04-30,95 (%.1f%% / +%.1f%%); con rosca +10 %% 12,5 t: ~+2,5 t. sigma 13,22 %% sobre 28,88 = +-%.2f t (1 sigma: %.2f-%.2f; 2 sigma %.2f-%.2f)"%(100*(27.04/28.88-1),100*(30.95/28.88-1),.1322*28.88,28.88*(1-.1322),28.88*1.1322,28.88*(1-.2644),28.88*1.2644))
