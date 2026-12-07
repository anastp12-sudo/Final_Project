# -*- coding: utf-8 -*-
"""C3 (A4) - Material (ZAT), catalogo Hydro (verificacion geometrica de pesos), soldadura y corrosion.
Datos de fuentes/F57, F58, F59 (V-extracto; rotulados). Reproducir: python3 -I c3_material_catalogo.py"""
import io
out=io.StringIO()
def P(*a): print(*a,file=out); print(*a)
P('== 1. Propiedades base y en ZAT (MPa) - F57 ==')
# (aleacion/temple, Rp base, Rm base, ZAT Rp: {fuente: valor}, ZAT Rm)
mat = {
 '5083-H116 chapa (UR W25)':   (215,305,{'ABS/Tosun recocido':125,'DNV f1 0,60 (5183)':144,'Collette':144,'Hydro H116 soldado=H111':145},{'ABS/Tosun':275,'Hydro':290}),
 '5383-H116 chapa (UR W25)':   (220,305,{'UR W25 O/H111 (aprox.)':145},{'UR W25 O/H111':290}),
 '6082-T6 perfil >5 mm (UR W25)':(260,310,{'Tosun (RINA)':115,'Collette':138,'DNV f1 0,48':115,'Kasten (no regla)':144},{'Tosun':170}),
}
for k,(rp,rm,zrp,zrm) in mat.items():
    P(f'  {k}: Rp0,2 {rp} / Rm {rm}')
    for s,v in zrp.items(): P(f'      ZAT Rp0,2 {v} ({s}): {v/rp:.2f} x base')
P('  DNV: f1 = f/240, f<=0,7 Rm ; 5083 soldada 0,60 (ER5183) -> f = 144 ; 0,53 (ER5356) -> f = 127,2 ; 6082 soldada 0,48 -> f = 115,2 MPa')
for nm,f1 in (('5183',0.60),('5356',0.53)): P(f'      5083 con ER{nm}: f_w = {f1*240:.1f} MPa')
P('  Tensiones admisibles DNV (F55): normal 160 f1 / corte 90 f1 / equivalente 180 f1 [N/mm2]: 5083 soldada ER5183 f1=0,60 ->',
  f'{160*0.6:.0f} / {90*0.6:.0f} / {180*0.6:.0f} ; 6082 soldada f1=0,48 -> {160*.48:.1f} / {90*.48:.1f} / {180*.48:.1f}  [V-extracto de Scribd, NO regla vigente]')
P('  Rango ZAT 5083: 125-145 MPa (discrepancia 16 %): usar el que fije la regla; para pre-dimensionar acotar con 125 (conservador).')
P('  Ancho de ZAT: 25 mm a cada lado (Aluminum Association, F57).')
P('  Modulo de elasticidad E ~ 69 000 MPa; densidad 5083 2,66 / 6082 2,70 g/cm3 [NV: valores tipicos de hojas de datos, no en F57 salvo E]')
P('\n== 2. Chapa: peso por m2 (rho 2,66 t/m3) - espesores TIPICOS [NV: catalogo real pendiente de A2/alumna] ==')
for t in (4,5,6,8,10,12):
    P(f'  t {t:2d} mm: {2.66*t:5.2f} kg/m2 ; chapa 2000x6000? (Hydro H116 hasta 8 mm x 2000 x 12000; F58) = {2.66*t*2*6:.0f} kg (ref.)')
P('\n== 3. Perfiles Hydro (F58 p.6-9): verificacion GEOMETRICA del kg/m (rho 2,70 t/m3, sin radios) ==')
cat = [('L 40x40x4',40,40,4,0.823),('L 50x50x5',50,50,5,1.29),('L 60x60x6',60,60,6,1.854),('L 100x50x5',100,50,5,1.965)]
for n,a,b,t,kg in cat:
    A=(a+b-t)*t; w=2.70*A/1000
    P(f'  {n}: A = ({a}+{b}-{t})*{t} = {A} mm2 -> {w:.3f} kg/m vs F58 {kg} : {(w/kg-1)*100:+.1f} %')
P('  => coinciden (<1 %): pesos de F58 consistentes con el area nominal (la fila de columnas dudosa de F58 queda verificada para L).')
P('  bulbos HP y T de F58: sin peso/kg-m en el extracto; no verificables [NV].')
P('\n== 4. Alambres (F59) ==')
P('  ER5183 (Mg 4,3-5,2): 5083; Rm de soldadura >= 276 MPa (40 ksi) [Lincoln: 5356 se usa cuando NO se exigen 40 ksi]; DNV f1 0,60')
P('  ER5356 (Mg 4,5-5,5): 5xxx y 6082 (junta 5083/6082); DNV f1 0,53 (5083) / 0,48 (6082); mas dutil, mas comun')
P('  ER5556 (Mg 4,7-5,5): 5083 [Lincoln]; resistencia similar a 5183, mas caro/menos disponible')
P('  ER5654 (Mg 3,1-3,9): servicio > 65 C [NV, conocimiento general; F59 lo lista en Tabla 7 para 5083/5456]')
P('  Mg > 3 % y T > 65 C sostenida: sensibilizacion/SCC -> limitar T de estructura en sala de maquinas (< 65 C; escape aislado).')
P('  Calculo: ganancia de f_w por usar 5183 vs 5356 en 5083:', f'{(0.60/0.53-1)*100:.1f} % (144 vs 127 MPa)')
P('\n== 5. Corrosion: orden de magnitud [REF; sin fuente en fuentes/: tasa tipica 5xxx inmerso 0,005-0,02 mm/ano NV] ==')
for rate in (0.005,0.01,0.02):
    for life in (25,30):
        loss=rate*life
        P(f'  tasa {rate} mm/ano x {life} anos = {loss:.2f} mm = {loss/6*100:.1f} % de 6 mm / {loss/8*100:.1f} % de 8 mm')
P('  Alternativa: sin sobreespesor uniforme (el riesgo es picado/galvanico/sensibilizacion, no perdida uniforme); proteccion: pintura anticorrosiva+antiincrustante sin cobre/ anodos de Al-Zn-In, aislacion Al/acero (bocina, arbotante).')
open('c3_salida/c3_material_catalogo.txt','w').write(out.getvalue())
