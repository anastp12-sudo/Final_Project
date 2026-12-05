"""A4-70: choque caja de motor/reductor con el forro. Caja A3 [EST]: x 6,5-9,0, |y| 0,55-1,65, z 0,62-2,07. Mide la semimanga del casco a cada z y el
movimiento minimo (subir z, trasladar hacia crujia, o ambos) para dejar huelgo >= 0,05 m (soldadura/aislacion/forro interior [EST]).
Reproducir: cd calculos/agente4/cierre_v10 && python3 -I motor_forro_v10.py"""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "agente3"))
import casco as C
c = C.Casco(C.cargar_params())
HUELGO = 0.05
print("semimanga del casco [m] (min sobre x 6,5-9,0) vs z; esquina externa caja en |y| 1,65")
xs = np.linspace(6.5, 9.0, 26)
def sm(z): return float(np.nanmin(c.semimanga(xs, z)))
for z in (0.62, 0.70, 0.72, 0.75, 0.80, 0.85, 0.90, 1.00):
    s = sm(z); print(f"  z {z:4.2f}: semimanga min {s:.3f} m -> interferencia de la esquina (1,65) {1.65-s:+.3f} m ; huelgo con 0,05: {s-1.65-HUELGO:+.3f}")
def z_min(yext): # z minimo para que semimanga >= yext + HUELGO
    for z in np.arange(0.62, 1.3, 0.005):
        if sm(z) >= yext + HUELGO: return z
print("\nOpcion A (subir): z de base de caja necesario para |y| ext 1,65:", round(z_min(1.65), 3), "-> subida", round(z_min(1.65)-0.62, 3), "m")
print("Opcion B (trasladar hacia crujia, z 0,62): |y| ext maximo = sm(0,62)-0,05 =", round(sm(0.62)-HUELGO, 3), "-> traslado", round(1.65-(sm(0.62)-HUELGO), 3), "m por banda")
print("Opcion C (angostar caja al cárter: ext 1,45 [NV]) -> huelgo", round(sm(0.62)-1.45, 3), "m (solo si el fabricante confirma)")
for dz in (0.05, 0.08, 0.10):
    print(f"Mixta: subir {dz} m y trasladar", round(max(0, 1.65-(sm(0.62+dz)-HUELGO)), 3), "m")
print("luz a cubierta vigente sobre caja 0,38-0,39 m ->", [round(0.385-dz, 3) for dz in (0.05, 0.10)], "tras subir 0,05 / 0,10 m")
