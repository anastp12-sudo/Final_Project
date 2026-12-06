"""Carga de datos de C1 (solo lectura de calculos/). Modulo comun de los scripts de entregables/C1."""
import os, csv
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
M4 = os.path.join(RAIZ, 'calculos', 'agente4', 'c1_motor', 'salida')
S4 = os.path.join(RAIZ, 'calculos', 'agente4', 'c1_salida')
S3 = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c1')
C1 = os.path.join(RAIZ, 'entregables', 'C1')
FIG = os.path.join(C1, 'informe', 'figuras')

def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))

def fl(v):
    try: return float(v)
    except Exception: return float('nan')

def fmt(v, n=3):
    """Numero con coma decimal."""
    if isinstance(v, str):
        return v
    return f"{v:.{n}f}".replace('.', ',')

RES = {r['id']: r for r in rd(os.path.join(S4, 'c1_condiciones_resumen.csv'))}
ITEMS = rd(os.path.join(S4, 'c1_condiciones_items.csv'))
CRIT = rd(os.path.join(M4, 'criterios_condiciones.csv'))
GZ = rd(os.path.join(M4, 'gz_curvas.csv'))
INUND = rd(os.path.join(M4, 'inundacion.csv'))
KGC = rd(os.path.join(M4, 'kg_critico.csv'))
KN = rd(os.path.join(M4, 'kn_cruzadas.csv'))
HID = rd(os.path.join(M4, 'hidrostaticas_motor.csv'))
CAL = rd(os.path.join(M4, 'calados_delta_lcg.csv'))
AVE = rd(os.path.join(M4, 'averia_casos.csv'))
INC = rd(os.path.join(S4, 'c1_inclinacion_estados.csv'))
TANQ = rd(os.path.join(S3, 'tanques_listado.csv'))
ABER = rd(os.path.join(S3, 'aberturas_c1.csv'))
MARC = rd(os.path.join(S3, 'marcas_tabla.csv'))

def gz_curve(cond, var='A'):
    rows = [r for r in GZ if r['cond'] == cond and r['var'] == var]
    return [fl(r['phi']) for r in rows], [fl(r['GZ']) for r in rows]
