"""A3-55: sensibilidad de CP/CM/Delta/KMt a la astilla muerta de media nave (en memoria, no toca casco_params.json).
Reproducir: python3 -I c03_var_deadrise.py"""
import sys, numpy as np
sys.path.insert(0,'.')
import casco as C, c03_ajuste as J
LCG=8.183/19.5
for bmid in (20.0, 18.0, 16.0):
    best=None
    for tr in range(3):
        s=np.clip(J.x0+(np.random.default_rng(tr).uniform(-1,1,3)*(J.hi-J.lo)*0.2 if tr else 0),J.lo,J.hi)
        def res(v, w=0.02):
            p=J.build(v); p.beta_pts=[list(q) for q in p.beta_pts]
            p.beta_pts[2][1]=bmid; p.beta_pts[1][1]=min(18.0,bmid) if bmid<18 else 18.0
            c=C.Casco(p); h=c.hidrostaticas(c.p.T,C.RHO_SW,n=801)
            return [(h['Delta']-J.DELTA)/J.DELTA/0.002,(h['LCB_Lw']-0.43)/0.002]+list(w*(v-J.x0)/(J.hi-J.lo))
        r=J.least_squares(res,s,bounds=(J.lo,J.hi))
        if best is None or r.cost<best[0].cost: best=(r,res)
    p=J.build(best[0].x); p.beta_pts=[list(q) for q in p.beta_pts]; p.beta_pts[2][1]=bmid
    if bmid<18: p.beta_pts[1][1]=bmid
    c=C.Casco(p); h=c.hidrostaticas(p.T,C.RHO_SW,n=801,KG=1.826)
    xs=np.linspace(0.05,19.5,79); Am=max(c.area_sumergida(x,p.T)['area'] for x in xs)
    print(f"beta_mid {bmid:4.1f}: Delta {h['Delta']:.2f} LCB {h['LCB_Lw']:.4f} CP {h['V']/(Am*19.5):.3f} CM {h['CM']:.3f} CWP {h['CWP']:.3f} KMt {h['KMt']:.3f} rocker {best[0].x[2]:.2f} cost {best[0].cost:.2g}")
