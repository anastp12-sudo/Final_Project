"""A3-56: R_T/Delta indicativo con Mercier-Savitsky (F22 Tabla 4, transcripta) a Fn_vol 1,92 con la geometria del casco.
Ec. 18: RT/D = A1+A2 X+A4 U+A5 W+A6 XZ+A7 XU+A8 XW+A9 ZU+A10 ZW+A15 W^2+A18 XW^2+A19 ZX^2+A24 UW^2+A27 WU^2
X=V^(1/3)/L, Z=V/B^3, U=sqrt(2 iE), W=A_T/A_X.  Base Delta=100000 lb (444,97 kN), mar 15C, ITTC-47, CA=0 -> NO se corrige por tamano.
Reproducir: python3 -I c03_mercier_savitsky.py"""
import csv, sys, numpy as np
sys.path.insert(0,'.')
import casco as C
c=C.Casco(); T=c.p.T; h=c.hidrostaticas(T,C.RHO_SW,n=801)
rows={float(r['Fn']):{k:float(v) for k,v in r.items()} for r in csv.DictReader(open('../../fuentes/F22_Tabla4_Mercier_Savitsky.csv'))}
V=h['V']; L=19.5; B=h['bwl']; Fnv=21*0.514444/np.sqrt(9.80665*V**(1/3))
X=V**(1/3)/L; Z=V/B**3
# semiangulo de entrada en flotacion: entre x=0,85 Lw y Ppr (media de la tangente)
xs=np.linspace(0.6*L,L-0.01,200); y=np.nan_to_num(c.semimanga(xs,T))
iE=np.degrees(np.arctan((y[0]-y[-1])/(xs[-1]-xs[0])))     # secante 0,6 Lw -> Ppr
iE2=np.degrees(np.arctan(np.gradient(y,xs)[(xs>0.85*L)&(xs<0.97*L)].mean()*-1))   # tangente local proa
W=c.area_sumergida(0.05,T)['area']/max(c.area_sumergida(x,T)['area'] for x in np.linspace(0.05,L,79))
def rt(Fn,X,Z,iE,W):
    # interpolar coeficientes entre columnas contiguas
    ks=sorted(rows); lo=max(k for k in ks if k<=Fn+1e-9); hi=min(k for k in ks if k>=Fn-1e-9)
    t=0 if hi==lo else (Fn-lo)/(hi-lo); U=np.sqrt(2*iE)
    out=[]
    for k in (lo,hi):
        a=rows[k]
        out.append(a['A1']+a['A2']*X+a['A4']*U+a['A5']*W+a['A6']*X*Z+a['A7']*X*U+a['A8']*X*W+a['A9']*Z*U+a['A10']*Z*W+a['A15']*W**2+a['A18']*X*W**2+a['A19']*Z*X**2+a['A24']*U*W**2+a['A27']*W*U**2)
    return out[0]*(1-t)+out[1]*t
print(f"Fn_vol {Fnv:.2f}; X {X:.4f}; Z {Z:.3f}; iE secante {iE:.1f} deg, tangente proa {iE2:.1f} deg; W=A_T/A_X {W:.3f}")
for nom,ie,w in (("iE secante, W casco",iE,W),("iE tangente, W casco",iE2,W),("iE secante, W Fung 0,29",iE,0.289),("iE secante, W NPL 0,40",iE,0.40)):
    r=rt(Fnv,X,Z,ie,w); print(f"{nom}: RT/D = {r:.4f}  -> R = {r*36.08*9.80665:.1f} kN (D 36,08 t)")
print("Referencia: Savitsky acotado de A4 (C0-10): R 42,3 kN -> R/D = %.4f" % (42.3/(36.08*9.80665)))
