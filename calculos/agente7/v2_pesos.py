import json, csv, numpy as np
D=json.load(open('/home/claude/Final_Project/calculos/agente3/salida_c04/arreglo_general.json'))
cp=D['centros_propuestos_t']
sinm=['casco','superestructura','maquinaria_motores_y_reductores','maquinaria_lineas_helices_timones','sistemas_electricos','sistemas_tuberias_y_fluidos',
 'sistemas_gobierno_y_contra_incendio','sistemas_ventilacion_HVAC','habilitacion_butacas_y_acomodacion','equipo_navegacion_comunicaciones','equipo_cubierta_fondeo_defensas']
ros=[(k,cp[k]['peso_t'],cp[k]['x'],cp[k]['z']) for k in sinm]
ros+=[(i['id'],i['masa_t'],i['x'],i['z']) for i in D['nuevos_items_para_A4']]
ros+=[('ELEC',0.100,3.8,1.2)]
Wb=sum(r[1] for r in ros); marg=0.15*Wb
ros.append(('margen',marg,8.78,1.75))
Wr=sum(r[1] for r in ros); xr=sum(r[1]*r[2] for r in ros)/Wr; zr=sum(r[1]*r[3] for r in ros)/Wr
print(f'rosca sin margen {Wb:.3f} margen {marg:.3f} rosca {Wr:.3f} LCG {xr:.3f} KG {zr:.3f}')
tk={r['tanque']:r for r in csv.DictReader(open('/home/claude/Final_Project/calculos/agente3/salida_c04/tanques_c04_A3.csv'))}
def cond(fc,fr,vcg_frac=None):
    it=list(ros)
    for k in ['personas y equipaje (11)','equipos de seguridad removibles']: it.append((k,cp[k]['peso_t'],cp[k]['x'],cp[k]['z']))
    it.append(('viveres',cp['viveres']['peso_t']*fc,cp['viveres']['x'],cp['viveres']['z']))
    for n,f in [('COMB_ES',fc),('COMB_BR',fc),('AGUA_DULCE',fc),('ACEITE_LIMPIO',fc),('AGUAS_NEGRAS',fr),('AGUAS_GRISES',fr),('ACEITE_SUCIO',fr),('SENTINAS_LODOS',fr)]:
        t=tk[n]; m=float(t['masa98_t'])*f; x=float(t['LCG_m']); z=float(t['VCG_m'])
        if f<1: z=float(t['z1'])+(z-float(t['z1']))*(f**0.5 if False else 0.3+0.7*f)  # llenado parcial: VCG baja (aprox.)
        it.append((n,m,x,z))
    W=sum(i[1] for i in it); return W,sum(i[1]*i[2] for i in it)/W,sum(i[1]*i[3] for i in it)/W
V=json.load(open('/home/claude/Final_Project/calculos/agente7/hidro.json'))
LCB=V['LCB'];MTC=V['MTC'];Lw=19.5
for nm,fc,fr in [('Plena',1,1),('Salida',1,0),('Llegada10',0.1,1)]:
    W,x,z=cond(fc,fr); print(f'{nm:10s} W {W:.3f} LCG {x:.3f} ({x/Lw:.4f} Lw) KG {z:.3f}  LCG-LCB {x-LCB:+.3f} m ({100*(x-LCB)/Lw:+.2f} %Lw) asiento {W*(x-LCB)/MTC:+.1f} cm (+popa si LCG<LCB: {"popa" if x<LCB else "proa"})  GMt(KMt4.668,sin asiento) {4.668-z:.3f}')
print('porte plena', cond(1,1)[0]-Wr, 'salida', cond(1,0)[0]-Wr)
