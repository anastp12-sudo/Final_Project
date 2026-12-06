import re,sys
sys.path.insert(0,'.')
from sanea import *
src=open('/home/claude/Final_Project/entregables/C0/informe/informe_C0.md',encoding='utf-8').read().split('\n')
out=[limpia_codigos(l) for l in src]
pat=re.compile(r'Agente|\bA[1-7]\b|A[34]-|\bF[0-9]{2}|\bAna\b|equipo/|calculos/|fuentes/|\bIA\b|debate|[Rr]onda|C0-CL|\bCI[0-9]{2}|Claude|\bR-[0-9]{2}|\bN-0[0-9]')
n=0
for i,l in enumerate(out):
    if pat.search(l) and not (1355<=i+1<=1419 or 1572<=i+1<=1606):
        n+=1; 
        if len(sys.argv)>1: 
            for m in pat.finditer(l): print(i+1, l[max(0,m.start()-70):m.end()+60].replace('\n',' '))
print(n)
