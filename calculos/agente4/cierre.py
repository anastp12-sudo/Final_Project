"""Cierre C0.2.8-C0.2.11: Delta = rosca + porte bruto con iteracion potencia-peso; KG y LCG por grupos; KB/LCB; verificacion."""
import numpy as np
from dataclasses import replace
from params import Diseno, RHO_SW
import pesos, porte, potencia, carga

# posiciones de los items de porte bruto (x/Lw desde el espejo; z m sobre la linea base)
def posiciones_dw(d: Diseno):
    return {
        "combustible (300 MN + 20 % reserva)": (d.x_tanque_comb, 0.55),
        "aceite lubricante de reserva": (d.x_motor, 0.5),
        "personas y equipaje (11)": (d.x_cabina, d.D + 0.9),
        "viveres": (0.55, d.D + 0.6),
        "agua dulce": (0.55, 0.50),
        "aguas residuales (tanque lleno)": (0.22, 0.45),
        "equipos de seguridad removibles": (0.55, d.D + 1.0),
    }

def cerrar(d: Diseno, Delta0=30.0, z_eje=0.35, tol=1e-3, verbose=False):
    Delta = Delta0
    P_MCR = 900.0
    for it in range(60):
        G = pesos.grupos(d, P_MCR)
        W_ros, lcg_r, vcg_r = pesos.resumen(G)
        # porte bruto con la potencia actual
        s0 = potencia.savitsky_acotado(d, Delta, 0.42 * d.Lw, 1.75, z_eje=z_eje)
        pf = potencia.potencia_freno(d, s0["PE_kW"])
        items, cb = porte.porte_bruto(d, pf["PB_servicio_kW"], P_MCR)
        DW = sum(items.values()) / 1000
        pos = posiciones_dw(d)
        # CG total
        mom_x = W_ros * lcg_r + sum(items[k] / 1000 * pos[k][0] for k in items)
        mom_z = W_ros * vcg_r + sum(items[k] / 1000 * pos[k][1] for k in items)
        Dnew = W_ros + DW
        LCGf = mom_x / Dnew; KG = mom_z / Dnew
        # Savitsky con LCG/KG reales
        s = potencia.savitsky_acotado(d, Dnew, LCGf * d.Lw, KG, z_eje=z_eje)
        pf = potencia.potencia_freno(d, s["PE_kW"])
        P_new = pf["MCR_adoptada_kW"]
        if abs(Dnew - Delta) < tol and abs(P_new - P_MCR) < 0.5:
            Delta, P_MCR = Dnew, P_new; break
        Delta = 0.5 * Delta + 0.5 * Dnew; P_MCR = 0.5 * P_MCR + 0.5 * P_new
    G = pesos.grupos(d, P_MCR)
    W_ros, lcg_r, vcg_r = pesos.resumen(G)
    items, cb = porte.porte_bruto(d, pf["PB_servicio_kW"], P_MCR)
    DW = sum(items.values()) / 1000
    pos = posiciones_dw(d)
    Delta = W_ros + DW
    LCG = (W_ros * lcg_r + sum(items[k] / 1000 * pos[k][0] for k in items)) / Delta
    KG = (W_ros * vcg_r + sum(items[k] / 1000 * pos[k][1] for k in items)) / Delta
    s = potencia.savitsky_acotado(d, Delta, LCG * d.Lw, KG, z_eje=z_eje)
    pf = potencia.potencia_freno(d, s["PE_kW"])
    # condicion de llegada: 10 % consumibles (combustible, agua, viveres, aceite) y tanque residual 100 %
    frac = 0.10
    consum = ["combustible (300 MN + 20 % reserva)", "aceite lubricante de reserva", "viveres", "agua dulce"]
    Dl = Delta - sum(items[k] for k in consum) / 1000 * (1 - frac)
    LCGl = (Delta * LCG - sum(items[k] / 1000 * pos[k][0] for k in consum) * (1 - frac)) / Dl
    KGl = (Delta * KG - sum(items[k] / 1000 * pos[k][1] for k in consum) * (1 - frac)) / Dl
    return dict(d=d, Delta=Delta, W_rosca=W_ros, DW=DW, G=G, items=items, comb=cb, LCG_frac=LCG, LCG_m=LCG * d.Lw, KG=KG,
                lcg_rosca=lcg_r, vcg_rosca=vcg_r, sav=s, prop=pf, P_MCR=P_MCR, llegada=dict(Delta=Dl, LCG_frac=LCGl, KG=KGl), iter=it)

def kb_bm(d: Diseno, Delta):
    """Orientativo (para C0.2.12): KB y BM_T. Agente 3 lo reemplaza con hidrostaticas del casco."""
    nab = Delta / RHO_SW
    CB = nab / (d.Lw * d.b * d.T)
    KB = (0.55, 0.67)             # KB/T tipico V-profundo/planeante [EST]
    I = 0.040 * d.Lw * d.b ** 3   # Cit ~0,040 casco V con 18 gr de astillamiento [EST]
    BM = I / nab
    return dict(nab=nab, CB=CB, KB_rango=(KB[0] * d.T, KB[1] * d.T), BM=BM, KMt=(KB[0] * d.T + BM, KB[1] * d.T + BM))

def barrido_lcg(d: Diseno, Delta, KG, fr=np.arange(0.34, 0.52, 0.02)):
    out = []
    for x in fr:
        s = potencia.savitsky(d, Delta, x * d.Lw, KG)
        out.append((float(x), s["R_tot_kN"], s["tau"], s["Lk_Lw"]))
    return out

def matriz_sensibilidad():
    base = Diseno()
    casos = {
        "base A3 (Al, 18,5/17,2/5,45/b4,95/T1,5)": base,
        "provisorio previo 17,5/16,0": replace(base, LOA=17.5, Lw=16.0, B=5.5, b=4.8, T=1.4, beta=18.0),
        "opcion B 21 m (A3-10)": replace(base, LOA=21.0, Lw=19.5, B=6.0, b=5.45, T=1.62, D=2.45),
        "acero": replace(base, material="acero"),
        "prfv (ref.)": replace(base, material="prfv"),
        "Lw 16,5 (LOA 17,8)": replace(base, Lw=16.5, LOA=17.8),
        "Lw 18,0 (LOA 19,3)": replace(base, Lw=18.0, LOA=19.3),
        "b 4,65": replace(base, b=4.65),
        "b 5,25": replace(base, b=5.25),
        "T 1,35": replace(base, T=1.35),
        "beta 14": replace(base, beta=14.0),
        "beta 22": replace(base, beta=22.0),
        "etaO 0,55": replace(base, eta_o=0.55),
        "etaO 0,68": replace(base, eta_o=0.68),
        "sfoc 0,195": replace(base, sfoc=0.195),
        "sfoc 0,235": replace(base, sfoc=0.235),
        "reserva comb 10%": replace(base, reserva_comb=0.10),
        "margen servicio 15%": replace(base, margen_servicio=0.15),
        "apendices 8%": replace(base, apend_frac=0.08),
        "apendices 15%": replace(base, apend_frac=0.15),
        "motor mas a proa x=0.32": replace(base, x_motor=0.32),
        "motor mas a popa x=0.18": replace(base, x_motor=0.18),
        "tanque comb x=0.45": replace(base, x_tanque_comb=0.45),
    }
    out = {}
    for k, d in casos.items():
        r = cerrar(d)
        out[k] = r
    return out
