"""A3-60: ruta de extraccion del motor+reductor de E3 por la escotilla de cubierta (plano x-z, cuerpo rigido que se traslada y gira).
Cuerpo: rectangulo L x H (motor + reductor, 2,5 x 1,45 m; se desprecian accesorios) con W = 1,10 m perpendicular al plano.
Region permitida (plano x-z): cavidad de E3 = [x_BH2 + m, x_BH3 - m] x [z_piso_min, z_cub(x) - viga] UNION ventana de la escotilla [xh0, xh1] x [z_cub - viga, infinito).
Busqueda en anchura (BFS) sobre (x, z, theta) con paso 0,05 m / 0,05 m / 5 grados; exito = el cuerpo entero por encima de la cubierta.
No es un analisis de izado (sin cables ni aparejo, sin accesorios): es una condicion NECESARIA de cabida. Todo [EST]."""
import math, collections
import numpy as np

def _verts(cx, cz, th, L, H):
    c, s = math.cos(th), math.sin(th)
    return [(cx + c * a - s * b, cz + s * a + c * b) for a, b in ((-L / 2, -H / 2), (L / 2, -H / 2), (L / 2, H / 2), (-L / 2, H / 2))]

def _ok(vs, edges_ok):
    return edges_ok(vs)

def extraer(x0_motor, L, H, x_bh2, x_bh3, z_carter, zd, viga, hat, margen=0.05, paso=0.05, dth=5.0, z_tope=4.2, ang_max=90.0):
    """hat = (xh0, xh1): ventana de la escotilla en cubierta. zd(x): cota de cubierta. Devuelve (ok, n_estados, pose_final, th_max_deg, x_aft_min)."""
    xa, xb = x_bh2 + margen, x_bh3 - margen
    xh0, xh1 = hat
    def libre(cx, cz, th):
        vs = _verts(cx, cz, th, L, H)
        # puntos intermedios de los bordes (control fino contra la cubierta, que no es plana)
        pts = []
        for i in range(4):
            a, b = vs[i], vs[(i + 1) % 4]
            for t in np.linspace(0, 1, 9): pts.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        for x, z in pts:
            if x < xa - 1e-9 or x > xb + 1e-9: return False
            if z < z_carter - 1e-9: return False
            tope = zd(min(max(x, 0.0), 20.0)) - viga
            if z > tope + 1e-9 and not (xh0 + margen * 0 <= x <= xh1): return False
        return True
    cx0, cz0 = x0_motor + L / 2, z_carter + H / 2
    th_list = [math.radians(k * dth) for k in range(int(-ang_max / dth), int(ang_max / dth) + 1)]
    start = (round(cx0 / paso), round(cz0 / paso), 0)
    seen = {start}; q = collections.deque([start]); best = None; thmax = 0.0; xmin = cx0 - L / 2
    while q:
        i, j, k = q.popleft(); cx, cz, th = i * paso, j * paso, k * math.radians(dth)
        vs = _verts(cx, cz, th, L, H)
        xmin = min(xmin, min(v[0] for v in vs)); thmax = max(thmax, abs(math.degrees(th)))
        if min(v[1] for v in vs) > zd(min(max(cx, 0.0), 20.0)) + 0.05 and all(xh0 <= v[0] <= xh1 for v in vs):    # entero sobre la cubierta y dentro de la ventana en x
            return True, len(seen), (cx, cz, math.degrees(th)), thmax, xmin
        for di, dj, dk in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            n = (i + di, j + dj, k + dk)
            if n in seen or abs(n[2]) * dth > ang_max or n[1] * paso > z_tope: continue
            if libre(n[0] * paso, n[1] * paso, n[2] * math.radians(dth)): seen.add(n); q.append(n)
    return False, len(seen), None, thmax, xmin
