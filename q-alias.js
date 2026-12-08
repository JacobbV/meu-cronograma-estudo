/* Ponte entre os assuntos do edital da PCPE e os "assuntos" das questões que já existem.
   Chave: título do tópico do edital (em minúsculas, sem acento). Valor: lista de assuntos de questões.
   Assim as questões antigas (escritas com o nome IBGE/Cesgranrio) passam a contar no edital da PCPE sem reescrever nada. */
const _AL = {
 'compreensão e interpretação de textos de gêneros variados': ['Compreensão de texto'],
 'domínio da ortografia oficial': ['Ortografia oficial e acentuação gráfica','Questões de ortografia e acentuação'],
 'domínio dos mecanismos de coesão textual': ['Emprego dos pronomes pessoais','Base: orações adjetivas e pronome relativo','Pontuação: demais sinais; estrutura e sequência lógica de frases e parágrafos'],
 'domínio da estrutura morfossintática do período': ['Concordância nominal e verbal','Regência nominal e verbal','Crase','Pontuação: uso da vírgula','Colocação pronominal','Vozes dos verbos','Vozes dos verbos (ativa, passiva e reflexiva)','Classes de palavras','Classes de palavras I','Classes de palavras II','Verbos: conceitos gerais e conjugação dos regulares','Verbos irregulares, tempos e modos','Base: sujeito e predicação verbal','Base: orações adverbiais, coordenadas e reduzidas','Base: termos ligados ao nome e orações substantivas'],
 'reescrita de frases e parágrafos do texto': ['Reescrita de frases']
};
/* chaves sem acento e em minúsculas, igual à função nrm do app */
window.BANCO = window.BANCO || {}; window.BANCO.alias = {};
for(const k in _AL) window.BANCO.alias[k.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim()] = _AL[k];
