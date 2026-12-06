"""A7 - verificacion independiente cierre v13 (C0-CL): hidrostatica con asiento, pesos, centros, KG, GMt.
No importa modulos de A3/A4. Lee: offsets_semimangas.csv (formas p_c 1,3), arreglo_general.json (masas), tanques_c04_A3.csv (geometria de tanques).
Ejecutar: python3 -I cl_hidro_pesos.py"""
import csv, json, numpy as np
from scipy.optimize import brentq, fsolve
R='/home/claude/Final_Project/calculos/'
Lw=19.5; RHO=1.025
rows=list(csv.reader(open(R+'agente3/salida_c03/offsets_semimangas.csv')))
hdr=rows[1]; zl=[float(h.split('=')[1]) for h in hdr if h.startswith('y@z')]
secs=[]
for r in rows[2:]:
    x=float(r[1]); zk=float(r[2]); pts=[(0.0,zk),(float(r[3]),float(r[4])),(float(r[5]),float(r[6]))]
    for i,z in enumerate(zl):
        if r[8+i]!='': pts.append((float(r[8+i]),z))
    pts.sort(key=lambda p:(p[1],p[0])); secs.append((x,zk,pts))
XS=np.array([s[0] for s in secs]); NS=int(round(Lw/0.5))+1
def half(pts,z):
    return float(np.interp(z,[p[1] for p in pts],[p[0] for p in pts]))
def simpson(f,x):
    n=len(x)-1; h=x[1]-x[0]
    if n%2==0: return h/3*(f[0]+f[-1]+4*f[1:-1:2].sum()+2*f[2:-1:2].sum())
    return h/3*(f[0]+f[n-1]+4*f[1:n-1:2].sum()+2*f[2:n-1:2].sum())+0.5*h*(f[n-1]+f[n])
def hidro(Tm,tan_th=0.0):
    """Tm calado a Lw/2; tan_th>0 = popa mas sumida. Flotacion z_w(x)=Tm+(Lw/2-x) tan_th."""
    xs=XS[:NS]; A=np.zeros(NS); Mz=np.zeros(NS); yw=np.zeros(NS)
    for i in range(NS):
        zw=Tm+(Lw/2-xs[i])*tan_th; zk=secs[i][1]
        if zw<=zk: continue
        zz=np.linspace(zk,zw,801); yy=np.array([half(secs[i][2],z) for z in zz])
        A[i]=2*np.trapezoid(yy,zz); Mz[i]=2*np.trapezoid(yy*zz,zz); yw[i]=yy[-1]
    V=simpson(A,xs); LCB=simpson(A*xs,xs)/V; KB=simpson(Mz,xs)/V
    Awp=simpson(2*yw,xs); LCF=simpson(2*yw*xs,xs)/Awp
    IT=simpson(2/3*yw**3,xs); IL=simpson(2*yw*xs**2,xs)-Awp*LCF**2
    return dict(V=V,LCB=LCB,KB=KB,Awp=Awp,LCF=LCF,BMt=IT/V,KMt=KB+IT/V,MTC=RHO*IL/(100*Lw),TPC=Awp*RHO/100,Am=A.max(),bwl=2*yw.max(),
                CB=V/(Lw*2*yw.max()*Tm),CP=V/(A.max()*Lw),CWP=Awp/(Lw*2*yw.max()))
def equilibrio(W,LCG):
    f=lambda p:[hidro(p[0],p[1])['V']*RHO-W, hidro(p[0],p[1])['LCB']-LCG]
    s=fsolve(f,[0.95,0.004],xtol=1e-10); Tm,t=s; h=hidro(Tm,t)
    return Tm,t,h
# ---------- estaticos T=0,98 ----------
if __name__=='__main__':
    h=hidro(0.98)
    print('T 0,98 plano: V %.3f Delta %.3f LCB %.3f (%.4f Lw) LCF %.3f KB %.4f BMt %.4f KMt %.4f TPC %.4f MTC %.4f Am %.3f Awp %.2f bwl %.3f'%(h['V'],h['V']*RHO,h['LCB'],h['LCB']/Lw,h['LCF'],h['KB'],h['BMt'],h['KMt'],h['TPC'],h['MTC'],h['Am'],h['Awp'],h['bwl']))
    print('CB %.4f CP %.4f CWP %.4f CM %.4f'%(h['CB'],h['CP'],h['CWP'],h['Am']/(h['bwl']*0.98)))
