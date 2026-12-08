# Histórico de versões

## v4.20.1 · 08/12/2026
- **Caderno de erros em cadernos**: primeiro aparece um card por disciplina (com o número de erros para rever, assuntos e data do último erro). Ao abrir um caderno, dá para filtrar por assunto e por "ainda erro / já acertei depois", anotar o motivo de cada erro e treinar só os erros daquele caderno. Funciona igual com 5 ou 500 erros.
- **Previsão de nota**: corrigido o texto sobreposto no card (uma classe de CSS antiga estava atrapalhando o layout).

## v4.20.0 · 08/12/2026
- **Regra de prova lida do edital oficial (Cebraspe, Edital 1/2026 da PCPE)**: para Agente de Polícia a objetiva é de **múltipla escolha A a E, 60 questões** (20 de Noções de Direito + 40 de Conhecimentos Específicos), **sem desconto por erro** (subitem 8.11.2), e reprova quem faz menos de 30 pontos (8.11.4). O app assumia certo/errado com penalidade; agora o formato padrão da PCPE é A a E e o simulado deixa de descontar erros nesse concurso. Confira os subitens no edital.
- **Previsão de nota** em Questões › Desempenho: estimativa com faixa provável, comparada ao mínimo da prova, com a conta explicada. Na PCPE os pesos por disciplina são seus (o edital não define); no IBGE, a proporção de itens do edital.
- **Onde investir o tempo**: ranking de disciplinas por peso × o que falta acertar, com botão Treinar.
- **Reforçar meus pontos fracos**: monta a sessão com os assuntos de menor acerto (abaixo de 70%, com pelo menos 2 respostas).
- **Mapa de calor tocável**: tocar num quadradinho abre o treino daquele assunto.
- **Caderno de erros**: lista o que você errou, com a explicação e um campo para anotar o motivo (sincroniza com a conta).
- **Selo "Conferida por você"**: botão para marcar que você conferiu a questão na fonte. O selo "Revisada" continua só para revisão feita por outra pessoa (hoje, 0).
- **Backup em arquivo**: baixar tudo em um arquivo .json, restaurar de arquivo e baixar o histórico de questões em CSV.
- **16 questões da Lei nº 6.425/1972** (deveres, penas, competência, suspensão preventiva, processo disciplinar), escritas a partir do texto original de 1972; a lei foi alterada depois, então confira a redação vigente.
- **14 questões novas para o IBGE** (Português e Matemática, nos assuntos que tinham uma só). Total: 612.

## v4.19.0 · 08/12/2026
- **Inscrições (Novidades) abrem em PE e PB** por padrão, com a opção "Todos" e um filtro de banca (aparece quando o robô identifica a banca no título; hoje poucos itens trazem isso).
- **Barra de baixo** do celular com rótulos um pouco maiores e sem encostar uns nos outros.
- **Recado pessoal fora do código público**: o texto agora vem do Firestore (`recados/<e-mail>`), que só a própria conta lê. Sem recado cadastrado, aparece a mensagem padrão. Regra nova em `firestore.rules`.
- **Mapa de calor** em Questões › Desempenho: um quadradinho por assunto, do vermelho (poucos acertos) ao verde (muitos), cinza quando ainda não há respostas.
- **20 questões novas** (582 no total): Constituição (art. 144, art. 5º, art. 37), Administrativo (atos, responsabilidade civil, abuso de poder), Penal (furto, roubo, lesão corporal, abuso de autoridade, hediondos, tortura), Processo Penal (inquérito, flagrante, prisão temporária, cautelares) e Raciocínio Lógico.

