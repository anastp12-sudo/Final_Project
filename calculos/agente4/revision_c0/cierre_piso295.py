"""R-06: recalculo de KG/GMt/condiciones de carga con piso de cabina a z = 2,95 m (antes 3,05 m).
No edita archivos de A3: usa tanques/cierre_tanques.py (A4) en memoria, aplicando dz = -0,10 m a los centros_propuestos_t
de los items que se apoyan en el piso de cabina (criterio de A3, decisiones_agente3 'Respuesta a revision C0', 6,63 t):
superestructura, sistemas_ventilacion_HVAC, habilitacion_butacas_y_acomodacion, equipo_navegacion_comunicaciones (mastil),
personas y equipaje (11), equipos de seguridad removibles, viveres.  NO se mueven: casco, maquinaria, sistemas, equipo de cubierta
(z 2,70), margen, ni tanques (todos bajo la cubierta).  Salida: revision_c0/salida_piso295/ (no pisa tanques/salida)."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, "..", "tanques")
DZ = -0.10
SHIFT = ["superestructura", "sistemas_ventilacion_HVAC", "habilitacion_butacas_y_acomodacion", "equipo_navegacion_comunicaciones",
         "personas y equipaje (11)", "equipos de seguridad removibles", "viveres"]
src = open(os.path.join(T, "cierre_tanques.py"), encoding="utf-8").read()
src = src.replace('OUT = os.path.join(HERE, "salida")', 'OUT = os.path.join(%r, "salida_piso295")' % H)
src = src.replace('cp = D["centros_propuestos_t"]',
  'cp = D["centros_propuestos_t"]\n    for _k in %r: cp[_k]["z"] = round(cp[_k]["z"] + %r, 4)' % (SHIFT, DZ))
src = src.replace("HERE = os.path.dirname(os.path.abspath(__file__));", "HERE = %r;" % os.path.abspath(T))
assert "salida_piso295" in src and "_k in" in src
os.chdir(T)
exec(compile(src, "cierre_tanques_piso295", "exec"), {"__name__": "__main__", "__file__": os.path.join(T, "cierre_tanques.py")})
