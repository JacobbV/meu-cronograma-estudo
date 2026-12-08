#!/usr/bin/env python3
"""Lista as questões que ainda não têm o selo "Revisada" (mapa em q-rev.js), por matéria.
Uso: python3 tools/pendentes.py [--ids]   (--ids imprime um id por linha, para montar a fila de revisão)"""
import json, re, subprocess, sys, os
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js = r"""
global.window={};const fs=require('fs'),path=require('path');const R=process.argv[1];
const L=f=>(new Function('window',fs.readFileSync(path.join(R,f),'utf8')))(window);
L('questoes.js');fs.readdirSync(R).filter(f=>/^q-.*\.js$/.test(f)&&!/comentarios/.test(f)).forEach(L);
const rev=window.BANCO.rev||{};
console.log(JSON.stringify(window.BANCO.qs.map(q=>({id:q.id,m:q.m,a:q.a,rev:q.rev||rev[q.id]||''}))));
"""
qs = json.loads(subprocess.check_output(['node', '-e', js, raiz]))
pend = [q for q in qs if not q['rev']]
if '--ids' in sys.argv:
    print('\n'.join(q['id'] for q in pend)); sys.exit()
por = {}
for q in pend: por.setdefault(q['m'], []).append(q['id'])
print(f"{len(qs)-len(pend)} de {len(qs)} questões revisadas; {len(pend)} aguardando conferência por uma pessoa.\n")
for m, ids in sorted(por.items(), key=lambda x: -len(x[1])): print(f"{len(ids):4d}  {m}")
