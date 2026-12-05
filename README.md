# Proyecto Final – Lancha de Prácticos

Proyecto final de Ingeniería Naval: diseño de una lancha para transporte de prácticos, desarrollado por etapas según las consignas C0–C5 de la cátedra.

## Requerimientos del armador
- Capacidad: 8 prácticos + 3 tripulantes (11 personas).
- Velocidad de servicio: 21 kn. Autonomía: 300 MN.
- Propulsión: hélice de paso fijo.
- Normativa: Ordenanza N° 4-17 (DPSN) PNA (practicaje, pilotaje y baquía) y demás normativa PNA aplicable (OM 3/79 alta velocidad, etc.).

## Estructura del repositorio
| Carpeta / archivo | Contenido | Dueño (edita) |
|---|---|---|
| `contexto/consignas/` | Consignas C0–C5 de la cátedra (PDF) | – (solo lectura) |
| `contexto/normativa/` | Ordenanzas PNA provistas | – (solo lectura) |
| `contexto/texto/` | Texto extraído de los PDF para búsqueda rápida | – |
| `equipo/lista_de_tareas.md` | Lista de tareas granular y asignaciones | Agente 1 – Organizer |
| `fuentes/` | Fichas de fuentes, buques modelo, catálogos, normativa extra | Agente 2 – Researcher |
| `equipo/decisiones_agente3.md` + `calculos/agente3/` | Decisiones de diseño y cálculos | Agente 3 – Analista A |
| `equipo/decisiones_agente4.md` + `calculos/agente4/` | Decisiones de diseño y cálculos | Agente 4 – Analista B |
| `entregables/Cx/` | Informes (.docx/.md), planos (.dxf/.pdf), modelos | Agente 5 – Entregables |
| `equipo/revisiones_agente5.md` | Observaciones de revisión | Agente 6 – Revisor |
| `equipo/verificaciones_agente7.md` + `calculos/agente7/` | Verificación independiente de cálculos y normativa | Agente 7 – Verificador |
| `.claude/agents/` | Definición de los 7 agentes | Coordinación |

Todos los agentes pueden **leer** todo el repositorio; solo **editan** lo indicado en la columna "Dueño".

## Herramientas
Las consignas piden MS Word, AutoCAD y Maxsurf. En este entorno se usan equivalentes abiertos:
- Informes: `.docx` generado con python-docx (abre en MS Word) + fuente Markdown.
- Planos: `.dxf` (abre en AutoCAD) generado con ezdxf + exportación `.pdf`.
- Formas y estabilidad: modelo paramétrico de casco en Python (tabla de offsets, hidrostáticas por integración, exportable a IGES/DXF para importar en Maxsurf). La corrida final en Maxsurf Modeler/Stability debe hacerla el alumno con los offsets provistos.

## Etapas
| Etapa | Tema | Estado |
|---|---|---|
| C0 | Proyecto básico | en revisión final |
| C1 | Cuadernillo de estabilidad | pendiente |
| C2 | Diseño de propulsión | pendiente |
| C3 | Diseño de la estructura | pendiente |
| C4 | Seguridad del equipo | pendiente |
| C5 | Sistemas auxiliares de máquinas | pendiente |
