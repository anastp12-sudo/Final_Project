"""C0.2.10 Porte bruto: combustible, aceite, agua, personas, viveres, seguridad, residuos.
Combustible = (P_B servicio x sfoc x t_300MN + aux) x (1 + reserva). sfoc: fuentes/motores_preliminar.md (192-225 g/kWh a plena carga; sube a cargas parciales).
Reserva 20 %: limite alto del 10-20 % de la lista de tareas; cubre maniobras de embarco a baja velocidad, espera con motores en ralenti y degradacion;
el 5 % de volumen no utilizable se toma en el volumen de tanque, no en el peso.
"""
from params import Diseno
import carga

RHO_GASOIL = 0.85  # t/m3 (0,84-0,86 estandar, no verificado en fuente)

def combustible(d: Diseno, PB_servicio_kW: float, V_kn=None):
    V = V_kn or d.V_kn
    t_h = d.rango_MN / V
    kg_nav = PB_servicio_kW * d.sfoc * t_h
    kg_aux = d.P_aux_kW * 0.27 * t_h            # grupo/alternador 0,27 kg/kWh
    kg_util = (kg_nav + kg_aux) * (1 + d.reserva_comb)
    return dict(t_h=t_h, kg_nav=kg_nav, kg_aux=kg_aux, kg_total=kg_util, L_util=kg_util / RHO_GASOIL,
                L_tanque=kg_util / RHO_GASOIL / 0.95, caudal_Lh=(PB_servicio_kW * d.sfoc + d.P_aux_kW * 0.27) / RHO_GASOIL)

def aceite_kg(P_MCR_total_kW):
    """Reserva de aceite lubricante de repuesto y carter adicional: ~0,2 L/kW -> ~0,18 kg/kW [EST] (aceite en carter ya esta en rosca)."""
    return 0.18 * P_MCR_total_kW

def porte_bruto(d: Diseno, PB_servicio_kW, P_MCR_total_kW):
    pc = carga.perfil_carga()
    cb = combustible(d, PB_servicio_kW)
    items = {
        "combustible (300 MN + 20 % reserva)": cb["kg_total"],
        "aceite lubricante de reserva": aceite_kg(P_MCR_total_kW),
        "personas y equipaje (11)": sum(pc["personas"].values()),
        "viveres": pc["viveres_kg"],
        "agua dulce": pc["agua_dulce_kg"],
        "aguas residuales (tanque lleno)": pc["aguas_residuales_kg"],
        "equipos de seguridad removibles": sum(pc["seguridad"].values()),
    }
    return items, cb
