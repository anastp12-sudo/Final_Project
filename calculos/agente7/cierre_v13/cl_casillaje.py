"""A7 C0-CL: aritmetica del casillaje 1,4 t (A3-115/A4-91). Espesores y refuerzos son datos de A3 [NV]. python3 -I cl_casillaje.py"""
per,h=16.56,2.10; par=per*h; techo=17.06+0.6; ab=4.09+0.96+11.4+2.3; neta=par-ab
cp=neta*0.004*2700; ct=techo*0.005*2700; vid=11.4*(0.010*2500+8.0); ref=288+164+140
print(f'paredes {par:.2f} m2, aberturas {ab:.2f}, neta {neta:.2f}; chapa pared {cp:.0f} kg, techo {ct:.0f} kg, vidrio {vid:.0f} kg, refuerzos/puertas/otros {ref} kg -> {(cp+ct+vid+ref)/1000:.3f} t (A3/A4 1,380 t)')
