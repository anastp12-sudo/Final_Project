#!/usr/bin/env python3
"""Seleccion multicriterio de buques modelo (Agente 3, re-seleccion por aclaracion de la alumna).
Puntajes 0-5 por criterio; pesos suman 100. Salida: matriz_seleccion.csv, sensibilidad.csv, seleccion_modelos.png.
Los puntajes de criterios 1-3 se calculan por regla a partir de los datos; los 4-9 son juicio documentado en 'nota'.
Uso: python3 seleccion_modelos.py   (sin dependencias salvo numpy/matplotlib)"""
import csv, os, itertools
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
L_OBJ = 21.0
# ---- criterios y pesos (justificacion en equipo/decisiones_agente3.md) ----
CRIT = [("C1 eslora 19-23 m",12),("C2 personas (8+3)",10),("C3 v servicio 21-25 kn",8),
        ("C4 2 helices FPP",15),("C5 aluminio",10),("C6 mar abierto",10),
        ("C7 datos tecnicos",15),("C8 arreglo general",12),("C9 compat. Ord.4-17 (cub. corrida)",8)]
W = np.array([w for _,w in CRIT],float); assert W.sum()==100
def s_loa(L):   # 5 si 20-22; 4 si 19-23; decrece 1 punto por ~1,5 m fuera
    d = abs(L-L_OBJ)
    return 5 if d<=1 else 4 if d<=2 else max(0,round(4-(d-2)/1.5))
def s_pers(n):  # n = total tripulantes+practicos (requerido 11)
    return 5 if n>=11 else 4 if n==10 else 3 if n==9 else 2 if n==8 else 1 if n>=6 else 0
def s_v(v):     # velocidad de servicio/crucero declarada (kn); None = n/d
    if v is None: return 2
    return 5 if 21<=v<=25 else 4 if 18<=v<21 or 25<v<=28 else 3 if v>28 else 1
# nombre, LOA, personas, vserv, C4, C5, C6, C7, C8, C9, nota
# C4: 5=2 FPP confirmado, 4=2 lineas de eje no verificado FPP, 3=configurable/ambiguo, 2=n/d, 0=waterjet o 1 helice (excluyente)
# C5: 5=aluminio, 3=Al+FRP o n/d, 2=FRP, 1=acero.  C6-C9 juicio 0-5.
D = [
("BWB Pilot 22 WP",22.0,11,25,5,5,4,4,3,3,"Al, 2xD16MH 478 kW FPP, 3+8, ~300 MN/3000 L; datasheet (GA a pedir)"),
("BWB Pilot 20 WP",20.3,10,22,5,5,4,5,3,3,"Al, 2xD16MH, 2+8, >400 MN a 22 kn, 150 L/h; datasheet completo"),
("Hart ORC 181 Pilot",18.55,11,25,5,2,4,3,5,4,"GRP; 3+8; plano GA completo (2M71003-PL01); BV HSC; cubierta proa sin borda"),
("Metal Shark Defiant 64",19.5,9,None,3,5,4,1,3,5,"Al 5086; cubierta 360 grados enrasada, plataforma de embarco; sin dimensiones en el PDF"),
("Damen Stan Pilot 2205",22.7,8,25,5,2,5,4,2,3,"FRP (Damen) vs Al (planilla Ana): conflicto; 2xMTU 10V2000 FPP, BV Sea Area 3; sin GA"),
("Safehaven Interceptor 60",19.0,12,24,4,2,4,4,2,3,"GRP; 2xCAT C18 + Twin Disc; hasta 12 practicos; despl. rosca 26 t"),
("ZEYA LP (Unidelta, AR)",21.0,20,25,2,3,5,1,1,4,"Local Rio de la Plata; B=8,2 m dudosa (cat.?); 20 personas; sin GA ni propulsion/material"),
("Aresa Pilot 2200",22.0,11,25,3,2,4,3,1,3,"GRP; waterjet o FPP segun fuente; sin GA"),
("Aresa Pilot 1900",19.0,11,25,5,2,4,3,1,3,"GRP; FPP segun planilla Ana; sin GA"),
("Niche Berkeley",19.2,14,25,5,5,3,3,1,3,"Al; 2+12; 1800 kW; solo planilla Ana"),
("Southerly Genesis 18.5",19.2,11,25,5,5,3,3,1,3,"Al; 2+9; 25/29 kn; solo planilla Ana"),
("Hike Metal 18 m",18.0,10,25,4,5,3,2,1,3,"Al; 2x12V2000"),
("Docksta AP 20 m",19.4,None,22,2,5,4,2,1,3,"Al, hielo GL; propulsion y personas n/d"),
("HD 230 C",23.4,12,None,5,2,3,3,1,3,"GRP; 2+10; solo planilla Ana"),
("Camarc/Holyhead 16 m",16.6,8,25,5,2,4,4,5,4,"GRP; PDF con GA (en material_ana); LOA corta"),
("Vigor/Camarc 56",16.9,10,24,5,3,5,4,1,3,"2xC18 FPP; LOA corta"),
("PDL Pilot Cutter 16 m",16.45,11,18,5,3,4,2,4,3,"LOA corta, 18 kn"),
("Hart ORC 156",16.0,9,25,5,2,3,3,4,4,"GRP; 2+7; LOA corta"),
("Cheoy Lee 15 m",15.0,10,None,3,5,3,2,4,2,"Al; borda alta; LOA 15 m"),
("Damen Stan Pilot 1905",19.3,10,25,0,3,4,3,2,3,"EXCLUIDO: 2 waterjets"),
("Couach 2200 FPB",22.35,None,12,0,2,2,2,1,1,"EXCLUIDO: waterjets, no es lancha de practicos"),
("BWB Pilot 180",19.5,8,22,0,5,4,4,1,3,"EXCLUIDO: 1 motor/1 helice (Ord. 4.7.1)"),
]
rows=[]
for n,L,p,v,c4,c5,c6,c7,c8,c9,nota in D:
    s=np.array([s_loa(L),s_pers(p) if p else 2,s_v(v),c4,c5,c6,c7,c8,c9],float)
    tot=float((s*W).sum()/5)   # 0-100
    rows.append(dict(nombre=n,LOA=L,personas=p,v_kn=v,**{c:int(x) for (c,_),x in zip(CRIT,s)},total=round(tot,1),
                     excluido=int(c4==0),nota=nota))
    rows[-1]["_s"]=s
