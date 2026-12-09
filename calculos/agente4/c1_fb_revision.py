"""A4-117: recalculo independiente de A3-141 (OM 5/03 Ap.I, 4-17 4.3.1.2) y contraste con calados de carga A4.
Entradas de A3 (geometria): D=2.461, L=19.913, z_cubierta Ppr (de Tm_max 1.3945 con asiento 0.074 popa), Lw=19.5.
Uso: python3 -I c1_fb_revision.py"""
D, L, Lw = 2.461, 19.913, 19.5
Fb = D*L/(11.247*L-72.556)*1e3
HB = 0.09*L*(1+L/(-270))
fb417 = 75*Lw+230
zd_ppr = 1.3945 - 0.074/2 + fb417/1e3        # cubierta en Ppr (geometria de cubierta de A3: Tm_max 1,3945 con asiento 7,4 cm; la cubierta no cambia en v14)
print(f"Fb_geom {Fb:.1f} mm; H_B {HB:.3f} m; 4-17 {fb417:.1f} mm; zd(Ppr) {zd_ppr:.3f} m")
casos = {"C1 plena carga v14 (Tm .9738, asiento .099 popa)": (0.9738, 0.099),
         "T_LL 1,10 (A4-113, asiento 0)": (1.10, 0.0),
         "T_LL 1,10 con asiento .099 popa (v14)": (1.10, 0.099)}
for k, (Tm, t) in casos.items():
    Tpr = Tm - t/2
    print(f"{k}: T(Ppr) {Tpr:.3f}; fb Ppr {(zd_ppr-Tpr)*1e3:.0f} mm ({(zd_ppr-Tpr)*1e3/fb417:.2f}x 4-17); Fb centro {(D-Tm)*1e3:.0f} mm")
print(f"Tm max 4-17: asiento 0 -> {zd_ppr-fb417/1e3:.3f} m; asiento 0,074 popa -> {zd_ppr-fb417/1e3+0.037:.3f} m; asiento 0,099 popa (v14) -> {zd_ppr-fb417/1e3+0.0495:.3f} m")
print(f"HSC 2.2.7.6: borde inf. >= T+1,0: T_LL 1,10 -> {1.10+1.0:.2f} m (VENT_FIJA 3,55; parabrisas 3,80): margen {3.55-2.10:.2f} m")
