// Valida o banco de questões e mostra a cobertura. Uso: node tools/testes/banco.js
const fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..','..');
global.window={};
const load=f=>{const p=path.join(R,f);if(fs.existsSync(p))(new Function('window',fs.readFileSync(p,'utf8')))(window)};
const arqs=fs.readdirSync(R).filter(f=>/^q-.*\.js$/.test(f)&&!/comentarios/.test(f));
load('questoes.js'); arqs.forEach(load);
const w={};(new Function('window',fs.readFileSync(path.join(R,'vitrine.js'),'utf8')))(w);
const nrm=s=>String(s).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const canon=x=>nrm(x).replace(/^nocoes (de|do|da|dos|das) /,'').replace(/^lingua portuguesa$/,'portugues').replace(/^matematica e raciocinio logico$/,'matematica');
const ali=(window.BANCO.alias)||{};
let bad=0;const ids=new Set();
const erro=(m)=>{console.log('ERRO',m);bad++};
for(const q of window.BANCO.qs){
  if(ids.has(q.id))erro('id duplicado '+q.id);ids.add(q.id);
  if(!q.e||!q.c||!q.f)erro(`${q.id}: falta enunciado/comentário/fonte`);
  if(q.o){
    if(q.o.length!==5||(q.ca&&q.ca.length!==5))erro(q.id+': múltipla escolha precisa de 5 alternativas (e 5 comentários, se houver)');
    if(!(q.g>=0&&q.g<5))erro(q.id+': gabarito fora de 0-4');
    if(new Set(q.o).size!==q.o.length)erro(q.id+': alternativas repetidas');
    if(q.o.some(x=>/^(todas|nenhuma)\s+(d?as\s+)?(alternativas|anteriores|acima)|(alternativas|itens)\s+(anteriores|acima)|^outra[s]?\s/i.test(x)))erro(q.id+': alternativa não autônoma');
  }
}
// cobertura PCPE Agente
const t=w.VITRINE.find(x=>x.id==='pcpe-agente-2026');
let tem=0,tot=0;
for(const m of t.materias){let ok=0;
  for(const tp of m.topicos){tot++;
    const n=window.BANCO.qs.filter(q=>canon(m.nome)===canon(q.m)&&(nrm(tp[0]).startsWith(nrm(q.a))||(ali[String(tp[0]).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim()]||[]).some(a=>nrm(a)===nrm(q.a)))).length;
    if(n){ok++;tem++}}
  console.log(`${ok}/${m.topicos.length} assuntos com questão | ${m.nome}`);}
console.log(`\nquestões: ${window.BANCO.qs.length} | cobertura PCPE Agente: ${tem}/${tot} | com erro: ${bad}`);
process.exit(bad?1:0);
