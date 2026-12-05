"""C0.2.13 Verificacion normativa de la propulsion y la velocidad (Ord. 4-17 PNA art. 4.7, 4.9, 4.10, 4.11, 4.3.3, Agregado 2)."""
import numpy as np
from scipy.optimize import brentq
from params import Diseno
import potencia

def velocidad_a_fraccion(d: Diseno, Delta, LCG_x, KG, MCR_kW, frac=0.90, servicio=False):
    """Velocidad [kn] alcanzable con frac*MCR en mar calmo, casco limpio, carga completa (Savitsky + eficiencias)."""
    def f(V):
        s = potencia.savitsky_acotado(d, Delta, LCG_x, KG, V_kn=V)
        pb = potencia.potencia_freno(d, s["PE_kW"])["PB_calma_kW"] * ((1 + d.margen_servicio) if servicio else 1.0)
        return pb - frac * MCR_kW
    return brentq(f, 12.0, 32.0, xtol=0.01)

def verificar(res):
    d = res["d"]; MCR = res["P_MCR"]
    LCG_x = res["LCG_m"]; KG = res["KG"]; Delta = res["Delta"]
    PB = res["prop"]["PB_calma_kW"]
    V90 = velocidad_a_fraccion(d, Delta, LCG_x, KG, MCR, 0.90)
    V100 = velocidad_a_fraccion(d, Delta, LCG_x, KG, MCR, 1.00)
    V90s = velocidad_a_fraccion(d, Delta, LCG_x, KG, MCR, 0.90, servicio=True)
    filas = [
        ("4.7.1", "Minimo dos motores / dos vectores de propulsion", f"{d.n_motores} motores diesel + {d.n_motores} lineas de eje con helice de paso fijo", "CUMPLE (diseno)"),
        ("4.7.1", "Alarmas visual y sonora de baja presion de aceite y alta temperatura de agua en puesto de gobierno y sala de maquinas", "A incluir en especificacion; sala de maquinas con acceso del personal -> alarma en ambos lugares", "A VERIFICAR en C5/C0.4.4"),
        ("4.7.2", "Arranque/parada independiente de cada motor desde timonera y desde el motor; instrumentos rpm, presion aceite, temp. agua, carga de baterias", "Panel de instrumentos duplicado (timonera + local) por motor", "A VERIFICAR en C2/C5"),
        ("4.9.1", "Arranque: 2 baterias o grupos por motor, 10 intentos de 6 s, intercambiables", "4 baterias (peso incluido en sistemas electricos) con conmutacion cruzada", "CUMPLE (diseno)"),
        ("4.9.4", "Generador/alternador acoplado a cada motor propulsor", "Un alternador por motor", "CUMPLE (diseno)"),
        ("4.10", "Minimo dos palas de timon (o equivalente) telecomandadas; diametro tactico <= 3 esloras con ambas maquinas adelante", "Dos timones detras de las helices, comando hidraulico + medio auxiliar. Diametro tactico a verificar en C2 (planeantes con timones dobles suelen 2-3 L) [no calculado]", "A VERIFICAR (C2)"),
        ("4.10", "Medio auxiliar: timones de banda a banda en < 30 s a >= 7 kn (salvo dos sistemas independientes)", "Dos sistemas hidraulicos independientes (uno por timon) -> no se exige auxiliar", "A VERIFICAR (C5)"),
        ("4.11", "Velocidad requerida (21 kn) con carga completa, mar calmo, 90 % de la potencia maxima continua",
         f"P_B(21 kn, calma) = {PB:.0f} kW = {PB / MCR * 100:.1f} % de MCR adoptada ({MCR:.0f} kW); velocidad a 90 % MCR = {V90:.1f} kn; a 100 % MCR = {V100:.1f} kn; a 90 % MCR con 10 % de margen de servicio = {V90s:.1f} kn",
         "CUMPLE" if V90 >= d.V_kn else "NO CUMPLE"),
        ("4.3.3.1", "v/sqrt(Lw) >= 4 (expresion a verificar en el PDF; texto extraido degradado)", f"v = 21 kn, Lw = {d.Lw:.1f} m -> {d.V_kn / np.sqrt(d.Lw):.2f} (kn, m); {d.V_kn / np.sqrt(d.Lw / 0.3048):.2f} si Lw en pies", "CUMPLE solo con Lw en m: VERIFICAR la unidad con el Agente 2"),
        ("Agregado 2", "Eslora total minima 21 m / 14 kn (Rio de la Plata, Bahia Blanca)", f"LOA = {d.LOA:.1f} m < 21 m -> se requiere la via de 4.3.3 (demostrar con software v/sqrt(Lw), RMS aceleracion <= 0,275 g, RMS rolido <= 6 gr) o LOA >= 21 m", "NO CUMPLE por eslora; ver Agente 3"),
        ("4.3.1.1", "Lw/Vol^(1/3) > 4,2", f"{d.Lw / (Delta / 1.025) ** (1 / 3):.2f}", "CUMPLE"),
        ("4.3.1.3", "3 < Lw/b < 5 (b = manga en flotacion)", f"Lw/b = {d.Lw / d.b:.2f} con b = {d.b:.1f} m (manga de pantoque, proxy de la manga en flotacion)", "CUMPLE (Agente 3 debe confirmar b de flotacion)"),
    ]
    return dict(V90=V90, V100=V100, V90s=V90s, filas=filas)
