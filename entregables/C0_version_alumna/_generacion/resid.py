import re,sys
t=open('/home/claude/Final_Project/entregables/C0_version_alumna/informe/informe_C0_alumna.md',encoding='utf-8').read().split('\n')
pat=re.compile(sys.argv[1] if len(sys.argv)>1 else r'Agente|\bA[1-7]\b|A[34]-|\bF[0-9]{2}\b|\bAna\b|[Aa]lumna|equipo/|calculos/|fuentes/|contexto/|\bIA\b|[Dd]ebate|[Rr]onda|C0-CL|\bCI[0-9]{2}|Claude|\bR-[0-9]{2}|\bN-0[0-9]|ficha F|decisiones|auditor')
for i,l in enumerate(t):
    if l.startswith(('FIG|','FIG2|')): l='|'.join(l.split('|')[-1:])
    for m in pat.finditer(l): print(i+1, '…'+l[max(0,m.start()-80):m.end()+70].replace('\n',' '))
