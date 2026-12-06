#!/usr/bin/env python3
"""Plantilla de informe academico (python-docx) para las consignas C0-C5.

Convierte un informe Markdown con un subconjunto de marcas en un .docx con formato unificado:
A4, margenes 2,5 cm, Calibri 11 pt, interlineado 1,3, encabezados numerados, indice automatico
(campo TOC con numeros de pagina precalculados), epigrafes numerados por capitulo
("Tabla 2.1", "Figura 3.4", "Anexo A -> Tabla A.1"), tablas con encabezado sombreado y bordes
finos, cifras alineadas a la derecha, encabezado y pie con titulo y "Pagina x de y".

USO desde el generador de cada consigna (p. ej. entregables/C1/scripts/genera_informe_c1.py):

    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
    import plantilla_informe as P
    P.generar(P.Config(
        md='.../informe_C1.md', docx='.../informe_C1.docx', raiz='<raiz del repo>',
        titulo_corto='Lancha de practicos LOA 21 m - C1', ...))

SINTAXIS DEL .md
  CARATULA|Campo: valor|Campo: valor|...    caratula (los campos con [completar] quedan visibles)
  # Titulo / ## / ###                        titulos (el numero va escrito en el texto: "# 2. Titulo",
                                             "## 2.1 Titulo", "# Anexo A. Titulo"); H1 abre pagina nueva
  # Indice  +  INDICE                        indice automatico (niveles 1-2)
  parrafo                                    parrafo justificado (lineas contiguas se unen)
  - item                                     vineta
  TABLA|titulo  o  TABLA#id|titulo           la tabla markdown que sigue se numera "Tabla c.k"
  FIG|ruta|ancho_cm|titulo                   figura centrada ("Figura c.k"); FIG2|ruta1|ruta2|titulo: dos
  VISTA|ruta|titulo                          recorte de plano a ancho maximo de la hoja vigente
  PLANOS|patron|titulo                       figuras de entregables/Cx/planos/<patron>
  EQ|n|expresion                             ecuacion centrada con numero (n)
  NOTA|texto                                 nota al pie de bloque (cursiva chica)
  APAISADO / VERTICAL / PAGEBREAK            cambia orientacion / salta de pagina
  {@id}                                      en el texto: numero de la tabla/figura con ese #id
Inline: **negrita**, *cursiva*, `codigo`, ^{sup}, _{sub}.
Las llamadas "(Tabla c.k)" / "(Figura c.k)" se agregan solas al parrafo que antecede a cada
tabla o figura si el texto no la cita.
"""
import re, glob, os, subprocess, tempfile
from dataclasses import dataclass, field
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.section import WD_SECTION, WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

AZUL = RGBColor(0x1F, 0x3A, 0x5F)
GRIS = RGBColor(0x59, 0x59, 0x59)
FUENTE = 'Calibri'
ANCHO_UTIL = 16.0       # cm (A4 vertical, margenes 2,5 cm)
SOMBRA_ENC = 'D9E2F3'
BORDE = 'A6A6A6'


@dataclass
class Config:
    md: str
    docx: str
    raiz: str                       # raiz del repo (rutas de figuras relativas a ella)
    figdir: str = ''                # copias reducidas de figuras (por defecto <dir del md>/figuras)
    planos_dir: str = ''            # carpeta de planos para PLANOS| (por defecto entregables/C0/planos)
    titulo_corto: str = 'Lancha de prácticos de 21 m'
    consigna: str = 'Consigna Nro. 0: Proyecto básico'
    subtitulo: str = 'Lancha de prácticos de 21 m de eslora total'
    linea_req: str = '8 prácticos + 3 tripulantes · 21 kn · 300 MN · Bahía Blanca / Río de la Plata'
    departamento: str = 'Departamento de Ingeniería Naval'
    asignatura: str = 'Proyecto Final'
    tipo_doc: str = 'Informe técnico'
    prefijos_frontales: dict = field(default_factory=lambda: {'simbolog': 'S', 'resumen': 'R'})
    tocnivel: str = '1-2'
    landscape_margen: float = 1.8


# ------------------------------------------------------------------ utilidades docx
def add_field(run, instr):
    for t, txt in (('begin', None), ('instr', instr), ('separate', None), ('end', None)):
        if t == 'instr':
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        else:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
        run._r.append(e)


