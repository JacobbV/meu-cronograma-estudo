#!/bin/sh
# Confere a sintaxe do script principal do index.html e dos demais .js
set -e
cd "$(dirname "$0")/../.."
python3 - <<'P'
import re
s=open('index.html',encoding='utf8').read()
b=max(re.findall(r'<script>([\s\S]*?)</script>',s),key=len)
open('/tmp/main.js','w',encoding='utf8').write(b)
P
node --check /tmp/main.js && echo "index.html: sintaxe ok"
for f in sw.js vitrine.js questoes.js q-*.js; do node --check "$f"; done && echo "demais .js: sintaxe ok"
