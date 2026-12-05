"""Parametros de diseno. Caso base = Opcion A del Agente 3 (equipo/decisiones_agente3.md A3-07, estado propuesta).
Unidades SI: m, t (toneladas metricas), kW, kn, grados.  Cada campo se puede sobreescribir (replace) para sensibilidades.
"""
from dataclasses import dataclass, replace

RHO_SW = 1.025      # t/m3 agua de mar (ITTC 15 C: 1025 kg/m3)
NU_SW = 1.1883e-6   # m2/s viscosidad cinematica (ITTC, 15 C, S=35)
G = 9.80665
KN = 0.514444

@dataclass(frozen=True)
class Diseno:
    # --- dimensiones (PROVISORIAS; ver 'Para el Agente 3') ---
    LOA: float = 18.5
    Lw: float = 17.2        # eslora en flotacion a maxima carga (Ord. 4.3.1.1)
    B: float = 5.45         # manga de trazado del casco (A3-07); BOA con defensas 6,00 m
    b: float = 4.95         # manga en el pantoque / flotacion (Savitsky 'b')
    T: float = 1.5          # calado maximo (incl. quilla) a plena carga
    D: float = 2.3          # puntal a cubierta principal
    beta: float = 19.0      # astillamiento en el CG [gr]; A3-08: 16 en espejo, 20 en media nave
    # --- requerimientos ---
    V_kn: float = 21.0
    rango_MN: float = 300.0
    n_motores: int = 2
    # --- material ---
    material: str = "aluminio"   # 'aluminio' | 'acero' | 'prfv' (referencia)
    # --- arreglo supuesto (hasta C0.4.1) ---
    cabina_L: float = 6.5
    cabina_h: float = 2.0
    # --- propulsion ---
    eta_o: float = 0.62     # rendimiento de hélice aislada (5 palas, carga alta)
    eta_H: float = 1.00     # (1-t)/(1-w) con ejes inclinados, w~t~0,05
    eta_R: float = 1.00
    eta_S: float = 0.98     # linea de ejes
    eta_G: float = 0.97     # reductor/inversor
    eps_eje: float = 6.0    # inclinacion del eje respecto a la quilla [grados]
    apend_frac: float = 0.12  # resistencia de apendices (ejes, soportes, timones) / R casco desnudo
    margen_servicio: float = 0.10  # mar + ensuciamiento + envejecimiento sobre P_B (calma, limpio)
    sfoc: float = 0.215     # kg/kWh promedio (192-225 de fuentes/motores_preliminar.md, +cargas parciales)
    reserva_comb: float = 0.20
    P_aux_kW: float = 6.0   # carga electrica media (navegacion, luces, ventilacion)
    # --- pesos: reserva de diseno ---
    margen_rosca: float = 0.10
    # --- posiciones (fraccion de Lw medida desde el espejo de popa hacia proa) ---
    x_motor: float = 0.22
    x_tanque_comb: float = 0.34
    x_cabina: float = 0.47   # centro de la cabina (saloon+timonera)

BASE = Diseno()
PROVISORIO_17_5 = Diseno(LOA=17.5, Lw=16.0, B=5.5, b=4.8, T=1.4, beta=18.0)   # primer caso base de Agente 4 (antes de leer A3)
OPCION_B_21M = Diseno(LOA=21.0, Lw=19.5, B=6.0, b=5.45, T=1.62, D=2.45)      # A3-10
