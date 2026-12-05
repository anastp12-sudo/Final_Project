import json, csv, numpy as np, runpy
from scipy.optimize import brentq
H=runpy.run_path('v1_hidrostaticas.py',run_name='x')
D=json.load(open('/home/claude/Final_Project/calculos/agente3/salida_c04/arreglo_general.json'))
hid=json.load(open('hidro.json')); Lw=19.5
out=[]
def P(id,txt): print(id,txt); out.append((id,txt))
# --- relaciones 4.3
bwl=hid['bwl']; V=hid['V']
P('N1',f'Lw/V^(1/3)={Lw/V**(1/3):.3f} (>4.2)')
P('N2',f'Lw/bwl={Lw/bwl:.3f}; Lw/b_pantoque(5.45)={Lw/5.45:.3f} (3<..<5)')
P('N3',f'v/sqrt(Lw)={21/np.sqrt(Lw):.3f} (>4); Lw={Lw} >=16')
# francobordo en proa: cubierta (trancanil) en x=19.5 menos T proa
sec=[s for s in H['secs'] if abs(s[0]-19.5)<1e-6][0]
zt=[r for r in csv.reader(open('/home/claude/Final_Project/calculos/agente3/salida_c03/offsets_semimangas.csv'))][2:]
ztr=[float(r[6]) for r in zt if abs(float(r[1])-19.5)<1e-6][0]
req=75*Lw+230
for nm,Tpr in [('plena',0.939),('salida',0.931),('llegada',0.982)]:
    P('N4',f'francobordo Ppr {nm}: {1000*(ztr-Tpr):.0f} mm (req {req:.0f}); trancanil z={ztr}')
# --- items del arreglo
cab=D['cabina']
but=cab['butacas']
P('A1','butacas: n=%d, min ancho %.3f, min prof %.3f (>=0.45x0.62)'%(len(but),min(b['ancho'] for b in but),min(b['prof'] for b in but)))
xs=sorted(set(b['x_respaldo'] for b in but))
P('A2','pitch filas (respaldo a respaldo): '+', '.join(f'{b-a:.2f}' for a,b in zip(xs,xs[1:]))+' m; huelgo frente-respaldo siguiente: '+', '.join(f'{b-(a+0.62):.2f}' for a,b in zip(xs,xs[1:]))+' (>=0.40/0.12)')
P('A3',f'altura libre cabina: {cab["z_cielorraso"]-cab["z_piso"]:.3f} m (>=1.98); pasillo central entre P2/P3: {(0.575*2-0.45):.3f} m')
for s in D['salidas']:
    P('A4',f"{s['id']}: ancho {s.get('ancho_libre')} alto {s.get('alto')} (>=0.50x0.70; puertas >=0.60)")
for e in D['escaleras'][:2]:
    rise=e['z_tope']-e['z_pie']; run=abs(e['x_tope']-e['x_pie']); n=e['contrahuellas']; h=rise/n; g=run/n
    P('A5',f"{e['id']}: h={h:.4f} g={g:.4f} g+2h={g+2*h:.3f} (600-660) pend={np.degrees(np.arctan2(rise,run)):.2f} (A3 {e['pendiente_deg']}) ancho {e['ancho']}")
al=D['alojamiento']
# altura E4: z_cub min en x 10..14
per=D['cubierta']['perfil']; zc=min(p['z_cub'] for p in per if 10<=p['x']<=14)
P('A6',f"alojamiento: z_cub min x10-14={zc:.3f}; h estructural={zc-0.38:.3f}; neta (-0.09)={zc-0.38-0.09:.3f} (A3 {al['altura_libre_pasillo_min']}; req 1.98); libre sobre colchon={zc-1.1-0.09:.3f}")
# cabida cucheta usando mis offsets
def semimanga(x,z):
    xs_=[s[0] for s in H['secs']]; i=int(np.searchsorted(xs_,x))-1
    y0=H['half'](H['secs'][i][2],z); y1=H['half'](H['secs'][i+1][2],z); f=(x-xs_[i])/(xs_[i+1]-xs_[i]); return y0+f*(y1-y0)
for x in (10.2,12.2): P('A7',f'semimanga casco a z=1.10, x={x}: {semimanga(x,1.10):.3f} (borde colchon exterior 1.30 +0.05)')
P('A8',f"ventanas escape: x {D['salidas'][3]['x']} vs frente butacas T {max(b['x_frente'] for b in but):.2f}; S_POP x {D['salidas'][0]['x']}")
# pasillo lateral: semimanga cubierta - y_ext cabina
for x in (8.0,10.55): 
    p=min(per,key=lambda q:abs(q['x']-x)); P('A9',f"pasillo lateral cubierta x={x}: semimanga cubierta {p['semimanga_cub']} - cabina {cab['y_ext']} - baranda 0.10 = {p['semimanga_cub']-cab['y_ext']-0.10:.3f} (A3 1.23; req 0.70)")
P('A10',f"consola x {cab['consola']['x0']}-{cab['consola']['x1']}; T1 frente {11.47}; distancia butaca-consola {cab['consola']['x0']-11.47:.2f} m (>=0.70 pasillo)")
