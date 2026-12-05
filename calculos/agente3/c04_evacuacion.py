"""C0.4 / A3-41  Estimacion del tiempo de evacuacion (Ord. 4-17, 4.6.2.11 y Agregado 4, punto 6: <= 180 s).  [EST]
Metodo simple (distancias / velocidades / flujo en puertas), con la estructura de MSC.1/Circ.1533 simplificada [referencia NO verificada, no esta
en fuentes/]: T = t_reaccion + t_chaleco + t_recorrido_cabina + cola en la salida + t_umbral/ventana + t_recorrido_cubierta + t_posicionado.
Parametros todos [EST] (ver PAR). El Agregado 4 mide desde el zafarrancho (personas sentadas) hasta estar en el puesto de reunion con chaleco puesto.
Se usa desde c04_arreglo.py (funcion estimar) o por separado: python3 c04_evacuacion.py (lee salida_c04/arreglo_general.json).
Ejes: x desde el espejo (+proa), y + estribor.  Unidades m, s."""
import json, math, os, csv

PAR = {
    'central':   dict(t_reac=10.0, t_chaleco=30.0, v_cab=1.0, v_cub=0.8, Fs=1.3, t_umbral=1.5, t_ventana=6.0, t_pos=5.0, t_bajar=2.0, t_tapa=5.0, bloqueo=None),
    'pesimista': dict(t_reac=15.0, t_chaleco=60.0, v_cab=0.7, v_cub=0.6, Fs=1.0, t_umbral=3.0, t_ventana=10.0, t_pos=10.0, t_bajar=4.0, t_tapa=10.0, bloqueo=None),
    'pesim_bloqueo_babor': dict(t_reac=15.0, t_chaleco=60.0, v_cab=0.7, v_cub=0.6, Fs=1.0, t_umbral=3.0, t_ventana=10.0, t_pos=10.0, t_bajar=4.0, t_tapa=10.0, bloqueo='S_LAT_B'),
    'pesim_bloqueo_popa': dict(t_reac=15.0, t_chaleco=60.0, v_cab=0.7, v_cub=0.6, Fs=1.0, t_umbral=3.0, t_ventana=10.0, t_pos=10.0, t_bajar=4.0, t_tapa=10.0, bloqueo='S_POP'),
}
# A3-109 (obs. 1 de A7): t_bajar = bajar de la cucheta (0,74 m, 2 peldanos) y t_tapa = abrir la tapa de ESC_EMERG (solo E4; no afectan la cabina)
# Flujo especifico en puerta Fs [p/(s*m)] ~ 1,3 (corredor/puerta, MSC.1/Circ.1533 [NV]); pesimista 1,0 (chalecos puestos, equipaje de mano)

def d(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])