# ---------- pesos ----------
D=json.load(open(R+'agente3/salida_c04/arreglo_general.json')); cp=D['centros_propuestos_t']
K11=['casco','superestructura','maquinaria_motores_y_reductores','maquinaria_lineas_helices_timones','sistemas_electricos','sistemas_tuberias_y_fluidos',
 'sistemas_gobierno_y_contra_incendio','sistemas_ventilacion_HVAC','habilitacion_butacas_y_acomodacion','equipo_navegacion_comunicaciones','equipo_cubierta_fondeo_defensas']
ros=[(k,cp[k]['peso_t'],cp[k]['x'],cp[k]['z']) for k in K11]
for key in ('nuevos_items_para_A4','nuevos_items_A3_41_para_A4'):
    ros+=[(i['id'],i['masa_t'],i['x'],i['z']) for i in D[key]]
ros+=[('PARABRISAS 12+12',0.30,12.9,4.4),('ELEC_HOTEL',0.100,3.8,1.2)]
# ajustes de circulacion v11 (A3-96/98): (nombre, m_antes, x_antes, m_desp, x_desp, z) -> neto
F11=[('mastil',.080,8.70,.080,8.30,5.20),('TAB',.150,2.75,.150,3.09,1.35),('CO2',.200,3.00,.200,3.10,1.40),('ESC_AUX',.005,4.35,.005,5.30,1.7),('ESC_ALOJ',.045,11.20,.045,11.35,1.75),
 ('ESC_SM_herraje',0,9.0,.010,9.80,2.2),('ESC_POP',.010,1.30,.010,1.20,2.0),('butacas',.46,8.80,.46,8.70,3.70),('panol_E5',.300,16.0,.300,16.10,1.40),('ESC_CAD',0,18.65,.020,18.65,2.55),
 ('techo',0,7.65,.020,7.65,5.05),('peldanos',0,12.10,.012,12.10,.95),('asideros',0,9.50,.020,9.50,4.60)]
aj=[]
for n,m0,x0,m1,x1,z in F11:
    if m1: aj.append((n+'+',m1,x1,z))
    if m0: aj.append((n+'-',-m0,x0,z))
ros+=aj
Wsm=sum(r[1] for r in ros); Marg=0.15*Wsm
ros.append(('margen15',Marg,8.78,1.75)); Wr=sum(r[1] for r in ros)
xr=sum(r[1]*r[2] for r in ros)/Wr; zr=sum(r[1]*r[3] for r in ros)/Wr
# ---------- tanques: integracion propia box ∩ casco ----------
tk=list(csv.DictReader(open(R+'agente3/salida_c04/tanques_c04_A3.csv')))
def tank_state(t,frac):
    """frac respecto de la capacidad neta 98 %. Devuelve masa, LCG, TCG, VCG por integracion de caja ∩ casco (y <= semimanga)."""
    x1,x2=float(t['x1']),float(t['x2']); y1,y2=float(t['y1']),float(t['y2']); z1,z2=float(t['z1']),float(t['z2_tope'])
    xs=np.linspace(x1,x2,41); zs=np.linspace(z1,z2,301); ylo,yhi=min(y1,y2),max(y1,y2)
    def yh(x,z):
        i=min(max(int(np.searchsorted(XS,x))-1,0),len(XS)-2); f=(x-XS[i])/(XS[i+1]-XS[i])
        return (1-f)*half(secs[i][2],z)+f*half(secs[i+1][2],z) if z>=min(secs[i][1],secs[i+1][1]) else 0.0
    # ancho disponible a cada (x,z) en y>0 o y<0 (simetrico)
    sgn=1 if yhi>0 else -1; a,b=abs(ylo),abs(yhi); a,b=min(a,b),max(a,b)
    if ylo<0<yhi: W=np.array([[2*min(b,yh(x,z)) for z in zs] for x in xs]); cent=lambda x,z:0.0
    else: W=np.array([[max(0.0,min(b,yh(x,z))-a) for z in zs] for x in xs])
    dz=zs[1]-zs[0]
    areaz=np.array([simpson(W[:,j],xs) for j in range(len(zs))])    # m2 por z (integral en x)
    cumV=np.concatenate([[0],np.cumsum((areaz[1:]+areaz[:-1])/2*dz)]); Vg=cumV[-1]
    Vt=frac*0.98*Vg; k=np.searchsorted(cumV,Vt); k=min(max(k,1),len(zs)-1)
    if Vt>cumV[-1]: Vt=cumV[-1]
    # momentos hasta nivel k
    zc=[];xc=[];yc=[]
    wx=np.array([simpson(W[:,j]*xs,xs) for j in range(len(zs))]); wy=areaz*0
    def mom(w): return np.concatenate([[0],np.cumsum((w[1:]+w[:-1])/2*dz)])
    Mz=mom(areaz*zs); Mx=mom(wx); My=mom(W.sum(0)*0+wy)  # My aprox
    # interpolacion del nivel dentro del paso k
    fr=(Vt-cumV[k-1])/max(cumV[k]-cumV[k-1],1e-12)
    V=Vt; z_=(Mz[k-1]+fr*(Mz[k]-Mz[k-1]))/max(cumV[k-1]+fr*(cumV[k]-cumV[k-1]),1e-12)
    x_=(Mx[k-1]+fr*(Mx[k]-Mx[k-1]))/(cumV[k-1]+fr*(cumV[k]-cumV[k-1]))
    rho=float(t['masa98_t'])/(float(t['V_neto98_L'])/1000)
    return dict(Vgeom=Vg*1000,masa=V*0.97*rho,x=x_,z=z_,tcg=float(t['TCG_m']))
