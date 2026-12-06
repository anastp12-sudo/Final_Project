"""A7 C0-CL: chequeos Ordenanza 4-17 clave y cobertura/huelgo de helice. python3 -I cl_normativa.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, csv, json
import cl_hidro_pesos as H
Lw=19.5
cargas=json.load(open('/home/claude/Final_Project/calculos/agente7/cierre_v13/cl_cargas.json'))
h98=H.hidro(0.98)
pl=cargas['Plena carga']
print('4.3.1.1 Lw/V^(1/3): max carga real (32,906 t/1,025 = %.3f m3): %.3f ; a T 0,98 plano (V %.3f): %.3f (>4,2)'%(pl['W']/1.025,Lw/(pl['W']/1.025)**(1/3),h98['V'],Lw/h98['V']**(1/3)))
bwl=h98['bwl']; print('4.3.1.3 Lw/bwl (b = manga en flotacion, T 0,98) = %.3f ; b pantoque 5,45 -> %.3f ; b Savitsky 5,15 -> %.3f (3<..<5)'%(Lw/bwl,Lw/5.45,Lw/5.15))
print('4.3.3.1 v/sqrt(Lw) = %.3f (>4)'%(21/np.sqrt(Lw)))
# francobordo en Ppr, media carga: 50 % consumibles, residuos 50 %
W,x,z,_,_=H.carga(0.5,0.5); Tm,t,h=H.equilibrio(W,x)
rows=list(csv.reader(open(H.R+'agente3/salida_c03/offsets_semimangas.csv')))[2:]
r=[q for q in rows if abs(float(q[1])-19.5)<1e-6][0]; ztr=float(r[6]); zc=float(r[7])
Tpr=Tm-Lw/2*t
print('media carga (50 %%): D %.3f LCG %.3f T %.3f Tpr %.3f ; trancanil en x=19,5: %.3f, centro cubierta %.3f'%(W,x,Tm,Tpr,ztr,zc))
print('francobordo Ppr (trancanil): %.0f mm ; (centro cubierta) %.0f mm ; requerido costera 75*19,5+230 = %.0f mm ; protegida 52,5*19,5+190 = %.0f mm'%(1000*(ztr-Tpr),1000*(zc-Tpr),75*Lw+230,52.5*Lw+190))
# cobertura de helice: flotacion local en x 1,3 vs punta superior (hub 0,152 + 0,45)
for nm in ('Plena carga','Salida','Llegada 10 %'):
    c=cargas[nm]; 
    t_=(c['Tpp']-c['Tpr'])/Lw
    zw=c['T']+(Lw/2-1.3)*t_
    print(f'{nm:13s}: flotacion en x 1,3 = {zw:.3f} ; cobertura {zw-0.602:.3f} m = {(zw-0.602)/0.9:.2f} D ; calado navegacional (zw + 0,298) {zw+0.298:.3f}')
print('estatico T 0,98: cobertura %.3f m = %.2f D ; calado nav %.3f'%(0.98-0.602,(0.98-0.602)/0.9,0.98+0.298))
# huelgo punta de pala - casco (3D): disco de la helice perpendicular al eje; punto de mayor cercania al fondo
hub=np.array([1.3,1.75,0.152]); br=np.array([6.5,1.1,0.8688460923531137]); ax=(br-hub); ax/=np.linalg.norm(ax)
u=np.cross(ax,[0,0,1.0]); u/=np.linalg.norm(u); v=np.cross(ax,u)
th=np.linspace(0,2*np.pi,721); circ=np.array([hub+0.45*(np.cos(a)*u+np.sin(a)*v) for a in th])
# superficie del casco: puntos densos (x de estaciones interpoladas, polilinea de seccion), semimanga estribor
pts=[]
for i in range(len(H.XS)-1):
    for f in np.linspace(0,1,6):
        x=H.XS[i]*(1-f)+H.XS[i+1]*f
        if x>4.5: break
        P0=H.secs[i][2]; P1=H.secs[i+1][2]
        zs=np.linspace(min(H.secs[i][1],H.secs[i+1][1]),3.0,200)
        for z in zs: 
            y=(1-f)*H.half(P0,z)+f*H.half(P1,z)
            if y>0: pts.append((x,y,z))
pts=np.array(pts)
d=[np.min(np.linalg.norm(pts-c,axis=1)) for c in circ]
print('huelgo punta-casco (3D, hub 1,3/1,75/0,152; eje 7,85 gr): minimo %.3f m = %.2f D (A3/A4: 0,181 m = 0,201 D)'%(min(d),min(d)/0.9))
# distancia del punto mas alto del disco al forro en la vertical (cara exterior del fondo)
