"""A7 C0-CL: semimangas del casco p_c 1,3 en pañol E5 / caja de cadenas (A3-118/120). python3 -I cl_panol.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cl_hidro_pesos as H
def sm(x,z):
    i=int(np.searchsorted(H.XS,x))-1; i=max(0,min(i,len(H.XS)-2)); f=(x-H.XS[i])/(H.XS[i+1]-H.XS[i])
    return (1-f)*H.half(H.secs[i][2],z)+f*H.half(H.secs[i+1][2],z)
for x in (16.35,17.0,17.8): print('semimanga a z 1,0 en x %.2f: %.3f m (A3 1,00 / 0,78 / 0,50)'%(x,sm(x,1.0)))
for x in (18.6,19.0): print('semimanga a z 1,4 en x %.2f: %.3f m (A3 0,516 / 0,38)'%(x,sm(x,1.4)))
xs=np.arange(15.0,18.0,0.01); c=[x for x in xs if sm(x,1.0)<1.03]; print('esquina |y| 1,0 + 0,03 sale del casco desde x = %.2f (A4/A3 16,35)'%min(c))