TK={t['tanque']:t for t in tk}
def carga(fc,fr):
    it=list(ros)
    for k in ('personas y equipaje (11)','equipos de seguridad removibles'): it.append((k,cp[k]['peso_t'],cp[k]['x'],cp[k]['z']))
    it.append(('viveres',cp['viveres']['peso_t']*fc,cp['viveres']['x'],cp['viveres']['z']))
    tcg=0.0; det={}
    for n,f in [('COMB_ES',fc),('COMB_BR',fc),('AGUA_DULCE',fc),('ACEITE_LIMPIO',fc),('AGUAS_NEGRAS',fr),('AGUAS_GRISES',fr),('ACEITE_SUCIO',fr),('SENTINAS_LODOS',fr)]:
        if f<=0: continue
        s=tank_state(TK[n],f if f<1 else 1.0); det[n]=s
        it.append((n,s['masa'],s['x'],s['z'])); tcg+=s['masa']*s['tcg']
    W=sum(i[1] for i in it); tcg_tot=sum(i[1]*0 for i in it)  # TCG de masas fijas no calculado (A3 centros sin y): solo tanques
    return W,sum(i[1]*i[2] for i in it)/W,sum(i[1]*i[3] for i in it)/W,tcg/W,det
if __name__=='__main__':
    print('rosca sin margen %.3f margen %.3f rosca %.3f  LCG %.3f KG %.3f'%(Wsm,Marg,Wr,xr,zr))
    for n in ('COMB_ES','AGUA_DULCE','AGUAS_NEGRAS','SENTINAS_LODOS','ACEITE_LIMPIO'):
        s=tank_state(TK[n],1.0); print(' tanque %-15s Vgeom %.1f L (A3 %.1f) masa %.4f (A3 %s) LCG %.3f (%s) VCG %.3f (%s)'%(n,s['Vgeom'],float(TK[n]['V_geom_L']),s['masa'],TK[n]['masa98_t'],s['x'],TK[n]['LCG_m'],s['z'],TK[n]['VCG_m']))
    out={}
    for nm,fc,fr in [('Plena carga',1,1),('Salida',1,0),('Llegada 10 %',0.1,1)]:
        W,x,z,tcg,det=carga(fc,fr)
        Tm,t,h=equilibrio(W,x)
        ast=Lw*t*100; Tpp=Tm+Lw/2*t; Tpr=Tm-Lw/2*t; h0=hidro(Tm)
        print(f'{nm:13s} D {W:.3f} LCG {x:.3f} ({x/Lw:.4f} Lw) KG {z:.3f} | T {Tm:.3f} Tpp {Tpp:.3f} Tpr {Tpr:.3f} asiento {ast:+.1f} cm ({np.degrees(np.arctan(t)):+.3f} gr) | LCB(trim) {h["LCB"]:.3f} LCB(plano,T) {h0["LCB"]:.3f} LCG-LCB(plano) {x-h0["LCB"]:+.3f} = {100*(x-h0["LCB"])/Lw:+.2f} %Lw | KMt plano {h0["KMt"]:.3f} trim {h["KMt"]:.3f} | GMt {h0["KMt"]-z:.3f} / {h["KMt"]-z:.3f}')
        out[nm]=dict(W=W,LCG=x,KG=z,T=Tm,asiento_cm=ast,Tpp=Tpp,Tpr=Tpr,KMt0=h0['KMt'],KMt=h['KMt'],GM0=h0['KMt']-z,GM=h['KMt']-z,LCBp=h0['LCB'])
    json.dump(out,open('/home/claude/Final_Project/calculos/agente7/cierre_v13/cl_cargas.json','w'),indent=1)
    print('porte plena %.3f salida %.3f'%(out['Plena carga']['W']-Wr,out['Salida']['W']-Wr))