def fld(run, tipo):
    e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tipo); run._r.append(e)


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), color)
    tcPr.append(s)


def borde_parrafo(p, lado='bottom', color='1F3A5F', sz=6, space=2):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement('w:pBdr'); e = OxmlElement(f'w:{lado}')
    e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:space'), str(space)); e.set(qn('w:color'), color)
    b.append(e); pPr.append(b)


def borde_tabla(t, color=BORDE, sz=4):
    tblPr = t._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{lado}')
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(sz)); e.set(qn('w:space'), '0'); e.set(qn('w:color'), color)
        b.append(e)
    tblPr.append(b)
    m = OxmlElement('w:tblCellMar')
    for lado, v in (('top', 30), ('left', 70), ('bottom', 30), ('right', 70)):
        e = OxmlElement(f'w:{lado}'); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); m.append(e)
    tblPr.append(m)


def fila_enc_repetida(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); trPr.append(e)


def fila_no_cortar(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement('w:cantSplit'); e.set(qn('w:val'), 'true'); trPr.append(e)


def inline(p, text, size=None, italic=False, bold=False, sup=False, sub=False, color=None):
    """**negrita**, *cursiva*, `codigo`, ^{sup}, _{sub}; anidables."""
    toks = re.split(r'(`[^`]+`|\*\*.+?\*\*(?!\*)|\*[^*\s][^*]*\*|\^\{[^}]*\}|_\{[^}]*\})', text)
    for t in toks:
        if not t:
            continue
        if t.startswith('`'):
            r = p.add_run(t[1:-1]); r.font.name = 'Consolas'; r.font.size = Pt((size or 11) - 1.5)
            r._r.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), 'Consolas')
            r.bold = bold or None; r.italic = italic or None
            continue
        if t.startswith('**') and t.endswith('**') and len(t) > 4:
            inline(p, t[2:-2], size, italic, True, sup, sub, color); continue
        if t.startswith('*') and t.endswith('*') and len(t) > 2:
            inline(p, t[1:-1], size, True, bold, sup, sub, color); continue
        if t.startswith('^{'):
            inline(p, t[2:-1], size, italic, bold, True, sub, color); continue
        if t.startswith('_{'):
            inline(p, t[2:-1], size, italic, bold, sup, True, color); continue
        r = p.add_run(t)
        if size: r.font.size = Pt(size)
        if italic: r.italic = True
        if bold: r.bold = True
        if sup: r.font.superscript = True
        if sub: r.font.subscript = True
        if color is not None: r.font.color.rgb = color


def parse_table(lines):
    rows = []
    for l in lines:
        l = l.strip()
        if re.match(r'^\|[\s:\-|]+\|$', l):
            continue
        rows.append([c.strip() for c in l.strip('|').split('|')])
    return rows


_NUM = re.compile(r'^[\s~≈≤≥<>±+−\-–]*\d[\d\s.,/–−\-]*\s*(%|°|kn|kW|kN|kg|t|m|mm|cm|s|h|L|MN|m²|m³|rpm)?\s*$')


def es_numerica(txt):
    t = re.sub(r'[*_`]', '', txt).strip()
    return bool(t) and len(t) <= 22 and bool(_NUM.match(t))