rows.sort(key=lambda r:(r["excluido"],-r["total"]))
for i,r in enumerate(rows,1): r["rank"]=i
with open(os.path.join(OUT,"matriz_seleccion.csv"),"w",newline="",encoding="utf-8") as f:
    cols=["rank","nombre","LOA","personas","v_kn"]+[c for c,_ in CRIT]+["total","excluido","nota"]
    w=csv.DictWriter(f,cols,extrasaction="ignore"); w.writeheader(); w.writerows(rows)
# ---- sensibilidad: pesos perturbados (Monte Carlo +-40 %), frecuencia en top-3/top-4 ----
rng=np.random.default_rng(1); N=5000; names=[r["nombre"] for r in rows]; S=np.array([r["_s"] for r in rows])
ex=np.array([r["excluido"] for r in rows],bool)
cnt3=np.zeros(len(rows)); cnt4=np.zeros(len(rows))
for _ in range(N):
    w=W*rng.uniform(0.6,1.4,len(W)); sc=(S*w).sum(1); sc[ex]=-1
    o=np.argsort(-sc); cnt3[o[:3]]+=1; cnt4[o[:4]]+=1
with open(os.path.join(OUT,"sensibilidad.csv"),"w",newline="",encoding="utf-8") as f:
    f.write("nombre,total,pct_top3,pct_top4\n")
    for n,r,a,b in zip(names,rows,cnt3,cnt4): f.write(f"{n},{r['total']},{100*a/N:.1f},{100*b/N:.1f}\n")
