#!/usr/bin/env python3
"""Genera entregables/C0/informe/informe_C0.docx a partir de informe_C0.md (python-docx).

Sintaxis del .md (subconjunto):
  # / ## / ###  titulos numerados (el numero va escrito en el texto)
  parrafo        -> se numera solo como (S-k) segun la seccion vigente
  - item         -> vineta
  TABLA|titulo   -> la tabla markdown que sigue se numera "Tabla n"
  FIG|ruta|ancho_cm|titulo   (ruta relativa a la raiz del repo; si no existe, queda la referencia)
  FIG2|ruta1|ruta2|titulo    (dos figuras lado a lado)
  EQ|n|expresion -> ecuacion centrada con numero (n)
  NOTA|texto     -> parrafo sin numerar (cursiva)
  PAGEBREAK, INDICE (indice de secciones), SIMBOLOS (sin uso)
Uso: python3 genera_informe_c0.py   (desde cualquier directorio)
"""
import re, glob, os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
INF = os.path.join(RAIZ, 'entregables', 'C0', 'informe')
MD = os.path.join(INF, 'informe_C0.md')
OUT = os.path.join(INF, 'informe_C0.docx')
FIGDIR = os.path.join(INF, 'figuras')
os.makedirs(FIGDIR, exist_ok=True)


def fig_local(ruta):
    """Devuelve ruta absoluta de una copia reducida (JPG/PNG <= 1800 px) en informe/figuras/."""
    src = ruta if os.path.isabs(ruta) else os.path.join(RAIZ, ruta)
    if not os.path.exists(src):
        return None
    base = os.path.splitext(os.path.basename(src))[0]
    ext = os.path.splitext(src)[1].lower()
    dst = os.path.join(FIGDIR, base + ('.jpg' if ext in ('.jpg', '.jpeg') else '.png'))
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = Image.open(src)
        im.thumbnail((1800, 1800))
        if dst.endswith('.jpg'):
            im.convert('RGB').save(dst, quality=85)
        else:
            im.save(dst)
    return dst


def add_field(run, instr):
    for t, txt in (('begin', None), ('instr', instr), ('end', None)):
        if t == 'instr':
            e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
        else:
            e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
        run._r.append(e)


def inline(p, text, size=None, italic=False):
    """Soporta **negrita**, *cursiva* y ^{sup} / _{sub}."""
    toks = re.split(r'(`[^`]+`|\*\*[^*]+\*\*|\*[^*\s][^*]*\*|\^\{[^}]*\}|_\{[^}]*\})', text)
    for t in toks:
        if not t:
            continue
        if t.startswith('`'):
            r = p.add_run(t[1:-1]); r.font.name = 'Consolas'; r.font.size = Pt(8.5)
        elif t.startswith('**'):
            r = p.add_run(t[2:-2]); r.bold = True
        elif t.startswith('*') and t.endswith('*') and len(t) > 2:
            r = p.add_run(t[1:-1]); r.italic = True
        elif t.startswith('^{'):
            r = p.add_run(t[2:-1]); r.font.superscript = True
        elif t.startswith('_{'):
            r = p.add_run(t[2:-1]); r.font.subscript = True
        else:
            r = p.add_run(t)
        if size: r.font.size = Pt(size)
        if italic: r.italic = True


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), color)
    tcPr.append(s)