## v4.18.0 · 08/12/2026
- **Aviso de nova versão**: quando sai uma versão nova, aparece no topo "Nova versão disponível" com o botão **Atualizar**. Chega de ficar preso na versão antiga por causa do cache.
- **Edital da PCPE totalmente coberto**: agora os 97 assuntos têm questão (antes eram 72). Foram 29 questões novas em Legislação Estadual (Constituição de PE, Leis 6.425/1972 e 6.123/1968, LC 137/2008 e 317/2015), Informática, Estatística, Português (gêneros textuais e correspondência oficial), Constitucional, Administrativo, Penal (Lei Henry Borel) e Raciocínio Lógico. A legislação estadual foi conferida no texto oficial; o que não deu para conferir ficou de fora.
- **Assuntos de Português da PCPE** passam a contar as questões de Português que já existiam (mapa em `q-alias.js`), sem reescrever nada.
- **Selo "Revisada"** em cada questão, com o contador "N de M questões revisadas por uma pessoa" em Questões. Hoje nenhuma foi revisada por pessoa, então todas aparecem como "Aguardando revisão". `python3 tools/pendentes.py` lista o que falta.
- **Créditos**: Sobre e créditos agora cita PCI Concursos, Blog do Gran e Estratégia Concursos como origem do Radar, com links.
- **Testes automáticos**: cada PR roda sintaxe, validação do banco de questões e testes no navegador (GitHub Actions, pasta `tools/testes`).

## v4.17.1 · 08/12/2026
- **Abinhas dentro das Novidades**: o cartão agora tem quatro abas, **Resumo** (contadores, fecha em breve e as próximas datas de todos os seus concursos), **Inscrições** (o antigo Radar de concursos, com filtro por estado), **Notícias** e **Dicas**. Dá para recolher o cartão. O Radar e as Notícias que ficavam no fim da página foram para dentro dele, e a página ficou bem mais curta.

## v4.17.0 · 08/12/2026
- **Novidades foi para a Vitrine**: saiu da barra de baixo (que voltou a ter 6 abas no PCPE e 7 no IBGE) e agora é um cartão logo acima da Vitrine, na tela "Meus concursos". Mostra contadores, "Fecha em breve", as próximas datas de todos os seus concursos, novas inscrições e uma dica de estudo. O botão "Ver mais novidades e notícias" abre a lista completa. O selo "novo" some quando você abre.
- **Vitrine repaginada**: cada cartão agora mostra vagas, data da prova e fim da inscrição em três caixinhas, com os dias que faltam (em vermelho quando a inscrição fecha em até 7 dias).

## v4.16.2 · 08/12/2026
- **Corrigido** na aba Novidades: ao abrir pela primeira vez ela ficava em "Carregando as novidades…" com os contadores em 0, mesmo depois de o radar carregar. Agora ela se atualiza sozinha quando os dados chegam.