# pesos iguales
eq=(S.sum(1)/ (5*len(W)))*100; eq[ex]=-1
print("Pesos iguales, top4:",[names[i] for i in np.argsort(-eq)[:4]])
print(f"{'#':>2} {'modelo':26s} total  top3%  top4%")
for r,a,b in zip(rows,cnt3,cnt4): print(f"{r['rank']:>2} {r['nombre']:26s} {r['total']:5.1f} {100*a/N:5.1f} {100*b/N:5.1f}")
# ---- figura ----
fig,ax=plt.subplots(1,2,figsize=(15,7.5),gridspec_kw={"width_ratios":[1.2,1]})
sh=rows[:16]; y=np.arange(len(sh))[::-1]; left=np.zeros(len(sh))
cm=plt.cm.tab10(np.arange(9))
for j,(c,wt) in enumerate(CRIT):
    v=np.array([r["_s"][j]*wt/5 for r in sh]); ax[0].barh(y,v,left=left,color=cm[j],label=f"{c} (peso {wt})"); left+=v
ax[0].set_yticks(y); ax[0].set_yticklabels([f"{r['nombre']}" for r in sh]); ax[0].set_xlabel("Puntaje ponderado (0-100)")
for yi,r in zip(y,sh): ax[0].text(r["total"]+0.5,yi,f"{r['total']:.1f}",va="center",fontsize=8)
ax[0].set_title("Matriz de seleccion multicriterio (16 mejores; excluidos por 4.7.1/waterjet al final)"); ax[0].legend(fontsize=7,loc="upper center",bbox_to_anchor=(0.5,-0.08),ncol=3)
ax[1].barh(y,100*cnt3[:16]/N,color="#4c78a8",label="% top-3"); ax[1].barh(y,100*cnt4[:16]/N,color="#9ecae9",alpha=.6,label="% top-4")
ax[1].set_yticks(y); ax[1].set_yticklabels([]); ax[1].set_xlabel("% de 5000 sorteos de pesos (+-40 %)"); ax[1].legend(); ax[1].set_title("Robustez de la seleccion")
plt.tight_layout(); plt.savefig(os.path.join(OUT,"seleccion_modelos.png"),dpi=150)

# ---- contraste de los modelos elegidos con las decisiones vigentes (Opcion B, LOA 21 m) ----
# datos: fuentes/buques_modelo.csv (BWB 20/22 WP), planilla Ana (ORC 181); adoptado: valores_finales_C0 (B 6,00; T 1,15 con helices; 2x519 kW; 11,2 L/MN)
bwb20=dict(L=20.3,B=6.0,T=1.4,P=956); bwb22=dict(L=22.0,B=6.4,T=1.6,P=956); orc=dict(L=18.55,B=6.14,T=1.55,P=1070)
f=(L_OBJ-bwb20["L"])/(bwb22["L"]-bwb20["L"])
interp={k:bwb20[k]+f*(bwb22[k]-bwb20[k]) for k in ("B","T","P")}
rho=0.85 # kg/L gasoleo
lh=150; v=22; Lmn=lh/v
lines=["Contraste con decisiones vigentes (LOA 21 m)",
 f"Interpolacion lineal BWB 20 WP - 22 WP a LOA 21 m (f={f:.2f}): B={interp['B']:.2f} m, T={interp['T']:.2f} m, P_inst={interp['P']:.0f} kW",
 f"Adoptado: B=6,00 m (regresion 6,11), T=1,15 m con helices (0,98 casco), P_inst=2x519=1038 kW",
 f"ORC 181 escalado x{L_OBJ/orc['L']:.3f} en eslora: B={orc['B']*L_OBJ/orc['L']:.2f} m (isometrico), T={orc['T']*L_OBJ/orc['L']:.2f} m",
 f"L/B BWB20={bwb20['L']/bwb20['B']:.2f}, BWB22={bwb22['L']/bwb22['B']:.2f}, ORC181={orc['L']/orc['B']:.2f}, adoptado={L_OBJ/6.0:.2f} (LOA/BOA 6,00)",
 f"Consumo BWB 20 WP a 22 kn: {lh} L/h -> {Lmn:.1f} L/MN (dato fabricante via buques_modelo.csv); adoptado 11,2 L/MN a 21 kn (x{11.2/Lmn:.2f}): conservador o BWB optimista; pedir desplazamiento/curvas al A2",
 f"P_inst BWB 22 WP = 956 kW para 25 kn (dato fuente) vs 1038 kW adoptados para 21 kn con 15 % margen: coherente (adoptado >= modelo)"]
open(os.path.join(OUT,"contraste_modelos.txt"),"w").write("\n".join(lines)+"\n"); print("\n".join(lines))
