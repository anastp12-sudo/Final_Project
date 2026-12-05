"""C0.1.7 Perfil de carga (porte bruto sin combustible). Todas las masas en kg.
Criterios y fuentes:
 - Masa por persona 75 kg: criterio estandar de estabilidad/arqueo de pasajeros (IMO MSC.1/Circ.1452 / SOLAS: 75 kg) [valor normativo estandar, no leido en fuentes/ -> ver Pedidos al Agente 2].
 - Equipaje: practico 20 kg (bolso con casco/chaleco/ropa de abrigo/equipo de embarque, estimado de ingeniero); tripulante 10 kg.
 - Chalecos SOLAS 100 % personas, balsa 100 % personas (Ord. 4-17 Agregado 3, categoria I: balsa de zafa hidrostatica + chalecos SOLAS 100 %, 4 aros).
"""
from dataclasses import dataclass

M_PERSONA = 75.0
EQUIP_PRACTICO = 20.0
EQUIP_TRIPUL = 10.0

def personas(n_practicos=8, n_trip=3):
    return {
        "practicos (75 + 20 kg equipaje)": n_practicos * (M_PERSONA + EQUIP_PRACTICO),
        "tripulantes (75 + 10 kg efectos)": n_trip * (M_PERSONA + EQUIP_TRIPUL),
    }

def consumibles_no_comb(n_personas=11, horas_viaje=24.0):
    """Viveres y agua dulce para una jornada (viaje redondo + espera). Aguas residuales = tanque lleno (condicion 100 %)."""
    viveres = n_personas * 3.0 * (horas_viaje / 24.0) * 1.5   # 3 kg/persona/dia (viveres+bebidas) x 1,5 reserva
    agua_dulce_L = n_personas * 10.0 * (horas_viaje / 24.0) * 1.35   # 10 L/pers/dia (beber+aseo) +35 % reserva ~ 150 L
    return viveres, agua_dulce_L

def seguridad():
    """Equipos de seguridad removibles (Ord. 4-17 Agregado 3 cat. I). Estimado de ingeniero con masas tipicas de catalogo."""
    return {
        "balsa inflable 12 personas con contenedor y zafa": 140.0,
        "chalecos SOLAS 12 x 1,4 kg": 17.0,
        "aros salvavidas 4 x 2,5 kg (2 con guindola luminosa)": 10.0,
        "pirotecnia (Ord. 2-87) y linternas": 8.0,
        "extintores portatiles y botiquin": 30.0,
        "dispositivo de recuperacion de hombre al agua (articulado)": 45.0,
        "bichero, cabos de guia, megafono, otros": 25.0,
    }

def perfil_carga(n_practicos=8, n_trip=3, horas_viaje=24.0, rho_agua_dulce=1.0, V_aguas_res_L=100.0):
    p = personas(n_practicos, n_trip)
    viv, agua_L = consumibles_no_comb(n_practicos + n_trip, horas_viaje)
    seg = seguridad()
    return {
        "personas": p, "viveres_kg": viv, "agua_dulce_L": agua_L, "agua_dulce_kg": agua_L * rho_agua_dulce,
        "aguas_residuales_L": V_aguas_res_L, "aguas_residuales_kg": V_aguas_res_L * 1.0,
        "seguridad": seg, "total_sin_comb_kg": sum(p.values()) + viv + agua_L * rho_agua_dulce + V_aguas_res_L + sum(seg.values()),
    }

if __name__ == "__main__":
    import json; print(json.dumps(perfil_carga(), indent=1, ensure_ascii=False))