def parse_table(lines):
    rows = []
    for l in lines:
        l = l.strip()
        if re.match(r'^\|[\s:\-|]+\|$', l):
            continue
        rows.append([c.strip() for c in l.strip('|').split('|')])
    return rows


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.2)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    st.paragraph_format.space_after = Pt(5)
    for n, sz in (('Heading 1', 16), ('Heading 2', 13), ('Heading 3', 11.5)):
        h = doc.styles[n]; h.font.name = 'Calibri'; h.font.size = Pt(sz); h.font.bold = True
        h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
        h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')

    # pie de pagina con numero de pagina
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run('Proyecto Final – Lancha de prácticos LOA 21 m – C0 Proyecto Básico – Página ')
    r.font.size = Pt(8)
    r2 = fp.add_run(); r2.font.size = Pt(8); add_field(r2, 'PAGE')
    sec.different_first_page_header_footer = True

    lines = open(MD, encoding='utf-8').read().split('\n')
    # --- primera pasada: titulos para el indice
    heads = [(len(m.group(1)), m.group(2)) for l in lines if (m := re.match(r'^(#{1,2}) (.+)$', l))]

    cont = {'tabla': 0, 'fig': 0}
    seccion = '0'; kpar = 0
    i = 0
    first_h1 = True
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip():
            i += 1; continue
        if l.startswith('CARATULA'):
            for _ in range(5): doc.add_paragraph()
            for txt, sz, b in (('UNIVERSIDAD / DEPARTAMENTO DE INGENIERÍA NAVAL', 12, True),
                               ('PROYECTO FINAL', 14, True), ('', 10, False),
                               ('CONSIGNA Nro. 0: PROYECTO BÁSICO', 20, True),
                               ('Lancha de prácticos de 21 m de eslora total', 16, False),
                               ('8 prácticos + 3 tripulantes · 21 kn · 300 MN · Bahía Blanca / Río de la Plata', 11, False),
                               ('', 10, False), ('INFORME TÉCNICO', 14, True)):
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rr = p.add_run(txt); rr.font.size = Pt(sz); rr.bold = b
            for _ in range(3): doc.add_paragraph()
            for txt in l.split('|')[1:]:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rr = p.add_run(txt); rr.font.size = Pt(10.5)
            doc.add_page_break(); i += 1; continue
        if l == 'PAGEBREAK':
            doc.add_page_break(); i += 1; continue
        if l == 'INDICE':
            for lv, t in heads:
                p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.8 * (lv - 1))
                p.paragraph_format.space_after = Pt(1)
                rr = p.add_run(t); rr.bold = (lv == 1)
            doc.add_paragraph()
            i += 1; continue
        m = re.match(r'^(#{1,3}) (.+)$', l)
        if m:
            lv = len(m.group(1)); txt = m.group(2)
            if lv == 1 and not first_h1 and not txt.startswith(('Referencias', 'Anexo')):
                pass
            first_h1 = False
            doc.add_heading(txt, level=lv)
            mm = re.match(r'^(\d+(?:\.\d+)*)[ .]', txt)
            seccion = mm.group(1) if mm else re.sub(r'\W+', '', txt)[:6]
            kpar = 0
            i += 1; continue
        if l.startswith('TABLA|'):
            cont['tabla'] += 1
            cap = doc.add_paragraph(); cap.paragraph_format.keep_with_next = True
            rr = cap.add_run(f"Tabla {cont['tabla']} – {l.split('|', 1)[1]}"); rr.bold = True; rr.font.size = Pt(9.5)
            i += 1
            blk = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                blk.append(lines[i]); i += 1
            rows = parse_table(blk)
            nc = max(len(r_) for r_ in rows)
            t = doc.add_table(rows=len(rows), cols=nc); t.style = 'Table Grid'
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            fs = 8 if nc <= 6 else 7
            t.autofit = False
            w = [max(3, min(40, max(len(r_[c]) if c < len(r_) else 0 for r_ in rows))) for c in range(nc)]
            tot = float(sum(w)); ancho_t = 16.6
            for c in range(nc):
                for rw in t.rows:
                    rw.cells[c].width = Cm(ancho_t * w[c] / tot)
            for ri, row in enumerate(rows):
                for ci in range(nc):
                    c = t.cell(ri, ci); c.text = ''
                    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
                    inline(p, row[ci] if ci < len(row) else '', size=fs)
                    if ri == 0:
                        for rr in p.runs: rr.bold = True
                        shade(c, 'D9E2F3')
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue
        if l.startswith('FIG|') or l.startswith('FIG2|'):
            parts = l.split('|')
            cont['fig'] += 1
            if parts[0] == 'FIG':
                rutas, ancho, tit = [parts[1]], float(parts[2]), parts[3]
            else:
                rutas, ancho, tit = [parts[1], parts[2]], 7.9, parts[3]
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            for ru in rutas:
                loc = fig_local(ru)
                if loc:
                    p.add_run().add_picture(loc, width=Cm(ancho))
                    if len(rutas) > 1: p.add_run('  ')
                else:
                    p.add_run(f'[figura no disponible: {ru}]').italic = True
            cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rr = cap.add_run(f"Figura {cont['fig']} – {tit}"); rr.font.size = Pt(9); rr.italic = True
            i += 1; continue
        if l.startswith('PLANOS|'):
            _, pat, tit = l.split('|', 2)
            hallados = sorted(glob.glob(os.path.join(RAIZ, 'entregables', 'C0', 'planos', pat)))
            if hallados:
                for h in hallados:
                    cont['fig'] += 1
                    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.add_run().add_picture(fig_local(h), width=Cm(16.5))
                    cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    rr = cap.add_run(f"Figura {cont['fig']} – {tit}: {os.path.basename(h)}"); rr.font.size = Pt(9); rr.italic = True
            else:
                p = doc.add_paragraph(); inline(p, f"*{tit}: archivos .dxf/.pdf/.png en `entregables/C0/planos/` (no incorporados a esta edición del informe).*", size=9)
            i += 1; continue
        if l.startswith('EQ|'):
            _, n, ex = l.split('|', 2)
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            inline(p, ex)
            rr = p.add_run(f'        ({n})'); rr.bold = True
            i += 1; continue
        if l.startswith('NOTA|'):
            p = doc.add_paragraph(); inline(p, l[5:], size=9, italic=True)
            i += 1; continue
        if l.startswith('- '):
            p = doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after = Pt(2)
            inline(p, l[2:])
            i += 1; continue
        # parrafo normal (puede continuar en lineas siguientes hasta linea en blanco)
        txt = l
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|-\s|TABLA\||FIG|EQ\||NOTA\||PLANOS\||PAGEBREAK|INDICE|\|)', lines[i]):
            txt += ' ' + lines[i].strip(); i += 1
        kpar += 1
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if seccion != '0' and re.match(r'^\d', seccion):
            r0 = p.add_run(f'[{seccion}-{kpar}] '); r0.bold = True; r0.font.size = Pt(8.5)
            r0.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
        inline(p, txt)
    doc.save(OUT)
    print('OK', OUT, 'tablas', cont['tabla'], 'figuras', cont['fig'])


if __name__ == '__main__':
    main()