# ------------------------------------------------------------------ estilos
def estilos(doc, cfg):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.5)
    sec.header_distance = Cm(1.2); sec.footer_distance = Cm(1.2)
    st = doc.styles['Normal']; st.font.name = FUENTE; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FUENTE)
    pf = st.paragraph_format
    pf.space_after = Pt(8); pf.space_before = Pt(0)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE; pf.line_spacing = 1.3
    pf.widow_control = True
    for n, sz, antes, desp in (('Heading 1', 18, 0, 14), ('Heading 2', 14, 18, 8), ('Heading 3', 12, 14, 6)):
        h = doc.styles[n]; h.font.name = FUENTE; h.font.size = Pt(sz); h.font.bold = True; h.font.italic = False
        h.font.color.rgb = AZUL
        h.element.rPr.rFonts.set(qn('w:eastAsia'), FUENTE)
        h.element.rPr.rFonts.set(qn('w:ascii'), FUENTE); h.element.rPr.rFonts.set(qn('w:hAnsi'), FUENTE)
        h.paragraph_format.space_before = Pt(antes); h.paragraph_format.space_after = Pt(desp)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.line_spacing = 1.1
    doc.styles['Heading 1'].paragraph_format.page_break_before = True
    lb = doc.styles['List Bullet']; lb.font.name = FUENTE; lb.font.size = Pt(11)
    lb.paragraph_format.space_after = Pt(4); lb.paragraph_format.line_spacing = 1.25
    cap = doc.styles['Caption']; cap.font.name = FUENTE; cap.font.size = Pt(10); cap.font.bold = True
    cap.font.italic = False; cap.font.color.rgb = AZUL
    cap.paragraph_format.space_before = Pt(10); cap.paragraph_format.space_after = Pt(4)
    cap.paragraph_format.line_spacing = 1.1
    for nom, sang in (('toc 1', 0), ('toc 2', 0.6)):
        try:
            s = doc.styles.add_style(nom, WD_STYLE_TYPE.PARAGRAPH)
        except Exception:
            s = doc.styles[nom]
        s.base_style = doc.styles['Normal']
        s.paragraph_format.left_indent = Cm(sang); s.paragraph_format.space_after = Pt(3 if sang else 4)
        s.paragraph_format.space_before = Pt(0 if sang else 6); s.paragraph_format.line_spacing = 1.1
        s.font.size = Pt(10.5 if sang else 11); s.font.bold = not sang
        s.paragraph_format.tab_stops.add_tab_stop(Cm(ANCHO_UTIL), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    # encabezado y pie
    hp = sec.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(0)
    r = hp.add_run(f'{cfg.titulo_corto}'); r.font.size = Pt(9); r.font.color.rgb = GRIS
    borde_parrafo(hp, 'bottom', 'A6A6A6', 4, 4)
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.paragraph_format.space_after = Pt(0)
    for txt, campo in (('Página ', None), ('', 'PAGE'), (' de ', None), ('', 'NUMPAGES')):
        rr = fp.add_run(txt); rr.font.size = Pt(9); rr.font.color.rgb = GRIS
        if campo:
            add_field(rr, campo)
    sec.different_first_page_header_footer = True
    return sec


# ------------------------------------------------------------------ figuras
def fig_local(raiz, figdir, ruta):
    src = ruta if os.path.isabs(ruta) else os.path.join(raiz, ruta)
    if not os.path.exists(src):
        return None
    base = os.path.splitext(os.path.basename(src))[0]
    ext = os.path.splitext(src)[1].lower()
    dst = os.path.join(figdir, base + ('.jpg' if ext in ('.jpg', '.jpeg') else '.png'))
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = Image.open(src); im.thumbnail((1800, 1800))
        (im.convert('RGB').save(dst, quality=85) if dst.endswith('.jpg') else im.save(dst))
    return dst


def vista_local(figdir, src):
    dst = os.path.join(figdir, os.path.basename(src))
    im = Image.open(src); im.thumbnail((4000, 4000)); im.save(dst, optimize=True)
    return dst


# ------------------------------------------------------------------ preproceso: numeracion y referencias
ESPECIAL = re.compile(r'^(#|-\s|TABLA|FIG|EQ\||NOTA\||PLANOS\||VISTA\||VISTA3\||PLANOREAL\||APAISADO|A3APAISADO|VERTICAL|PAGEBREAK|INDICE|\||CARATULA)')


def prefijo_capitulo(titulo, cfg):
    m = re.match(r'^(\d+)\.', titulo)
    if m:
        return m.group(1)
    m = re.match(r'^Anexo ([A-Z])\b', titulo)
    if m:
        return m.group(1)
    for clave, pre in cfg.prefijos_frontales.items():
        if clave in titulo.lower():
            return pre
    return '0'


def preprocesa(lines, cfg):
    """Asigna numeros, resuelve {@id} y agrega las llamadas a tablas/figuras en el texto previo."""
    cap = '0'; ct = {}; cf = {}
    items = []          # (indice_linea, 'Tabla'|'Figura', numero)
    ids = {}
    for k, l in enumerate(lines):
        m = re.match(r'^# (.+)$', l)
        if m:
            cap = prefijo_capitulo(m.group(1), cfg)
        t = re.match(r'^TABLA(?:#(\w+))?\|', l)
        if t:
            ct[cap] = ct.get(cap, 0) + 1; num = f'{cap}.{ct[cap]}'
            items.append((k, 'Tabla', num))
            if t.group(1): ids[t.group(1)] = f'Tabla {num}'
        elif l.startswith(('FIG|', 'FIG2|', 'VISTA|', 'VISTA3|', 'PLANOREAL|')):
            cf[cap] = cf.get(cap, 0) + 1; num = f'{cap}.{cf[cap]}'
            items.append((k, 'Figura', num))
            fid = None
        elif l.startswith('PLANOS|'):
            pass
    out = list(lines)
    # {@id}
    for k, l in enumerate(out):
        out[k] = re.sub(r'\{@(\w+)\}', lambda m: ids.get(m.group(1), '??'), l)
    # llamadas
    pend = {}
    for k, tipo, num in items:
        j = k - 1
        while j >= 0 and (not out[j].strip() or out[j].startswith(('APAISADO', 'A3APAISADO', 'VERTICAL', 'VISTA|', 'VISTA3|', 'PLANOREAL|', 'FIG|', 'FIG2|'))
                          and tipo == 'Figura'):
            j -= 1
        # saltar encabezados de la misma pagina apaisada
        pend.setdefault(j, []).append((tipo, num, k))
    for j, lst in pend.items():
        if j < 0:
            continue
        ya = out[j]
        faltan = [(t, n) for t, n, k in lst if f'{t} {n}' not in ya]
        if not faltan:
            continue
        if len(faltan) > 1 and all(t == 'Figura' for t, n in faltan):
            ref = f'Véanse las Figuras {faltan[0][1]} a {faltan[-1][1]}.'
        else:
            ref = 'Véase ' + ' y '.join(f'la {t} {n}' for t, n in faltan) + '.'
        if ya.strip() and not ESPECIAL.match(ya):
            out[j] = ya.rstrip() + ' ' + ref
        else:
            out[j] = ya + '\n\n' + ref
    return '\n'.join(out).split('\n')


# ------------------------------------------------------------------ caratula
def caratula(doc, cfg, partes):
    def par(txt, sz, b=False, color=None, antes=0, desp=6, italic=False):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(antes); p.paragraph_format.space_after = Pt(desp)
        p.paragraph_format.line_spacing = 1.1
        r = p.add_run(txt); r.font.size = Pt(sz); r.bold = b; r.italic = italic
        if color is not None: r.font.color.rgb = color
        return p
    par(cfg.departamento.upper(), 12, True, GRIS, antes=20, desp=2)
    par(cfg.asignatura, 14, True, GRIS, desp=10)
    p = par('', 4, desp=40); borde_parrafo(p, 'bottom', '1F3A5F', 12, 1)
    par(cfg.consigna.upper(), 24, True, AZUL, antes=50, desp=10)
    par(cfg.subtitulo, 16, False, None, desp=6)
    par(cfg.linea_req, 11, False, GRIS, desp=30, italic=True)
    p = par(cfg.tipo_doc.upper(), 14, True, AZUL, desp=60); borde_parrafo(p, 'top', '1F3A5F', 12, 8)
    campos = []
    for x in partes:
        if ':' in x and x.index(':') < 40:
            a, b = x.split(':', 1); campos.append((a.strip(), b.strip()))
        else:
            campos.append(('', x.strip()))
    t = doc.add_table(rows=len(campos), cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for i, (a, b) in enumerate(campos):
        for c, w in ((t.cell(i, 0), 3.6), (t.cell(i, 1), 12.0)):
            c.width = Cm(w)
        t.columns[0].width = Cm(3.6); t.columns[1].width = Cm(12.0)
        pa = t.cell(i, 0).paragraphs[0]; pb = t.cell(i, 1).paragraphs[0]
        for q in (pa, pb):
            q.paragraph_format.space_after = Pt(4); q.paragraph_format.line_spacing = 1.15
        ra = pa.add_run(a); ra.bold = True; ra.font.size = Pt(10.5); ra.font.color.rgb = AZUL
        inline(pb, b, size=10.5)
    doc.add_page_break()


# ------------------------------------------------------------------ tabla
def tabla(doc, rows, fs_hint=None, izq=False):
    nc = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=nc); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False; borde_tabla(t)
    fs = 9.5 if nc <= 4 else (9 if nc <= 6 else (8 if nc <= 8 else 7.5))
    w = []; minw = []
    cw = fs * 0.0215
    for c in range(nc):
        cel = [re.sub(r'[*`]', '', r[c]) for r in rows[:80] if c < len(r)]
        mx = max(len(x) for x in cel); av = sum(len(x) for x in cel) / len(cel)
        mw = max(len(tk) for x in cel for tk in (x.split() or ['']))
        w.append(max(min(45, 0.5 * mx + 0.5 * av), 3)); minw.append(min(mw, 16) * cw + 0.4)
    libre = max(ANCHO_UTIL - sum(minw), 0.0); tot = float(sum(w))
    anchos = [m_ + libre * x / tot for m_, x in zip(minw, w)]
    esc = ANCHO_UTIL / sum(anchos)
    anchos = [a_ * esc for a_ in anchos]
    # numericas: toda la columna (salvo encabezado) corta y numerica
    numcol = [all(es_numerica(r[c]) for r in rows[1:] if c < len(r) and r[c].strip()) and
              any(r[c].strip() for r in rows[1:] if c < len(r)) for c in range(nc)]
    for c in range(nc):
        t.columns[c].width = Cm(anchos[c])
        for rw in t.rows:
            rw.cells[c].width = Cm(anchos[c])
    for ri, row in enumerate(rows):
        fila_no_cortar(t.rows[ri])
        for ci in range(nc):
            c = t.cell(ri, ci); c.text = ''
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.08
            txt = row[ci] if ci < len(row) else ''
            inline(p, txt, size=fs)
            if ri == 0:
                for rr in p.runs: rr.bold = True; rr.font.color.rgb = AZUL
                shade(c, SOMBRA_ENC); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif not izq and (numcol[ci] or (es_numerica(txt) and len(txt) < 12)):
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fila_enc_repetida(t.rows[0])
    return t


# ------------------------------------------------------------------ construccion
def construir(cfg, pages=None):
    pages = pages or {}
    figdir = cfg.figdir or os.path.join(os.path.dirname(cfg.md), 'figuras'); os.makedirs(figdir, exist_ok=True)
    planos_dir = cfg.planos_dir or os.path.join(cfg.raiz, 'entregables', 'C0', 'planos')
    doc = Document(); estilos(doc, cfg)
    lines = open(cfg.md, encoding='utf-8').read().split('\n')
    lines = preprocesa(lines, cfg)
    heads = [(len(m.group(1)), m.group(2)) for l in lines if (m := re.match(r'^(#{1,3}) (.+)$', l))]
    nivmax = int(cfg.tocnivel.split('-')[1])
    cont = {'tabla': 0, 'fig': 0}; ct = {}; cf = {}
    cap_act = '0'; apais = False; en_a3 = False; i = 0

    def nueva_num(tipo):
        d = ct if tipo == 'Tabla' else cf
        d[cap_act] = d.get(cap_act, 0) + 1
        cont['tabla' if tipo == 'Tabla' else 'fig'] += 1
        return f'{cap_act}.{d[cap_act]}'

    def epigrafe(txt, centrado=False):
        c = doc.add_paragraph(style='Caption')
        if centrado: c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        inline(c, txt, size=10, bold=True, color=AZUL)
        return c

    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip():
            i += 1; continue
        if l.startswith('CARATULA'):
            caratula(doc, cfg, l.split('|')[1:]); i += 1; continue
        if l in ('APAISADO', 'VERTICAL', 'A3APAISADO'):
            ns = doc.add_section(WD_SECTION.NEW_PAGE); ap = (l != 'VERTICAL'); a3 = (l == 'A3APAISADO')
            ns.orientation = WD_ORIENT.LANDSCAPE if ap else WD_ORIENT.PORTRAIT
            ns.page_width, ns.page_height = ((Cm(42.0), Cm(29.7)) if a3 else (Cm(29.7), Cm(21))) if ap else (Cm(21), Cm(29.7))
            if ap:
                ns.left_margin = ns.right_margin = Cm(1.0 if a3 else cfg.landscape_margen)
                ns.top_margin = Cm(0.9 if a3 else 2.0); ns.bottom_margin = Cm(0.9 if a3 else 1.8)
                if a3: ns.header_distance = Cm(0.3); ns.footer_distance = Cm(0.3)
            else:
                ns.left_margin = ns.right_margin = ns.top_margin = ns.bottom_margin = Cm(2.5)
            ns.different_first_page_header_footer = False
            apais = ap; en_a3 = a3; i += 1; continue
        if l.startswith(('VISTA|', 'VISTA3|', 'PLANOREAL|')):
            _, ruta, tit = l.split('|', 2)
            src = os.path.join(cfg.raiz, ruta); n = nueva_num('Figura')
            if l.startswith('PLANOREAL|') and os.path.exists(src):
                # hoja a medida del plano (sin reduccion): ancho = ancho real del plano; alto = plano + franja de pie/numero de pagina
                _im = Image.open(src); _dpi = float(_im.info.get('dpi', (250, 250))[0])
                _w, _h = _im.size[0] / _dpi * 2.54, _im.size[1] / _dpi * 2.54
                ns = doc.add_section(WD_SECTION.NEW_PAGE); ns.orientation = WD_ORIENT.LANDSCAPE
                ns.page_width, ns.page_height = Cm(_w), Cm(_h + 5.0)
                ns.left_margin = ns.right_margin = Cm(0); ns.top_margin = Cm(0.9); ns.bottom_margin = Cm(2.4)
                ns.header_distance = Cm(0.3); ns.footer_distance = Cm(0.5); ns.different_first_page_header_footer = False
                apais = True; en_a3 = True
            wmax, hmax = ((38.4, 25.0) if en_a3 else (26.0, 14.2)) if apais else (ANCHO_UTIL, 21.0)
            if os.path.exists(src):
                dst = vista_local(figdir, src); w0, h0 = Image.open(dst).size
                wd = min(wmax, hmax * w0 / h0)
                if l.startswith(('VISTA3|', 'PLANOREAL|')):   # plano A3 a tamano real: ancho = pixeles / dpi del PNG (sin reduccion)
                    _im = Image.open(src); wd = _im.size[0] / float(_im.info.get('dpi', (250, 250))[0]) * 2.54
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                p.add_run().add_picture(dst, width=Cm(wd))
            else:
                p = doc.add_paragraph(); p.add_run(f'[vista no disponible: {ruta}]').italic = True
            c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            c.paragraph_format.line_spacing = 1.05; c.paragraph_format.space_after = Pt(6)
            inline(c, f'**Figura {n} –** {tit} Archivo: `{os.path.basename(ruta)}`', size=9.5, italic=True)
            i += 1; continue
        if l == 'PAGEBREAK':
            doc.add_page_break(); i += 1; continue
        if l == 'INDICE':
            toc(doc, heads, pages, nivmax, cfg); i += 1; continue
        m = re.match(r'^(#{1,3}) (.+)$', l)
        if m:
            lv = len(m.group(1)); txt = m.group(2)
            if lv == 1:
                cap_act = prefijo_capitulo(txt, cfg)
            if txt.startswith('Índice'):
                p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(14)
                r = p.add_run(txt); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = AZUL
                borde_parrafo(p, 'bottom', '1F3A5F', 6, 4)
            else:
                h = doc.add_heading(txt, level=lv)
                if lv == 1: borde_parrafo(h, 'bottom', '1F3A5F', 6, 4)
            i += 1; continue
        if l.startswith('TABLA'):
            mt = re.match(r'^TABLA(?:#\w+)?\|(.*)$', l)
            n = nueva_num('Tabla'); izq = mt.group(1).startswith('~')
            c = epigrafe(f'Tabla {n} – {mt.group(1).lstrip("~")}'); c.paragraph_format.keep_with_next = True
            i += 1; blk = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                blk.append(lines[i]); i += 1
            tabla(doc, parse_table(blk), izq=izq)
            sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(6); sp.paragraph_format.line_spacing = 0.6
            continue
        if l.startswith('FIG|') or l.startswith('FIG2|'):
            parts = l.split('|'); n = nueva_num('Figura')
            if parts[0] == 'FIG':
                rutas, ancho, tit = [parts[1]], min(float(parts[2]), ANCHO_UTIL), parts[3]
            else:
                rutas, ancho, tit = [parts[1], parts[2]], 7.7, parts[3]
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(6); p.paragraph_format.line_spacing = 1.0
            for ru in rutas:
                loc = fig_local(cfg.raiz, figdir, ru)
                if loc:
                    p.add_run().add_picture(loc, width=Cm(ancho))
                    if len(rutas) > 1: p.add_run('  ')
                else:
                    p.add_run(f'[figura no disponible: {ru}]').italic = True
            c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            c.paragraph_format.line_spacing = 1.05; c.paragraph_format.space_after = Pt(10)
            inline(c, f'**Figura {n} –** {tit}', size=9.5, italic=True)
            i += 1; continue
        if l.startswith('PLANOS|'):
            _, pat, tit = l.split('|', 2)
            hallados = sorted(glob.glob(os.path.join(planos_dir, pat)))
            if hallados:
                for h in hallados:
                    n = nueva_num('Figura')
                    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.keep_with_next = True
                    p.add_run().add_picture(fig_local(cfg.raiz, figdir, h), width=Cm(ANCHO_UTIL))
                    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    inline(c, f'**Figura {n} –** {tit}: `{os.path.basename(h)}`', size=9.5, italic=True)
            else:
                p = doc.add_paragraph(); inline(p, f'*{tit}: archivos en `entregables/` (no incorporados a esta edición).*', size=10)
            i += 1; continue
        if l.startswith('EQ|'):
            _, n, ex = l.split('|', 2)
            p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(ANCHO_UTIL / 2), WD_TAB_ALIGNMENT.CENTER)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(ANCHO_UTIL), WD_TAB_ALIGNMENT.RIGHT)
            p.add_run('\t'); inline(p, ex); rr = p.add_run(f'\t({n})'); rr.bold = True
            p.paragraph_format.keep_together = True
            i += 1; continue
        if l.startswith('NOTA|'):
            p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.15
            inline(p, l[5:], size=9.5, italic=True, color=GRIS)
            i += 1; continue
        if l.startswith('- '):
            p = doc.add_paragraph(style='List Bullet'); inline(p, l[2:])
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            i += 1; continue
        txt = l; i += 1
        while i < len(lines) and lines[i].strip() and not ESPECIAL.match(lines[i]):
            txt += ' ' + lines[i].strip(); i += 1
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        inline(p, txt)
    doc.save(cfg.docx)
    return cont