## v4.16.1 · 08/12/2026
- **Comentário corrigido** da questão cppm-03 (inquérito policial): a explicação falava da ação pública incondicionada, mas a questão era sobre a condicionada. Agora cita o art. 5º, §4º do CPP e mostra a diferença para a incondicionada e a privada. Obrigado pelo aviso (#28).

## v4.16.0 · 08/12/2026
- **Nova aba "Novidades"**: resumo da semana dentro do app, sem e-mail. Traz a saudação com o seu nome, contadores (inscrições abertas e novas na semana), "Fecha em breve", novas inscrições do radar (com PE e PB primeiro e botão para montar o cronograma), notícias, as próximas datas do concurso e uma dica de estudo que muda toda semana (com botão "Outra dica"). Tem filtro por estado.
- Um ponto vermelho aparece na aba uma vez por semana, até você abrir. Nada de pop-up.
- Com 7 ou mais abas, os nomes da barra inferior diminuíram um pouco para caber no celular.

## v4.15.1 · 21/11/2026
- **Corrigido** o bloco "Alternativa por alternativa": o texto das alternativas erradas aparecia sobreposto (conflito de classe CSS). Agora cada alternativa ocupa sua linha, sem cobrir nada.
- **Fontes proporcionais**: o enunciado fica um pouco maior que as alternativas e, ao usar A− / A+, os dois crescem e diminuem juntos, no mesmo passo.

## v4.15.0 · 21/11/2026
- **Comentários mais completos** nas 32 questões de múltipla escolha que tinham explicação curta (Constituição, Código Penal, leis especiais, CPP e Contabilidade): agora trazem o artigo, o motivo do gabarito e a pegadinha mais comum. As outras 145 de múltipla escolha já tinham resolução detalhada.
- No modo certo/errado, o bloco "Em contexto" também mostra esse comentário completo.

## v4.14.0 · 21/11/2026
- **IBGE: mais 64 questões** (33 de Português e 31 de Matemática), agora cobrindo quase todos os assuntos do edital: classes de palavras, termos ligados ao nome, orações substantivas e adjetivas, pontuação, verbos irregulares, vozes, reescrita, compreensão de texto, sinônimos e homônimos, ortografia; e conjuntos e fatoração, MDC e MMC, equações e sistemas, proporção, regra de três, porcentagem, geometria, áreas, volumes, medidas, tabelas e mapas.
- O IBGE passa a ter **176 questões** no banco (66 de Conhecimentos Técnicos, 58 de Português, 52 de Matemática).

## v4.13.0 · 21/11/2026
- **Banco único para todos os concursos**: as questões não ficam mais presas à PCPE. Cada concurso mostra as questões das matérias que ele cobra (o app casa pelo nome: "Noções de Direito Penal" e "Direito Penal" são a mesma matéria; "Língua Portuguesa" e "Português" também). Uma questão escrita uma vez vale para todos.
- **Filtro por lei ou norma** em Praticar: Código Penal, CPP, Constituição, Maria da Penha, Desarmamento, Drogas, Abuso de Autoridade, Tortura, Hediondos, ECA e outras, cada uma com a contagem de questões.
- **Aba Questões no IBGE**: 112 questões novas. 66 de Conhecimentos Técnicos feitas a partir da apostila do 12º Censo Agro (estrutura censitária, instrumentos, mapas e escala, divisão político-administrativa, setores, PCTs, endereço, coordenadas, estabelecimento agropecuário e situações especiais), 25 de Português e 21 de Matemática, em múltipla escolha (A a E), como a Cesgranrio cobra.
- Créditos: a apostila do IBGE/ENCE/CTA entra na lista de fontes do app.

## v4.12.1 · 21/11/2026
- **Questões certo/errado com contexto**: cada item agora começa pelo enunciado da questão original (ex.: "Sobre a instituição do júri, a Constituição assegura: …"), em vez de mostrar só a alternativa solta.

## v4.12.0 · 21/11/2026
- **Nova aba Desempenho**: todas as estatísticas ficam num lugar só, com filtros por período (hoje, 7 dias, 30 dias, tudo ou um dia específico), disciplina, assunto, formato (certo/errado ou múltipla escolha) e resultado (acertei/errei). Mostra rosca de acertos, número de questões, gráfico por dia e desempenho por disciplina, assunto e formato, em cores (verde, amarelo e vermelho). Botão para treinar só as que você errou.
- **Aba Praticar repaginada**: cabeçalho com o resumo do dia, montagem da sessão (formato, disciplina, assunto, quantidade) e atalhos "Refazer erradas" e "Só novas".
- **Explicação em blocos**: faixa de acertou/errou com o gabarito, "Por quê", "Em contexto", alternativa por alternativa e base legal.
- **Comentários mais completos** nas 180 questões certo/errado antigas (regra, por que o gabarito é esse e a pegadinha mais comum).
- Histórico de respostas por dia guardado para alimentar as estatísticas.

## v4.11.0 · 21/11/2026
- **Modo foco nas questões**: ao clicar em "Resolver", abre uma tela cheia só com a questão (sem abas nem cabeçalho), uma por vez, com barra de progresso e botão para sair.
- **Questões por sessão** (5, 10, 20 ou 50) em vez de uma página longa. Ao fim da sessão aparece o resultado, com "Mais N questões".
- **Tamanho da letra** ajustável (A− / A+) em 6 níveis; a escolha fica salva na sua conta.
- **Ao responder**, as alternativas ficam marcadas (a certa em verde, a sua em vermelho se errou) e abaixo aparece a explicação: gabarito, por que é assim, comentário de cada alternativa e, em letra pequena, a base (lei e artigo).
- **Correção importante**: nas questões de múltipla escolha a alternativa certa estava sempre na letra A. Agora as alternativas são embaralhadas de forma fixa (cada questão mantém a mesma ordem sempre).
- **Novas matérias no banco**: Raciocínio Lógico (30 questões: lógica proposicional, quantificadores, conjuntos, porcentagem, regra de três, PA e PG, contagem, probabilidade, equações, sistemas e argumentos) e Contabilidade Geral (27 questões: CPC 00 R2, patrimônio, fatos contábeis, partidas dobradas, regime de competência, balancete, balanço e DRE, com a Lei 6.404/1976). Os cálculos foram conferidos por programa.
- Total: **357 questões**, que viram **1.065 itens** certo/errado na Cebraspe. Nas questões de conta, o enunciado é repetido junto de cada alternativa para o item fazer sentido sozinho.

## v4.10.0 · 21/11/2026
- **Banco de questões ampliado e em dois formatos**: além das 180 questões certo/errado, entram 120 questões de **múltipla escolha** (A a E) escritas a partir da lei: Constituição Federal (32), Código Penal (27), leis penais especiais (29: hediondos, preconceito, abuso de autoridade, tortura, ECA, organizações criminosas, trânsito, Maria da Penha, drogas, desarmamento e crimes ambientais) e Código de Processo Penal e leis processuais (32: inquérito, provas, prisões, fiança, cautelares, prisão temporária, juizados e investigação criminal).
- **Cada alternativa vira um item certo/errado**: o mesmo conjunto rende 780 itens na Cebraspe (cada alternativa é uma afirmação completa, com comentário próprio de por que está certa ou errada). Em bancas de A a E, aparece como múltipla escolha. O formato segue a banca do concurso e pode ser trocado no seletor "Formato das questões".
- **Comentário em toda questão**, com explicação do artigo e dos pontos em que costuma haver pegadinha, e **botões de curtir / não curtir** o comentário (👍 👎). O "não gostei" abre o link para dizer o que faltou. As curtidas ficam na sua conta; não há contagem geral.
- O simulado do banco passa a sortear também as de múltipla escolha, sem repetir alternativas da mesma questão.
- Bloco "Leis usadas e quando foram conferidas" na aba Questões. Dispositivos suspensos por decisão judicial (como o juiz das garantias) ficaram de fora de propósito.
- Ainda **sem conferência de outra pessoa**: o app marca "não conferida" e o botão "Reportar erro" continua valendo (precisa de Issues ligadas no repositório).

## v4.9.0 · 21/11/2026
- **Banco de questões da PCPE** (`questoes.js`): 180 questões no estilo certo/errado da Cebraspe sobre Direito Penal, Processo Penal, Constitucional e Administrativo. Foram escritas para o app a partir do texto da lei, sem copiar prova nem cursinho. Cada uma traz gabarito, comentário e a fonte (artigo, lei ou súmula). Ainda não passaram por conferência de outra pessoa e o app avisa isso; há link para reportar erro.
- Nova aba **Questões** (só aparece nos concursos que têm banco): filtro por matéria, assunto e "ainda não respondidas" / "as que errei", correção na hora e acerto por matéria.
- No **Hoje**, o passo de questões ganhou o atalho "Resolver N questões do banco" daquele assunto.
- **Simulado do banco**: na aba Simulados, "Gerar do banco de questões" sorteia as questões (dá preferência às que você ainda não fez), mostra o cronômetro e a grade de questões, e ao terminar corrige tudo, calcula a nota (na Cebraspe, cada errada anula uma certa), entra no gráfico e no nível e deixa a correção comentada no histórico.
- Responder questões conta para a sequência de dias; as respostas do banco entram no placar de acertos por matéria.

## v4.8.1 · 21/11/2026
- Simulado livre: nome opcional (aparece no histórico), quantidade de questões à escolha. Quando o edital informa as questões da disciplina, o número já vem preenchido, com aviso se você passar dele.
- O histórico mostra nome, tipo (completo ou disciplina), data, acertos e total de questões.

## v4.8.0 · 21/11/2026
- Nova aba **Simulados**: simulado completo ou por disciplina, com cronômetro que continua contando com o app fechado. No fim, anota os acertos por matéria (na Cebraspe, também as erradas, que anulam certas).
- **Nível e gráfico de evolução**: XP por simulado e por revisão, nível com barra de progresso, meta de acerto editável, linha do tempo até a prova com tendência (a partir de 3 completos), média por disciplina e histórico.
- **Resultado da prova de verdade**: depois da data, o app pede o resultado, compara com a média dos simulados e sugere o próximo concurso.
- **Revisão espaçada**: ao concluir um assunto, o app pergunta se quer revisar (amanhã, 3, 7, 15 ou 30 dias, com repetição cada vez mais espaçada). A pilha aparece no Hoje com "Revisei", "Adiar" e "Tirar". Também dá para adicionar à mão.
- **Lembrete diário** (aba Prova): horário à escolha, avisos do navegador (com o app aberto ou em segundo plano) e arquivo de calendário com os próximos 30 dias, que avisa mesmo com o app fechado.
- Simulados e revisões contam para a sequência de dias.
- Nova pilha de ideias em `docs/IDEIAS.md`.

## v4.7.0 · 20/11/2026
- Fixar o concurso principal: o alfinete no card de Meus concursos deixa o concurso em primeiro e faz o app abrir direto nele.

## v4.6.0 · 20/11/2026
- Versão para computador (tela larga e mouse): barra lateral com a marca e as abas, Hoje em duas colunas (assuntos do dia de um lado; curso, próximos dias, andamento e datas do outro), semana em 7 colunas como agenda, mês com o dia escolhido ao lado, Edital e Prova em duas colunas e vitrine, radar e meus concursos em grade.
- Celular e tablet continuam com o layout de antes, mesmo o iPad deitado.
- Botão "Abrir meu curso" no Hoje, usando o link do curso salvo na aba Prova.

## v4.5.1 · 20/11/2026
- Mais uma conta com o cronograma do IBGE pré-carregado.

## v4.5.0 · 20/11/2026
- Voltar deslizando da borda esquerda da tela no app instalado no iPhone, com uma setinha que acompanha o dedo.
- O voltar do navegador, o gesto do Safari e o botão voltar do Android agora voltam dentro do app (fecha a janela aberta, sai da página Sobre, do novo concurso ou do concurso), em vez de sair dele.

## v4.4.1 · 20/11/2026
- Marca QYUDEV. com fundo transparente e um brilho ciano nos créditos, sem a caixa branca (igual ao README).

## v4.4.0 · 20/11/2026
- Compartilhar o app de dentro dele: no menu do perfil, na página Sobre e no fim da tela de concursos (abre o compartilhar do celular, com WhatsApp e outros; sem isso, copia o link).
- Nova página "Sobre e créditos", aberta pelo menu do perfil, com os créditos que antes ficavam na aba Prova.

## v4.3.0 · 20/11/2026
- Nova marca na tela de entrada e nas boas-vindas: o check laranja com os quadrados das matérias, igual à imagem de compartilhamento, com uma animação curta ao abrir.
- Notícias do radar ganharam o botão "montar cronograma".

## v4.2.1 · 20/11/2026
- Radar mais limpo: manchetes do PCI sem prazo de inscrição viram notícias, saem menus e propaganda dos blogs e, quando uma fonte é lida, o radar troca tudo dela pelo que está no ar hoje.

## v4.2.0 · 20/11/2026
- Radar de concursos: um robô no GitHub Actions lê todo dia o PCI Concursos, o blog do Gran e o Estratégia e mostra na vitrine os concursos com inscrições abertas (nome, estado, vagas, salário, prazo e link) e as notícias. Filtro por estado e botão para montar o cronograma já com o nome e o link.
- Modelos da comunidade: quem monta um cronograma a partir do edital pode compartilhar na vitrine com o selo "Criado pela comunidade". Só o autor atualiza ou tira; o admin também pode tirar.
- Links da vitrine e da prova só abrem se forem http(s).

## v4.1.1 · 20/11/2026
- Modo "já estudei" no Edital: o que foi estudado antes de usar o app fica marcado sem entrar no dia de hoje, no calendário ou no foguinho.
- Botão para passar para "já estudado" os assuntos concluídos hoje de uma vez.

## v4.1.0 · 20/11/2026
- Vitrine de concursos montada a partir de 7 editais oficiais, com selo automático pela data (inscrições abertas, pós-edital e pré-edital).
- Pré-edital com meta de 3 meses, 6 meses ou 1 ano.
- O app completo (Hoje, Calendário, foguinho, avisos, Edital e Prova) em qualquer concurso, com reta final e feriados nacionais.
- Montar o cronograma a partir do PDF do edital ou do conteúdo colado, com tela de conferência e editor de conteúdo.
- Escolha da plataforma e do link do curso para o botão "Abrir aula".

## v4.0.0 · 19/11/2026
- Conta na nuvem com login pelo Google ou por e-mail e senha, sincronização entre aparelhos e funcionamento sem internet.
- Importação do progresso que já estava salvo no aparelho e opção de usar sem conta.
- Correção dos campos de data e horário que se sobrepunham.

## v3.6.2 · 19/11/2026
- Conteúdo não fica mais cortado atrás da barra de abas; barra de abas mais baixa no iPhone.

## v3.6.1 · 19/11/2026
- Recado de boas-vindas fixado no topo dos Avisos.

## v3.6.0 · 19/11/2026
- Cartão de boas-vindas na primeira abertura.

## v3.5.0 · 19/11/2026
- Assuntos do IBGE organizados pela ordem das videoaulas do curso, botão para abrir a aula e ritmo padrão com 1 assunto no domingo.

## v3.4.1 · 19/11/2026
- Matérias do Edital em blocos que abrem e fecham.

## v3.4.0 · 19/11/2026
- Nova tela de entrada "Bora estudar?", perfis em cartões, tela de PIN com foto e a marca QYUDEV. nos créditos.

## v3.3.0 · 19/11/2026
- Foguinho e perfil em janela flutuante, avisos em gaveta lateral e escolha da cor do app.

## v3.2.0 · 19/11/2026
- Novo visual com fundo neutro e laranja de destaque, etiquetas coloridas por matéria e Modo noturno no menu.

## v3.1.0 · 19/11/2026
- Foguinho, avisos e foto do perfil no cabeçalho; calendário da sequência; apostila em tela cheia.

## v3.0.0 · 19/11/2026
- Cronograma em fila com ritmo por dia da semana, etapas por assunto, botão Adiantar, apostila dentro do app, sequência de dias, placar de questões e tema claro e noite.

## v2.1.0 · 19/11/2026
- Card de compartilhamento, ícone na aba do navegador e foto de perfil.

## v2.0.0 · 19/11/2026
- Calendário mensal, gráfico de andamento do edital, pausas, datas do edital e regras do dia da prova.

## v1.0.0 · 19/11/2026
- Primeira versão: perfis, cronograma do IBGE 2027, abas Hoje, Semana, Conteúdo e Prova, PWA e cópia de segurança.
