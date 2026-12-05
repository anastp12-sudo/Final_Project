"""C0.2.4-C0.2.7 Regimen, dimensiones, coeficientes, LCB, deadrise, francobordo. Agente 3.
Entradas adoptadas (ver equipo/decisiones_agente3.md). SI: m, t, m3, kn."""
import numpy as np
from scipy.optimize import brentq
g = 9.81; KN = 0.514444

def caso(nombre, LOA, Lw, B, b, T, D, disp, rho=1.000, v=21.0, beta_mid=20.0, CP=0.68, CWP=0.78, LCBpct=-6.0, verbose=True):
    V = disp/rho                      # volumen de carena [m3]; rho=1,000 t/m3 (Rio de la Plata, agua dulce/salobre: caso conservador)
    vms = v*KN
    Fn = vms/np.sqrt(g*Lw); FnV = vms/np.sqrt(g*V**(1/3)); Cv = vms/np.sqrt(g*b)
    vL = v/np.sqrt(Lw)                # kn/m^0.5 (Ord. 4.3.3.1)
    LV = Lw/V**(1/3); Lb = Lw/b
    # Seccion maestra sumergida: V con chine en b y quilla en Tm, deadrise beta_mid
    rise = (b/2)*np.tan(np.radians(beta_mid))
    Am_req = V/(CP*Lw)                # CP=V/(Am*Lw)
    Tm = Am_req/b + 0.5*rise          # quilla a flotacion (calado de trazado en el casco, sin apendices)
    Am = b*Tm-0.5*b*rise
    CM = Am/(b*Tm); CB = V/(Lw*b*Tm)
    out = dict(nombre=nombre, V=V, Fn=Fn, FnV=FnV, Cv=Cv, v_sqrtLw=vL, Lw_V13=LV, Lw_b=Lb, Tm=Tm, Am=Am,
               CM=CM, CP=CP, CB=CB, CWP=CWP, LCB_m=LCBpct/100*Lw, LCB_pct_desde_popa=50+LCBpct,
               fb_bow_mm=75*Lw+230, B_T=B/T, L_D=LOA/D, Lw_LOA=Lw/LOA, B_LOA=B/LOA)
    if verbose:
        print(f"--- {nombre}: LOA={LOA} Lw={Lw} B={B} b={b} T(total)={T} D={D} Disp={disp} t  V={V:.1f} m3 (rho={rho})")
        for k in ('Fn','FnV','Cv','v_sqrtLw','Lw_V13','Lw_b','Tm','Am','CM','CP','CB','CWP','LCB_m','LCB_pct_desde_popa','fb_bow_mm','B_T','L_D','Lw_LOA','B_LOA'):
            print(f"   {k:20s} {out[k]:.3f}")
        ok = [('4.3.1.1 Lw/V^1/3>4,2', LV > 4.2), ('4.3.1.3 3<Lw/b<5', 3 < Lb < 5), ('4.3.3.1 v/sqrt(Lw)>4', vL > 4), ('4.3.3.4 Lw>=16', Lw >= 16)]
        print('   verificaciones:', ', '.join(f"{n}: {'OK' if c else 'NO'}" for n, c in ok))
        print('   regimen (Radojcic 2026): ', 'semiplaneo' if (Fn > 0.65 and FnV < 3) else ('planeo' if FnV >= 3 else 'semidesplazamiento/desplazamiento'))
    return out

def v90(Lw): return 4*np.sqrt(Lw)      # velocidad minima por 4.3.3.1 [kn]

if __name__ == '__main__':
    # ADOPTADO: LOA 18,5 (base Modelo 1)
    a = caso('ADOPTADO LOA 18,5 m', 18.5, 17.2, 5.45, 4.95, 1.50, 2.30, 29.0)
    # Sensibilidad por densidad (agua de mar)
    caso('ADOPTADO, rho=1,025', 18.5, 17.2, 5.45, 4.95, 1.50, 2.30, 29.0, rho=1.025)
    # Alternativa: LOA 21 m (cumple Agregado 2 al pie de la letra): regresiones LOA=21
    caso('ALT LOA 21 m', 21.0, 19.5, 6.00, 5.45, 1.62, 2.45, 36.5)
    # Modelos de Ana (Lw y desplazamientos publicados)
    caso('Modelo 1 ORC181 (publicado)', 18.55, 17.40, 5.50, 5.0, 1.55, 2.30, 28.0)
    caso('Modelo 2 ORC156 (despl. ~ escalado)', 16.0, 14.94, 4.75, 4.3, 1.42, 2.11, 21.0)
    caso('Modelo 3 Cheoy Lee 15 m (despl. ~ estimado)', 15.0, 13.65, 4.40, 4.0, 1.35, 2.33, 17.0)
    # v/sqrt(Lw) a distintas velocidades para el adoptado
    for v in (14, 16, 21):
        print(f"v={v} kn -> v/sqrt(17,2)={v/np.sqrt(17.2):.2f}; Lw maxima con v/sqrt(Lw)>4: {(v/4)**2:.2f} m")
    # Francobordo y puntal (C0.2.7)
    Lw = 17.2; fb = 75*Lw+230; print('fb proa (mm) =', fb)
    T_half = 1.50-0.03                  # calado a media carga aprox (consumibles 50 %) -3 cm
    alt_proa = T_half+fb/1000
    print(f'altura de cubierta en la PP de proa sobre linea base >= {alt_proa:.2f} m; D (puntal de trazado en seccion media) adoptado 2,30 -> sheer + trimado proa = {alt_proa-2.30:.2f} m ')
    print('fb en sec. media con D=2,30, T=1,50: %.2f m' % (2.30-1.50))
