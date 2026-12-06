"""Saneado de texto para la version impersonal del informe C0 y de sus planos.
Elimina codigos internos de decision (A3-xx, A4-xx), identificadores de fichas (Fxx) y alusiones a
roles internos; el contenido tecnico (cifras, normas, bibliografia) se conserva."""
import re

N = r'(?:N?\d+(?:\.\d[a-z]?)?[a-z]?)'
SEP = r'(?:\s*(?:\.\.\.|…|–|/|,|;|\s+y\s+|\s+a\s+)\s*)'
CODE = r'A[347]-' + N + r'(?:' + SEP + r'(?:A[347]-)?' + N + r')*'
CODE_RE = re.compile(CODE)

# frases completas (sustituciones literales previas), las especificas de cada documento se agregan aparte
def limpia_codigos(s):
    # (codigos) completos entre parentesis o corchetes
    s = re.sub(r'\s*[\(\[]\s*(?:C0-CL\d+(?:/CL\d+)?[,; ]*)?(?:' + CODE + r')(?:[;,]\s*(?:' + CODE + r'|C0-CL\d+(?:/CL\d+)?))*\s*[\)\]]', '', s)
    # listas dentro de parentesis mezcladas con texto: quitar pieza + separador
    s = re.sub(r'\s*[;,]\s*' + CODE, '', s)
    s = re.sub(CODE + r'\s*[;,]\s*', '', s)
    s = CODE_RE.sub('', s)
    s = re.sub(r'\(\s*\)', '', s)
    s = re.sub(r'\(\s*[;,]\s*', '(', s)
    s = re.sub(r'\s*[;,]\s*\)', ')', s)
    s = re.sub(r'\s+([,;.:)])', r'\1', s)
    s = re.sub(r'  +', ' ', s)
    return s


def aplica(s, reglas):
    for a, b in reglas:
        if isinstance(a, re.Pattern):
            s = a.sub(b, s)
        else:
            s = s.replace(a, b)
    return s