def estimar(butacas, salidas, reunion, pas_lat, x_borde_proa_embarco=13.5):
    """butacas: lista de dict(id,x_respaldo,yc); salidas: dict id -> dict(x,y,ancho,tipo); reunion: dict(x0,x1,y0,y1);
    pas_lat: y (positivo) del centro del pasillo lateral de cubierta. Devuelve (filas, resumen)."""
    B = {b['id']: (b['x_respaldo'] + 0.31, b['yc']) for b in butacas}          # centro del asiento
    X_GAP1, X_GAP2 = 9.32, 10.50    # holgura entre filas 1-2 (0,40 m) y pasillo transversal (x 10,14-10,85)
    pt = (0.5 * (reunion['x0'] + reunion['x1']), 0.5 * (reunion['y0'] + reunion['y1']))  # punto de reunion (centro)
    ent = (reunion['x0'], pt[1])                                                          # entrada al puesto (borde de popa)

    def cab_path(pid, ex):
        """longitud del recorrido dentro de la cabina de la persona pid hasta la salida ex (poligonal por pasillos)."""
        sx, sy = B[pid]; e = salidas[ex]; ex_, ey_ = e['x'], e['y']
        if pid in ('P1', 'P2', 'P3', 'P4'):          # fila 1: sale a la holgura (x 9,32), cruza al pasillo central y busca la salida
            w = [(X_GAP1, sy), (X_GAP1, 0.0)]
            if ex == 'S_POP': w += [(ex_ + 0.0, 0.0)]
            else: w += [(X_GAP2, 0.0), (X_GAP2, ey_)] + [(ex_, ey_)]
        elif pid in ('P5', 'P6', 'P7', 'P8'):        # fila 2: sale al pasillo transversal (x 10,5) y lateral hasta la puerta
            if ex in ('S_LAT_E', 'S_LAT_B'): w = [(X_GAP2, sy), (ex_, ey_)]
            elif ex == 'S_POP': w = [(X_GAP2, sy), (X_GAP2, 0.0), (10.0, 0.0), (ex_, 0.0)]
            else: w = [(X_GAP2, sy), (ex_, ey_)]
        else:                                        # tripulantes: al espacio delante de las butacas (x 11,6) y a la ventana/puerta
            w = [(11.60, sy), (ex_, ey_)]
        L = 0.0; cur = (sx, sy)
        for q in w: L += d(cur, q); cur = q
        return L

    def deck_path(ex):
        """de la salida al puesto de reunion por el pasillo lateral de cubierta (poligonal)."""
        e = salidas[ex]; ex_, ey_ = e['x'], e['y']
        side = -pas_lat if ey_ <= 0 else pas_lat      # y del pasillo lateral de la banda de la salida
        if ex == 'S_POP': side, w = -pas_lat, [(ex_ - 0.3, 0.0), (ex_ - 0.3, side)]
        else: w = [(ex_, side)]
        w += [(x_borde_proa_embarco, side)]
        if side > 0: w += [(x_borde_proa_embarco, ent[1])]      # estribor: cruza la cubierta de proa hasta el puesto (a babor)
        w += [ent]
        L = 0.0; cur = (ex_, ey_)
        for q in w: L += d(cur, q); cur = q
        return L

    asign = {'P1': 'S_POP', 'P2': 'S_POP', 'P3': 'S_POP', 'P4': 'S_POP',
             'P5': 'S_LAT_B', 'P6': 'S_LAT_B', 'P7': 'S_LAT_E', 'P8': 'S_LAT_E',
             'T1': 'S_VENT_E', 'T2': 'S_VENT_B', 'T3': 'S_VENT_B'}
    filas = []; resumen = {}
    for nom, P in PAR.items():
        asg = dict(asign)
        if P['bloqueo']:   # salida inutilizada: sus ocupantes van a la salida alternativa mas cercana
            alt = {'S_LAT_B': 'S_LAT_E', 'S_LAT_E': 'S_LAT_B', 'S_POP': 'S_LAT_E'}[P['bloqueo']]
            for k, v in list(asg.items()):
                if v == P['bloqueo']: asg[k] = alt
        # tiempos de llegada a cada salida
        llegada = {}
        for pid in B:
            ex = asg[pid]; t_ready = P['t_reac'] + P['t_chaleco']
            llegada[pid] = (t_ready + cab_path(pid, ex) / P['v_cab'], ex)
        t_fin = {}
        for ex in set(a for a in asg.values()):
            cola = sorted([(t, pid) for pid, (t, e) in llegada.items() if e == ex])
            e = salidas[ex]; es_vent = e['tipo'] == 'ventana'
            t_serv = (P['t_ventana'] if es_vent else (1.0 / (P['Fs'] * e['ancho']) + P['t_umbral']))   # s por persona (serie)
            libre = 0.0
            for t, pid in cola:
                ini = max(t, libre); libre = ini + t_serv
                t_fin[pid] = libre + deck_path(ex) / P['v_cub'] + P['t_pos']
                filas.append(dict(escenario=nom, persona=pid, salida=ex, t_llegada_salida_s=round(t, 1), cola_s=round(ini - t, 1),
                                  t_cabina_m=round(cab_path(pid, ex), 2), t_cubierta_m=round(deck_path(ex), 2), t_total_s=round(t_fin[pid], 1)))
        resumen[nom] = dict(t_max_s=round(max(t_fin.values()), 1), margen_s=round(180.0 - max(t_fin.values()), 1),
                            cumple=max(t_fin.values()) <= 180.0, **{k: v for k, v in P.items() if k != 'bloqueo'}, bloqueo=P['bloqueo'])
    return filas, resumen

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(os.path.join(here, 'salida_c04', 'arreglo_general.json')))
    S = {s['id']: dict(x=s['x'], y=s['y'], ancho=s['ancho'], tipo='ventana' if s['tipo'].startswith('ventana') else 'puerta') for s in J['salidas'] if s['id'] in ('S_POP', 'S_LAT_E', 'S_LAT_B', 'S_VENT_E', 'S_VENT_B')}
    f, r = estimar(J['cabina']['butacas'], S, J['cubierta']['puesto_reunion'], 2.2)
    for k, v in r.items(): print(k, v)