def toc(doc, heads, pages, nivmax, cfg):
    """Campo TOC con el resultado precalculado (se actualiza con F9 en Word)."""
    ents = [(lv, t) for lv, t in heads if lv <= nivmax and not t.startswith('Índice')]
    for k, (lv, t) in enumerate(ents):
        p = doc.add_paragraph(style=f'toc {min(lv, 2)}')
        if k == 0:
            r = p.add_run(); fld(r, 'begin')
            r = p.add_run(); e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve')
            e.text = f' TOC \\o "1-{nivmax}" \\h \\z \\u '; r._r.append(e)
            r = p.add_run(); fld(r, 'separate')
        p.add_run(f'{t}\t{pages.get(t, "000")}')
        if k == len(ents) - 1:
            r = p.add_run(); fld(r, 'end')


def paginas_indice(cfg, docx_path):
    td = tempfile.mkdtemp()
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', td, docx_path], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    pdf = os.path.join(td, os.path.splitext(os.path.basename(docx_path))[0] + '.pdf')
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    paginas = txt.split('\f')
    heads = [m.group(2) for l in open(cfg.md, encoding='utf-8').read().split('\n') if (m := re.match(r'^(#{1,3}) (.+)$', l))]
    out = {}; k0 = 2
    for t in heads:
        if t.startswith('Índice'): continue
        for k in range(k0, len(paginas) + 1):
            pg = paginas[k - 1]
            if any(ln.strip() == t or (ln.strip().startswith(t[:45]) and not re.search(r'\s\d+$', ln.strip()))
                   for ln in pg.split('\n')):
                out[t] = k; k0 = k; break
    return out, pdf


def generar(cfg, pdf_dir=None):
    """Dos pasadas (la 2.a con numeros de pagina del indice). Devuelve la ruta del PDF si se pudo."""
    cont = construir(cfg)
    try:
        pg, _ = paginas_indice(cfg, cfg.docx)
        cont = construir(cfg, pg)
        pg2, pdf = paginas_indice(cfg, cfg.docx)
        if pg2 != pg:
            construir(cfg, pg2)
    except Exception as e:
        print('indice sin paginas:', e)
    print('OK', cfg.docx, 'tablas', cont['tabla'], 'figuras', cont['fig'])
    return cont
