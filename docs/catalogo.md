<!-- ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão. -->
# Catálogo vygolint — indicadores

Indicadores, definições, evidências, recomendações e fichas: Rodrigo Dobbin Fellows (vygolint).

Fonte das diretrizes: CARVALHO, Diego Marques. *Diretrizes para o desenvolvimento de jogos educacionais digitais embasados na teoria sociointeracionista de Lev Semionovich Vigotski*. Dissertação (Mestrado), UFABC, 2020. Quadro 3.

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

> Carvalho (2020, seção 4.4) suprimiu as categorias na apresentação final das diretrizes por considerar que rotular, classificar e ordenar requisitos pode gerar a falsa impressão de que a teoria de Vigotski também pode ser classificada assim. O vygolint usa as categorias apenas como instrumento de organização e de relatório, não como taxonomia da teoria.

Regras de cálculo, cobertura e leitura: `docs/regras.md`. A ficha de cada indicador traz a avaliação dele nas 12 propriedades do Quadro 1 de Jannuzzi (2005, p. 140).

## Vocabulário

Termos do método, com o mesmo texto de `docs/regras.md` (seção 1).

| Termo | Definição |
|---|---|
| Diretriz | Enunciado normativo de Carvalho (2020) sobre o que o jogo deve fazer. São 40. A diretriz não é mensurável; ela é operacionalizada por um indicador. |
| Indicador | Medida que operacionaliza uma diretriz. Tem uma propriedade observada, um numerador, um denominador e um valor. Um por diretriz, 40 no total. |
| Valor do indicador | Numerador ÷ denominador, de 0 a 1, sempre calculado. Apresentado em percentual. |
| Unidade | Elemento contado do jogo que serve de denominador: missão, cenário jogável, desafio, ponto de feedback, objetivo de aprendizagem e os demais de `catalog/definicoes.yaml`. |
| Componente | Item de uma lista fixa, definida no catálogo, que serve de denominador quando a diretriz trata de um recurso do jogo como um todo. |
| Índice | Síntese de vários indicadores em um número. No vygolint, o índice da categoria: média aritmética dos indicadores da categoria. São 12. Não há índice geral do jogo. |
| Cobertura | Quanto do denominador as fontes mostraram: itens observados ÷ itens existentes, de 0 a 1. Acompanha todo indicador e todo índice. |
| Perfil | O resultado do jogo: os 12 índices de categoria, cada um com a sua cobertura. |
| Aderência | O que a avaliação mede: quanto o jogo segue as diretrizes, expresso pelos indicadores e pelos índices. |
| Sinal | O que o avaliador procura em uma fonte para decidir se uma unidade atende ou se um componente está presente (`evidencia.<fonte>.sinais`). |
| Fonte | De onde vem a evidência: código, documentação (GDD ou documento equivalente) ou vídeo. |

## Glossário

Definições compartilhadas, referenciadas pelos indicadores em `definicoes.glossario`. O termo que serve de unidade traz o que conta e o que não conta.

- **missão** (âncora D28; gatilhos: missão, missões): uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
  - Conta:
    - cada fase de um jogo de plataforma, que termina quando o jogador alcança a saída
    - o capítulo de uma aventura que se encerra quando o jogador entrega o item pedido
    - o jogo inteiro, quando não há divisão em fases e existe um só objetivo final
  - Não conta:
    - a tela de menu ou de seleção de fases: não tem objetivo nem condição de conclusão
    - a cutscene entre duas fases: o jogador não tem objetivo a cumprir
    - o trecho de fase entre dois pontos de salvamento: não tem objetivo e condição de conclusão próprios, e faz parte da missão em que está
- **minijogo** (âncora D37; gatilhos: minijogo): uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
  - Conta:
    - o jogo da memória aberto dentro de uma fase, com regras próprias, que termina quando todos os pares são achados
    - o quiz acessado pelo menu, à parte das missões, que termina depois da última pergunta
  - Não conta:
    - a pergunta isolada que um personagem faz durante a missão: não tem regras nem condição de conclusão próprias, e é parte da missão
    - o tutorial que só mostra os controles, sem objetivo a cumprir
- **desafio** (âncora D19; gatilhos: desafio): cada missão ou minijogo
  - Conta:
    - o jogo com 4 fases e 2 minijogos tem 6 desafios
  - Não conta:
    - o obstáculo, o inimigo ou a pergunta dentro de uma fase: é parte de uma missão, e não um desafio contado à parte
    - a mesma fase jogada em outro grau de dificuldade (fácil, médio, difícil): é a mesma missão com outro parâmetro, e não outro desafio
- **cenário jogável** (âncora D29; gatilhos: cenário): cada espaço do jogo (mapa, sala ou fase) em que o jogador executa ações e em que há uma missão em curso; cenário em que nenhuma missão está em curso (hub, sandbox) não tem caminho obrigatório e não é cenário jogável
  - Conta:
    - a sala do laboratório em que o jogador cumpre a missão de montar o circuito
    - o mapa de uma fase, do ponto de partida até a saída
  - Não conta:
    - o hub em que o jogador só escolhe a próxima missão: nenhuma missão está em curso
    - o espaço mostrado em uma cutscene: o jogador não executa ações nele
    - a tela de inventário ou de menu: é interface, e não espaço do jogo
- **caminho obrigatório (caminho da missão)** (âncora D05; gatilhos: caminho obrigatório, caminho da missão): a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- **situação-problema** (âncora D01; gatilhos: situação-problema): uma situação com estado inicial, objetivo e mais de uma ação possível, cuja resolução exige uma decisão do jogador, e não apenas a repetição de uma mesma ação; escolher entre alternativas prontas, sem estado inicial a ser transformado pelas ações do jogador, não conta como situação-problema
- **GDD ou documento equivalente** (âncora D22 (texto novo); gatilhos: GDD, documento equivalente): o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- **objetivo de aprendizagem** (âncora D31; gatilhos: objetivo de aprendizagem, objetivos de aprendizagem): cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
  - Conta:
    - «identificar as fases da Lua», listado na seção de conteúdos do GDD
    - «somar frações de mesmo denominador», listado no guia do professor
  - Não conta:
    - «chegar ao fim da fase em 2 minutos»: é objetivo de jogo, e não conteúdo a ser aprendido
    - o conteúdo que aparece no jogo e não está na lista do GDD ou documento equivalente: só a lista define os objetivos avaliados
- **sessão de jogo** (âncora D36 (texto novo); gatilhos: sessão de jogo): o período contínuo entre o jogador iniciar o jogo, ou carregar um estado salvo, e encerrá-lo (fechar o jogo ou voltar ao menu inicial)
- **erro** (âncora D40; gatilhos: erro): uma ação do jogador que o jogo avalia como incorreta em relação ao objetivo da missão ou do desafio (resposta errada, objeto ou ordem errados, violação de regra) e à qual responde, e não são erro a inação do jogador nem o esgotamento do tempo sem ação incorreta
  - Conta:
    - o jogador escolhe a alternativa errada de uma pergunta, e o jogo exibe «Resposta incorreta»
    - o jogador encaixa a peça no lugar errado, e o jogo a devolve à bandeja
    - o jogador toca o obstáculo que a regra da fase proíbe, e o jogo tira uma vida
  - Não conta:
    - o tempo da fase acaba sem o jogador ter feito ação incorreta
    - o jogador fica parado, sem agir
    - o jogador segue um caminho mais longo, que o jogo aceita: o jogo não avalia a ação como incorreta
    - o jogador clica em um objeto sem função, e nada acontece: o jogo não avalia a ação nem responde a ela
- **resposta a erro** (âncora D40; gatilhos: resposta a erro, respostas a erro, resposta ao erro): tudo o que o jogo exibe ou toca em consequência de um erro, do momento em que o avalia até o jogador poder agir de novo; conta-se uma resposta por tipo de erro, isto é, por ramo ou condição que o jogo avalia como incorreta em cada missão, minijogo ou tipo de interação
  - Conta:
    - depois da alternativa errada, o jogo toca um som, treme a tela e exibe «Essa é a Lua cheia; procure a minguante»: o conjunto é uma resposta a erro
    - depois da peça fora do lugar, a peça volta à bandeja com uma animação: a animação é a resposta a erro
  - Não conta:
    - a mensagem exibida quando o tempo acaba sem ação incorreta: o esgotamento do tempo não é erro
    - a mensagem de acerto
    - a dica que o jogador abre no menu depois de já poder agir de novo: está fora da resposta
- **ponto de feedback** (âncora D18; gatilhos: ponto de feedback, pontos de feedback): cada tipo de interação, dentro de uma missão ou minijogo, em que o jogo exibe, em texto ou fala, mensagem em resposta a uma ação do jogador; a missão ou o minijogo com um só tipo de interação com mensagem conta como um ponto
  - Conta:
    - as perguntas feitas por personagens, quando o jogo responde a cada resposta com uma frase
    - o quebra-cabeça de encaixe, quando o jogo comenta cada peça colocada
    - a coleta de amostras, quando o jogo diz «Muito bem!» a cada amostra
    - na mesma missão, o jogo responde com texto quando o jogador é capturado por um inimigo e quando conclui o percurso: são dois pontos de feedback
  - Não conta:
    - a interação a que o jogo responde só com som, cor ou ícone, sem texto nem fala: não há mensagem
    - a instrução exibida na abertura da missão: não responde a uma ação do jogador
    - a missão inteira, quando nela há mais de um tipo de interação com mensagem: conta-se cada tipo, e não a missão
- **mensagem de feedback** (âncora D17 (texto novo); gatilhos: mensagem de feedback, mensagens de feedback): cada texto ou fala que o jogo exibe em um ponto de feedback em resposta a uma ação do jogador, tanto quando a ação é correta quanto quando é incorreta; duas exibições são a mesma mensagem quando têm o mesmo texto ou a mesma fala, ou quando só diferem em valor que o jogo insere em um mesmo modelo de frase (nome do jogador, pontuação, número da tentativa, item citado); a sequência de legendas ou falas de uma mesma cena, exibida sem ação do jogador entre elas, conta como uma mensagem, e textos de telas ou cenas diferentes são mensagens diferentes
  - Conta:
    - «Correto!», exibido quando o jogador acerta a pergunta
    - «Releia a placa da entrada», exibido quando o jogador erra a pergunta
    - «Tentativa 2 de 3» e «Tentativa 3 de 3»: uma só mensagem, porque só o número muda
    - as três legendas da cena exibida depois da captura, uma depois da outra e sem ação do jogador entre elas: uma só mensagem
    - a frase da tela de falha e, em seguida, as legendas da cena de consequência: duas mensagens, porque são duas telas
  - Não conta:
    - a buzina ou o X vermelho, sem texto nem fala
    - a instrução da missão, exibida antes de qualquer ação do jogador
    - a mesma frase exibida de novo em outra tentativa: não é outra mensagem
- **transição** (âncora D03 (texto novo); gatilhos: transição, transições): a passagem de uma missão ou minijogo para outra missão ou minijogo: o momento em que o jogo deixa um e inicia ou retoma o outro, com ou sem tela intermediária (menu, mapa ou cena não jogável); a mesma passagem (mesma origem e mesmo destino) conta uma vez, ainda que ocorra várias vezes, e não são transição o primeiro início depois de abrir o jogo nem o reinício da mesma missão ou minijogo depois de uma falha
  - Conta:
    - ao fim da fase 1, o jogador aperta «Continuar», e a fase 2 começa
    - ao fim da fase 1, o jogo carrega a fase 2 sozinho, depois de uma contagem regressiva
    - o jogador termina uma missão, volta ao mapa e escolhe outra: a passagem da primeira para a segunda é uma transição, com o mapa como tela intermediária
    - no meio da missão, o jogo abre um minijogo
  - Não conta:
    - o jogador aperta «Jogar» no menu inicial, e a primeira fase começa: não há missão ou minijogo anterior
    - o jogador perde e reinicia a mesma fase
    - o jogador passa de uma sala a outra dentro da mesma missão: a missão em curso não mudou
    - a cutscene no meio da missão, que volta à mesma missão
- **ponto de seleção** (âncora D03 (texto novo); gatilhos: ponto de seleção, pontos de seleção): cada tela, menu, mapa ou hub que mostra ao jogador missões ou minijogos (pelo nome, pelo ícone ou pelo lugar no mapa) e em que ele inicia um deles; a mesma tela conta uma vez, ainda que o jogador volte a ela, e o início de uma missão ou minijogo sem tela que os mostre não é ponto de seleção
  - Conta:
    - o mapa em que três fases aparecem desbloqueadas e o jogador entra em uma delas
    - o menu de minijogos acessado pela tela inicial
    - a tela de seleção de fases com uma só fase liberada por vez: é ponto de seleção, ainda que com uma opção
  - Não conta:
    - a passagem automática da fase 1 para a fase 2: o jogo não mostra missões nem minijogos
    - a tela «Fase concluída» com o botão «Continuar»: mostra o botão de seguir, e não as missões ou minijogos
    - o menu de opções (som, idioma, dificuldade)
    - a escolha entre dois caminhos dentro de uma fase: é escolha dentro da missão, e não entre missões
- **situação de troca** (âncora D08 (texto novo); gatilhos: situação de troca, situações de troca): cada diálogo, quadro de pergunta ou mecanismo de entrega e recebimento de itens em que um personagem não jogável ou mecanismo do jogo entrega informação ao jogador e em seguida recebe dele uma entrada (resposta, escolha ou item); a mesma situação, repetida, conta uma vez, e a fala ou o painel que só emite informação, sem receber entrada do jogador, não é situação de troca
  - Conta:
    - o personagem pergunta qual ferramenta usar, e o jogador escolhe uma entre três
    - a máquina mostra a receita, e o jogador entrega os ingredientes pedidos
    - o terminal exibe um enigma, e o jogador digita a resposta
  - Não conta:
    - o personagem conta a história da missão, e o jogador só aperta «Avançar»: avançar a fala não é resposta, escolha nem item
    - a placa que o jogador lê: só emite informação
    - o jogador pega um item do chão: nenhum personagem ou mecanismo entregou informação antes
- **ponto de entrada de linguagem** (âncora D09 (texto novo); gatilhos: ponto de entrada de linguagem, pontos de entrada de linguagem): cada campo, tela, diálogo ou ferramenta do jogo em que o jogador produz linguagem escrita que o jogo recebe, digitando texto ou compondo mensagem por seleção de palavras ou frases prontas que o jogo exibe ou envia como mensagem do jogador sem avaliá-las como certas ou erradas; o mesmo ponto conta uma vez, ainda que usado várias vezes, e a escolha de opção que o jogo avalia como certa ou errada não é ponto de entrada de linguagem
  - Conta:
    - o campo em que o jogador digita o nome do personagem
    - o chat entre jogadores
    - a pergunta de resposta aberta, em que o jogador digita a resposta
    - o caderno de anotações em que o jogador escreve
    - o diálogo em que o jogador escolhe uma entre três falas prontas, que o jogo exibe como fala dele sem avaliar: é ponto de entrada, com mensagem composta por seleção
  - Não conta:
    - a pergunta de múltipla escolha: o jogo avalia a opção como certa ou errada
    - a montagem de frase por palavras com correção: o jogo avalia a frase como certa ou errada
    - o botão ou o ícone que o jogador aperta, sem texto composto por ele
- **informação coletável** (âncora D11; gatilhos: informação coletável, informações coletáveis): cada item, dado, texto, imagem ou medida, relativo a ao menos um objetivo de aprendizagem listado no GDD ou documento equivalente, que o jogador pode obter por ação própria e que o jogo guarda (inventário, diário, caderno ou painel) para consulta ou uso posterior; é relativo a um objetivo quando o GDD ou documento equivalente, ou a marcação do item no código (campo, identificador ou etiqueta de objetivo), o associa a esse objetivo; cada informação distinta conta uma vez: informações de conteúdo diferente contam em separado, ainda que sejam do mesmo tipo, e as cópias de uma mesma informação contam como uma
  - Conta:
    - a ficha do animal que o jogador fotografa e que vai para o diário de campo, em jogo cujo GDD lista o objetivo «reconhecer espécies da fauna local»
    - a medida de temperatura que o jogador registra no painel e que o GDD associa ao objetivo «ler um termômetro»
    - as dez fichas de animais diferentes de um mesmo diário de campo: são dez informações coletáveis, uma por animal
  - Não conta:
    - a moeda ou o ponto de experiência: o jogo guarda, mas não é relativo a objetivo de aprendizagem
    - o texto da placa que o jogador lê e que o jogo não guarda
    - a pista que o jogo põe sozinho no diário, sem ação do jogador
    - o item guardado que nem o GDD ou documento equivalente nem o código associam a um objetivo de aprendizagem
    - o segundo exemplar da ficha de um animal já fotografado, ou o décimo peixe igual aos outros nove: é cópia de informação já contada, e não outra informação coletável
- **objeto interativo** (âncora D32; gatilhos: objeto interativo, objetos interativos): um objeto do jogo sobre o qual o jogador executa ao menos uma ação (examinar, pegar, tocar, usar, abrir, mover, combinar ou selecionar) e ao qual o jogo responde com mudança de estado ou com mensagem; o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele; objetos iguais (mesmo nome e mesma função) contam uma vez, e não são objeto interativo o objeto que o jogador apenas vê, sem ação possível, nem o elemento de interface (botão, menu, barra)
  - Conta:
    - a alavanca que o jogador puxa e que abre a porta
    - o livro que o jogador examina e que exibe um texto
    - a chave que o jogador pega e que vai para o inventário
    - o alimento que some e enche a barra quando o personagem do jogador o toca
    - o predador ou o obstáculo que, ao contato com o personagem do jogador, tira uma vida ou encerra a fase
  - Não conta:
    - a árvore do fundo, que o jogador só vê
    - o botão «Pausar» e a barra de vida: são interface
    - o personagem não jogável com quem o jogador conversa: é personagem, e não objeto
- **conteúdo fornecido** (âncora D38; gatilhos: conteúdo fornecido, conteúdos fornecidos): cada instrução de missão (o que o jogo diz ao jogador, em texto ou em áudio, sobre o que fazer na missão), cada diálogo com personagem não jogável (a sequência de falas de um ou mais personagens dirigidas ao jogador, iniciada por interação do jogador ou por evento da missão) e cada descrição de objeto interativo (o que o jogo diz, em texto ou em áudio, sobre o que o objeto é ou faz, quando o jogador interage com ele); a instrução conta uma por missão, mesmo quando o jogo não a fornece, e não são conteúdo fornecido o texto que é apenas o nome do objeto ou da missão nem o diálogo ou a descrição que o jogo não fornece em forma alguma
  - Conta:
    - a caixa de texto «Encontre as três amostras de gelo», exibida na abertura da missão: instrução de missão
    - a conversa em que o pesquisador explica ao jogador como usar o termômetro: diálogo com personagem não jogável
    - o texto «Barômetro: mede a pressão do ar», exibido quando o jogador examina o objeto: descrição de objeto interativo
    - a narração que diz o que fazer na missão, sem texto na tela: é conteúdo fornecido, só em áudio
  - Não conta:
    - o rótulo «Barômetro» sobre o objeto: é só o nome
    - o título da missão na tela de seleção
    - a mensagem «Correto!» depois de uma resposta: é mensagem de feedback, e não instrução, diálogo ou descrição
    - o objeto interativo sobre o qual o jogo não diz nada: não há descrição fornecida

## Resumo

| ID | Categoria | Indicador | Cálculo |
|---|---|---|---|
| D01 | Interação | Resolução de problemas | desafios que apresentam uma situação-problema ÷ desafios |
| D02 | Interação | Transposição de conceitos | objetivos de aprendizagem cobrados em missão ou cenário com estrutura de problema diferente da de introdução ÷ objetivos de aprendizagem listados |
| D03 | Interação | Autorregulação | média de 3 razões |
| D04 | Interação | Interação com objetos | cenários jogáveis com ao menos um objeto interativo cuja resposta se relaciona a um objetivo de aprendizagem ÷ cenários jogáveis |
| D05 | Interação | Exploração livre | cenários jogáveis com áreas ou objetos fora do caminho da missão que o jogador alcança sem bloqueio, interrupção ou reposicionamento ÷ cenários jogáveis |
| D06 | Interação | Comunicação síncrona | componentes presentes ÷ componentes decididos, em uma lista de 2 |
| D07 | Interação | Comunicação assíncrona | componentes presentes ÷ componentes decididos, em uma lista de 2 |
| D08 | Interação | Troca com mecanismos | situações de troca em que a entrada do jogador altera o que o jogo exibe a seguir ÷ situações de troca |
| D09 | Interação | Linguagem escrita | pontos de entrada de linguagem em que o jogador digita texto livre ÷ pontos de entrada de linguagem |
| D10 | Interação | Comportamento ativo | tempo ativo: o tempo total das partes avaliadas menos a soma dos comprimentos integrais dos trechos passivos ÷ tempo total das partes avaliadas |
| D11 | Interação | Coleta de informações | informações coletáveis que, depois de coletadas, têm uso posterior em missão ou desafio ÷ informações coletáveis |
| D12 | Interação | Construção | desafios em que o jogador gera, por combinação de dois ou mais elementos, um artefato novo que persiste ÷ desafios |
| D13 | Interação | Missões em grupo | missões em que dois ou mais jogadores podem atuar ÷ missões |
| D14 | Interação | Comentários para outros | componentes presentes ÷ componentes decididos, em uma lista de 2 |
| D15 | Interação | Ferramentas de comunicação | componentes presentes ÷ componentes decididos, em uma lista de 4 |
| D16 | Mediação | Pedir ajuda a jogadores | componentes presentes ÷ componentes decididos, em uma lista de 2 |
| D17 | Mediação | Feedback construtivo | média, por ponto de feedback, de (mensagens de feedback do ponto que orientam a próxima ação ÷ mensagens de feedback do ponto) |
| D18 | Mediação | Feedback individualizado | pontos de feedback que exibem feedback individualizado ÷ pontos de feedback |
| D19 | Mediação | Ferramentas mentais | componentes presentes ÷ componentes decididos, em uma lista de 5 |
| D20 | Mediação | Pistas | desafios com ao menos um mecanismo de ajuda que fornece pista ÷ desafios |
| D21 | Mediação | Simulações | desafios com ao menos uma simulação que não substitui a ação do jogador ÷ desafios |
| D22 | Mediação | Professor como mediador | média de 2 razões |
| D23 | Mediação | Reflexão crítica | objetivos de aprendizagem tratados por ao menos um dilema ÷ objetivos de aprendizagem |
| D24 | Autonomia | Escolha de recursos | desafios em que o jogador escolhe entre dois ou mais recursos alternativos válidos disponíveis ao mesmo tempo ÷ desafios |
| D25 | Autonomia | Escolha de conteúdo | objetivos de aprendizagem com ao menos um conteúdo opcional acessível por escolha do jogador ÷ objetivos de aprendizagem |
| D26 | Socialização | Competição | missões cujo resultado entra em uma competição com comparação visível ÷ missões |
| D27 | Socialização | Colaboração | missões com objetivo compartilhado e ações interdependentes ÷ missões |
| D28 | Lúdico | Curiosidade | missões cuja abertura tem ao menos um dispositivo com resolução exibida só depois de uma ação do objetivo da missão ÷ missões |
| D29 | Lúdico | Incentivo à exploração | cenários jogáveis com ao menos um incentivo de exploração ÷ cenários jogáveis |
| D30 | Realismo | Situação realística | componentes presentes ÷ componentes decididos, em uma lista de 3 |
| D31 | Realismo | Contexto real do conteúdo | objetivos de aprendizagem apresentados em ao menos uma situação real do jogo ÷ objetivos de aprendizagem listados |
| D32 | Realismo | Objetos do cotidiano | objetos interativos que são item do cotidiano do público-alvo ÷ objetos interativos |
| D33 | Personalização | Adaptação ao desempenho | desafios, sem contar o primeiro, com ao menos um parâmetro ajustado por métrica de desempenho ÷ desafios, sem contar o primeiro |
| D34 | Personalização | Adaptação às ações | desafios, sem contar o primeiro, com ao menos um parâmetro ajustado por ação anterior do jogador ÷ desafios, sem contar o primeiro |
| D35 | Personalização | Criação de desafios | componentes presentes ÷ componentes decididos, em uma lista de 2 |
| D36 | Organização | Organização de informações | informações coletáveis sobre as quais o jogador executa uma operação de organização, com o estado organizado guardado e consultado depois ÷ informações coletáveis |
| D37 | Resolução de problemas | Situação-problema explícita | desafios cuja abertura declara, em texto ou fala, o estado inicial e o objetivo antes de o jogador poder executar a primeira ação do objetivo ÷ desafios |
| D38 | Linguagem | Informação escrita | conteúdos fornecidos com forma escrita ÷ conteúdos fornecidos |
| D39 | Atenção | Percepção de detalhes | desafios que exigem ao menos um detalhe do cenário jogável não sinalizado explicitamente ÷ desafios |
| D40 | Aprendizado | Aprender com o erro | média, por resposta a erro, de (componentes presentes ÷ 3) × (1 se a condição é satisfeita, 0 se não) |

## Indicadores

### D01 — Resolução de problemas

- Diretriz: Os desafios do jogo devem ser direcionados a resolução de problemas (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada desafio apresenta uma situação-problema cuja resolução exige uma decisão do jogador, e não apenas a repetição de uma mesma ação

**Cálculo.** desafios que apresentam uma situação-problema ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *situação-problema*: uma situação com estado inicial, objetivo e mais de uma ação possível, cuja resolução exige uma decisão do jogador, e não apenas a repetição de uma mesma ação; escolher entre alternativas prontas, sem estado inicial a ser transformado pelas ações do jogador, não conta como situação-problema
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta

**Evidência.**

- Código: não é fonte deste indicador
- Documentação: Listar no GDD ou documento equivalente cada missão e cada minijogo. Para cada um, identificar o estado inicial, o objetivo, as ações possíveis e a decisão que a resolução exige, e marcar se apresenta uma situação-problema. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o desafio descreve estado inicial, objetivo e mais de uma ação possível
  - a resolução descrita exige uma decisão do jogador, e não se reduz a repetir uma mesma ação nem a escolher entre alternativas prontas, sem estado inicial a ser transformado pelas ações do jogador
  - o desafio citado só pelo nome, sem a descrição do que o jogador faz, conta como existente e não observado
- Vídeo: Registrar o início e o fim de cada missão ou minijogo que aparece no vídeo. Para cada um, anotar o estado inicial, o objetivo, as ações disponíveis ao jogador e a decisão que ele tomou para concluí-lo, e marcar se apresenta uma situação-problema. O vídeo mostra o total de desafios quando exibe uma tela que os lista (seleção de fases, mapa ou contador), ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o estado inicial é visível, há objetivo e há mais de uma ação disponível ao jogador
  - o jogador resolve por ações que transformam o estado inicial, e não apenas escolhendo entre alternativas prontas
  - concluir o desafio não depende de repetir a mesma ação até o fim
  - o desafio de que o vídeo mostra só um trecho, sem a conclusão, conta como não observado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada missão e minijogo, a situação-problema com estado inicial, objetivo e ações possíveis. Registrar também a decisão do jogador que a resolução exige
- Design: Converter cada missão ou minijogo que se resolve repetindo uma ação ou escolhendo entre alternativas prontas em situação-problema, nos termos das definições. Condicionar a conclusão a uma decisão do jogador entre as ações disponíveis
- Código: não se aplica

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D01 de Carvalho (2020), da categoria Interação. A resolução de problemas sustenta as demais diretrizes: sem problema a resolver, não há atividade do jogador a mediar. O valor diz à equipe de desenvolvimento quais desafios reformular e ao professor que parte do jogo exige decisão do aluno. |
| Validade de representação do conceito | Para Vigotski a aprendizagem nasce da atividade do sujeito sobre um problema, e o conhecimento é construído quando o jogador precisa operar com os conceitos, não quando os reproduz. Em um desafio de repetição mecânica o jogador executa a mesma ação sem escolher entre alternativas, de modo que a atividade não exige operar com o conteúdo. O indicador operacionaliza «direcionado a resolução de problemas» como o desafio que é situação-problema: tem estado inicial, objetivo, mais de uma ação possível e exige decisão. Ele mede a estrutura do desafio; não mede se o problema é difícil, se trata do conteúdo a ser aprendido (D31) nem se o jogador o resolve. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios (o que é missão e o que é só trecho de missão); em decidir se as ações disponíveis são mais de uma ação possível ou variações da mesma ação; e em separar a decisão que transforma o estado inicial da escolha entre alternativas prontas, nos desafios de pergunta e resposta. As definições de missão, minijogo e situação-problema tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: o jogo sem divisão em missões conta como uma única missão, de modo que sempre há ao menos um desafio. Alcança todas as missões e minijogos, e não o que o jogador faz fora deles (menus, hub). |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio convertido em situação-problema sobe o valor em 1 ÷ número de desafios. Em um jogo com 5 desafios, cada conversão vale 20 pontos percentuais; no jogo com uma só missão, o valor só pode ser 0% ou 100%. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que os desafios tenham mudado, quando o jogo é dividido em mais ou em menos missões: fundir em uma só duas fases que não são situação-problema sobe o valor. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula está neste arquivo, e as definições de missão, minijogo, desafio e situação-problema, em catalog/definicoes.yaml. Escolhas declaradas: todo desafio pesa igual, seja uma fase longa ou um minijogo curto; o desafio conta por inteiro ou não conta, sem meio-termo; a escolha entre alternativas prontas, sem estado inicial a transformar, não conta como situação-problema. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, tantos exigem que o jogador decida como resolver um problema». O relatório lista os desafios que contam e os que não contam, com a prova de cada um. |
| Factibilidade operacional para sua obtenção | O código não é fonte deste indicador: a estrutura do problema não se lê nele com segurança. Com o GDD, o custo é baixo quando o documento descreve cada missão e minijogo. Com o vídeo, o custo cresce com o número de desafios, e é preciso que a gravação mostre cada um do início à conclusão. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D02 — Transposição de conceitos

- Diretriz: Avaliar os conteúdos ensinados no jogo de forma a transcender o contexto que eles foram abordados, possibilitando a transposição dos conceitos para resolução de outras situações-problema (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada objetivo de aprendizagem é cobrado ao menos uma vez em uma missão ou cenário com estrutura de problema diferente daquela em que foi introduzido

**Cálculo.** objetivos de aprendizagem cobrados em missão ou cenário com estrutura de problema diferente da de introdução ÷ objetivos de aprendizagem listados

- denominador zero: O GDD ou documento equivalente não lista objetivos de aprendizagem: não há objetivo a contar

**Cobertura.** objetivos de aprendizagem observados ÷ objetivos de aprendizagem listados; o objetivo está observado quando alguma fonte mostra onde ele é introduzido e onde é cobrado, ou mostra que ele não é cobrado fora da introdução

**Definições.**

- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *cobrado*: a missão ou cenário só se resolve aplicando o conceito, o fato ou o procedimento do objetivo
- *estrutura de problema diferente*: a missão ou cenário de cobrança tem objetivo, ou conjunto de objetos ou dados que o jogador manipula, diferente do da introdução; mudar apenas o mapa ou a aparência do cenário não conta
- *cenário* (sentido corrente): lugar ou situação do jogo em que o objetivo é introduzido ou cobrado («missão ou cenário», «aparência do cenário»), e não o cenário jogável

**Evidência.**

- Código: não é fonte deste indicador
- Documentação: Extrair do GDD ou documento equivalente a lista de objetivos de aprendizagem. Para cada objetivo, localizar a missão ou cenário em que ele é introduzido e as missões ou cenários em que é cobrado, comparar o objetivo da missão e os objetos ou dados manipulados em cada um e marcar se alguma cobrança tem estrutura de problema diferente da de introdução. Quando o documento descreve todas as missões, o objetivo que ele não mostra cobrado fora da introdução, ou não mostra cobrado em parte alguma, conta como observado e não atende. A lista do documento é o total de objetivos
  - o documento associa o objetivo à missão ou cenário de introdução e à missão ou cenário de cobrança
  - a cobrança tem objetivo de missão, ou conjunto de objetos ou dados manipulados, diferente do da introdução
  - o objetivo cuja introdução ou cobrança o documento não localiza, sem descrever todas as missões, conta como existente e não observado
- Vídeo: Para cada objetivo de aprendizagem listado no GDD ou documento equivalente, registrar a missão e o instante em que ele é introduzido e a missão e o instante em que é cobrado depois, e comparar o objetivo da missão e os objetos manipulados nas duas. O vídeo mostra o objetivo cobrado em outra estrutura; sozinho, não mostra que um objetivo não é cobrado em parte alguma do jogo, e o objetivo que ele não mostra cobrado conta como não observado
  - o objetivo aparece em duas missões ou cenários diferentes
  - a segunda missão só se resolve aplicando o que foi apresentado na primeira, e tem objetivo ou objetos manipulados diferentes

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Listar no GDD ou documento equivalente os objetivos de aprendizagem. Registrar, para cada objetivo listado, a missão ou cenário de introdução e a missão ou cenário de cobrança, com o objetivo da missão e os objetos ou dados manipulados em cada uma
- Design: Incluir, para cada objetivo de aprendizagem que não é cobrado fora da situação de introdução, ao menos uma missão ou cenário em que ele seja cobrado com objetivo de missão, ou conjunto de objetos ou dados manipulados, diferente do da introdução
- Código: não se aplica

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D02 de Carvalho (2020), da categoria Interação. A transposição é o que distingue o conteúdo aprendido do conteúdo decorado no contexto em que apareceu. O valor diz à equipe de desenvolvimento para quais objetivos de aprendizagem falta uma segunda situação e ao professor quanto do conteúdo o jogo cobra fora do contexto de origem. |
| Validade de representação do conceito | Em Vigotski, conceitos científicos se consolidam quando o sujeito os generaliza e os usa de modo consciente em situações novas, e não quando os repete no contexto de origem. Avaliar apenas na situação de introdução mede memorização do contexto, não domínio do conceito. O indicador operacionaliza a transposição como o objetivo cobrado ao menos uma vez em missão ou cenário com objetivo, ou com material manipulado, diferente do da introdução. Ele mede se a segunda situação existe; não mede quão distante ela é da primeira, quantas vezes o objetivo é cobrado nem se o jogador transpõe de fato. Depende inteiramente da lista de objetivos do GDD ou documento equivalente: o conteúdo que o jogo ensina e a lista não traz fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em ligar um trecho do jogo a um objetivo da lista; em separar o momento em que o objetivo é introduzido do momento em que é cobrado; e em decidir se a segunda situação muda o objetivo ou o material manipulado, ou só a aparência. As definições locais de «cobrado» e de «estrutura de problema diferente» tratam dos dois últimos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança só o jogo cujo GDD ou documento equivalente lista objetivos de aprendizagem. Sem a lista, o denominador é zero e o valor é 0, com o motivo registrado. Alcança todos os objetivos da lista, e nenhum conteúdo fora dela. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada objetivo que ganha uma cobrança em estrutura diferente sobe o valor em 1 ÷ número de objetivos listados. Com 4 objetivos, cada um vale 25 pontos percentuais. |
| Especificidade ao programa | O valor não muda com gráficos ou narrativa. Muda, sem que o jogo tenha mudado, quando a lista do documento muda: tirar da lista um objetivo que não é transposto sobe o valor. Uma segunda situação que só troca os objetos manipulados já basta para o objetivo contar, de modo que o valor não distingue a transposição próxima da distante. |
| Transparência metodológica na sua construção | A fórmula e as definições locais estão neste arquivo, e a de objetivo de aprendizagem, em catalog/definicoes.yaml. Escolhas declaradas: basta uma cobrança em estrutura diferente; a diferença é de objetivo da missão ou de material manipulado, e não de aparência; a lista do documento é o único universo de objetivos; o objetivo que não é cobrado em parte alguma conta como não atendendo. |
| Comunicabilidade ao público | Lê-se como «de cada 100 objetivos de aprendizagem do jogo, tantos são cobrados em uma situação diferente daquela em que foram ensinados». O relatório lista, por objetivo, a missão de introdução e a de cobrança. |
| Factibilidade operacional para sua obtenção | O código não é fonte deste indicador. Com o GDD, o custo é baixo quando o documento já associa objetivos a missões; quando não associa, o avaliador monta a tabela a partir da descrição das missões. Com o vídeo, é preciso que a gravação mostre a introdução e a cobrança de cada objetivo, e ele não prova que um objetivo não é cobrado. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por objetivo de aprendizagem. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D03 — Autorregulação

- Diretriz: O desenvolvimento das atividades/missões/minijogos deve ser autorregulado pelo jogador (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogador escolhe o que jogar em cada ponto de seleção, dispara cada transição por ação própria e joga cada desafio sem limite de tempo obrigatório

**Cálculo.** Média de 3 razões:

- **Escolha do que jogar** (`escolha`): pontos de seleção em que, em ao menos um estado do jogo, duas ou mais missões ou minijogos estão disponíveis ao mesmo tempo e o jogador inicia o que escolher ÷ pontos de seleção
  - denominador zero: O jogo não tem tela, menu, mapa ou hub que mostre missões ou minijogos para o jogador iniciar: não há ponto de seleção
- **Passagem por ação do jogador** (`passagem`): transições disparadas por ação do jogador ÷ transições
  - denominador zero: O jogo tem uma só missão e nenhum minijogo: não há transição
- **Ritmo sem limite de tempo obrigatório** (`ritmo`): desafios sem limite de tempo obrigatório, ou cujo limite o jogador pode desativar ou ampliar ÷ desafios
  - denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** média das coberturas das três partes: pontos de seleção observados ÷ existentes, transições observadas ÷ existentes e desafios observados ÷ existentes

**Definições.**

- *ponto de seleção*: cada tela, menu, mapa ou hub que mostra ao jogador missões ou minijogos (pelo nome, pelo ícone ou pelo lugar no mapa) e em que ele inicia um deles; a mesma tela conta uma vez, ainda que o jogador volte a ela, e o início de uma missão ou minijogo sem tela que os mostre não é ponto de seleção
- *transição*: a passagem de uma missão ou minijogo para outra missão ou minijogo: o momento em que o jogo deixa um e inicia ou retoma o outro, com ou sem tela intermediária (menu, mapa ou cena não jogável); a mesma passagem (mesma origem e mesmo destino) conta uma vez, ainda que ocorra várias vezes, e não são transição o primeiro início depois de abrir o jogo nem o reinício da mesma missão ou minijogo depois de uma falha
- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *disponíveis ao mesmo tempo*: desbloqueados e selecionáveis no mesmo estado do jogo; depois da escolha, o que não foi escolhido pode continuar disponível, ser iniciado depois ou ficar indisponível
- *disparada por ação do jogador*: a passagem só ocorre depois de uma entrada do jogador (botão, escolha ou interação); a passagem disparada só por temporizador ou pelo término automático da etapa anterior não é por ação do jogador
- *limite de tempo obrigatório*: um temporizador cujo esgotamento encerra ou reprova a missão ou o minijogo

**Evidência.**

- Código: Fazer três levantamentos. Pontos de seleção: localizar as telas, os menus, os mapas e os hubs que mostram missões ou minijogos e a lógica de desbloqueio, e verificar, em cada um, se existe estado do jogo com dois ou mais desbloqueados ao mesmo tempo e se o que começa é determinado pela entrada do jogador. Transições: localizar cada passagem de uma missão ou minijogo para outro e verificar o que a dispara. Limite de tempo: procurar os temporizadores associados a cada missão e minijogo e verificar o que ocorre quando o tempo se esgota e se há configuração que os desativa ou amplia. O código mostra o total de pontos de seleção, de transições e de desafios
  - no ponto de seleção, existe estado do jogo em que dois ou mais itens estão desbloqueados ao mesmo tempo, e o item iniciado vem da entrada do jogador (menu, mapa ou interação), e não de ordem fixa no código
  - a transição é disparada por entrada do jogador (botão, escolha ou interação), e não só por temporizador ou pelo término automático da etapa anterior
  - o desafio não tem temporizador com encerramento ou reprovação ao esgotar, ou há configuração do jogador que o desativa ou amplia
- Documentação: A documentação só é fonte da terceira parte. Verificar no GDD ou documento equivalente as regras de tempo de cada missão e minijogo: quais têm limite de tempo, o que ocorre quando ele se esgota e se o jogador pode desativá-lo ou ampliá-lo. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento diz quais desafios têm limite de tempo
  - o documento diz se há opção do jogador para desativar ou ampliar o limite
- Vídeo: Fazer três registros, com o instante. Pontos de seleção: cada tela, menu, mapa ou hub que mostra missões ou minijogos, quantos aparecem disponíveis e qual o jogador inicia. Transições: cada passagem de uma missão ou minijogo para outro, e se houve ação do jogador antes dela. Limite de tempo: em cada missão e minijogo, se há contador de tempo visível e o que ocorre quando ele chega a zero. O vídeo mostra o total de desafios quando exibe uma tela que os lista, e o de desafios, de pontos de seleção e de transições quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1); fora disso, sem código, o total de pontos de seleção e de transições é desconhecido
  - no ponto de seleção, dois ou mais itens aparecem disponíveis ao mesmo tempo, e o jogador inicia um deles
  - a transição é precedida por ação do jogador
  - o jogador permanece no desafio sem ser interrompido por esgotamento de tempo; se há contador visível e o vídeo mostra o esgotamento, o desafio não termina nem falha
  - o desafio com contador visível cujo esgotamento o vídeo não mostra conta como não observado
  - o desafio em que o jogo anuncia pressão de tempo em texto ou fala, sem contador visível e sem que a gravação mostre o que ocorre quando o jogador demora, conta como não observado: o vídeo não mostra se há temporizador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente as regras de tempo de cada missão e minijogo, indicando quais têm limite de tempo. Registrar, para cada um com limite, a opção do jogador que o desativa ou amplia
- Design: Definir, em cada ponto de seleção, duas ou mais missões ou minijogos disponíveis ao mesmo tempo, para o jogador escolher qual iniciar. Prever, ao fim de cada missão ou minijogo, uma ação do jogador que dispare a passagem para o seguinte. Retirar o limite de tempo obrigatório de cada desafio que o tem, ou prever uma opção do jogador que o desative ou amplie
- Código: Alterar a lógica de desbloqueio para que cada ponto de seleção tenha um estado do jogo com dois ou mais itens desbloqueados ao mesmo tempo, e determinar o item iniciado pela entrada do jogador. Substituir cada transição disparada por temporizador ou por término automático por uma transição disparada por entrada do jogador. Remover o encerramento ou a reprovação disparados por cada temporizador de desafio, ou acrescentar uma configuração do jogador que o desative ou amplie

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D03 de Carvalho (2020), da categoria Interação. A autorregulação é o que separa o jogador que conduz a própria atividade do jogador conduzido pelo sistema. O valor, lido com as três partes, diz à equipe de desenvolvimento onde o controle está com o jogo: na ordem, na passagem ou no ritmo. |
| Validade de representação do conceito | Em Vigotski, a autorregulação é o movimento em que o controle da própria ação passa do outro para o aprendiz. Decidir o que fazer a seguir, decidir o momento de passar de uma etapa à seguinte e trabalhar no próprio ritmo são partes desse controle: no jogo estritamente linear a ordem é do sistema; se o jogo encadeia as etapas sozinho, a passagem é do sistema; e o temporizador obrigatório impõe a todos o mesmo ritmo e leva o jogador a responder antes de elaborar. O indicador operacionaliza a diretriz nessas três razões, com peso igual. Ele não mede a autorregulação dentro de um desafio (a ordem das ações, a escolha de recursos, que é de D24) nem se o jogador usa a liberdade que tem. |
| Confiabilidade da medida | Dois avaliadores podem divergir na contagem das unidades das duas primeiras partes: se uma tela mostra missões ou só um botão de seguir, e quantas transições distintas o jogo tem quando há hub. As definições de ponto de seleção e de transição dizem o que conta uma vez. A terceira parte é verificável no código, e a divergência esperada é pequena. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | A terceira parte alcança todo jogo. As duas primeiras não alcançam o jogo de uma só missão, sem minijogos, nem o jogo linear sem tela de seleção: neles a parte tem denominador zero e vale 0, com o motivo registrado, de modo que o indicador não passa de 33% ou de 67%. |
| Sensibilidade às ações previstas | Cada parte responde à mudança correspondente: abrir a escolha em um ponto de seleção, pôr uma ação do jogador em uma transição, tirar um limite de tempo. O efeito de cada mudança no valor é 1 ÷ (3 × unidades da parte). Como os pontos de seleção costumam ser poucos, a primeira parte muda em degraus grandes. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. A média esconde a origem do valor: 67% tanto pode ser um jogo sem escolha como um jogo com temporizador em toda fase; por isso o relatório mostra as três partes. Acrescentar uma tela de seleção com uma só opção tira a primeira parte do caso de denominador zero sem mudar o valor dela, que continua 0. |
| Transparência metodológica na sua construção | As três razões, as definições e o que conta uma vez estão neste arquivo e em catalog/definicoes.yaml. Escolhas declaradas: as três partes pesam igual; a parte sem nenhuma unidade vale 0, e não sai da média; basta um estado do jogo com duas opções para o ponto de seleção contar; o limite de tempo que o jogador pode desativar ou ampliar não conta como obrigatório. |
| Comunicabilidade ao público | Lê-se melhor pelas partes: «em tantos por cento dos pontos de seleção o jogador escolhe o que jogar; em tantos por cento das transições é ele quem dispara a passagem; tantos por cento dos desafios não têm limite de tempo obrigatório». O valor do indicador é a média das três. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo a médio: desbloqueio, transições e temporizadores estão em poucos pontos do programa. O GDD só serve à terceira parte. Com o vídeo, as duas primeiras partes ficam com total desconhecido, e a terceira exige que a gravação mostre o que ocorre quando o tempo acaba. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nas três partes e, dentro de cada uma, por ponto de seleção, por transição e por desafio. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D04 — Interação com objetos

- Diretriz: O jogador deve interagir com os objetos dos cenários (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada cenário jogável tem ao menos um objeto interativo cuja resposta se relaciona a um objetivo de aprendizagem

**Cálculo.** cenários jogáveis com ao menos um objeto interativo cuja resposta se relaciona a um objetivo de aprendizagem ÷ cenários jogáveis

- denominador zero: O jogo não tem espaço em que o jogador executa ações com uma missão em curso: não há cenário jogável

**Cobertura.** cenários jogáveis observados ÷ cenários jogáveis existentes

**Definições.**

- *cenário jogável*: cada espaço do jogo (mapa, sala ou fase) em que o jogador executa ações e em que há uma missão em curso; cenário em que nenhuma missão está em curso (hub, sandbox) não tem caminho obrigatório e não é cenário jogável
- *objeto interativo*: um objeto do jogo sobre o qual o jogador executa ao menos uma ação (examinar, pegar, tocar, usar, abrir, mover, combinar ou selecionar) e ao qual o jogo responde com mudança de estado ou com mensagem; o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele; objetos iguais (mesmo nome e mesma função) contam uma vez, e não são objeto interativo o objeto que o jogador apenas vê, sem ação possível, nem o elemento de interface (botão, menu, barra)
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *caminho obrigatório (caminho da missão)*: a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- *desafio*: cada missão ou minijogo
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *resposta que se relaciona a um objetivo de aprendizagem*: a mudança de estado ou a informação com que o jogo responde à ação do jogador sobre o objeto enuncia, exemplifica ou testa um conceito, fato ou procedimento listado, ou é dado necessário para resolver um desafio ligado a ele

**Evidência.**

- Código: Listar, em cada cenário jogável, os objetos interativos (objetos com manipulador de evento de clique, toque, colisão ou uso de item) e o efeito de cada manipulador. Comparar cada efeito com os objetivos de aprendizagem listados no GDD ou documento equivalente e marcar o cenário que tem ao menos um objeto cuja resposta se relaciona a um objetivo. Sem a lista de objetivos, nenhum cenário atende, porque só ela define os objetivos avaliados. O código mostra o total de cenários jogáveis
  - o cenário tem ao menos um objeto com manipulador de evento de interação
  - o efeito do manipulador é mudança de estado ou exibição de informação que enuncia, exemplifica ou testa um objetivo listado, ou é dado necessário para resolver um desafio ligado a ele
  - o cenário só tem objetos cuja resposta não se relaciona a nenhum objetivo listado, ou não tem objeto interativo: não atende
- Documentação: não é fonte deste indicador
- Vídeo: Percorrer cada cenário jogável que aparece no vídeo e registrar, com o instante, os objetos com os quais o jogador interage e a resposta do jogo. Comparar cada resposta com os objetivos de aprendizagem listados no GDD ou documento equivalente. O vídeo mostra o cenário que atende; o cenário em que o jogador gravado não usa objeto ligado a objetivo conta como não observado, porque pode haver objeto que ele não usou. O vídeo mostra o total de cenários jogáveis quando exibe uma tela que os lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o jogador age sobre um objeto do cenário, e o objeto muda de estado ou o jogo exibe informação
  - a mudança de estado ou a informação enuncia, exemplifica ou testa um objetivo listado, ou é dado necessário para resolver um desafio ligado a ele
  - sem GDD ou documento equivalente e sem código entre as fontes, o vídeo não liga a resposta de um objeto interativo a um objetivo de aprendizagem: o cenário conta como não observado, e não como cenário que não atende

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: não se aplica
- Design: Definir, para cada cenário jogável, ao menos um objeto interativo cuja resposta enuncie, exemplifique ou teste um objetivo de aprendizagem do GDD ou documento equivalente, ou seja dado necessário para resolver um desafio ligado a ele
- Código: Acrescentar, em cada cenário jogável, ao menos um objeto com manipulador de evento de interação (clique, toque, colisão ou uso de item). Fazer o manipulador mudar o estado do objeto ou exibir informação que enuncie, exemplifique ou teste um objetivo de aprendizagem do GDD ou documento equivalente, ou que seja dado necessário para resolver um desafio ligado a ele

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D04 de Carvalho (2020), da categoria Interação. Agir sobre objetos é a forma mais direta de o jogador exercer atividade no jogo. O valor diz à equipe de desenvolvimento em quais cenários falta um objeto que responda com conteúdo e ao professor que parte do jogo põe o aluno a manipular o que está aprendendo. |
| Validade de representação do conceito | Para Vigotski o conhecimento é construído na atividade sobre objetos e instrumentos, e interagir com o ambiente é a forma pela qual o jogador exerce essa atividade. Um cenário apenas contemplativo reduz o jogador a espectador, e um objeto que responde sem relação com o conteúdo mantém a interação fora da atividade de aprender. O indicador operacionaliza a diretriz como o cenário jogável que tem ao menos um objeto interativo cuja resposta se relaciona a um objetivo de aprendizagem. Ele mede se esse objeto existe em cada cenário; não mede quantos objetos há, quanto da missão passa por eles nem se o jogador os usa. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos cenários jogáveis (onde um espaço termina e outro começa); em decidir se um elemento é objeto interativo ou interface; e em julgar se a resposta do objeto se relaciona a um objetivo listado. As definições de cenário jogável e de objeto interativo e a definição local tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que tem ao menos um cenário jogável, em todos os cenários jogáveis, e não nos espaços sem missão em curso (hub, menus). No jogo cujo GDD ou documento equivalente não lista objetivos de aprendizagem, nenhum cenário atende e o valor é 0. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada cenário que ganha um objeto interativo ligado a objetivo sobe o valor em 1 ÷ número de cenários jogáveis. Acrescentar um segundo objeto a um cenário que já atende não muda o valor. |
| Especificidade ao programa | O valor não muda com gráficos ou narrativa. Muda, sem que a interação tenha mudado, quando o jogo é dividido em mais ou em menos cenários e quando a lista de objetivos do documento muda: acrescentar à lista o conteúdo de um objeto que já existia sobe o valor. Um único objeto por cenário basta, de modo que o valor não distingue o cenário rico em objetos do cenário com um só. |
| Transparência metodológica na sua construção | A fórmula e a definição local estão neste arquivo, e as de cenário jogável, objeto interativo e objetivo de aprendizagem, em catalog/definicoes.yaml. Escolhas declaradas: basta um objeto por cenário; a resposta precisa se relacionar a objetivo listado, e não a qualquer conteúdo; todo cenário pesa igual; o elemento de interface não conta como objeto. |
| Comunicabilidade ao público | Lê-se como «de cada 100 cenários do jogo, em tantos o jogador age sobre ao menos um objeto que responde com o conteúdo a ser aprendido». O relatório lista os cenários e, em cada um, o objeto que conta. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: os objetos com manipulador de evento se listam por busca, mas é preciso ler o efeito de cada um e compará-lo com a lista de objetivos. A documentação não é fonte deste indicador, embora a lista de objetivos venha dela. Com o vídeo, só se confirma o cenário que atende, e a cobertura depende de o jogador gravado usar os objetos. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por cenário jogável e, agrupando os cenários, por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D05 — Exploração livre

- Diretriz: O jogador deve explorar livremente o cenário (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada cenário jogável, o jogador alcança áreas ou objetos que não pertencem ao caminho da missão em curso, sem que o jogo o impeça ou o conduza de volta ao objetivo

**Cálculo.** cenários jogáveis com áreas ou objetos fora do caminho da missão que o jogador alcança sem bloqueio, interrupção ou reposicionamento ÷ cenários jogáveis

- denominador zero: O jogo não tem espaço em que o jogador executa ações com uma missão em curso: não há cenário jogável

**Cobertura.** cenários jogáveis observados ÷ cenários jogáveis existentes

**Definições.**

- *cenário jogável*: cada espaço do jogo (mapa, sala ou fase) em que o jogador executa ações e em que há uma missão em curso; cenário em que nenhuma missão está em curso (hub, sandbox) não tem caminho obrigatório e não é cenário jogável
- *caminho obrigatório (caminho da missão)*: a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *escopo*: este indicador mede só se o jogador pode sair do caminho da missão: o que ele ganha fora do caminho é medido em D29

**Evidência.**

- Código: Localizar, em cada cenário jogável, os acessos a áreas ou objetos que nenhum objetivo da missão exige (portas, colisores, gatilhos, verificações do estado da missão) e verificar se alguma condição impede o acesso, interrompe o jogador ou o reposiciona no caminho da missão. Marcar o cenário que tem área ou objeto fora do caminho com acesso livre. O código mostra o total de cenários jogáveis
  - existem áreas ou objetos fora do caminho da missão com acesso ou interação ativos
  - nenhuma verificação do estado da missão bloqueia o acesso a essas áreas ou objetos
  - nenhuma lógica interrompe o jogador ou o reposiciona no caminho da missão quando ele se afasta dele
  - o cenário não tem área nem objeto além do que os objetivos da missão exigem: não atende
- Documentação: Identificar no GDD ou documento equivalente, inclusive nos mapas, para cada cenário jogável, os objetivos que compõem o caminho da missão e as áreas ou objetos que nenhum desses objetivos exige, e verificar se o documento os descreve como acessíveis durante a missão. O documento mostra o total de cenários jogáveis quando lista todos os espaços de todas as missões
  - o documento ou o mapa descreve áreas ou objetos acessíveis fora do caminho da missão
  - o documento descreve essas áreas ou objetos como acessíveis em qualquer estado da missão, e o jogador sai do caminho e volta a ele sem ser interrompido nem reposicionado
  - o cenário cujo mapa ou descrição não permite separar o caminho da missão do restante conta como existente e não observado
- Vídeo: Registrar, com o instante, cada momento em que o jogador deixa o caminho da missão e o que o jogo faz em seguida. O cenário atende quando o jogador alcança área ou objeto fora do caminho sem ser impedido; não atende quando o jogo o interrompe, bloqueia ou reposiciona, e, se o vídeo mostra as duas coisas no mesmo cenário, vale a restrição. O cenário em que o jogador gravado não deixa o caminho conta como não observado: a falta de saída do caminho não prova restrição nem liberdade
  - o jogador se afasta do caminho da missão e alcança área ou objeto que nenhum objetivo exige
  - o jogo não interrompe, não bloqueia nem reposiciona o jogador
  - no cenário de percurso ou rolagem automáticos, em que a gravação não mostra o jogador tentar sair do caminho da missão nem o jogo impedi-lo, o cenário conta como não observado: o vídeo sozinho não decide a restrição

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada cenário jogável, os objetivos que compõem o caminho da missão e as áreas ou objetos que nenhum desses objetivos exige. Descrever o deslocamento do jogador até essas áreas durante a missão. Registrar que essas áreas ou objetos são acessíveis em qualquer estado da missão e que o jogador sai do caminho e volta a ele sem ser interrompido nem reposicionado
- Design: Incluir, em cada cenário jogável que restringe o jogador ao caminho da missão, áreas ou objetos que nenhum objetivo da missão exige. Permitir o acesso a essas áreas ou objetos em qualquer estado da missão, sem interromper nem reposicionar o jogador
- Código: Ativar o acesso ou a interação das áreas ou objetos fora do caminho da missão. Remover as verificações do estado da missão que bloqueiam esse acesso. Remover a lógica que interrompe o jogador ou o reposiciona no caminho da missão quando ele se afasta dele

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D05 de Carvalho (2020), da categoria Interação. Explorar é decidir o que investigar, e essa decisão é parte da atividade do jogador. O valor diz à equipe de desenvolvimento quais cenários prendem o jogador ao caminho da missão. |
| Validade de representação do conceito | Em Vigotski o conhecimento se constrói na atividade do sujeito sobre o meio, e é o jogador quem decide o que investigar. Um cenário reduzido ao caminho da missão limita essa atividade ao que o jogo prescreve e converte a exploração em seguimento de instruções. O indicador operacionaliza «explorar livremente» como o cenário jogável que tem áreas ou objetos fora do caminho da missão e não impede o jogador de alcançá-los. Ele mede a possibilidade de sair do caminho; não mede o tamanho do que há fora dele, se há algo a ganhar lá (D29) nem se o jogador explora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos cenários jogáveis; em traçar o caminho da missão, isto é, em decidir o que os objetivos exigem; e em classificar como bloqueio uma barreira que é só o limite do mapa. A definição de caminho obrigatório trata do segundo. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que tem ao menos um cenário jogável, em todos os cenários jogáveis. Não alcança os espaços sem missão em curso (hub, sandbox), que não têm caminho obrigatório. No jogo sem cenário jogável, o denominador é zero e o valor é 0, com o motivo registrado. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada cenário que ganha área ou objeto acessível fora do caminho, ou que perde o bloqueio, sobe o valor em 1 ÷ número de cenários jogáveis. |
| Especificidade ao programa | O valor não muda com gráficos ou narrativa. Muda, sem que a liberdade tenha mudado, quando o jogo é dividido em mais ou em menos cenários. Uma única área vazia fora do caminho basta para o cenário contar, de modo que o valor não distingue o cenário amplo do cenário com um canto a mais. |
| Transparência metodológica na sua construção | A fórmula está neste arquivo, e as definições de cenário jogável e de caminho obrigatório, em catalog/definicoes.yaml. Escolhas declaradas: basta uma área ou um objeto fora do caminho; o cenário conta por inteiro ou não conta; todo cenário pesa igual; no vídeo, a restrição observada vale mais que a saída livre observada no mesmo cenário. |
| Comunicabilidade ao público | Lê-se como «de cada 100 cenários do jogo, em tantos o jogador pode sair do caminho da missão e ir a outros lugares ou objetos sem ser impedido». O relatório lista os cenários e, em cada um, a área ou o bloqueio encontrado. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso reconstruir o caminho da missão e conferir colisores, gatilhos e verificações de estado. Com o GDD, depende de haver mapa ou descrição dos espaços. Com o vídeo, o cenário só é observado quando o jogador gravado deixa o caminho, o que gravações comuns raramente mostram em todos os cenários. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por cenário jogável e, agrupando os cenários, por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D06 — Comunicação síncrona

- Diretriz: O jogador deve trocar informações com outros jogadores por comunicação síncrona (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Durante a sessão, o jogador envia e recebe mensagens de conteúdo livre, em texto ou voz, de outros jogadores em tempo real

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 2

- componente `canal`: há canal de mensagens entre jogadores durante a sessão: o jogador envia e recebe mensagens de outros jogadores sem que a sessão termine
- componente `conteudo_livre`: o canal aceita conteúdo livre: texto digitado ou voz, e não apenas mensagens prontas, emotes ou sinais
- por que componentes: O canal de comunicação é um recurso do jogo inteiro: existe ou não existe, e não varia de uma missão para outra. Contado por missão, o valor seria sempre 0% ou 100%. Os dois componentes separam o que a diretriz pede em dois passos verificáveis, e o valor assume 0%, 50% ou 100%

**Cobertura.** componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código ou a documentação permitem afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *escopo*: este indicador mede só a comunicação em que os jogadores estão presentes ao mesmo tempo: a comunicação que não exige presença simultânea é medida em D07, e o número de ferramentas de comunicação, em D15

**Evidência.**

- Código: Procurar módulo de rede, de chat ou de voz e verificar se envia e recebe mensagens entre clientes durante a partida. Havendo canal, verificar o que ele transmite: texto digitado ou voz do jogador, ou só mensagens prontas, emotes e sinais. O código decide os dois componentes, como presentes ou como ausentes
  - existe canal de mensagens entre jogadores conectados, e as mensagens chegam sem exigir o fim da sessão
  - o canal recebe texto digitado em campo de entrada ou áudio do microfone
  - o canal só oferece lista fechada de mensagens, emotes ou sinais: o primeiro componente está presente e o segundo, ausente
  - não há código de rede nem de troca de mensagens entre clientes: os dois componentes estão ausentes
- Documentação: Verificar no GDD ou documento equivalente a seção de multijogador ou de comunicação: se há chat, voz ou mensagens em tempo real entre jogadores, e que conteúdo o canal transmite. O documento que declara o jogo como de um só jogador permite afirmar os dois componentes ausentes
  - o documento especifica chat, voz ou mensagens em tempo real entre jogadores
  - o documento diz se o conteúdo é digitado ou falado pelo jogador, ou escolhido de lista
- Vídeo: Observar sessão com dois ou mais jogadores e registrar, com o instante, cada troca de mensagens e se o conteúdo é digitado ou falado pelo jogador ou escolhido de lista. O vídeo mostra componente presente; sozinho, não permite afirmar que um componente está ausente
  - ao menos uma mensagem enviada e uma resposta recebida na mesma sessão
  - a mensagem tem conteúdo digitado ou falado pelo jogador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente o canal de chat, voz ou mensagens em tempo real entre jogadores e o conteúdo livre que ele transmite
- Design: Prever uma sessão com dois ou mais jogadores e um canal em que eles troquem mensagens de texto ou voz em tempo real. Permitir no canal mensagens de conteúdo livre, e não apenas mensagens prontas, emotes ou sinais
- Código: Implementar um canal de mensagens de texto ou voz entre clientes conectados que entregue as mensagens durante a partida. Aceitar no canal conteúdo digitado ou falado pelo jogador, e não apenas mensagens prontas, emotes ou sinais

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D06 de Carvalho (2020), da categoria Interação. A troca entre pares é constitutiva do sociointeracionismo, e a comunicação entre jogadores é o pré-requisito técnico de outras diretrizes sociais (D13, D15, D16). O valor diz à equipe de desenvolvimento se o jogo tem o canal e se ele permite conversa de fato. |
| Validade de representação do conceito | Socialização entre pares é constitutiva do sociointeracionismo, mas a interação social também pode ocorrer de forma assíncrona (D07) ou fora do jogo (D22). O indicador operacionaliza «trocar informações por comunicação síncrona» em dois componentes: existir o canal e o canal aceitar conteúdo livre. Ele mede o recurso que o jogo oferece; não mede se os jogadores o usam nem o que dizem. A comunicação feita fora do jogo (conversa na sala, aplicativo externo) fica de fora. |
| Confiabilidade da medida | Os dois componentes são verificáveis no código, e a divergência esperada é pequena. Dois avaliadores podem divergir em classificar como conteúdo livre um canal de frases prontas muito numerosas e, só com vídeo, em decidir se as mensagens exibidas vêm de outro jogador ou do próprio jogo. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador, que sai com 0%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. |
| Sensibilidade às ações previstas | O valor só assume 0%, 50% e 100%. Responde às duas mudanças que a diretriz pede (criar o canal; abrir o canal a conteúdo livre) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor só muda quando um dos dois componentes muda. Não distingue o canal de texto do canal de voz, nem o canal disponível em todas as missões do canal disponível em uma só. |
| Transparência metodológica na sua construção | Os dois componentes e a justificativa da forma estão neste arquivo. Escolhas declaradas: o canal limitado a mensagens prontas vale metade; o recurso é avaliado no jogo inteiro, sem contagem por missão; o vídeo sozinho não prova ausência. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 2 componentes da comunicação síncrona»: 0% é sem canal, 50% é canal só de mensagens prontas, 100% é canal de conteúdo livre. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta procurar o módulo de rede ou de chat, e a ausência dele decide os dois componentes. Com o GDD, basta a seção de multijogador. Com o vídeo, é preciso gravação de sessão com dois ou mais jogadores, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos dois componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D07 — Comunicação assíncrona

- Diretriz: O jogador deve trocar informações com outros jogadores por meio de comunicação assíncrona (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogo guarda mensagens ou registros deixados por um jogador e os exibe a outros jogadores em sessões posteriores, e o jogador tanto lê os de outros quanto deixa os seus

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 2

- componente `le`: o jogador lê mensagens ou registros deixados por outros jogadores em sessão distinta daquela em que foram deixados
- componente `deixa`: o jogador deixa mensagens ou registros que o jogo guarda e exibe a outros jogadores em sessões posteriores
- por que componentes: A troca assíncrona é um recurso do jogo inteiro: o mecanismo que guarda e exibe registros existe ou não existe, e não varia de uma missão para outra. Contado por missão, o valor seria sempre 0% ou 100%. Os dois componentes separam os dois sentidos da troca, ler e deixar, e o valor assume 0%, 50% ou 100%

**Cobertura.** componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código ou a documentação permitem afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *mensagem ou registro*: conteúdo que um jogador produz ou deixa no jogo e que fica associado a ele (bilhete, comentário, recado em mural, entrada em diário compartilhado, construção ou marca deixada em um lugar); a pontuação exibida em placar não é mensagem nem registro
- *escopo*: este indicador mede só a troca que não exige os jogadores presentes ao mesmo tempo: a comunicação em tempo real é medida em D06, e o comentário ligado a um local ou objeto, em D14

**Evidência.**

- Código: Procurar onde o código grava mensagens, comentários ou registros de um jogador de modo que persistam depois da sessão (servidor, arquivo ou banco compartilhado) e onde lê e exibe os gravados por outros jogadores. O código decide os dois componentes, como presentes ou como ausentes
  - o código grava a mensagem ou o registro associado ao jogador e ao contexto em que foi deixado: o jogador deixa
  - o código lê e exibe, em sessão distinta, mensagens ou registros gravados por outros jogadores: o jogador lê
  - o que é gravado só volta para o próprio jogador (anotação pessoal, jogo salvo): nenhum dos dois componentes está presente
  - não há gravação compartilhada entre jogadores: os dois componentes estão ausentes
- Documentação: Verificar no GDD ou documento equivalente se há mecânica de mural, bilhetes, diário compartilhado ou semelhante, e se ela descreve quem deixa a mensagem, onde ela fica e quem a lê. O documento que declara o jogo como de um só jogador, sem dados compartilhados, permite afirmar os dois componentes ausentes
  - o documento descreve a mecânica com autor, local e leitor da mensagem
  - o documento diz se o jogador só lê, só deixa ou faz as duas coisas
- Vídeo: Registrar, com o instante, cada momento em que o jogador encontra mensagem ou registro deixado por outro jogador e cada momento em que deixa o seu. O vídeo mostra componente presente; sozinho, não permite afirmar que um componente está ausente
  - mensagem ou registro de outro jogador visível na sessão gravada, com indicação de que vem de outro jogador
  - o jogador gravado escreve ou deixa mensagem ou registro em lugar que o jogo apresenta como visível a outros

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a mecânica de troca assíncrona (mural, bilhetes, diário compartilhado ou semelhante), com o autor, o local e o leitor da mensagem
- Design: Prever uma mecânica em que o jogador deixe mensagens ou registros e leia os deixados por outros jogadores em sessões posteriores
- Código: Gravar de forma persistente a mensagem do jogador, associada ao jogador e ao contexto em que foi deixada. Ler e exibir, em sessão distinta, as mensagens gravadas por outros jogadores

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D07 de Carvalho (2020), da categoria Interação. A troca entre pares é constitutiva do sociointeracionismo, e a forma assíncrona é a que cabe ao jogo sem sessão multijogador simultânea; ela é também pré-requisito técnico de outras diretrizes sociais (D13, D15, D16, D35). O valor diz à equipe de desenvolvimento se o jogo guarda e mostra o que um jogador deixa para os outros, e em que sentido da troca falta o recurso. |
| Validade de representação do conceito | A base é a de D06: a socialização entre pares é constitutiva do sociointeracionismo. Na forma assíncrona, um jogador encontra o que outro deixou antes, e a troca não depende de os dois estarem presentes ao mesmo tempo. O indicador operacionaliza «trocar informações por comunicação assíncrona» em dois componentes, um para cada sentido da troca: ler o que outros deixaram e deixar algo para outros. Ele mede o recurso que o jogo oferece; não mede se os jogadores o usam nem o que escrevem. A troca feita fora do jogo (caderno da turma, aplicativo externo) fica de fora. |
| Confiabilidade da medida | Os dois componentes são verificáveis no código, e a divergência esperada é pequena. Dois avaliadores podem divergir em aceitar como registro um conteúdo que não é texto (construção, marca, placar) e, só com vídeo, em decidir se o registro exibido vem de outro jogador ou do próprio jogo. A definição local de «mensagem ou registro» trata do primeiro ponto. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador sem dados compartilhados, que sai com 0%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. |
| Sensibilidade às ações previstas | O valor só assume 0%, 50% e 100%. Responde às duas mudanças que a diretriz pede (permitir ler o que outros deixaram; permitir deixar algo para outros) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor só muda quando um dos dois componentes muda. Não distingue o mural usado em todas as missões do mural disponível em uma só, nem o registro de texto do registro sem texto. Com valor 50%, o número não diz qual dos dois sentidos falta; o relatório mostra os componentes. |
| Transparência metodológica na sua construção | Os dois componentes e a justificativa da forma estão neste arquivo. Escolhas declaradas: ler e deixar valem metade cada um; o recurso é avaliado no jogo inteiro, sem contagem por missão; o que só volta para o próprio jogador não conta; o vídeo sozinho não prova ausência. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 2 componentes da comunicação assíncrona»: 0% é sem troca, 50% é o jogador que só lê ou só deixa, 100% é o jogador que lê e deixa. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta procurar a gravação compartilhada e o ponto de leitura, e a ausência deles decide os dois componentes. Com o GDD, basta a descrição da mecânica. Com o vídeo, é preciso que a gravação mostre registros de outro jogador, o que exige jogo já usado por mais de uma pessoa, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos dois componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D08 — Troca com mecanismos

- Diretriz: O jogador deve trocar informações com os mecanismos do jogo (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada situação de troca, a resposta, a escolha ou o item que o jogador entrega altera o que o jogo exibe a seguir

**Cálculo.** situações de troca em que a entrada do jogador altera o que o jogo exibe a seguir ÷ situações de troca

- denominador zero: Nenhum personagem não jogável ou mecanismo do jogo entrega informação ao jogador e recebe dele uma entrada: não há situação de troca

**Cobertura.** situações de troca observadas ÷ situações de troca existentes

**Definições.**

- *situação de troca*: cada diálogo, quadro de pergunta ou mecanismo de entrega e recebimento de itens em que um personagem não jogável ou mecanismo do jogo entrega informação ao jogador e em seguida recebe dele uma entrada (resposta, escolha ou item); a mesma situação, repetida, conta uma vez, e a fala ou o painel que só emite informação, sem receber entrada do jogador, não é situação de troca
- *altera o que o jogo exibe a seguir*: existem ao menos duas entradas possíveis do jogador que levam a saídas diferentes do personagem ou mecanismo, ou a estados diferentes do jogo; a situação em que o jogo exibe o mesmo para qualquer entrada não atende

**Evidência.**

- Código: Localizar os diálogos, os quadros de pergunta e os mecanismos de entrega e recebimento de itens em que o jogo entrega informação ao jogador e depois lê uma entrada dele. Cada um é uma situação de troca. Em cada situação, verificar se a entrada do jogador é registrada e se duas entradas diferentes levam a saídas diferentes ou a estados diferentes do jogo. O código mostra o total de situações de troca
  - o personagem ou mecanismo emite informação ao jogador e lê a entrada dele (escolha, resposta ou item)
  - ao menos duas entradas possíveis levam a saídas diferentes do mecanismo ou a estados diferentes do jogo: a situação atende
  - o código lê a entrada, mas segue para a mesma saída e o mesmo estado, qualquer que seja ela: a situação não atende
- Documentação: não é fonte deste indicador
- Vídeo: Registrar, com o instante, cada troca entre o jogador e um personagem ou mecanismo: a informação recebida, a entrada do jogador e o que o jogo exibe depois. A situação de troca só fica observada quando o vídeo, ou duas gravações, a mostram em duas tentativas com entradas diferentes; a situação vista uma só vez conta como não observada. Sem código, o total de situações de troca é desconhecido
  - uma troca completa aparece no vídeo: informação recebida, entrada do jogador e resposta do jogo
  - a mesma troca aparece de novo com outra entrada do jogador
  - o que o jogo exibe depois difere entre as duas tentativas: a situação atende; é igual nas duas: não atende

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: não se aplica
- Design: Prever, em cada situação em que um personagem não jogável ou mecanismo entrega informação ao jogador e recebe dele uma resposta, escolha ou item, duas ou mais entradas possíveis que levem a saídas diferentes do jogo
- Código: Fazer, em cada diálogo ou mecanismo que lê a entrada do jogador (escolha, resposta ou item), a próxima saída do mecanismo ou o estado do jogo depender dessa entrada, com ao menos duas entradas levando a saídas diferentes

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D08 de Carvalho (2020), da categoria Interação. A troca de mão dupla com o jogo é a forma de interação disponível a qualquer jogo, inclusive ao de um só jogador. O valor diz à equipe de desenvolvimento em quais diálogos e mecanismos a entrada do jogador não faz diferença. |
| Validade de representação do conceito | Em Vigotski, a interação com o meio é mediada por signos e instrumentos, e uma troca de mão dupla com o jogo faz do sistema um interlocutor, e não um painel de exibição. Se o jogo só emite informação, o jogador permanece receptor. O indicador operacionaliza «trocar informações com os mecanismos» como a situação de troca em que a entrada do jogador muda o que vem depois. Ele mede se a entrada tem consequência; não mede a qualidade da informação trocada, se ela trata do conteúdo a ser aprendido nem quanto do jogo é feito de trocas: o jogo com uma única situação de troca, que atende, sai com 100%. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem das situações de troca (se dois diálogos com o mesmo personagem são uma situação ou duas); em aceitar como entrada o gesto de avançar a fala; e em decidir se duas saídas são diferentes quando só muda uma palavra. A definição de situação de troca trata dos dois primeiros, e a definição local, do terceiro. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo em que algum personagem não jogável ou mecanismo entrega informação e recebe entrada do jogador. Não alcança o jogo cujos mecanismos só emitem informação: nele o denominador é zero e o valor é 0, com o motivo registrado. Não trata da troca entre jogadores, medida em D06 e D07. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada situação de troca que passa a responder de modo diferente a entradas diferentes sobe o valor em 1 ÷ número de situações de troca. |
| Especificidade ao programa | O valor não muda com gráficos ou narrativa. Muda, sem que a troca tenha melhorado, quando o jogo remove uma situação de troca em que a entrada não tem efeito: tirar do personagem a pergunta de enfeite sobe o valor. Duas saídas que só diferem em uma frase bastam para a situação contar. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e a definição local estão neste arquivo, e a de situação de troca, em catalog/definicoes.yaml. Escolhas declaradas: a diretriz é lida como fração de todas as situações de troca, e não como «ao menos uma situação»; toda situação pesa igual; bastam duas entradas com saídas diferentes; a situação repetida conta uma vez. |
| Comunicabilidade ao público | Lê-se como «de cada 100 situações em que o jogo pede uma resposta, uma escolha ou um item ao jogador, em tantas o que ele entrega muda o que acontece depois». O relatório lista as situações que contam e as que não contam. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: diálogos e mecanismos de itens são localizáveis, e é preciso seguir os ramos de cada um. A documentação não é fonte deste indicador. Com o vídeo, o custo é alto: cada situação precisa aparecer duas vezes com entradas diferentes, o que gravações comuns quase nunca trazem, e o total continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por situação de troca e, agrupando as situações, por personagem ou mecanismo e por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D09 — Linguagem escrita

- Diretriz: O jogador deve se comunicar por linguagem escrita (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada ponto de entrada de linguagem, o jogador digita texto livre, como em chat, resposta aberta, anotação ou nome de item

**Cálculo.** pontos de entrada de linguagem em que o jogador digita texto livre ÷ pontos de entrada de linguagem

- denominador zero: O jogador não digita texto nem compõe mensagem por seleção em parte alguma do jogo: não há ponto de entrada de linguagem

**Cobertura.** pontos de entrada de linguagem observados ÷ pontos de entrada de linguagem existentes

**Definições.**

- *ponto de entrada de linguagem*: cada campo, tela, diálogo ou ferramenta do jogo em que o jogador produz linguagem escrita que o jogo recebe, digitando texto ou compondo mensagem por seleção de palavras ou frases prontas que o jogo exibe ou envia como mensagem do jogador sem avaliá-las como certas ou erradas; o mesmo ponto conta uma vez, ainda que usado várias vezes, e a escolha de opção que o jogo avalia como certa ou errada não é ponto de entrada de linguagem
- *texto livre*: uma sequência de caracteres digitada pelo jogador em campo de entrada (ou em teclado exibido na tela que permita qualquer sequência), sem ser escolhida de lista de opções prontas, e recebida pelo jogo
- *composição por seleção*: escolher, em lista fechada oferecida pelo jogo, palavras ou frases prontas que o jogo exibe ou envia como mensagem do jogador sem avaliá-las como certas ou erradas (opção de diálogo, chat rápido, montagem de frase por palavras); o ponto em que o jogador só compõe por seleção é ponto de entrada de linguagem e não conta no numerador
- *alternativa de múltipla escolha*: uma opção que o jogo avalia como certa ou errada para uma pergunta ou tarefa, mesmo quando o texto dela também é exibido ou enviado como mensagem do jogador (montagem de frase por palavras com correção, opção de diálogo avaliada); escolher uma alternativa de múltipla escolha não é produção de linguagem e não forma ponto de entrada de linguagem

**Evidência.**

- Código: Localizar os campos de entrada de texto (campos de digitação, teclados exibidos na tela) e as listas fechadas de palavras ou frases que o jogo oferece ao jogador. Classificar cada um: o campo que aceita qualquer sequência de caracteres e cujo conteúdo o jogo lê é ponto de entrada de linguagem com texto livre; a lista cuja opção o jogo exibe ou envia como mensagem do jogador, sem avaliá-la como certa ou errada, é ponto de entrada de linguagem com composição por seleção; a lista cuja opção o jogo avalia como certa ou errada é múltipla escolha e não entra na contagem. O código mostra o total de pontos de entrada de linguagem
  - existe campo de entrada ou teclado na tela que aceita qualquer sequência de caracteres digitada pelo jogador, sem lista fechada de opções
  - um manipulador de evento ou função do jogo lê o texto digitado e o usa (exibe, guarda, envia ou avalia): o ponto conta no numerador
  - a lista fechada é exibida ou enviada como mensagem do jogador, sem avaliação: o ponto conta só no denominador
  - a opção é avaliada como certa ou errada, ou não é textual: não é ponto de entrada de linguagem
- Documentação: não é fonte deste indicador
- Vídeo: Registrar, com o instante, cada momento em que o jogador digita ou escolhe texto, e anotar se ele digita caracteres de sua escolha, compõe mensagem por seleção ou escolhe alternativa de múltipla escolha. Agrupar os registros por ponto de entrada de linguagem. O vídeo só mostra os pontos que o jogador gravado usou: a falta de digitação no vídeo não prova que o jogo não oferece texto livre. Sem código, o total de pontos de entrada de linguagem é desconhecido
  - o jogador digita caracteres de sua escolha em campo de entrada, e o texto aparece no jogo: o ponto conta no numerador
  - o jogador compõe mensagem por seleção, e o jogo a exibe sem avaliar: o ponto conta só no denominador
  - o jogador escolhe alternativa que o jogo avalia como certa ou errada: não é ponto de entrada de linguagem

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: não se aplica
- Design: Prever, em cada ponto em que o jogador só compõe mensagem por seleção, a opção de digitar texto livre. No jogo sem ponto de entrada de linguagem, prever ao menos um ponto em que o jogador digite texto livre, como em chat, resposta aberta, anotação ou nome de item
- Código: Acrescentar um campo de entrada de texto ou teclado na tela que aceite qualquer sequência de caracteres, sem lista fechada de opções. Ler o texto digitado em um manipulador de evento ou função que o exiba, guarde, envie ou avalie

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D09 de Carvalho (2020), da categoria Interação. Escrever obriga o jogador a formular o que pensa, e o jogo é um dos poucos lugares em que essa escrita pode ter consequência imediata. O valor diz à equipe de desenvolvimento em quais pontos o jogador só escolhe frases prontas e poderia escrever. |
| Validade de representação do conceito | Em Vigotski, a linguagem é instrumento de mediação que organiza o pensamento, e a escrita exige que o sujeito formule por conta própria o que quer dizer. Quando o jogador apenas lê, seleciona frases prontas ou escolhe alternativas, o jogo dispensa essa formulação. A comunicação também ocorre por fala (D06) ou por ação no jogo, que este indicador não mede. O indicador operacionaliza «comunicar-se por linguagem escrita» como o ponto de entrada de linguagem em que o jogador digita texto livre. Ele mede se o jogo recebe a escrita do jogador; não mede o que o jogador escreve, se alguém lê nem quanto do jogo passa por escrita: o jogo com um só ponto de entrada, de texto livre, sai com 100%. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em separar a composição por seleção da múltipla escolha, quando o jogo exibe a frase escolhida e também a avalia; na contagem dos pontos (se o mesmo campo, reaparecendo em várias telas, é um ponto ou vários); e em aceitar como texto livre o campo que só recebe números ou uma palavra. As definições locais tratam do primeiro, e a definição de ponto de entrada de linguagem, do segundo. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo em que o jogador digita texto ou compõe mensagem por seleção em algum ponto. Não alcança o jogo em que o jogador só lê, escolhe alternativas avaliadas ou age sobre objetos: nele o denominador é zero e o valor é 0, com o motivo registrado. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada ponto de composição por seleção que passa a aceitar texto livre sobe o valor em 1 ÷ número de pontos de entrada de linguagem. Como esses pontos costumam ser poucos, o valor muda em degraus grandes. |
| Especificidade ao programa | O valor não muda com gráficos ou narrativa. Muda, sem que o jogador escreva mais, quando o jogo remove um ponto de composição por seleção: tirar as falas prontas de um diálogo sobe o valor. O jogo que acrescenta frases prontas a quem não tinha nenhuma entrada de linguagem sai do denominador zero e continua com 0%. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e as definições locais estão neste arquivo, e a de ponto de entrada de linguagem, em catalog/definicoes.yaml. Escolhas declaradas: o recurso é contado por ponto de entrada de linguagem, e não para o jogo inteiro; a composição por seleção entra no denominador e não no numerador; a opção avaliada como certa ou errada fica fora da contagem; todo ponto pesa igual, seja o chat ou o campo do nome do personagem. |
| Comunicabilidade ao público | Lê-se como «de cada 100 pontos em que o jogador usa linguagem escrita no jogo, em tantos ele digita o próprio texto, e não escolhe frases prontas». O relatório lista os pontos e o tipo de entrada de cada um. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: campos de entrada e listas de frases se localizam por busca, e basta ver o que o jogo faz com a opção escolhida. A documentação não é fonte deste indicador. Com o vídeo, só aparecem os pontos que o jogador gravado usou, e o total continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por ponto de entrada de linguagem e, agrupando os pontos, por tipo (chat, resposta aberta, anotação, nome). Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D10 — Comportamento ativo

- Diretriz: O jogo deve viabilizar o comportamento ativo do jogador (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Durante todo o tempo das partes avaliadas, a interface oferece ao jogador ação que altera o estado do jogo, sem trechos passivos

**Cálculo.** tempo ativo: o tempo total das partes avaliadas menos a soma dos comprimentos integrais dos trechos passivos ÷ tempo total das partes avaliadas

**Cobertura.** tempo observado ÷ tempo total do jogo, quando alguma fonte mostra o total (duração do jogo inteiro declarada no GDD ou documento equivalente, ou vídeo que percorre o jogo inteiro); sem isso, o total é desconhecido

**Definições.**

- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *trecho passivo*: um intervalo contínuo do jogo em que a interface não oferece ao jogador nenhuma ação que altere o estado do jogo (mover-se, selecionar, manipular objeto, responder, construir), restando apenas assistir, ler, avançar texto ou pular cena
- *avançar texto e pular cena*: ações que não alteram o estado do jogo e não tornam o trecho ativo
- *comprimento integral*: o tempo que o próprio jogo leva para exibir o trecho inteiro: para cena ou animação, a duração de sua reprodução completa, mesmo quando o jogo permite pulá-la; para sequência de texto em que a única ação oferecida é avançar, a soma das esperas que o jogo impõe antes de aceitar cada avanço (inclui o efeito de digitação do texto), isto é, o tempo medido quando o jogador avança na primeira oportunidade que o jogo oferece; o trecho que o jogador pula termina no pulo, mas conta pelo seu comprimento integral, e não pelo tempo até o pulo
- *partes avaliadas*: as cobertas pelas fontes de evidência fornecidas: no vídeo, só o que foi gravado; no código e na documentação, o jogo descrito; as partes não gravadas nem descritas não são avaliadas; ficam fora das partes avaliadas as telas de abertura anteriores ao menu inicial (logotipos), o próprio menu inicial e a tela final com as opções de reiniciar ou sair: o tempo conta do instante em que o jogador inicia o jogo no menu até o fim do desfecho
- *tempo total das partes avaliadas*: com vídeo, o tempo gravado fora dos trechos passivos mais a soma dos comprimentos integrais dos trechos passivos; sem vídeo, a duração de jogo que o GDD ou documento equivalente declara para as partes descritas; o código não fornece tempo total
- *trecho de comprimento não determinado*: o trecho passivo pulado cujo comprimento integral nenhuma fonte fornecida mostra (barra de progresso, contador ou a mesma cena exibida inteira em outro ponto da gravação, GDD ou código); fica fora do tempo observado: não entra no numerador nem no denominador, e reduz a cobertura
- *desempate de duração*: quando as fontes divergem sobre o comprimento integral de um mesmo trecho, vale o valor do código; sem código, o do GDD ou documento equivalente; sem ambos, a medida do vídeo; a fonte que existe e não traz dado sobre o trecho conta como ausente para esse trecho
- *sequência de diálogo sem espera*: a sequência de diálogo em que o jogo não impõe nenhuma espera antes do avanço tem comprimento integral próximo de 0 e quase não reduz o tempo ativo; a validade dessa sequência é tratada por outras diretrizes (por exemplo, D03 e D04)

**Evidência.**

- Código: Localizar cenas, animações, vídeos e sequências de texto ou diálogo, nos dados de cena e de diálogo, nas durações de linhas do tempo, clipes e animações e nos marcadores de pular cena. Para cada uma, verificar nos manipuladores de entrada ativos durante ela se o jogador tem alguma ação que altere o estado do jogo; se não tem, é trecho passivo. Calcular o comprimento integral de cada trecho passivo: a duração total da cena, ou a soma das esperas mínimas antes de cada avanço de texto, ignorando o marcador de pular. O código mede os trechos passivos e não mede o tempo total: o tempo total vem do vídeo ou da duração de jogo declarada na documentação, e sem eles nenhum tempo conta como observado. Se as fontes divergem sobre o comprimento de um trecho, vale o código, depois a documentação, depois o vídeo
  - todas as cenas, animações, vídeos e sequências de texto sem ação do jogador que altere o estado do jogo foram listados, cada um com a duração da linha do tempo, do clipe ou da animação, ou com a soma das esperas mínimas antes de cada avanço
  - o marcador de pular cena de cada trecho foi anotado, e o comprimento integral foi calculado ignorando o marcador
- Documentação: Verificar no GDD ou documento equivalente a descrição das cenas, animações, vídeos e sequências de texto sem ação do jogador, a duração declarada de cada uma e se podem ser puladas. A duração declarada é o comprimento integral, mesmo para a cena que pode ser pulada. Verificar também se o documento declara a duração de jogo de cada parte e do jogo inteiro: a das partes descritas é o tempo total quando não há vídeo, e a do jogo inteiro é o total usado na cobertura. Se as fontes divergem sobre o comprimento de um trecho, vale o código, depois a documentação, depois o vídeo
  - o documento descreve cada cena, animação, vídeo ou sequência de texto em que o jogador não tem ação que altere o estado do jogo e declara o comprimento integral de cada uma
  - o documento declara a duração prevista de jogo das partes descritas ou do jogo inteiro
- Vídeo: Assistir a toda a gravação e registrar, com início e fim, os intervalos em que a interface não oferece ao jogador nenhuma ação que altere o estado do jogo, restando apenas assistir, ler, avançar texto ou pular cena. A classificação depende do que a interface oferece, e não de o jogador agir: o intervalo em que há ações disponíveis e o jogador não as usa não é trecho passivo; o intervalo em que o jogador não age e nenhum controle ou indicação de ação é visível é trecho passivo, salvo se o código ou a documentação mostrarem ação disponível nele. Medir o comprimento integral de cada trecho: na cena ou animação exibida até o fim, pelos marcadores de tempo do vídeo; na sequência de texto, pela soma, a cada avanço, do tempo entre o texto aparecer e o jogo aceitar o avanço pela primeira vez, sem contar o tempo que o jogador gravado leva depois disso; no trecho pulado, pelo comprimento que a gravação mostra (barra de progresso, contador ou a mesma cena exibida inteira em outro ponto) ou que o código ou a documentação declaram. O tempo total é o tempo gravado fora dos trechos passivos mais a soma dos comprimentos integrais. O vídeo mostra o tempo total do jogo quando percorre o jogo inteiro. Se as fontes divergem sobre o comprimento de um trecho, vale o código, depois a documentação, depois o vídeo
  - todos os trechos passivos da gravação foram anotados com início, fim e comprimento integral; na sequência de texto, o comprimento é a soma das esperas de cada avanço
  - cada trecho pulado teve o comprimento integral determinado, ou foi registrado como de comprimento não determinado e ficou fora do tempo observado
  - o tempo das telas de abertura, do menu inicial e da tela final de reiniciar ou sair foi deixado fora do tempo gravado e dos trechos passivos

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Descrever no GDD ou documento equivalente cada cena, animação, vídeo ou sequência de texto em que o jogador não tem ação que altere o estado do jogo. Declarar o comprimento integral de cada um desses trechos, inclusive dos que podem ser pulados, e a duração prevista de jogo de cada parte
- Design: Encurtar os trechos passivos, ou dividi-los com ações do jogador que alterem o estado do jogo, começando pelos de maior comprimento integral
- Código: Reduzir a duração da linha do tempo, do clipe ou da animação, ou a soma das esperas mínimas antes de cada avanço de texto, dos trechos passivos, começando pelos mais longos. Acrescentar, nos trechos que não forem reduzidos, manipuladores de entrada que ofereçam ao jogador ação que altere o estado do jogo

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D10 de Carvalho (2020), da categoria Interação. O comportamento ativo é a condição das demais diretrizes de interação: enquanto o jogador só assiste ou lê, nenhuma delas se exerce. O valor diz à equipe de desenvolvimento quanto do tempo de jogo é de espectador, e o relatório mostra em quais cenas e textos esse tempo está. |
| Validade de representação do conceito | Para Vigotski, o conhecimento se constrói na atividade do sujeito, e não na recepção de informação pronta. Longos trechos em que o jogador só assiste ou lê o tornam espectador e interrompem a atividade que sustenta a aprendizagem. O indicador operacionaliza «comportamento ativo» como a fração do tempo de jogo em que a interface oferece ao jogador ação que altera o estado do jogo. Ele mede a oferta de ação, e não o uso: o tempo em que o jogador fica parado diante de ações disponíveis conta como ativo. Não mede a qualidade da atividade (repetir o mesmo toque conta como ativo) nem o tamanho de cada trecho passivo: dez cenas de 30 segundos e uma cena de 5 minutos dão o mesmo valor. |
| Confiabilidade da medida | O tempo ativo depende do ritmo do jogador gravado: o mesmo jogo, gravado com um jogador mais lento nas partes ativas, sai com valor mais alto. Os trechos passivos não dependem do ritmo, porque contam pelo comprimento integral. Dois avaliadores podem divergir ainda em classificar como passivo o intervalo em que a interface não deixa claro se há ação disponível, e em medir a espera de cada avanço de texto. As definições locais tratam dos dois pontos; a dependência do ritmo é limite do indicador. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo, nas partes cobertas pelas fontes. O valor só se calcula com uma fonte de tempo total: o vídeo, ou a duração de jogo declarada na documentação. Só com o código, os trechos passivos são medidos, mas nenhum tempo conta como observado. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede, segundo a segundo: trocar 1 minuto de cena por 1 minuto com ação do jogador, em uma parte de 10 minutos, sobe o valor em 10 pontos percentuais. |
| Especificidade ao programa | O valor muda sem que o jogo tenha mudado em dois casos: com o ritmo do jogador gravado, e com as partes gravadas (a gravação que para antes de uma cena longa sai com valor mais alto). Muda também, sem que nenhum trecho passivo diminua, quando as partes ativas ficam mais demoradas, por exemplo com deslocamentos mais longos. |
| Transparência metodológica na sua construção | A fórmula e as definições locais estão neste arquivo. Escolhas declaradas: mede-se a fração de tempo, e não um limite por trecho; o trecho passivo conta pelo comprimento integral, mesmo quando o jogador o pula; avançar texto e pular cena não tornam o trecho ativo; conta a oferta de ação, e não o uso; o trecho pulado de comprimento não determinado fica fora do tempo observado; a duração de um trecho tem desempate próprio entre as fontes. |
| Comunicabilidade ao público | Lê-se como «de cada 100 minutos de jogo, em tantos o jogador tem o que fazer, e não só assiste ou lê». O relatório lista os trechos passivos, com o instante e o comprimento de cada um. |
| Factibilidade operacional para sua obtenção | Com o vídeo, o custo é alto: é preciso assistir à gravação inteira e marcar cada intervalo, mas é a única fonte que dá o valor sozinha. Com o código, o custo é médio e o resultado é parcial: ele mede os trechos passivos com precisão e não dá o tempo total. Com o GDD, depende de o documento declarar durações, o que é raro. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por trecho passivo e, separando o tempo por parte do jogo, por missão ou minijogo. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D11 — Coleta de informações

- Diretriz: O jogador deve coletar informações (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada informação coletável do jogo é usada, depois de coletada, em missão ou desafio

**Cálculo.** informações coletáveis que, depois de coletadas, têm uso posterior em missão ou desafio ÷ informações coletáveis

- denominador zero: O jogo não tem informação coletável: nada que seja relativo a um objetivo de aprendizagem é obtido pelo jogador por ação própria e guardado pelo jogo, ou o GDD ou documento equivalente não lista objetivos de aprendizagem

**Cobertura.** informações coletáveis observadas ÷ informações coletáveis existentes

**Definições.**

- *informação coletável*: cada item, dado, texto, imagem ou medida, relativo a ao menos um objetivo de aprendizagem listado no GDD ou documento equivalente, que o jogador pode obter por ação própria e que o jogo guarda (inventário, diário, caderno ou painel) para consulta ou uso posterior; é relativo a um objetivo quando o GDD ou documento equivalente, ou a marcação do item no código (campo, identificador ou etiqueta de objetivo), o associa a esse objetivo; cada informação distinta conta uma vez: informações de conteúdo diferente contam em separado, ainda que sejam do mesmo tipo, e as cópias de uma mesma informação contam como uma
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *desafio*: cada missão ou minijogo
- *uso posterior*: um trecho de missão ou desafio, posterior ao momento da coleta, que só pode ser resolvido ou avançado com a posse, o valor ou o conteúdo da informação
- *escopo*: este indicador mede a coleta e o uso do que foi coletado: a organização das informações pelo jogador é medida em D36

**Evidência.**

- Código: Localizar a mecânica de coleta (inventário, diário, caderno ou painel) e listar cada item que uma ação do jogador adiciona a essas estruturas. Separar as informações coletáveis: os itens que o código marca com objetivo de aprendizagem (campo, identificador ou etiqueta) ou que o GDD ou documento equivalente, quando fornecido, associa a um objetivo. Para cada informação coletável, procurar nas missões e desafios posteriores à coleta uma condição que verifique a posse, o valor ou o conteúdo dela, e marcar se há uso posterior. O código mostra o total de informações coletáveis e decide as que não têm uso posterior
  - uma ação do jogador (interação, seleção ou resposta) adiciona o item a uma estrutura persistente do jogo
  - o item está marcado no código com um objetivo de aprendizagem, ou o GDD ou documento equivalente o associa a um
  - uma condição de missão ou desafio posterior à coleta verifica a posse, o valor ou o conteúdo da informação: há uso posterior
  - o item guardado que nenhuma fonte associa a objetivo de aprendizagem não é informação coletável e não entra na conta
- Documentação: Listar no GDD ou documento equivalente o que o jogador coleta, como o jogo guarda cada item e a que objetivo de aprendizagem cada um é relativo. Para cada informação coletável, verificar se o documento descreve a missão ou o desafio posterior que exige a posse, o valor ou o conteúdo dela. O documento mostra o total quando lista tudo o que o jogador coleta
  - o documento descreve o item coletado, onde o jogo o guarda e o objetivo de aprendizagem a que é relativo
  - o documento descreve a missão ou o desafio posterior que exige a informação: há uso posterior
  - a informação coletável cujo uso o documento não descreve conta como existente e não observada
- Vídeo: Registrar, com o instante, cada momento em que o jogador obtém um item por ação própria e o item passa a constar em inventário, diário, caderno ou painel, e cada momento posterior em que uma missão ou desafio exige a posse, o valor ou o conteúdo de um item coletado. O vídeo não decide se o item é relativo a objetivo de aprendizagem: isso vem do código ou da documentação. O vídeo mostra o uso posterior; a falta de uso no vídeo não prova que o jogo não usa a informação. Sem código ou documentação, o total de informações coletáveis é desconhecido
  - o item obtido passa a constar em inventário, diário, caderno ou painel
  - em momento posterior, uma missão ou desafio só avança com a posse, o valor ou o conteúdo do item coletado: há uso posterior
  - a informação coletável cuja coleta o vídeo mostra, sem mostrar o uso, conta como não observada
  - sem GDD ou documento equivalente e sem código entre as fontes, nenhum item pode ser classificado como informação coletável: nenhuma unidade é listada, e o total é desconhecido, e não zero

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente o que o jogador coleta, como o jogo o guarda e a qual objetivo de aprendizagem cada informação é relativa. Registrar, para cada informação coletável, a missão ou o desafio posterior que exige a posse, o valor ou o conteúdo dela
- Design: Incluir, para cada informação coletável que não tem uso posterior, uma condição em missão ou desafio posterior à coleta que exija a posse, o valor ou o conteúdo dela. No jogo sem informação coletável, definir ao menos uma informação relativa a um objetivo de aprendizagem que o jogador obtenha por ação própria e que o jogo guarde em inventário, diário, caderno ou painel
- Código: Fazer uma ação do jogador adicionar cada informação a uma estrutura persistente (inventário, diário, caderno ou painel) e marcar o item guardado com o objetivo de aprendizagem a que se relaciona (campo, identificador ou etiqueta). Acrescentar a uma condição de missão ou desafio posterior à coleta a verificação da posse, do valor ou do conteúdo de cada informação coletável

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D11 de Carvalho (2020), da categoria Interação. Coletar é o que faz o jogador buscar o conteúdo em vez de recebê-lo pronto. O valor diz à equipe de desenvolvimento quais informações o jogo manda coletar e depois não usa, e ao professor quanto do que o aluno reúne no jogo volta a ser exigido dele. |
| Validade de representação do conceito | Em Vigotski, as funções psicológicas superiores, como a memória e a atenção voluntárias, se desenvolvem com apoio de instrumentos e signos externos, e registros guardados funcionam como esse apoio. A coleta é o ato pelo qual o jogador se apropria desses signos e instrumentos: sem ela o conteúdo é entregue pronto pelo jogo, e não construído pelo jogador. Coletar informação que será necessária mais tarde obriga o jogador a selecionar, reter e relacionar dados em vez de reagir ao que está na tela. O indicador operacionaliza «coletar informações» como a fração das informações coletáveis que o jogo volta a exigir. Ele não mede quantas informações o jogo oferece, se o jogador de fato as coleta nem se ele as compreende. O que o jogador coleta sem relação com objetivo de aprendizagem fica fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se um item guardado é relativo a um objetivo de aprendizagem, quando a associação não está marcada no código nem escrita no documento; em contar como uma ou como várias as informações de um mesmo tipo (dez fichas de animais); e em decidir se um trecho posterior só avança com a informação ou apenas a menciona. As definições de informação coletável e de uso posterior tratam dos três: a de informação coletável diz que cada informação distinta conta uma vez, e as cópias da mesma contam como uma. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança o jogo que tem ao menos uma informação coletável, o que exige objetivos de aprendizagem listados no GDD ou documento equivalente, ou marcados no código. No jogo sem lista de objetivos, ou em que nada relativo a eles é coletado, o denominador é zero e o valor é 0, com o motivo registrado. Não alcança o que o jogador coleta sem relação com o conteúdo (moedas, pontos). |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada informação coletável que passa a ser exigida depois sobe o valor em 1 ÷ número de informações coletáveis. No jogo sem coleta, criar a primeira informação coletável e usá-la leva o valor de 0% a 100%. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que o jogo passe a usar mais o que o jogador coleta, quando o jogo deixa de guardar as informações que não usa: tirá-las do diário sobe o valor. O jogo com uma única informação coletável, usada, sai com 100%, igual ao jogo com vinte, todas usadas; por isso o relatório mostra o numerador e o denominador. |
| Transparência metodológica na sua construção | A fórmula e a definição de uso posterior estão neste arquivo, e a de informação coletável, em catalog/definicoes.yaml. Escolhas declaradas: só conta a informação relativa a objetivo de aprendizagem; coletar sem usar depois não conta no numerador; toda informação coletável pesa igual; a falta de uso no vídeo ou no documento não prova que o jogo não usa a informação, e só o código decide que ela não é usada. |
| Comunicabilidade ao público | Lê-se como «de cada 100 informações sobre o conteúdo que o jogador pode coletar, tantas voltam a ser exigidas em missão ou desafio». O relatório lista as informações usadas e as não usadas, com a prova de cada uma. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso listar o que entra no inventário ou no diário e procurar onde cada item é verificado depois. Com o GDD, o custo é baixo quando o documento lista o que se coleta e para quê. O vídeo sozinho não serve: não diz se o item é relativo a objetivo de aprendizagem, e só mostra o uso que o jogador gravado chegou a fazer. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por informação coletável e, agrupando, por objetivo de aprendizagem e por missão ou minijogo em que a coleta ocorre. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D12 — Construção

- Diretriz: O jogo deve fornecer mecanismos para o jogador construir coisas (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada desafio, o jogador combina dois ou mais elementos por ação própria e obtém um artefato novo que persiste no jogo

**Cálculo.** desafios em que o jogador gera, por combinação de dois ou mais elementos, um artefato novo que persiste ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *elemento*: uma peça, item, bloco, valor ou outro objeto disponível ao jogador
- *artefato novo*: um objeto, estrutura ou configuração inexistente no estado do jogo antes da combinação e identificável como unidade
- *persiste*: permanece disponível ao jogador depois de concluída a ação de combinar e só deixa de existir se o jogador o remover ou o consumir em uso posterior; o resultado que o jogo só avalia como correto ou incorreto e descarta não persiste

**Evidência.**

- Código: Localizar a lógica de combinação, criação ou montagem de objetos e verificar, para cada missão e minijogo, se ela está disponível ao jogador e se o resultado é registrado no estado do jogo. Marcar o desafio em que uma ação do jogador combina dois ou mais elementos e gera um artefato novo que persiste. O código mostra o total de desafios e decide os desafios sem construção
  - uma ação do jogador combina dois ou mais elementos e instancia um objeto, estrutura ou configuração identificável como unidade, que não existia antes
  - o artefato criado é adicionado ao estado do jogo (espaço do jogo, inventário ou lista) e não é destruído ao fim da ação de combinar
  - o artefato só é removido por ação do jogador ou consumido em uso posterior
  - a combinação que o jogo só avalia e descarta não gera artefato que persiste: o desafio não conta no numerador
- Documentação: Verificar no GDD ou documento equivalente a mecânica de construção e em quais missões e minijogos ela está disponível: quais elementos o jogador combina, qual artefato resulta e onde ele permanece depois de criado. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento descreve quais elementos o jogador combina e qual artefato resulta da combinação
  - o documento descreve onde o artefato permanece disponível depois de criado e em que condições deixa de existir
  - o desafio descrito sem menção ao que o jogador faz nele conta como existente e não observado
- Vídeo: Registrar, com o instante, cada momento em que o jogador combina elementos, em que missão ou minijogo isso ocorre e, em momentos posteriores da gravação, se o artefato resultante continua disponível. O vídeo mostra o desafio em que há construção; a falta de construção no vídeo não prova que o desafio não a oferece, e o desafio em que o jogador gravado não constrói conta como não observado. O vídeo mostra o total de desafios quando exibe uma tela que os lista (seleção de fases, mapa ou contador), ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o jogador combina dois ou mais elementos, e um objeto, estrutura ou configuração novo, identificável como unidade, passa a existir
  - em momento posterior da gravação, o artefato continua disponível ao jogador (no espaço do jogo, no inventário ou em lista)
  - a gravação que termina logo depois da combinação não mostra se o artefato persiste: o desafio conta como não observado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada missão e minijogo, quais elementos o jogador combina e qual artefato resulta de cada combinação. Registrar onde o artefato permanece disponível depois de criado e em que condições deixa de existir
- Design: Definir, em cada desafio sem construção, ao menos uma combinação de dois ou mais elementos, feita por ação do jogador, que produza um artefato novo. Manter esse artefato disponível ao jogador depois da combinação, até que ele o remova ou o consuma
- Código: Instanciar, na ação de combinar, o objeto, estrutura ou configuração resultante como unidade. Adicionar o artefato ao estado do jogo (espaço do jogo, inventário ou lista) sem destruí-lo ao fim da ação. Removê-lo só por ação do jogador ou por consumo em uso posterior

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D12 de Carvalho (2020), da categoria Interação. Construir é a forma de interação em que o jogador produz algo que não estava no jogo, e não só manipula o que recebeu. O valor diz à equipe de desenvolvimento em que parte do jogo o jogador constrói e ao professor quanto do jogo pede produção do aluno. |
| Validade de representação do conceito | Em Vigotski, a atividade humana é mediada por instrumentos, e construir é agir sobre objetos com esses instrumentos para produzir um artefato que o sujeito pode examinar e usar depois (mediação por instrumentos). O indicador operacionaliza «mecanismos para o jogador construir coisas» como o desafio em que a combinação de elementos gera um artefato novo que persiste, e mede em que fração dos desafios isso ocorre. Ele não mede a complexidade do que se constrói, a liberdade de criação (um encaixe com solução única conta, se o resultado persiste) nem a relação do artefato com o conteúdo. A construção oferecida fora de missão e de minijogo, em modo livre, fica fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se o resultado da combinação é um artefato novo, identificável como unidade, ou só a mudança de estado de um objeto que já existia; em decidir se ele persiste, quando some ao fim do desafio; e na contagem dos desafios. As definições locais de artefato novo e de persiste tratam dos dois primeiros. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo e todas as missões e minijogos: o jogo sem mecânica de construção sai com 0%, porque não existe «não se aplica» por falta de recurso. Não alcança a construção oferecida fora dos desafios (editor ou modo livre no menu). |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que ganha construção com artefato que persiste sobe o valor em 1 ÷ número de desafios. Tornar persistente o resultado de uma combinação que hoje é descartada tem o mesmo efeito. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que o jogador construa mais, quando o jogo é dividido em mais ou em menos missões. Não distingue o desafio com uma só combinação do desafio todo feito de construção, nem o jogo que repete a mesma montagem em todas as fases do jogo com mecânicas de construção variadas. |
| Transparência metodológica na sua construção | A fórmula e as definições de elemento, artefato novo e persiste estão neste arquivo. Escolhas declaradas: a diretriz fala de um recurso do jogo, e o indicador o conta por desafio, de modo que a pergunta passa de «o jogo tem construção?» para «em que fração do jogo ela aparece?»; a combinação cujo resultado não persiste não conta; basta uma combinação no desafio; todo desafio pesa igual. |
| Comunicabilidade ao público | Lê-se como «em tantos de cada 100 desafios do jogo, o jogador constrói algo que continua existindo depois». O relatório lista os desafios com construção e os sem, com a prova de cada um. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo a médio: a lógica de combinação fica em poucos pontos, e resta ver em quais missões e minijogos ela está ativa. Com o GDD, depende de o documento descrever a mecânica por missão. Com o vídeo, só se confirma o desafio em que o jogador gravado construiu, e a persistência exige que a gravação continue depois da combinação. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D13 — Missões em grupo

- Diretriz: O jogo permite o desenvolvimento de tarefas e missões em grupo (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada missão, dois ou mais jogadores diferentes podem realizar ações previstas para ela, na mesma sessão ou em sessões diferentes

**Cálculo.** missões em que dois ou mais jogadores podem atuar ÷ missões

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** missões observadas ÷ missões existentes

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *jogador*: uma pessoa que joga; personagem não jogável não conta
- *missão em que dois ou mais jogadores podem atuar*: o jogo oferece meio de dois ou mais jogadores diferentes entrarem na mesma missão (sessão, sala, convite, segundo controle ou registro compartilhado) e aceita ações previstas de cada um sobre o mesmo estado da missão, na mesma sessão ou em sessões diferentes; a missão conta mesmo quando também pode ser concluída por um só jogador; não conta a missão em que o outro jogador só assiste, nem a que só compara os resultados de jogadores que jogaram em separado (a competição é medida em D26)
- *escopo*: este indicador mede só se a missão admite a ação de mais de um jogador: a missão que só se conclui com a ação de cada um, o objetivo compartilhado e a interdependência das ações são medidos em D27

**Evidência.**

- Código: Localizar o que permite a entrada de mais de um jogador (sessão, sala, convite, segundo controle ou registro compartilhado) e, em cada missão, verificar se o código aceita ações de mais de um identificador de jogador sobre o mesmo estado da missão. Marcar a missão em que dois ou mais jogadores podem atuar. O código mostra o total de missões e decide as missões em que só um jogador pode atuar
  - existe sessão, sala, convite, segundo controle ou registro compartilhado que aceita dois ou mais jogadores diferentes na mesma missão
  - a missão lê ou registra ações de dois ou mais identificadores de jogador sobre o mesmo estado: conta, mesmo que a condição de conclusão se satisfaça com a ação de um só
  - o segundo jogador entra na missão, mas o código não aceita nenhuma ação dele: só assiste, e a missão não conta no numerador
  - não há identificador de jogador nem estado compartilhado entre jogadores: nenhuma missão conta no numerador
- Documentação: Listar no GDD ou documento equivalente as missões e, em cada uma, se o documento prevê a entrada de dois ou mais jogadores e ações para cada um. Marcar a missão em que o documento descreve ações de dois ou mais jogadores, mesmo quando ela também pode ser jogada por um só. O documento que declara o jogo como de um só jogador decide todas as missões. O documento mostra o total quando lista todas as missões
  - o documento descreve, na missão, ações previstas para dois ou mais jogadores
  - o documento diz que a missão pode ser jogada sozinho ou em grupo: conta
  - o documento declara o jogo, ou a missão, como de um só jogador: não conta no numerador
- Vídeo: Registrar, com o instante, cada missão que aparece no vídeo, quantos jogadores diferentes atuam nela e as ações de cada um, na mesma gravação ou em gravações distintas. A missão em que o vídeo mostra dois ou mais jogadores atuando conta. O vídeo com um só jogador não prova, sozinho, que a missão não admite outro: a missão só fica decidida como de um só jogador quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1) e nenhuma tela do caminho (menu, seleção de modo, sala ou convite) oferece a entrada de outro jogador; fora disso, a missão fica não observada
  - dois ou mais jogadores diferentes atuam na mesma missão: conta
  - a gravação vai do início ao fim do jogo com um só jogador, e nenhuma tela oferece a entrada de outro jogador: não conta no numerador
  - a missão de que o vídeo mostra só um trecho, ou a gravação que não mostra o menu e as telas de entrada, deixa a missão não observada

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada missão, se dois ou mais jogadores podem atuar nela, como o segundo jogador entra e as ações previstas para cada um
- Design: Definir, em cada missão em que só um jogador pode atuar, a entrada de ao menos um segundo jogador e as ações previstas para ele, na mesma sessão ou em sessões diferentes, sem retirar a possibilidade de jogar sozinho
- Código: Criar sessão, sala, convite ou registro compartilhado que aceite dois ou mais jogadores na mesma missão. Fazer cada missão ler e registrar as ações de cada identificador de jogador sobre o mesmo estado

**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D06 ou D07.

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D13 de Carvalho (2020), da categoria Interação. A missão em grupo é o lugar em que os jogadores agem juntos dentro do jogo, e não só conversam. O valor diz à equipe de desenvolvimento que parte do jogo pode ser jogada em grupo e ao professor em quanto do jogo os alunos podem trabalhar juntos. |
| Validade de representação do conceito | Em Vigotski, a interação social é a origem das funções psicológicas superiores, e uma missão em que mais de um jogador pode agir cria a situação em que a zona de desenvolvimento proximal entre pares pode se formar. A interação também ocorre por comunicação entre jogadores (D06, D07) e fora do jogo. O indicador operacionaliza «permite o desenvolvimento de tarefas e missões em grupo» como a missão em que dois ou mais jogadores podem atuar. A diretriz diz «permite», e o indicador conta a missão que admite o grupo, mesmo quando ela também pode ser concluída por um só jogador. Ele não mede se os jogadores de fato jogam em grupo, a qualidade da colaboração, nem se a missão depende da ação de cada um, que é de D27. |
| Confiabilidade da medida | No código, a entrada de um segundo jogador e a leitura das ações dele são verificáveis, e a divergência esperada é pequena. Dois avaliadores podem divergir em decidir se o segundo jogador atua ou só assiste, quando o documento é vago, em decidir pelo vídeo que nenhuma tela oferece a entrada de outro jogador, e na contagem das missões. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador, que sai com 0%: não existe «não se aplica» por falta de recurso. Alcança as missões, e não os minijogos. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada missão que passa a admitir a ação de dois ou mais jogadores sobe o valor em 1 ÷ número de missões. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que haja mais trabalho em grupo, quando o jogo é dividido em mais ou em menos missões. Como basta a missão admitir um segundo jogador, o valor não distingue a missão em que o grupo é opcional da missão que só se conclui em grupo; essa diferença aparece em D27. Um modo de dois jogadores acrescentado a todas as missões leva o valor de 0% a 100% de uma vez. |
| Transparência metodológica na sua construção | A fórmula e as definições de jogador e de missão em que dois ou mais jogadores podem atuar estão neste arquivo. Escolhas declaradas: conta a missão que admite o grupo, e não só a que o exige; o jogador que só assiste não conta; a ação dos jogadores pode ser na mesma sessão ou em sessões diferentes; toda missão pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 missões do jogo, tantas podem ser jogadas por dois ou mais jogadores». O relatório lista as missões que contam e as que não contam, com a prova de cada uma. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: a ausência de identificador de jogador e de estado compartilhado decide todas as missões, e, havendo multijogador, basta ver em cada missão se as ações de mais de um jogador são aceitas. Com o GDD, depende de o documento dizer quem pode jogar cada missão. Com o vídeo, a gravação com dois ou mais jogadores mostra a missão que conta; a gravação com um só jogador só decide quando percorre o jogo inteiro e mostra as telas de entrada. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D14 — Comentários para outros

- Diretriz: O jogador deve conseguir inserir comentários no jogo que ficarão disponíveis para outros jogadores (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogador escreve um comentário associado a um local ou objeto do jogo, e o jogo o exibe a outro jogador, em sessão posterior, quando este alcança esse local ou objeto

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 2

- componente `exibido_a_outro`: o comentário escrito por um jogador é guardado pelo jogo e exibido a outro jogador em sessão posterior
- componente `ligado_a_local`: o comentário está associado a um local ou objeto do jogo e é exibido quando o outro jogador alcança esse local ou objeto, e não em lista geral
- por que componentes: O recurso de comentários é do jogo inteiro: existe ou não existe, e não varia de uma missão para outra. Contado por missão, o valor seria sempre 0% ou 100%. Os dois componentes separam o que a diretriz pede (o comentário ficar disponível para outros jogadores) do que faz dele mediação situada (estar no lugar a que se refere), e o valor assume 0%, 50% ou 100%

**Cobertura.** componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código permite afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *comentário*: um texto digitado pelo jogador
- *outro jogador*: um jogador com perfil ou conta diferente do autor
- *sessão posterior*: uma sessão iniciada depois do término da sessão em que o comentário foi escrito
- *escopo*: este indicador mede o comentário que fica no jogo para outros jogadores: a troca de mensagens e registros entre jogadores, com ou sem local associado, é medida em D07

**Evidência.**

- Código: Localizar a escrita e a leitura de comentários: o campo em que o jogador digita, onde o texto é guardado e em que condição é exibido. O código decide os dois componentes, como presentes ou como ausentes
  - existe campo de entrada que grava o texto digitado com o identificador do autor, e o comentário é guardado fora do estado da sessão (arquivo, banco de dados ou servidor)
  - o jogo lê e exibe comentários de autores com perfil diferente do jogador atual: o primeiro componente está presente
  - o comentário é gravado com identificador de local ou objeto, e a leitura ocorre quando o jogador alcança esse local ou objeto: o segundo componente está presente
  - a leitura não filtra por local ou objeto e exibe os comentários em lista geral: o primeiro componente está presente e o segundo, ausente
  - não há escrita de comentário, ou o comentário não sobrevive ao fim da sessão: os dois componentes estão ausentes
- Documentação: não é fonte deste indicador
- Vídeo: Usar duas gravações: uma em que um jogador escreve o comentário e outra, de sessão posterior e com perfil diferente, em que outro jogador o vê. Registrar, com o instante, onde o comentário é escrito e onde e quando é exibido. O vídeo mostra componente presente; sozinho, não permite afirmar que um componente está ausente
  - na primeira gravação, o jogador digita um comentário
  - na segunda gravação, de sessão posterior e com perfil diferente, o comentário é exibido: o primeiro componente está presente
  - na segunda gravação, o comentário aparece quando o jogador alcança o local ou objeto em que foi escrito: o segundo componente está presente

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: não se aplica
- Design: Prever que o jogador escreva comentários associados a um local ou objeto do jogo. Definir que o jogo exiba esses comentários a outro jogador, em sessão posterior, quando este alcança esse local ou objeto
- Código: Acrescentar um campo de entrada de texto associado ao local ou objeto. Gravar o texto digitado com o identificador do local ou objeto e o identificador do autor. Guardar o comentário fora do estado da sessão (arquivo, banco de dados ou servidor). Ler e exibir, quando o jogador alcança o local ou objeto, os comentários associados a ele cujo autor tem perfil diferente do jogador atual

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D14 de Carvalho (2020), da categoria Interação. O comentário deixado no jogo é uma forma de um jogador ajudar outro sem que os dois estejam presentes juntos. O valor diz à equipe de desenvolvimento se o jogo guarda comentários para outros jogadores e se os mostra no lugar a que se referem. |
| Validade de representação do conceito | Em Vigotski, os signos produzidos por uma pessoa mediam a atividade de outras, e um comentário deixado num local do jogo funciona como mediação entre jogadores que nem precisam estar presentes juntos. A interação entre jogadores também ocorre em tempo real (D06) e por trocas assíncronas (D07). O indicador operacionaliza a diretriz em dois componentes: o comentário de um jogador ser exibido a outro e o comentário estar ligado a um local ou objeto. O primeiro é o que a diretriz pede; o segundo vem da leitura de que o comentário medeia quando aparece junto daquilo que comenta. Ele mede o recurso que o jogo oferece; não mede se os jogadores comentam nem o que escrevem. |
| Confiabilidade da medida | Os dois componentes são verificáveis no código, e a divergência esperada é pequena. Dois avaliadores podem divergir em decidir se um comentário preso a uma missão ou a uma fase inteira, e não a um ponto dela, está ligado a um local, e, só com vídeo, em decidir se o texto exibido veio de outro jogador ou do próprio jogo. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao que não guarda nada entre sessões nem tem perfis de jogador, que sai com 0%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. |
| Sensibilidade às ações previstas | O valor só assume 0%, 50% e 100%. Responde às duas mudanças que a diretriz pede (guardar comentários e exibi-los a outros jogadores; ligá-los a um local ou objeto) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor só muda quando um dos dois componentes muda. Não distingue o jogo em que se comenta em qualquer lugar do jogo em que só um objeto aceita comentário, nem diz se há moderação do que é escrito. |
| Transparência metodológica na sua construção | Os dois componentes e a justificativa da forma estão neste arquivo. Escolhas declaradas: o comentário exibido em lista geral, sem local associado, vale metade; o comentário é texto digitado, e não frase pronta; a exibição conta só em sessão posterior e para jogador de outro perfil; a documentação não é fonte deste indicador; o vídeo sozinho não prova ausência. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 2 componentes dos comentários para outros jogadores»: 0% é sem comentários, 50% é comentário exibido em lista geral, 100% é comentário exibido no local ou objeto a que se refere. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta procurar onde o texto do jogador é gravado e lido, e a ausência de persistência decide os dois componentes. Com o vídeo, o custo é alto: são precisas duas gravações, de sessões e perfis diferentes, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos dois componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D15 — Ferramentas de comunicação

- Diretriz: O jogo deve estimular a interação entre jogadores por diversas ferramentas de comunicação (Carvalho (2020), Quadro 3)
- Categoria: Interação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogo oferece aos jogadores os quatro tipos de ferramenta de comunicação: texto em tempo real, voz em tempo real, comunicação assíncrona e sinais predefinidos

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 4

- componente `sincrona_texto`: comunicação síncrona por texto: ferramenta em que o jogador digita e outro jogador recebe em tempo real
- componente `sincrona_voz`: comunicação síncrona por voz: ferramenta em que o jogador fala e outro jogador ouve em tempo real
- componente `assincrona`: comunicação assíncrona: ferramenta em que o jogador digita ou grava conteúdo que outro jogador lê ou ouve em sessão posterior
- componente `sinais`: sinais predefinidos: ferramenta em que o jogador escolhe conteúdo em lista fechada oferecida pelo jogo, sem digitar nem falar, como emotes, marcadores e frases prontas (chat rápido, roda de frases)
- por que componentes: As ferramentas de comunicação são recursos do jogo inteiro: cada uma existe ou não existe, e não varia de uma missão para outra. A lista fixa de quatro tipos dá o denominador que a diretriz não dá («diversas ferramentas»), e o valor assume 0%, 25%, 50%, 75% ou 100%

**Cobertura.** componentes decididos ÷ 4; o componente está decidido quando o código ou a documentação o mostram presente ou permitem afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *ferramenta de comunicação*: um recurso do jogo pelo qual um jogador envia conteúdo a outro jogador
- *classificação da ferramenta*: cada ferramenta conta em um só componente: a de lista fechada é sinais predefinidos, em tempo real ou não; das demais, a que é lida ou ouvida em sessão posterior é assíncrona, e a de tempo real é de texto ou de voz, conforme o meio; duas ferramentas do mesmo componente, como um chat geral e um chat privado, ou um chat rápido e uma roda de frases, contam uma vez
- *escopo*: este indicador conta os tipos de ferramenta: a existência do canal síncrono e o conteúdo livre nele são medidos em D06, e a leitura e a escrita de mensagens assíncronas, em D07; a ferramenta conta aqui mesmo quando só preenche parte dos componentes de D06 ou de D07

**Evidência.**

- Código: Localizar os módulos de comunicação entre jogadores (chat de texto, voz, mensagens persistidas, sinais predefinidos) e classificar cada um em um dos quatro componentes: o módulo em que o jogador escolhe conteúdo de lista fechada, incluindo chat rápido e roda de frases, é sinais predefinidos; dos demais, o que guarda conteúdo para sessão posterior é comunicação assíncrona, e o de tempo real é de texto ou de voz, conforme o jogador digite ou fale. O código decide os quatro componentes, como presentes ou como ausentes
  - existe módulo que envia conteúdo de um jogador a outro jogador
  - cada módulo foi classificado em um só componente, pelo conteúdo (lista fechada ou não), pela temporalidade (tempo real ou sessão posterior) e pelo meio (texto ou voz)
  - o componente sem nenhum módulo correspondente está ausente
  - não há código de rede nem de troca de conteúdo entre jogadores: os quatro componentes estão ausentes
- Documentação: Verificar no GDD ou documento equivalente a lista de ferramentas de comunicação entre jogadores e classificar cada uma em um dos quatro componentes, pela mesma regra: lista fechada é sinais predefinidos; conteúdo lido ou ouvido em sessão posterior é comunicação assíncrona; tempo real é texto ou voz. O documento que lista todas as ferramentas, ou que declara o jogo como de um só jogador, permite afirmar ausentes os componentes sem ferramenta
  - o documento descreve cada ferramenta de comunicação, o meio dela e se a entrega é em tempo real ou em sessão posterior
  - o documento diz que a lista de ferramentas é completa, ou declara o jogo como de um só jogador
  - a ferramenta citada sem descrição do meio ou da temporalidade não decide componente
- Vídeo: não é fonte deste indicador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente cada ferramenta de comunicação entre jogadores, com o seu meio (texto, voz ou sinais predefinidos) e a sua temporalidade (tempo real ou sessão posterior)
- Design: Prever, para cada componente ausente, uma ferramenta de comunicação entre jogadores daquele tipo: texto em tempo real, voz em tempo real, conteúdo deixado para sessão posterior ou sinais predefinidos
- Código: Implementar, para cada componente ausente, um módulo que envie conteúdo de um jogador a outro no meio e na temporalidade daquele tipo: texto digitado em tempo real, voz em tempo real, conteúdo guardado para sessão posterior ou escolha em lista fechada de sinais

**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D06 ou D07.

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D15 de Carvalho (2020), da categoria Interação. Mais de um meio de comunicação dá a mais jogadores, em mais situações, a chance de se fazer entender. O valor diz à equipe de desenvolvimento quais tipos de ferramenta o jogo já tem e quais faltam. |
| Validade de representação do conceito | Em Vigotski, a linguagem é instrumento de mediação, e diferentes instrumentos semióticos (fala, escrita, sinais) dão ao jogador mais de um meio de se fazer entender e de entender o outro. Um único canal já sustenta a interação social (D06, D07); a diretriz pede diversidade. O indicador operacionaliza «diversas ferramentas de comunicação» como a fração de quatro tipos presentes no jogo: texto síncrono, voz síncrona, comunicação assíncrona e sinais predefinidos. A lista de quatro é escolha do instrumento, e não da diretriz. Ele mede a variedade oferecida; não mede se os jogadores usam as ferramentas nem se o jogo os estimula a usá-las, que é o verbo da diretriz. |
| Confiabilidade da medida | A presença de cada módulo é verificável no código, e a divergência esperada está na classificação: uma ferramenta de frases prontas muito numerosas (sinais ou texto?) e uma ferramenta que entrega em tempo real e também guarda o histórico (síncrona ou assíncrona?). A definição local de classificação da ferramenta decide pelo conteúdo, depois pela temporalidade e depois pelo meio. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador, que sai com 0%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. A comunicação feita fora do jogo fica de fora. |
| Sensibilidade às ações previstas | O valor muda em degraus de 25 pontos percentuais: cada tipo de ferramenta acrescentado sobe um degrau. Uma segunda ferramenta de um tipo que o jogo já tem não muda o valor. |
| Especificidade ao programa | O valor só muda quando o jogo ganha ou perde um tipo de ferramenta. Não distingue a ferramenta disponível em todo o jogo da disponível em uma só tela, nem a ferramenta rica da mínima (um único emote já preenche o componente de sinais). Os quatro tipos pesam igual, embora voz síncrona custe muito mais que sinais predefinidos. |
| Transparência metodológica na sua construção | Os quatro componentes, a regra de classificação e a justificativa da forma estão neste arquivo. Escolhas declaradas: o denominador é uma lista fixa de quatro tipos, definida pelo vygolint; cada ferramenta conta em um só componente; duas ferramentas do mesmo tipo contam uma vez; o vídeo não é fonte deste indicador. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 4 tipos de ferramenta de comunicação entre jogadores». O relatório diz quais tipos estão presentes e quais faltam. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta localizar os módulos de comunicação, e a ausência de rede decide os quatro componentes. Com o GDD, basta a seção de multijogador ou de comunicação. O vídeo não é fonte: não mostra o conjunto das ferramentas que o jogo oferece. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos quatro componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D16 — Pedir ajuda a jogadores

- Diretriz: O jogo deve fornecer meios do jogador solicitar ajuda de outros jogadores (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Existe uma ação explícita de pedir ajuda que encaminha a solicitação do jogador a outro jogador

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 2

- componente `acao_de_pedir`: existe ação explícita de pedir ajuda (botão, comando ou opção), distinta do chat geral
- componente `chega_a_jogador`: o pedido de ajuda chega a outro jogador, e não só ao sistema ou a personagem não jogável
- por que componentes: O pedido de ajuda é um recurso do jogo inteiro: existe ou não existe, e não varia de uma missão para outra. Contado por missão, o valor seria sempre 0% ou 100%. Os dois componentes separam haver um meio de pedir ajuda de esse meio alcançar outro jogador, e o valor assume 0%, 50% ou 100%

**Cobertura.** componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código ou a documentação permitem afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *pedido de ajuda*: a solicitação que o jogador envia pela ação explícita de pedir ajuda; sem essa ação, o segundo componente está ausente, ainda que os jogadores possam pedir ajuda pelo chat geral
- *escopo*: este indicador mede a ajuda pedida a outros jogadores: as pistas e as demonstrações que o próprio jogo oferece são medidas em D20 e D21

**Evidência.**

- Código: Localizar ação, botão ou comando de pedir ajuda e verificar para onde a solicitação é enviada: a outro jogador, ao sistema ou a personagem não jogável. O código decide os dois componentes, como presentes ou como ausentes
  - existe ação de pedir ajuda distinta do chat geral: o primeiro componente está presente
  - o manipulador de evento dessa ação envia a solicitação a outro jogador: o segundo componente está presente
  - a ação existe, mas a resposta vem só do sistema ou de personagem não jogável: o primeiro componente está presente e o segundo, ausente
  - não há ação de pedir ajuda: os dois componentes estão ausentes
- Documentação: Verificar no GDD ou documento equivalente a mecânica de pedido de ajuda: quem pede, quem recebe e o que acontece depois do pedido. O documento que descreve todos os meios de ajuda do jogo, ou que declara o jogo como de um só jogador, permite afirmar ausente o componente que ele não descreve
  - o documento descreve a ação de pedir ajuda e quem recebe o pedido
  - o documento diz que o pedido é atendido só pelo sistema ou por personagem não jogável: o segundo componente está ausente
- Vídeo: Registrar, com o instante, o momento em que o jogador aciona o pedido de ajuda e o que ocorre em seguida: se o pedido aparece para outro jogador ou se quem responde é o próprio jogo. O vídeo mostra componente presente; sozinho, não permite afirmar que um componente está ausente
  - o jogador aciona uma ação de pedir ajuda distinta do chat geral
  - o pedido aparece para outro jogador, na mesma gravação ou em gravação de outro perfil

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a ação de pedir ajuda, com quem pede, quem recebe e o que acontece depois do pedido. Registrar que a solicitação chega a outro jogador, e não só ao sistema ou a personagem não jogável
- Design: Definir uma ação de pedir ajuda, distinta do chat geral, que encaminhe a solicitação do jogador a outro jogador, e não só ao sistema ou a personagem não jogável
- Código: Acrescentar uma ação, botão ou comando de pedir ajuda distinto do chat geral. Fazer o manipulador de evento dessa ação enviar a solicitação a outro jogador, e não só ao sistema ou a personagem não jogável

**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D06 ou D07.

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D16 de Carvalho (2020), da categoria Mediação. Pedir ajuda a um colega é a forma mais direta de um jogador ser mediado por outro. O valor diz à equipe de desenvolvimento se o jogo tem um meio próprio para isso e se esse meio alcança pessoas, e não só o sistema. |
| Validade de representação do conceito | Mediação por pares é a forma mais direta da zona de desenvolvimento proximal entre jogadores, mas a mediação também é oferecida pelo próprio jogo (D17 a D21). O indicador operacionaliza «meios de solicitar ajuda de outros jogadores» em dois componentes: existir uma ação explícita de pedir ajuda e o pedido chegar a outro jogador. Ele mede o recurso que o jogo oferece; não mede se o pedido é atendido, se a ajuda recebida é boa nem se os jogadores usam o recurso. A ajuda pedida pelo chat geral, sem ação própria, e a ajuda pedida fora do jogo ficam de fora. |
| Confiabilidade da medida | Os dois componentes são verificáveis no código, e a divergência esperada é pequena. Dois avaliadores podem divergir em decidir se um botão de dica, atendido pelo sistema, é ação de pedir ajuda, e, só com vídeo, em decidir se quem responde é outro jogador ou um personagem do jogo. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador, que não passa de 50%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. |
| Sensibilidade às ações previstas | O valor só assume 0%, 50% e 100%. Responde às duas mudanças que a diretriz pede (criar a ação de pedir ajuda; encaminhar o pedido a outro jogador) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor só muda quando um dos dois componentes muda. O jogo de um só jogador com botão de ajuda atendido pelo sistema sai com 50%, embora não ofereça ajuda de outros jogadores, que é o que a diretriz pede: o primeiro componente não distingue a quem o pedido se dirige. Por isso o relatório mostra os componentes, e o aviso de consistência com D06 e D07 aponta o caso. |
| Transparência metodológica na sua construção | Os dois componentes e a justificativa da forma estão neste arquivo. Escolhas declaradas: a ação de pedir ajuda atendida só pelo sistema vale metade; o chat geral não conta como ação de pedir ajuda; o recurso é avaliado no jogo inteiro, sem contagem por missão; o vídeo sozinho não prova ausência. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 2 componentes do pedido de ajuda a outros jogadores»: 0% é sem ação de pedir ajuda, 50% é ajuda que vem só do sistema, 100% é pedido que chega a outro jogador. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta procurar a ação de ajuda e seguir para onde ela envia o pedido. Com o GDD, basta a descrição da mecânica de ajuda. Com o vídeo, é preciso que o jogador gravado peça ajuda e que a gravação mostre quem recebe o pedido, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos dois componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D17 — Feedback construtivo

- Diretriz: O jogo deve exibir feedback construtivo para as ações do jogador (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada ponto de feedback, as mensagens de feedback que o jogo exibe em resposta às ações do jogador, corretas ou incorretas, orientam a próxima ação

**Cálculo.** média, por ponto de feedback, de (mensagens de feedback do ponto que orientam a próxima ação ÷ mensagens de feedback do ponto)

- denominador zero: O jogo não exibe, em texto ou fala, mensagem em resposta a ações do jogador: não há ponto de feedback

**Cobertura.** mensagens de feedback observadas ÷ mensagens de feedback existentes, somadas em todos os pontos de feedback

**Definições.**

- *ponto de feedback*: cada tipo de interação, dentro de uma missão ou minijogo, em que o jogo exibe, em texto ou fala, mensagem em resposta a uma ação do jogador; a missão ou o minijogo com um só tipo de interação com mensagem conta como um ponto
- *mensagem de feedback*: cada texto ou fala que o jogo exibe em um ponto de feedback em resposta a uma ação do jogador, tanto quando a ação é correta quanto quando é incorreta; duas exibições são a mesma mensagem quando têm o mesmo texto ou a mesma fala, ou quando só diferem em valor que o jogo insere em um mesmo modelo de frase (nome do jogador, pontuação, número da tentativa, item citado); a sequência de legendas ou falas de uma mesma cena, exibida sem ação do jogador entre elas, conta como uma mensagem, e textos de telas ou cenas diferentes são mensagens diferentes
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *orienta a próxima ação*: a mensagem diz ao jogador o que fazer em seguida: uma ação a executar, um conteúdo a rever ou o próximo objetivo; não orienta a mensagem que só sinaliza o resultado («Correto!», «Incorreto», «Tente novamente»), nem a que só explica por que a ação estava certa ou não, sem dizer o que fazer
- *escopo*: este indicador mede só se a mensagem orienta: a variação da mensagem conforme a ação ou o histórico do jogador é medida em D18, e as modalidades da resposta e a explicação do que estava incorreto são medidas em D40

**Evidência.**

- Código: Percorrer as missões, os minijogos e os tipos de interação e localizar onde o código exibe texto ou toca fala em resposta a uma ação do jogador (tratadores de ação correta, de ação incorreta e de conclusão, tabelas de mensagens, arquivos de tradução). Cada lugar desses é um ponto de feedback. Em cada ponto, listar todas as mensagens de feedback, contando uma vez as que só diferem em valor inserido, e marcar em cada uma se orienta a próxima ação. O código mostra o total de pontos e o total de mensagens de cada ponto
  - a mensagem nomeia uma ação a executar, um conteúdo a rever ou o próximo objetivo: orienta
  - a mensagem só sinaliza ou só explica o resultado: não orienta
  - fala sem texto correspondente e sem transcrição: o conteúdo não pode ser lido, e a mensagem conta como existente e não observada
- Documentação: Localizar no GDD ou documento equivalente a especificação das mensagens exibidas em resposta às ações do jogador (tabela de feedback, roteiro de falas, descrição de cada missão ou minijogo). Listar os pontos de feedback e as mensagens de feedback descritos e marcar em cada mensagem se orienta a próxima ação. O documento só mostra o total de mensagens de um ponto quando traz a lista completa delas
  - o documento traz o texto da mensagem, e não só a menção de que há feedback
  - a mensagem descrita sem o texto («feedback positivo», «aviso de resposta incorreta») conta como existente e não observada
- Vídeo: Registrar, com o instante, cada texto ou fala que o jogo exibe em resposta a uma ação do jogador. Agrupar os registros por ponto de feedback, contar uma vez as mensagens repetidas e marcar em cada mensagem se orienta a próxima ação. O vídeo só mostra as mensagens das ações que o jogador fez: no ponto em que ele só acerta, as mensagens de ação incorreta ficam sem ser vistas. Sem código ou documentação, o total de mensagens é desconhecido
  - a mensagem aparece inteira e legível, ou a fala é audível, no trecho citado
  - a mensagem cortada pela edição ou ilegível conta como não observada; a que o próprio jogo exibe cortada, com o trecho legível suficiente para decidir se orienta, conta como observada

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada ponto de feedback, a lista das mensagens exibidas em resposta às ações do jogador e a próxima ação que cada uma indica
- Design: Definir, para cada mensagem de feedback que só sinaliza ou só explica o resultado, inclusive a de ação correta, o que ela passa a dizer ao jogador sobre o que fazer em seguida: uma ação a executar, um conteúdo a rever ou o próximo objetivo
- Código: Trocar, em cada ponto de feedback, o texto ou a fala das mensagens que só sinalizam ou só explicam o resultado por mensagens que indicam a próxima ação

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D17 de Carvalho (2020), da categoria Mediação. A mensagem em resposta à ação é uma das formas de apoio que o próprio jogo oferece, ao lado da pista (D20) e da simulação (D21). O valor diz à equipe de desenvolvimento quais mensagens reescrever e ao professor quanto o jogo orienta o aluno sem a sua ajuda. |
| Validade de representação do conceito | Para Vigotski, a criança realiza com o auxílio de outra pessoa o que ainda não realiza sozinha. Esse auxílio é de pessoas, um par ou o professor; a mensagem que o jogo exibe em resposta a uma ação é um apoio do próprio jogo, que simula esse auxílio quando diz ao jogador o que fazer em seguida, e não o substitui. A mensagem que só informa acerto ou erro dá o resultado da ação e deixa a próxima ação sem orientação. O indicador operacionaliza «feedback construtivo» como a mensagem que diz o que fazer em seguida. Ele mede se a orientação existe; não mede se ela é correta, adequada à idade ou seguida pelo jogador. O feedback sem texto nem fala (som, cor, ícone, animação) fica fora: não forma ponto de feedback. |
| Confiabilidade da medida | Três decisões podem fazer dois avaliadores divergirem: onde termina um ponto de feedback e começa outro (a definição fala em «tipo de interação»); se uma mensagem curta orienta ou só sinaliza («Tente de outro jeito»); e se duas exibições são a mesma mensagem. As definições e os sinais tratam das três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que exibe, em texto ou fala, mensagem em resposta a ação do jogador, em todas as missões e minijogos. Não alcança o jogo cujo feedback é só sonoro ou visual: nele o denominador é zero e o valor é 0, com o motivo registrado. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede. Trocar uma mensagem que só sinaliza por uma que orienta sobe o valor em 1 ÷ (mensagens do ponto × pontos de feedback). Em um jogo com 3 pontos e 2 mensagens em cada um, cada mensagem reescrita vale 17 pontos percentuais. |
| Especificidade ao programa | O valor não muda com gráficos, dificuldade ou narrativa. Muda, sem que a orientação tenha melhorado, em dois casos: quando o jogo remove uma mensagem que não orienta (apagar um «Parabéns!» sobe o valor) e quando um ponto de feedback é dividido ou fundido. Por isso a recomendação manda reescrever a mensagem, e não removê-la, e a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula, as definições de ponto de feedback e de mensagem de feedback e a regra do que orienta estão neste arquivo e em docs/regras.md. Escolhas declaradas: a mensagem de ação correta entra na conta; cada ponto vale uma fração, e não tudo ou nada; a média é por ponto, de modo que todo ponto pesa igual, tenha 2 ou 20 mensagens. |
| Comunicabilidade ao público | Lê-se como «em média, tantos por cento das mensagens de cada ponto de feedback dizem ao jogador o que fazer em seguida». O relatório mostra, por ponto, quantas mensagens orientam e quantas existem, com o texto de cada uma. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: as mensagens são textos que se listam por busca. Com o GDD, depende de o documento trazer o texto das mensagens, o que é raro. Com o vídeo, o custo é alto e a cobertura tende a ser baixa: é preciso que a gravação mostre ações corretas e incorretas em cada ponto, e o total de mensagens continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por ponto de feedback e, agrupando os pontos, por missão ou minijogo. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D18 — Feedback individualizado

- Diretriz: O jogo deve exibir feedback individualizado para as ações do jogador (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada ponto de feedback exibe feedback individualizado: a mensagem de feedback varia conforme a ação específica do jogador ou conforme o histórico dele, e não é a mesma para qualquer ação com o mesmo resultado

**Cálculo.** pontos de feedback que exibem feedback individualizado ÷ pontos de feedback

- denominador zero: O jogo não exibe, em texto ou fala, mensagem em resposta a ações do jogador: não há ponto de feedback

**Cobertura.** pontos de feedback observados ÷ pontos de feedback existentes; no vídeo, só é observado o ponto com duas ocorrências comparáveis

**Definições.**

- *ponto de feedback*: cada tipo de interação, dentro de uma missão ou minijogo, em que o jogo exibe, em texto ou fala, mensagem em resposta a uma ação do jogador; a missão ou o minijogo com um só tipo de interação com mensagem conta como um ponto
- *mensagem de feedback*: cada texto ou fala que o jogo exibe em um ponto de feedback em resposta a uma ação do jogador, tanto quando a ação é correta quanto quando é incorreta; duas exibições são a mesma mensagem quando têm o mesmo texto ou a mesma fala, ou quando só diferem em valor que o jogo insere em um mesmo modelo de frase (nome do jogador, pontuação, número da tentativa, item citado); a sequência de legendas ou falas de uma mesma cena, exibida sem ação do jogador entre elas, conta como uma mensagem, e textos de telas ou cenas diferentes são mensagens diferentes
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *desafio*: cada missão ou minijogo
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *ação específica*: o que o jogador de fato fez no ponto de feedback (a alternativa escolhida, o objeto usado, a resposta digitada ou o local acionado)
- *histórico*: o conjunto de ações anteriores do mesmo jogador, na sessão ou em sessões salvas (número de tentativas, ações corretas e incorretas anteriores)
- *feedback individualizado*: o de um ponto de feedback em que existem ao menos duas ações específicas diferentes, ou dois históricos diferentes, que levam ao mesmo resultado (ação correta ou ação incorreta) e produzem mensagens que diferem em ao menos uma informação que cita ou descreve o que o jogador fez (a resposta dada, o objeto usado, o que estava incorreto, o número da tentativa); não contam como diferença o resultado sozinho, o nome do jogador, a pontuação, sinônimos de elogio ou de reprovação que não citam a ação e a escolha de mensagem por sorteio, sem uso da ação ou do histórico
- *ocorrências comparáveis*: duas ocorrências do mesmo ponto de feedback com o mesmo resultado e com ações específicas diferentes ou números de tentativa diferentes
- *escopo*: este indicador mede só se a mensagem varia: a orientação da próxima ação é medida em D17, e a mudança do desafio conforme o desempenho e as ações do jogador, em D33 e D34

**Evidência.**

- Código: Localizar os manipuladores de evento e as funções que exibem mensagens de feedback, em texto ou fala, em resposta a ações do jogador, e listar cada ponto de feedback. Em cada ponto, verificar se a mensagem é escolhida ou montada a partir da ação específica (valor escolhido, objeto, resposta) ou do histórico (contadores de tentativas, registro de ações anteriores), e se há ao menos dois ramos, ou um texto que insere o dado da ação, que produzem mensagens diferentes para o mesmo resultado. O código mostra o total de pontos de feedback e decide os pontos sem feedback individualizado
  - a mensagem é escolhida ou montada a partir da ação específica ou do histórico, e não por sorteio nem apenas pelo resultado
  - existem ao menos duas ações específicas diferentes, ou dois históricos diferentes, com o mesmo resultado, que produzem mensagens diferentes em informação que cita ou descreve o que o jogador fez
  - o ponto exibe a mesma mensagem para qualquer ação com o mesmo resultado, ou mensagens que só diferem pelo nome do jogador, pela pontuação ou por sinônimos: não conta no numerador
- Documentação: Verificar no GDD ou documento equivalente a especificação das mensagens de feedback de cada ponto de feedback e o que seleciona cada mensagem: a ação específica, o histórico ou só o resultado. O documento mostra o total de pontos de feedback quando lista o feedback de todas as missões e minijogos
  - o documento lista, por ponto de feedback, as mensagens previstas e a ação específica ou o histórico que seleciona cada uma
  - ao menos duas ações específicas diferentes, ou dois históricos diferentes, com o mesmo resultado, têm mensagens previstas que diferem em informação que cita ou descreve o que o jogador fez
  - o ponto de feedback de que o documento só traz a mensagem, sem dizer o que a seleciona, conta como existente e não observado
- Vídeo: Registrar, com o instante, cada mensagem de feedback, a ação específica que a gerou, o resultado e o número da tentativa. Agrupar as ocorrências por ponto de feedback e identificar as ocorrências comparáveis. O ponto sem duas ocorrências comparáveis conta como não observado: a falta de variação no vídeo não prova que o jogo não varia, porque depende de o jogador gravado ter feito ações diferentes. Sem código ou documentação, o total de pontos de feedback é desconhecido
  - cada ocorrência registrada traz o instante, a ação específica, o resultado e o texto ou a fala da mensagem
  - as mensagens de duas ocorrências comparáveis diferem em informação que cita ou descreve o que o jogador fez: o ponto conta no numerador
  - duas ocorrências comparáveis recebem a mesma mensagem, ou mensagens que só diferem pelo nome do jogador, pela pontuação ou por sinônimos: o ponto não conta no numerador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada ponto de feedback, as mensagens previstas e a ação específica ou o histórico que seleciona cada uma. Registrar, em cada ponto de feedback, ao menos duas ações específicas diferentes, ou dois históricos diferentes, com o mesmo resultado, cujas mensagens previstas diferem em informação que cita ou descreve o que o jogador fez
- Design: Definir, em cada ponto de feedback, mensagens diferentes para ao menos duas ações específicas diferentes, ou dois históricos diferentes, com o mesmo resultado, que difiram em informação que cita ou descreve o que o jogador fez. No jogo sem ponto de feedback, definir ao menos uma mensagem, em texto ou fala, que o jogo exiba em resposta a uma ação do jogador
- Código: Fazer cada ponto de feedback escolher ou montar a mensagem a partir da ação específica (valor escolhido, objeto, resposta) ou do histórico (contadores de tentativas, registro de ações anteriores), e não por sorteio nem apenas pelo resultado. Acrescentar, em cada ponto de feedback, ao menos dois ramos, ou um texto que insira o dado da ação, que produzam para o mesmo resultado mensagens que diferem em informação que cita ou descreve o que o jogador fez

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D18 de Carvalho (2020), da categoria Mediação. A mensagem que leva em conta o que o jogador fez supõe que o jogo identificou a ação dele, condição para o apoio se ajustar ao jogador. O valor diz à equipe de desenvolvimento em quais pontos a mensagem é a mesma para todos e ao professor quanto o jogo responde ao que cada aluno faz. |
| Validade de representação do conceito | A mediação de que Vigotski trata é a de pessoas; o jogo oferece um apoio próprio, que a literatura descreve com o conceito de andaime, de Wood, Bruner e Ross (1976), e que não é conceito de Vigotski. Puntambekar e Hübscher (2005) observam que, em software, o andaime costuma perder o diagnóstico contínuo do aprendiz e o apoio calibrado. Uma mensagem igual para ações diferentes não mostra ao jogador que o jogo identificou o que ele fez, e não se apoia em diagnóstico da ação. O indicador operacionaliza «feedback individualizado» como o ponto de feedback em que duas ações diferentes, ou dois históricos diferentes, com o mesmo resultado, recebem mensagens que diferem no que dizem sobre a ação. Ele mede se a mensagem varia; não mede se a variação ajuda, se orienta a próxima ação (D17) nem quanto varia: duas mensagens distintas bastam para o ponto contar. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: onde termina um ponto de feedback e começa outro (a definição fala em «tipo de interação»); em decidir se a diferença entre duas mensagens cita o que o jogador fez ou é só sinônimo; e, no vídeo, em decidir se duas ocorrências são comparáveis. As definições locais de feedback individualizado e de ocorrências comparáveis tratam dos dois últimos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que exibe, em texto ou fala, mensagem em resposta a ação do jogador, em todas as missões e minijogos. Não alcança o jogo cujo feedback é só sonoro ou visual: nele o denominador é zero e o valor é 0, com o motivo registrado. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada ponto de feedback que passa a variar a mensagem conforme a ação ou o histórico sobe o valor em 1 ÷ número de pontos de feedback. Acrescentar uma terceira ou uma quarta variação a um ponto que já conta não muda o valor. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que o feedback se ajuste mais ao jogador, em dois casos: quando o jogo insere na mensagem um dado da ação sem mudar mais nada (repetir a resposta dada ou o número da tentativa já faz o ponto contar) e quando um ponto de feedback é dividido, fundido ou removido. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e as definições de ação específica, histórico, feedback individualizado e ocorrências comparáveis estão neste arquivo, e a de ponto de feedback, em catalog/definicoes.yaml. Escolhas declaradas: o ponto conta por inteiro ou não conta; bastam duas mensagens que difiram no que citam da ação; a variação pelo número da tentativa conta, embora em D17 duas exibições que só diferem nesse número sejam a mesma mensagem, porque lá se contam mensagens e aqui se compara o conteúdo; no vídeo, só o ponto com duas ocorrências comparáveis é observado. |
| Comunicabilidade ao público | Lê-se como «em tantos de cada 100 pontos de feedback do jogo, a mensagem muda conforme o que o jogador fez». O relatório lista os pontos que contam e os que não contam, com as mensagens comparadas. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso localizar cada ponto de feedback e ler como a mensagem é escolhida ou montada. Com o GDD, depende de o documento dizer o que seleciona cada mensagem, o que é raro. Com o vídeo, o custo é alto e a cobertura tende a ser baixa: é preciso que o jogador gravado faça, no mesmo ponto, duas ações diferentes com o mesmo resultado, e o total de pontos continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por ponto de feedback e, agrupando os pontos, por missão ou minijogo. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D19 — Ferramentas mentais

- Diretriz: Os desafios devem proporcionar o desenvolvimento de competências no uso das ferramentas mentais (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Os desafios do jogo, em conjunto, exigem as cinco funções psicológicas superiores avaliadas (memória, atenção voluntária, planejamento, linguagem e formação de conceitos): cada função é exigida por ao menos um desafio

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 5

- componente `memoria`: memória: ao menos um desafio exige usar, na ação pedida, informação que o jogo exibiu antes e que deixou de estar visível ou audível no momento da ação
- componente `atencao_voluntaria`: atenção voluntária: ao menos um desafio exige identificar, entre dois ou mais estímulos exibidos ao mesmo tempo (objetos, sons ou trechos de texto), o estímulo que a ação correta exige usar, sem que o jogo o destaque ou o indique
- componente `planejamento`: planejamento: ao menos um desafio exige escolher e ordenar, antes de agir, ao menos duas ações dependentes entre si (a segunda só é possível, ou só tem efeito, depois da primeira), sem que o jogo dite a sequência passo a passo
- componente `linguagem`: linguagem: ao menos um desafio exige obter de texto ou fala a informação que define qual ação o resolve (e não apenas como operar os controles), ou produzir texto ou fala que o jogo usa ou avalia
- componente `formacao_de_conceitos`: formação de conceitos: ao menos um desafio exige classificar, comparar ou agrupar objetos, situações ou exemplos segundo um conceito dos objetivos de aprendizagem, ou aplicar esse conceito a um caso novo, de modo que a ação correta depende da propriedade do conceito
- por que componentes: A diretriz fala dos desafios em conjunto («os desafios devem proporcionar»), e não de cada desafio: o jogo em que cada desafio exercita uma função diferente proporciona as cinco. Por isso a função conta para o jogo inteiro, presente quando ao menos um desafio a exige, e a lista fixa de cinco funções dá o denominador. O valor assume 0%, 20%, 40%, 60%, 80% ou 100%
- o vídeo pode decidir a ausência de um componente, nas condições da evidência de vídeo

**Cobertura.** componentes decididos ÷ 5; a função está decidida como presente quando a fonte descreve ou mostra ao menos um desafio que a exige, e como ausente quando a fonte descreve ou mostra todos os desafios do jogo, cada um a ponto de aplicar o teste, e nenhum a exige

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *função exigida*: a função é exigida por um desafio quando o desafio contém um elemento que atende ao teste do componente; a decisão olha a estrutura do desafio e não pede prova de que ele não possa ser concluído sem a operação (por tentativas repetidas, ou porque o jogo segue adiante depois da falha)
- *um elemento por função*: cada função conta por um elemento do desafio próprio dela (informação exibida e depois ocultada, estímulos simultâneos, ações dependentes, texto ou fala que define a ação, objetos ou exemplos a classificar), e, dentro de um mesmo desafio, um mesmo elemento não conta para duas funções
- *função presente*: a função exigida por ao menos um desafio do jogo; um desafio basta, e o número de desafios que a exigem não muda o valor
- *função ausente*: a função que nenhum desafio do jogo exige; a ausência só se decide quando a fonte descreve ou mostra todos os desafios, cada um a ponto de aplicar o teste da função: enquanto houver desafio não descrito nem mostrado, a função não encontrada fica por decidir
- *formação de conceitos sem lista*: quando nenhuma fonte fornecida traz a lista de objetivos de aprendizagem, o componente formação de conceitos não pode ser decidido como presente nem como ausente e fica por decidir; os outros quatro componentes são decididos normalmente

**Evidência.**

- Código: não é fonte deste indicador
- Documentação: Listar no GDD ou documento equivalente cada missão e cada minijogo. Para cada uma das cinco funções, procurar um desafio em que o documento descreve o elemento que a exige e verificar se esse elemento atende ao teste do componente; achado um, a função está presente, e a prova cita o desafio e o elemento. Não basta o documento nomear a função. A função que nenhum desafio exige só é marcada como ausente quando o documento descreve o que o jogador faz em todas as missões e em todos os minijogos; se algum desafio é citado só pelo nome, a função não encontrada fica por decidir
  - o documento descreve, em ao menos um desafio, o elemento que exige a função: informação exibida e depois ocultada, estímulos simultâneos, ações dependentes, texto ou fala que define a ação, objetos ou exemplos a classificar
  - o elemento descrito atende ao teste do componente e não é o mesmo elemento usado para outra função no mesmo desafio
  - o documento descreve todos os desafios e nenhum tem elemento que atenda ao teste: a função está ausente
  - há desafio citado só pelo nome, sem a descrição do que o jogador faz: a função não encontrada nos demais fica por decidir
- Vídeo: Assistir a cada missão e minijogo gravados e registrar, com o instante, os elementos que atendem ao teste de cada função: a informação exibida e depois oculta antes da ação em que é usada, os estímulos simultâneos sem destaque, as ações dependentes sem sequência ditada, o texto ou a fala que define a ação, os objetos ou exemplos a classificar. Para cada função, achado um desafio que a exige, marcá-la como presente, com o desafio e o instante na prova. A decisão depende da estrutura do desafio mostrada na interface, e não do desempenho do jogador gravado. O vídeo decide que a função está ausente só quando mostra todos os desafios do jogo, cada um do início à conclusão, e nenhum a exige: isso pede uma tela que liste os desafios (seleção de fases, mapa ou contador) ou a gravação que percorre o jogo do início ao fim (docs/regras.md, 3.1). Se algum desafio não aparece, ou aparece só em parte, a função não encontrada fica por decidir
  - o elemento que atende ao teste da função aparece no trecho citado, em ao menos um desafio
  - cada função marcada como presente tem um elemento próprio, diferente do de outra função no mesmo desafio
  - a gravação mostra todos os desafios do início à conclusão e nenhum tem elemento que atenda ao teste: a função está ausente
  - há desafio que o vídeo não mostra, ou de que mostra só um trecho: a função não encontrada fica por decidir

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente cada desafio e as funções psicológicas superiores (memória, atenção voluntária, planejamento, linguagem e formação de conceitos) que ele exige. Registrar, para cada função, o elemento do desafio que a exige (informação exibida e depois ocultada, estímulos simultâneos, ações dependentes, texto ou fala que define a ação, objetos ou exemplos a classificar), diferente do elemento de outra função no mesmo desafio
- Design: Definir, para cada função que nenhum desafio do jogo exige (memória, atenção voluntária, planejamento, linguagem ou formação de conceitos), ao menos um desafio com um elemento próprio dela que atenda ao teste do componente, nos termos das definições
- Código: não se aplica

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D19 de Carvalho (2020), da categoria Mediação. O desenvolvimento das funções psicológicas superiores é o que a teoria de Vigotski espera da atividade mediada, e o desafio é o lugar do jogo em que elas são exigidas. O valor diz à equipe de desenvolvimento quais das cinco funções nenhum desafio do jogo exige. |
| Validade de representação do conceito | Para Vigotski, as funções psicológicas superiores (memória mediada, atenção voluntária, pensamento em conceitos, linguagem, planejamento) se formam pelo uso de instrumentos e signos como mediadores e se desenvolvem na atividade que as exige. Um jogo cujos desafios pedem só reação imediata ou reprodução de uma resposta não exige o uso dessas ferramentas mentais. O indicador operacionaliza «competências no uso das ferramentas mentais» como a fração das cinco funções que os desafios do jogo, em conjunto, exigem, cada uma por um elemento próprio. A diretriz fala dos desafios no plural, e o indicador a lê para o conjunto: a função conta quando ao menos um desafio a exige. Ele mede o que a estrutura dos desafios exige, pelo elemento presente no desafio; não mede se o desafio pode ser concluído sem a operação (por tentativas repetidas, ou porque o jogo segue adiante depois da falha), se o jogador desenvolve a função, quantas vezes cada função é exigida ao longo do jogo, nem a relação entre as funções, que Vigotski trata como sistemas inter-relacionados. A lista de cinco funções e o teste de cada uma são convenções operacionais do vygolint. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se um elemento atende ao teste de uma função (por exemplo, se o jogo destaca o estímulo, ou se a sequência é ditada); em atribuir um mesmo elemento a uma função ou a outra; e em decidir se a fonte mostra todos os desafios, o que a marcação de ausência pede. Os testes dos componentes, a regra de um elemento por função e a definição de função ausente tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: sempre há ao menos um desafio. Alcança todas as missões e minijogos, e só as cinco funções listadas; outras funções psicológicas superiores ficam de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada função que passa a ser exigida por ao menos um desafio sobe o valor em 20 pontos percentuais. Exigir em mais desafios uma função que algum já exige não muda o valor. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade, nem com a divisão do jogo em mais ou em menos missões. Como basta um desafio por função, o valor não distingue o jogo em que uma função é exigida uma única vez do jogo em que ela é exigida em todos os desafios: um desafio isolado leva a função de ausente a presente. Também não distingue o desafio em que o elemento é indispensável do desafio em que o jogador pode contorná-lo por tentativas repetidas. Por isso o valor deve ser lido com o desafio e o elemento citados na prova de cada função. |
| Transparência metodológica na sua construção | A fórmula, os cinco componentes com o teste de cada um, a regra de um elemento por função e as definições de função presente e de função ausente estão neste arquivo. Escolhas declaradas: a lista tem cinco funções e elas pesam igual; a função conta para o jogo inteiro, e basta um desafio que a exija; a função só conta com elemento próprio; a função conta pelo elemento presente no desafio, sem prova de que ele seja indispensável para concluí-lo; a ausência só se decide com todos os desafios descritos ou mostrados; o documento que só nomeia a função, sem descrever o elemento, não conta. |
| Comunicabilidade ao público | Lê-se como «os desafios do jogo exigem tantas das cinco funções psicológicas superiores avaliadas». O relatório mostra, por função, se está presente e a prova, que cita o desafio e o elemento que a exigem. |
| Factibilidade operacional para sua obtenção | O código não é fonte deste indicador: o que o desafio exige do jogador não se lê nele com segurança. Com o GDD, o custo depende de o documento descrever os elementos de cada desafio, o que é raro. Com o vídeo, marcar uma função como presente custa pouco, porque basta um desafio que a exija; marcá-la como ausente custa mais, porque pede assistir a todos os desafios inteiros. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por função. A prova de cada função cita o desafio que a exige, mas o valor não se decompõe por desafio. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D20 — Pistas

- Diretriz: O jogo pode fornecer pista para o jogador resolver problemas (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: pode
- Aplicabilidade: —

**O que mede.** Cada desafio tem um mecanismo de ajuda que fornece pista, isto é, informação sobre como resolver o desafio que não entrega a solução completa

**Cálculo.** desafios com ao menos um mecanismo de ajuda que fornece pista ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *mecanismo de ajuda*: uma ação explícita do jogador dedicada a obter ajuda (botão ou comando de dica, interação com personagem ou objeto que só oferece ajuda) ou um disparo automático do jogo por condição acumulada (número de tentativas ou tempo sem progresso no desafio) que exibe ao jogador, durante um desafio em curso, informação sobre como resolvê-lo; a mensagem exibida em reação a uma única ação incorreta é feedback (D17) e a ajuda de outro jogador é medida em D16, e nenhuma das duas é mecanismo de ajuda
- *solução completa*: a resposta final do desafio ou a sequência inteira de ações que o conclui; a informação de um mecanismo entrega a solução completa quando, depois de exibida, concluir o desafio só exige reproduzi-la, sem nenhuma decisão do jogador (inclui reduzir as opções a uma só e inclui o jogo executar a solução)
- *pista*: a informação de um mecanismo de ajuda que não entrega a solução completa

**Evidência.**

- Código: Percorrer cada missão e cada minijogo e localizar botões ou comandos de dica, personagens ou objetos de ajuda e disparos automáticos por contagem de tentativas ou por tempo (contadores de tentativas, temporizadores de inatividade). Para cada mecanismo, ler a informação exibida (texto, imagem, destaque, execução de ações) e verificar se, depois dela, concluir o desafio ainda exige decisão do jogador, ou se a informação é a resposta final ou executa a solução (por exemplo, exibe o valor guardado como gabarito, destaca a única opção restante ou aciona as ações finais). Marcar cada desafio como tendo ou não mecanismo que fornece pista. O código mostra o total de desafios e decide também o desafio sem mecanismo de ajuda
  - o desafio tem mecanismo de ajuda, acionado pelo jogador ou disparado pelo jogo por tentativas ou por tempo
  - depois da informação exibida, concluir o desafio ainda exige decisão do jogador: é pista
  - a informação exibida é a resposta final, reduz as opções a uma só ou executa a solução: não é pista
  - o desafio sem nenhum mecanismo de ajuda no código conta como observado e sem pista
- Documentação: não é fonte deste indicador
- Vídeo: Registrar, com o instante, em cada missão ou minijogo gravado, os momentos em que o jogador aciona um mecanismo de ajuda ou o jogo o dispara, a informação exibida e o que ocorre depois: se o desafio segue em curso e o jogador ainda precisa decidir, ou se o jogo exibe a resposta final ou executa a solução. O vídeo mostra o mecanismo que foi acionado; sozinho, não permite afirmar que um desafio não tem mecanismo de ajuda, e o desafio gravado sem ajuda acionada conta como não observado
  - o mecanismo de ajuda aparece acionado, e a informação exibida é legível ou audível no trecho citado
  - depois da informação, o desafio segue em curso e o jogador ainda decide o que fazer: é pista
  - depois da informação, o jogo exibe a resposta final ou executa a solução: não é pista

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: não se aplica
- Design: Definir, em cada desafio sem pista, um mecanismo de ajuda (botão ou comando de dica, personagem ou objeto que só oferece ajuda, ou disparo automático por número de tentativas ou por tempo sem progresso) que exiba informação sobre como resolver o desafio. Definir essa informação de modo que, depois de exibida, concluir o desafio ainda exija decisão do jogador, sem exibir a resposta final, reduzir as opções a uma só nem executar a solução
- Código: Acrescentar, em cada desafio sem pista, um botão ou comando de dica, ou um disparo automático por contador de tentativas ou por temporizador de inatividade, que exiba informação sobre como resolver o desafio. Limitar a informação exibida por esse mecanismo de modo que concluir o desafio ainda exija decisão do jogador, sem exibir o valor guardado como gabarito, destacar a única opção restante nem acionar as ações finais

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D20 de Carvalho (2020), da categoria Mediação. A pista é a forma mais direta de o jogo ajudar sem resolver pelo jogador. A diretriz tem a redação «pode»; no vygolint ela é medida como as demais, e o jogo sem pistas tem valor 0. O valor diz à equipe de desenvolvimento em quais desafios o jogador fica sem ajuda ou recebe a resposta pronta. |
| Validade de representação do conceito | Na zona de desenvolvimento proximal o jogador resolve com ajuda o que ainda não resolve sozinho, e a ajuda cumpre esse papel quando indica um caminho sem realizar a tarefa por ele; uma pista que entrega a resposta substitui a atividade do jogador. O indicador operacionaliza «fornecer pista» como o desafio que tem mecanismo de ajuda cuja informação deixa uma decisão ao jogador. Ele mede a existência da pista; não mede se a pista é boa, se é graduada, nem se o jogador a usa. Outras formas de mediação (D16, D17, D18, D21 e D22) também aproximam o jogador da solução e ficam fora deste indicador. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios; em separar o mecanismo de ajuda do feedback a uma ação incorreta (D17); e em decidir se, depois da informação, ainda resta decisão ao jogador. As definições de mecanismo de ajuda, pista e solução completa tratam dos dois últimos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: sempre há ao menos um desafio. Alcança a ajuda dada pelo próprio jogo durante o desafio; a ajuda de outro jogador (D16), do professor (D22) e a que está fora do jogo ficam de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que ganha uma pista sobe o valor em 1 ÷ número de desafios. Trocar a ajuda que entrega a solução por uma pista tem o mesmo efeito. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Não distingue o desafio com uma pista do desafio com várias pistas graduadas, nem a pista útil da pista vaga. Muda, sem que as pistas tenham mudado, quando o jogo é dividido em mais ou em menos missões; por isso a comparação entre versões deve olhar o numerador e o denominador. |
| Transparência metodológica na sua construção | A fórmula e as definições de mecanismo de ajuda, pista e solução completa estão neste arquivo. Escolhas declaradas: a diretriz «pode» é calculada como as demais; o desafio conta por inteiro ou não conta; a ajuda que entrega a solução completa não conta; basta um mecanismo com pista por desafio; o vídeo sozinho não prova que um desafio não tem pista. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, tantos oferecem ao jogador uma pista que não entrega a resposta». O relatório lista os desafios com pista, os sem ajuda e os em que a ajuda entrega a solução. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo a médio: botões de dica e contadores de tentativas são localizáveis, e a ausência deles decide o desafio. O GDD não é fonte deste indicador. Com o vídeo, só se vê a ajuda que o jogador gravado acionou, e a cobertura tende a ser baixa. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D21 — Simulações

- Diretriz: O jogo pode fornecer simulações de formas para resolver o problema (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: pode
- Aplicabilidade: —

**O que mede.** Cada desafio tem uma simulação de uma forma de resolvê-lo que não substitui a ação do jogador, isto é, depois dela o desafio continua a ser resolvido pelas ações do jogador

**Cálculo.** desafios com ao menos uma simulação que não substitui a ação do jogador ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *forma de resolver o desafio*: uma sequência de ações que leva do estado inicial ao objetivo do desafio
- *simulação*: a execução, pelo próprio jogo (personagem, animação ou repetição gravada), de ao menos uma ação de uma forma de resolver o desafio sobre o estado do desafio, com a mudança de estado visível ao jogador, acionada pelo jogador ou exibida pelo jogo antes ou durante o desafio; a descrição por texto ou imagem estática, sem execução de ações, é pista (D20) e não é simulação, e a demonstração de como operar os controles, sem avançar o estado do desafio rumo ao objetivo, também não é simulação
- *simulação substitui a ação do jogador*: quando, ao fim dela, o jogo registra o desafio como concluído (concede conclusão, pontuação ou progresso do desafio) sem que o jogador tenha agido, ou o jogador não pode mais jogar o desafio depois dela

**Evidência.**

- Código: Percorrer cada missão e cada minijogo e localizar modos de demonstração, repetições gravadas, tutoriais animados, personagens ou rotinas que executam as ações do desafio (por exemplo, chamadas automáticas das mesmas funções que as ações do jogador executam). Para cada simulação, verificar se o estado do desafio muda durante a execução, se ao fim é chamada a rotina que registra conclusão, pontuação ou progresso do desafio e se o jogador pode jogar o desafio depois. Marcar cada desafio como tendo ou não simulação que não substitui a ação do jogador. O código mostra o total de desafios e decide também o desafio sem simulação
  - a simulação executa ao menos uma ação sobre o estado do desafio, e não apenas texto, imagem estática ou demonstração dos controles
  - ao fim da simulação, o código não chama a rotina que registra conclusão, pontuação ou progresso do desafio, e o jogador pode jogar o desafio depois: não substitui a ação do jogador
  - ao fim da simulação, o desafio é registrado como concluído, ou o jogador não pode mais jogá-lo: substitui a ação do jogador
  - o desafio sem nenhuma rotina de demonstração no código conta como observado e sem simulação
- Documentação: Verificar no GDD ou documento equivalente, para cada missão e minijogo, a descrição de modo de demonstração, repetição gravada ou tutorial animado: quando é acionado, qual forma de resolver é mostrada e o que acontece com o desafio depois. Marcar cada desafio descrito como tendo ou não simulação que não substitui a ação do jogador. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos; o desafio que o documento descreve por inteiro, sem simulação, conta como observado e sem simulação
  - o documento descreve a simulação, a forma de acionamento e a ação executada sobre o estado do desafio
  - o documento diz se o jogo registra o desafio como concluído ao fim da simulação e se o jogador pode jogá-lo depois
  - a simulação citada sem dizer o que acontece com o desafio depois dela conta como existente e não observada
- Vídeo: Registrar, com o instante, cada momento em que uma simulação é exibida, em que missão ou minijogo ocorre, se o estado do desafio muda durante ela, se pontuação, conclusão ou progresso do desafio mudam ao fim dela e se o jogador passa a controlar o desafio depois. O vídeo mostra a simulação que foi exibida; sozinho, não permite afirmar que um desafio não tem simulação, e o desafio gravado sem simulação exibida conta como não observado
  - o jogo executa ao menos uma ação sobre o estado do desafio, com a mudança visível
  - ao fim da simulação, conclusão, pontuação e progresso do desafio não mudam sem ação do jogador, e ele passa a controlar o desafio
  - ao fim da simulação, o desafio aparece concluído sem que o jogador tenha agido: substitui a ação do jogador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada desafio, a simulação, a forma de acionamento e a ação executada sobre o estado do desafio. Registrar que, ao fim da simulação, o jogo não registra a conclusão do desafio e o jogador pode jogá-lo depois
- Design: Definir, em cada desafio sem simulação, uma simulação em que o próprio jogo (personagem, animação ou repetição gravada) executa ao menos uma ação de uma forma de resolver o desafio, com a mudança no estado do desafio visível ao jogador. Definir que, ao fim dessa simulação, o jogo não registre conclusão, pontuação ou progresso do desafio e que o jogador possa jogar o desafio em seguida
- Código: Acrescentar, em cada desafio sem simulação, uma rotina de demonstração que execute, chamando as mesmas funções que as ações do jogador executam, ao menos uma ação de uma forma de resolver o desafio, com a mudança no estado do desafio visível ao jogador. Fazer essa rotina terminar sem chamar a rotina que registra conclusão, pontuação ou progresso do desafio. Devolver ao jogador o controle do desafio ao fim da rotina de demonstração

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D21 de Carvalho (2020), da categoria Mediação. Mostrar uma forma de resolver é o apoio que permite ao jogador imitar o que ainda não faz sozinho. A diretriz tem a redação «pode»; no vygolint ela é medida como as demais, e o jogo sem simulações tem valor 0. O valor diz à equipe de desenvolvimento em quais desafios falta demonstração ou a demonstração joga no lugar do jogador. |
| Validade de representação do conceito | Para Vigotski, na zona de desenvolvimento proximal o aprendiz realiza por imitação, ou em colaboração, o que ainda não realiza sozinho, e ver uma forma de resolução executada é o apoio que a imitação pressupõe. Se a simulação conclui o desafio pelo jogador, a imitação não ocorre e a atividade é substituída. O indicador operacionaliza «fornecer simulações» como o desafio que tem ao menos uma execução, pelo jogo, de ação de uma forma de resolver, depois da qual o desafio continua com o jogador. Ele mede a existência da simulação; não mede se ela é clara, se mostra a melhor forma de resolver nem se o jogador a imita. Outras formas de mediação (D16 a D20 e D22) ficam fora deste indicador. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios; em separar a simulação da demonstração de controles e da pista por texto ou imagem (D20); e, só com vídeo, em decidir se o progresso do desafio mudou ao fim da simulação. As definições de simulação e de substituição da ação do jogador tratam dos dois últimos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: sempre há ao menos um desafio. Alcança a demonstração executada pelo próprio jogo; a demonstração feita pelo professor ou por outro jogador e o vídeo externo ao jogo ficam de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que ganha uma simulação que não substitui o jogador sobe o valor em 1 ÷ número de desafios. Fazer uma simulação existente deixar de concluir o desafio tem o mesmo efeito. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Não distingue a simulação de uma ação da simulação da resolução inteira, nem o tutorial do início do jogo da demonstração disponível durante o desafio. Pede simulação em todo desafio, o que nem sempre é desejável em desafios que repetem a mesma mecânica; por isso o valor deve ser lido com a lista de desafios. Muda, sem que as simulações tenham mudado, quando o jogo é dividido em mais ou em menos missões. |
| Transparência metodológica na sua construção | A fórmula e as definições de simulação, de forma de resolver e de substituição da ação do jogador estão neste arquivo. Escolhas declaradas: a diretriz «pode» é calculada como as demais; o desafio conta por inteiro ou não conta; a simulação que conclui o desafio pelo jogador não conta; a demonstração de controles não conta; o vídeo sozinho não prova que um desafio não tem simulação. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, tantos mostram ao jogador uma forma de resolver e depois devolvem o desafio a ele». O relatório lista os desafios com simulação, os sem simulação e os em que a simulação joga pelo jogador. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso localizar as rotinas de demonstração e seguir cada uma até o registro de conclusão. Com o GDD, depende de o documento descrever o que ocorre depois da simulação. Com o vídeo, só se vê a simulação que foi exibida na gravação, e a cobertura tende a ser baixa. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D22 — Professor como mediador

- Diretriz: O jogo, quando aplicado em sala de aula, cria oportunidades para o professor atuar como mediador / facilitador (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: Somente quando o jogo é aplicado em sala de aula

**O que mede.** O GDD ou documento equivalente descreve, para cada desafio, ao menos um momento de mediação do professor, e o jogo oferece ao professor um recurso de acompanhamento que mostra, por jogador ou por grupo, o resultado por desafio e ao menos um dado de dificuldade

**Cálculo.** Média de 2 razões:

- **Momentos de mediação documentados** (`momentos`): desafios com ao menos um momento de mediação descrito no GDD ou documento equivalente ÷ desafios
  - denominador zero: não ocorre (todo jogo tem ao menos uma missão)
- **Recurso de acompanhamento do professor** (`painel`): componentes presentes ÷ componentes decididos, em uma lista de 2
  - componente `resultado_por_desafio`: o recurso de acompanhamento do professor mostra, por jogador ou por grupo, o resultado por desafio
  - componente `dado_de_dificuldade`: o recurso de acompanhamento do professor mostra, por jogador ou por grupo, ao menos um dado de dificuldade
  - por que componentes: O recurso de acompanhamento é do jogo inteiro: existe ou não existe, e não varia de um desafio para outro. Contado por desafio, o valor seria sempre 0% ou 100%. Os dois componentes são os dois dados de que o professor precisa para saber onde intervir, e a parte assume 0%, 50% ou 100%

**Cobertura.** média das coberturas das duas partes: desafios observados ÷ desafios existentes, e componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código ou a documentação permitem afirmar que está ausente

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *intervenção do professor*: uma ação do professor sobre os jogadores durante a sessão, em sala de aula, dentro ou fora do jogo, presencialmente ou por qualquer canal (perguntar, explicar, orientar ou discutir o resultado); não exige canal de comunicação dentro do jogo (D06 e D07)
- *momento de mediação*: um ponto da sessão que o GDD ou documento equivalente identifica (por exemplo, ao falhar no desafio, ao concluí-lo ou em pausa indicada), com a intervenção do professor prevista nesse ponto e o objetivo de aprendizagem que a intervenção trabalha; a descrição que cita só o ponto, sem a intervenção do professor ou sem o objetivo de aprendizagem, não é momento de mediação
- *recurso de acompanhamento do professor*: uma tela, painel ou relatório (exibido no jogo ou em outra ferramenta, ou exportado em arquivo) destinado ao professor, e não ao jogador, que mostra dados por jogador ou por grupo, e não apenas agregados da turma
- *resultado por desafio*: o registro de se o jogador ou o grupo concluiu cada desafio
- *dado de dificuldade*: o número de tentativas, a lista de ações incorretas ou o tempo gasto em cada desafio
- *desafio observado na primeira parte*: o momento de mediação só existe quando está escrito; por isso, lido o GDD ou documento equivalente, todo desafio do jogo está observado: tem momento de mediação descrito ou não tem, inclusive o desafio que o documento não cita

**Evidência.**

- Código: O código só é fonte da segunda parte. Procurar telas, rotas, funções ou exportações restritas ao professor (perfil de professor, senha ou modo docente) que leiam registros por jogador ou por grupo, e listar os campos que elas exibem ou exportam. Marcar cada um dos dois componentes como presente ou ausente. O código decide os dois componentes; sem recurso de acompanhamento no código, os dois estão ausentes
  - existe tela, rota, função ou exportação com acesso restrito ao professor
  - o recurso lista dados por jogador ou por grupo, e não apenas agregados da turma
  - entre os campos há o resultado por desafio: primeiro componente presente
  - entre os campos há número de tentativas, lista de ações incorretas ou tempo gasto por desafio: segundo componente presente
  - o recurso só mostra agregados da turma: os dois componentes estão ausentes
- Documentação: Fazer dois levantamentos no GDD ou documento equivalente. Momentos de mediação: listar as missões e os minijogos e, para cada desafio, localizar os momentos de mediação descritos, verificando os três elementos de cada um (o ponto da sessão, a intervenção do professor e o objetivo de aprendizagem). Recurso de acompanhamento: localizar a descrição de tela, painel ou relatório para o professor e os campos que ele traz por jogador ou por grupo, e marcar cada componente como presente ou ausente. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos; o documento que descreve o recurso decide os dois componentes, e o que não o menciona não decide nenhum
  - o momento de mediação traz os três elementos: ponto da sessão, intervenção do professor e objetivo de aprendizagem
  - o objetivo de aprendizagem citado no momento de mediação consta da lista de objetivos de aprendizagem do documento
  - o documento descreve o recurso de acompanhamento, quem o acessa e como é acessado
  - os campos descritos são por jogador ou por grupo e incluem o resultado por desafio, um dado de dificuldade ou os dois
- Vídeo: não é fonte deste indicador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada desafio, ao menos um momento de mediação com o ponto da sessão, a intervenção do professor prevista nesse ponto e o objetivo de aprendizagem que essa intervenção trabalha, escolhido da lista de objetivos de aprendizagem do documento. Registrar o recurso de acompanhamento do professor, quem o acessa, como é acessado e os campos que traz por jogador ou por grupo, entre eles o resultado por desafio e ao menos um dado de dificuldade
- Design: Definir, para cada desafio, ao menos um ponto da sessão em sala de aula (ao falhar no desafio, ao concluí-lo ou em pausa indicada) em que o professor intervém, a intervenção (perguntar, explicar, orientar ou discutir o resultado) e o objetivo de aprendizagem que ela trabalha. Definir uma tela, painel ou relatório destinado ao professor que mostre, por jogador ou por grupo, e não apenas em agregados da turma, o resultado por desafio e ao menos um dado de dificuldade (número de tentativas, lista de ações incorretas ou tempo gasto em cada desafio)
- Código: Acrescentar uma tela, rota, função ou exportação com acesso restrito ao professor (perfil de professor, senha ou modo docente). Gravar, por jogador ou por grupo, o resultado por desafio e ao menos um dado de dificuldade (número de tentativas, lista de ações incorretas ou tempo gasto em cada desafio). Exibir ou exportar nesse recurso esses dados por jogador ou por grupo, e não apenas agregados da turma

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D22 de Carvalho (2020), da categoria Mediação, e só é calculado quando o jogo é aplicado em sala de aula. O professor é o mediador que o jogo não substitui. O valor, lido com as duas partes, diz à equipe de desenvolvimento se o material prepara a intervenção do professor e se o jogo lhe dá os dados para intervir, e diz ao professor o que ele pode esperar do jogo em aula. |
| Validade de representação do conceito | Na zona de desenvolvimento proximal, o professor é o outro mais experiente que ajusta o apoio ao que o aluno ainda não faz sozinho, e essa mediação pode ocorrer fora do jogo. Ela depende de saber o que cada aluno já faz sozinho e onde precisa de ajuda; com uma turma inteira jogando, o professor não observa cada jogador, e um registro de resultado e de dificuldade por desafio indica onde intervir. O indicador operacionaliza «criar oportunidades para o professor atuar como mediador» em duas razões de peso igual: os desafios com momento de mediação escrito e os componentes do recurso de acompanhamento. A exigência de um momento por desafio é convenção operacional do vygolint: cada desafio tem objetivo de aprendizagem e dificuldade próprios, e a intervenção descrita para um não prevê a ajuda de que outro precisa. O indicador mede o que o material e o jogo oferecem; não mede se o professor intervém nem a qualidade da intervenção. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios; em aceitar como momento de mediação uma descrição em que a intervenção ou o objetivo de aprendizagem está implícito; e em decidir se um campo do recurso é dado de dificuldade. As definições locais tratam dos dois últimos. Os componentes do recurso são verificáveis no código, e a divergência esperada neles é pequena. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança só o jogo com uso declarado em sala de aula; fora desse contexto o indicador não é calculado e não entra no índice da categoria. No jogo alcançado, a primeira parte trata de todos os desafios e a segunda, do jogo inteiro. A mediação que o professor faz sem apoio do material e do jogo fica de fora. |
| Sensibilidade às ações previstas | Cada parte responde à mudança correspondente. Escrever o momento de mediação de um desafio sobe o valor em 1 ÷ (2 × número de desafios). Cada componente acrescentado ao recurso de acompanhamento sobe o valor em 25 pontos percentuais. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. A primeira parte sobe com texto escrito no documento, sem nenhuma mudança no jogo: mede a preparação do material, e não o jogo. A média esconde a origem do valor: 50% tanto pode ser um guia completo sem recurso de acompanhamento como o contrário; por isso o relatório mostra as duas partes. |
| Transparência metodológica na sua construção | As duas razões, os dois componentes, a justificativa da forma e as definições estão neste arquivo. Escolhas declaradas: as duas partes pesam igual; pede-se um momento de mediação por desafio; o momento só conta com ponto da sessão, intervenção e objetivo de aprendizagem; o desafio que o documento não cita conta como sem momento; o recurso que só mostra agregados da turma não conta. |
| Comunicabilidade ao público | Lê-se melhor pelas partes: «tantos por cento dos desafios têm intervenção do professor prevista por escrito; o recurso de acompanhamento tem tantos dos 2 dados de que o professor precisa». O valor do indicador é a média das duas. |
| Factibilidade operacional para sua obtenção | A primeira parte só se obtém com o GDD ou documento equivalente, e o custo é baixo: basta ler o guia do professor. A segunda se obtém com o código, a custo baixo, ou com a descrição do recurso no documento. O vídeo não é fonte deste indicador. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nas duas partes e, dentro delas, por desafio e por componente. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D23 — Reflexão crítica

- Diretriz: A narrativa do jogo deve viabilizar reflexões críticas ao trabalhar os conteúdos (Carvalho (2020), Quadro 3)
- Categoria: Mediação
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Para cada objetivo de aprendizagem, a narrativa apresenta ao menos um dilema, isto é, uma situação sobre o objetivo em que o jogador toma uma posição entre ao menos duas e o jogo exibe a consequência narrativa da posição tomada

**Cálculo.** objetivos de aprendizagem tratados por ao menos um dilema ÷ objetivos de aprendizagem

- denominador zero: O GDD ou documento equivalente não lista objetivos de aprendizagem: não há objetivo de aprendizagem a contar

**Cobertura.** objetivos de aprendizagem observados ÷ objetivos de aprendizagem existentes

**Definições.**

- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *narrativa*: a sequência de eventos, cenas, personagens e diálogos que o jogo apresenta ao jogador
- *situação trata de um objetivo de aprendizagem*: quando o texto, a fala ou a cena da situação cita ou descreve conceito, fato ou procedimento listado entre os objetivos de aprendizagem; uma situação pode tratar de mais de um objetivo e conta para cada um deles
- *posição*: uma opção ou resposta (escolhida ou digitada) do jogador, numa situação, que o jogo não avalia como certa ou errada, isto é, que não concede, retira nem condiciona pontuação, progresso ou conclusão do desafio conforme a opção ou resposta; a alternativa que o jogo avalia como certa ou errada é múltipla escolha e não é posição
- *consequência narrativa*: o evento, a fala de personagem ou a mudança na ambientação ou na história, exibido depois da posição, que retoma ou depende da posição escolhida (no código ou no GDD, um ramo diferente para cada posição; no vídeo, conteúdo exibido que cita ou responde à posição escolhida)
- *dilema*: uma situação da narrativa que trata de um objetivo de aprendizagem, em que o jogador toma uma posição entre ao menos duas e o jogo usa a posição tomada para exibir a consequência narrativa dela

**Evidência.**

- Código: Localizar os pontos da narrativa em que o jogador escolhe ou digita uma opção (menus de diálogo, escolhas de história, respostas abertas). Em cada um, verificar quais objetivos de aprendizagem a situação cita, se a escolha altera pontuação, progresso ou conclusão do desafio, e se há ramo, variável ou evento diferente para cada opção, que decide a consequência exibida. Marcar, para cada objetivo de aprendizagem da lista do GDD ou documento equivalente, se ao menos um dilema trata dele. O código percorre toda a narrativa e por isso decide também o objetivo de que nenhum dilema trata; a lista de objetivos vem do documento
  - a situação cita ou descreve conceito, fato ou procedimento de um objetivo de aprendizagem
  - a escolha não concede, retira nem condiciona pontuação, progresso ou conclusão do desafio: as opções são posições
  - a escolha do jogador é guardada ou lida pelo jogo e decide um ramo, variável ou evento diferente para cada posição, que exibe a consequência narrativa
  - a situação em que as opções são avaliadas como certas ou erradas, ou em que a consequência é a mesma para qualquer opção, não é dilema
- Documentação: Tomar a lista de objetivos de aprendizagem do GDD ou documento equivalente. Verificar na descrição da narrativa as situações em que o jogador toma posição: o objetivo de aprendizagem tratado, as posições possíveis, se alguma é avaliada como certa ou errada e a consequência narrativa prevista para cada posição. Marcar, para cada objetivo de aprendizagem, se ao menos um dilema trata dele. O documento mostra o total de objetivos de aprendizagem; o documento que descreve a narrativa inteira decide também o objetivo de que nenhum dilema trata
  - o documento descreve a situação com ao menos duas posições que o jogo não avalia como certas ou erradas
  - o documento descreve uma consequência narrativa diferente para cada posição
  - a situação descrita sem dizer o que ocorre depois de cada opção não decide o objetivo de que trata, que conta como não observado se nenhum outro dilema trata dele
- Vídeo: Registrar, com o instante, as situações da narrativa em que o jogador escolhe ou digita uma opção, as opções visíveis, o que o jogo exibe depois da escolha e o objetivo de aprendizagem que a situação cita. Marcar como tratado por dilema o objetivo de aprendizagem de cada situação que é dilema. O vídeo mostra a opção escolhida e a consequência dela, e não o que as outras opções produziriam; sozinho, não permite afirmar que nenhum dilema trata de um objetivo, e o objetivo sem dilema gravado conta como não observado. A lista de objetivos vem do GDD ou documento equivalente
  - as opções visíveis são ao menos duas, e depois da escolha o jogo não exibe sinal de certo ou errado nem muda pontuação, progresso ou conclusão do desafio
  - o conteúdo exibido depois da escolha cita ou responde à posição escolhida
  - a situação cita ou descreve conceito, fato ou procedimento de um objetivo de aprendizagem

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente as situações da narrativa em que o jogador toma posição, cada uma com o objetivo de aprendizagem tratado. Registrar, para cada objetivo de aprendizagem, ao menos uma situação com ao menos duas posições que o jogo não avalia como certas ou erradas e uma consequência narrativa diferente para cada posição
- Design: Definir, para cada objetivo de aprendizagem sem dilema, uma situação da narrativa que cite ou descreva o objetivo e ofereça ao jogador ao menos duas opções. Definir que nenhuma dessas opções seja avaliada como certa ou errada, de modo que cada uma seja uma posição, nos termos das definições. Definir, para cada opção, uma consequência narrativa diferente (evento, fala de personagem ou mudança na história) que retome a opção escolhida
- Código: Acrescentar ou usar, para cada objetivo de aprendizagem sem dilema, um ponto da narrativa que cite ou descreva o objetivo, com menu de diálogo, escolha de história ou resposta aberta de ao menos duas opções. Remover dessa escolha qualquer efeito que conceda, retire ou condicione pontuação, progresso ou conclusão do desafio conforme a opção. Guardar em uma variável a opção escolhida pelo jogador. Acrescentar, para cada opção, um ramo ou evento que leia essa variável e exiba uma consequência narrativa diferente

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D23 de Carvalho (2020), da categoria Mediação. A reflexão crítica é o que leva o jogador de receber o conteúdo a tomar posição sobre ele. O valor diz à equipe de desenvolvimento sobre quais conteúdos a narrativa só informa e ao professor quais conteúdos o jogo põe em discussão. |
| Validade de representação do conceito | Para Vigotski, os conceitos científicos se formam quando o sujeito os opera de modo consciente e deliberado, e não quando os recebe prontos. Uma narrativa que só informa o conteúdo mantém o jogador como receptor, enquanto um dilema o obriga a tomar posição sobre o conteúdo e a ver o resultado dessa posição, o que torna o conteúdo objeto de reflexão. O indicador operacionaliza «viabilizar reflexões críticas ao trabalhar os conteúdos» como a fração dos objetivos de aprendizagem que têm ao menos um dilema. Ele mede a oportunidade de reflexão que a narrativa oferece; não mede se o jogador reflete, a qualidade do dilema nem a reflexão provocada por outros meios, como a discussão conduzida pelo professor (D22). |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se uma situação trata de um objetivo de aprendizagem; em separar a posição da alternativa avaliada como certa ou errada, quando o efeito sobre o progresso é indireto; e, só com vídeo, em decidir se o conteúdo exibido depende da posição escolhida. As definições locais tratam dos três. A lista de objetivos de aprendizagem vem do documento e não depende do avaliador. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança o jogo cujo GDD ou documento equivalente lista objetivos de aprendizagem. Sem essa lista o denominador é zero e o valor é 0, com o motivo registrado. No jogo sem narrativa, nenhum objetivo tem dilema, e o valor é 0. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada objetivo de aprendizagem que ganha um dilema sobe o valor em 1 ÷ número de objetivos de aprendizagem. Com 4 objetivos listados, cada um vale 25 pontos percentuais. |
| Especificidade ao programa | O valor não muda com gráficos ou dificuldade. Muda, sem que a narrativa tenha mudado, quando a lista de objetivos de aprendizagem do documento é alterada: fundir objetivos ou tirar da lista os que não têm dilema sobe o valor. O segundo dilema sobre o mesmo objetivo não muda o valor. Por isso a comparação entre versões deve olhar o numerador e o denominador. |
| Transparência metodológica na sua construção | A fórmula e as definições de narrativa, posição, consequência narrativa e dilema estão neste arquivo. Escolhas declaradas: a unidade é o objetivo de aprendizagem, e não a cena, porque a diretriz fala em trabalhar os conteúdos e a cena não tem delimitação estável; basta um dilema por objetivo; a escolha avaliada como certa ou errada não conta; todo objetivo pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 conteúdos que o jogo se propõe a ensinar, tantos aparecem em ao menos um dilema, em que o jogador toma posição e vê a consequência». O relatório lista os objetivos com dilema e os sem dilema, com a situação que serve de prova. |
| Factibilidade operacional para sua obtenção | Sem o GDD ou documento equivalente não há lista de objetivos, e o indicador não se calcula. Com o código, o custo é médio: é preciso localizar as escolhas da narrativa e seguir os ramos. Com o documento, depende de ele descrever a consequência de cada posição. Com o vídeo, só se vê o dilema que o jogador gravado encontrou, e a cobertura tende a ser baixa. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por objetivo de aprendizagem. Não se decompõe por missão, por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D24 — Escolha de recursos

- Diretriz: O jogador decide quais recursos utilizar (Carvalho (2020), Quadro 3)
- Categoria: Autonomia
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada desafio o jogador escolhe qual usar entre dois ou mais recursos alternativos válidos disponíveis ao mesmo tempo

**Cálculo.** desafios em que o jogador escolhe entre dois ou mais recursos alternativos válidos disponíveis ao mesmo tempo ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *recurso*: um objeto, ferramenta, item, habilidade ou abordagem (conjunto de ações) que o jogador seleciona por uma ação explícita (menu, inventário, atalho ou interação) para agir no desafio e cuja seleção muda as ações que ele executa ou o efeito delas; a escolha só de aparência (cor, avatar) não é recurso, e a alternativa de resposta de pergunta (múltipla escolha ou resposta digitada) não é recurso, pois é a própria resposta e não um meio de chegar a ela
- *recursos disponíveis ao mesmo tempo*: recursos que o jogador pode selecionar em um mesmo estado do desafio
- *recursos alternativos válidos*: dois ou mais recursos tais que cada um, usado sem os demais, permite satisfazer a mesma condição de conclusão do desafio; os recursos que só concluem o desafio combinados (chave e alavanca) não são alternativos
- *escopo*: este indicador mede a escolha do meio de agir dentro do desafio: a escolha entre desafios é medida em D03, e o acesso a conteúdo opcional, dispensável para concluir a missão, em D25

**Evidência.**

- Código: Percorrer cada missão e cada minijogo e localizar os recursos que o jogador pode selecionar (inventário, menus de ferramentas, atalhos, objetos do jogo, seleção de abordagem). Para cada recurso, seguir os manipuladores de evento e as condições que levam à conclusão do desafio, e verificar se a condição de conclusão pode ser satisfeita por mais de um recurso, cada um sozinho, e se a seleção depende de entrada do jogador. Marcar cada desafio como tendo ou não escolha entre recursos alternativos válidos. O código mostra o total de desafios e decide também o desafio sem escolha
  - dois ou mais recursos estão disponíveis no mesmo estado do desafio
  - cada um desses recursos, sozinho, leva à mesma condição de conclusão, sem exigir o uso dos demais
  - a seleção do recurso é feita por ação explícita do jogador, e não definida automaticamente pelo jogo
  - o desafio com recurso único, com recurso imposto pelo jogo, com um só recurso que conclui ou com recursos que só concluem combinados conta como observado e sem escolha
- Documentação: Verificar no GDD ou documento equivalente, para cada missão e minijogo, os recursos oferecidos ao jogador, se estão disponíveis ao mesmo tempo, se cada um permite concluir o desafio sozinho e se é o jogador quem seleciona. Marcar cada desafio descrito como tendo ou não escolha entre recursos alternativos válidos. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento descreve dois ou mais recursos disponíveis ao mesmo tempo no desafio
  - o documento diz que cada recurso permite concluir o desafio sem os demais e que o jogador seleciona o recurso
  - o desafio descrito com seus recursos, sem dizer se cada um conclui sozinho, conta como existente e não observado
- Vídeo: Registrar, com o instante, em cada missão ou minijogo gravado, os recursos que a interface oferece ao mesmo tempo, o recurso que o jogador seleciona e como o desafio termina. O vídeo mostra que dois recursos são alternativos válidos quando o mesmo desafio é concluído com recursos diferentes, na mesma gravação ou em gravações distintas. O desafio concluído com um só recurso mostra apenas que esse recurso é válido e conta como não observado, assim como o desafio em que nenhuma escolha aparece: o vídeo, sozinho, não permite afirmar que o desafio não tem escolha
  - a interface oferece dois ou mais recursos ao mesmo tempo, e o jogador seleciona um deles
  - o mesmo desafio aparece concluído com recursos diferentes

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a lista de desafios com os recursos que o jogador pode selecionar em cada um. Registrar, em cada desafio, os recursos disponíveis ao mesmo tempo, que cada um permite concluir o desafio sem os demais e que o jogador seleciona o recurso
- Design: Definir, em cada desafio sem escolha de recurso, dois ou mais recursos disponíveis ao mesmo tempo que levem, cada um sozinho, à mesma condição de conclusão do desafio, sem exigir o uso dos demais. Definir que o jogador selecione o recurso por ação explícita (menu, inventário, atalho ou interação), e não que o jogo o imponha
- Código: Acrescentar, em cada desafio sem escolha de recurso, recursos selecionáveis até que dois ou mais estejam disponíveis no mesmo estado do desafio. Alterar a condição de conclusão do desafio para que seja satisfeita por cada um desses recursos sozinho, sem exigir o uso dos demais. Determinar o recurso usado pela entrada do jogador (menu, inventário, atalho ou interação), e não por seleção automática do jogo

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D24 de Carvalho (2020), da categoria Autonomia. Decidir com que meio agir é parte de o jogador estar no centro do processo. O valor diz à equipe de desenvolvimento em quais desafios o jogo prescreve um único caminho de resolução. |
| Validade de representação do conceito | Para Vigotski a atividade humana é mediada por instrumentos, e o sujeito se apropria deles ao escolhê-los e usá-los para resolver a tarefa; quando o jogo prescreve um único recurso, a escolha do meio de ação permanece com o sistema. O indicador operacionaliza «o jogador decide quais recursos utilizar» como o desafio em que dois ou mais recursos, disponíveis ao mesmo tempo, levam cada um sozinho à conclusão, e o jogador seleciona. Ele mede a existência da escolha; não mede se os recursos diferem em estratégia ou só em aparência de uso, nem se o jogador pondera a escolha. A escolha entre desafios (D03) e a de conteúdo opcional (D25) ficam fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios; em decidir o que é recurso, sobretudo quando a alternativa é uma abordagem e não um objeto; e em confirmar que cada recurso conclui o desafio sozinho, o que no vídeo exige ver o desafio concluído de dois modos. As definições de recurso e de recursos alternativos válidos tratam dos dois últimos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: sempre há ao menos um desafio. Alcança os meios de agir dentro de cada missão e minijogo; a personalização de aparência e as alternativas de resposta de perguntas ficam de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que ganha um segundo recurso válido sobe o valor em 1 ÷ número de desafios. Tornar suficiente, sozinho, um recurso que só funcionava combinado tem o mesmo efeito. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Não distingue o desafio com dois recursos do desafio com dez, nem a alternativa que muda a estratégia da que só troca uma ferramenta por outra equivalente. Muda, sem que os desafios tenham mudado, quando o jogo é dividido em mais ou em menos missões; por isso a comparação entre versões deve olhar o numerador e o denominador. |
| Transparência metodológica na sua construção | A fórmula e as definições de recurso, de disponibilidade ao mesmo tempo e de recursos alternativos válidos estão neste arquivo. Escolhas declaradas: o desafio conta por inteiro ou não conta; bastam dois recursos; os recursos que só concluem o desafio combinados não contam; o desafio que o vídeo mostra concluído de um só modo fica não observado, e não conta contra o jogo. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, em tantos o jogador pode escolher entre dois ou mais meios de resolver». O relatório lista os desafios com escolha, com os recursos alternativos de cada um, e os desafios sem escolha. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio a alto: é preciso seguir, em cada desafio, a condição de conclusão por recurso. Com o GDD, depende de o documento dizer que cada recurso basta sozinho. Com o vídeo, só conta o desafio gravado duas vezes com recursos diferentes, e a cobertura tende a ser baixa. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D25 — Escolha de conteúdo

- Diretriz: O jogador decide, com base em seus interesses e motivações, qual conteúdo explorar (Carvalho (2020), Quadro 3)
- Categoria: Autonomia
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Para cada objetivo de aprendizagem, existe ao menos um conteúdo opcional que trata dele e que o jogador acessa por escolha própria

**Cálculo.** objetivos de aprendizagem com ao menos um conteúdo opcional acessível por escolha do jogador ÷ objetivos de aprendizagem

- denominador zero: O GDD ou documento equivalente não lista objetivos de aprendizagem: não há objetivo de aprendizagem a contar

**Cobertura.** objetivos de aprendizagem observados ÷ objetivos de aprendizagem existentes

**Definições.**

- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *caminho obrigatório (caminho da missão)*: a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *conteúdo opcional*: uma parte do jogo (missão secundária, minijogo, texto, glossário, objeto ou área) que trata de um objetivo de aprendizagem, isto é, cita ou descreve conceito, fato ou procedimento listado entre os objetivos de aprendizagem, e cujo acesso nenhum objetivo do caminho da missão em curso exige, de modo que o jogador conclui a missão sem acessá-lo; um conteúdo opcional que trata de mais de um objetivo conta para cada um deles
- *acessível por escolha do jogador*: o jogador acessa o conteúdo opcional por ação própria (menu, interação ou deslocamento), e não por disparo automático do jogo
- *escopo*: este indicador mede a escolha do que explorar além do exigido: a escolha da ordem entre missões e minijogos é medida em D03, e a escolha entre recursos para resolver, em D24

**Evidência.**

- Código: Localizar as partes do jogo acessíveis fora do caminho da missão (missões secundárias, minijogos, textos, glossários, objetos e áreas). Para cada uma, identificar o objetivo de aprendizagem de que trata, o que a libera, se o acesso é por ação do jogador e se alguma condição de conclusão da missão em curso lê o acesso a ela. Marcar, para cada objetivo de aprendizagem da lista do GDD ou documento equivalente, se ao menos um conteúdo opcional acessível por escolha do jogador trata dele. O código percorre o jogo inteiro e por isso decide também o objetivo sem conteúdo opcional; a lista de objetivos vem do documento
  - a parte do jogo cita ou descreve conceito, fato ou procedimento de um objetivo de aprendizagem
  - nenhuma condição de conclusão da missão em curso lê o acesso a essa parte: é conteúdo opcional
  - o acesso é disparado por entrada do jogador (menu, interação ou deslocamento), e não automaticamente
  - a parte fora do caminho da missão que não trata de nenhum objetivo de aprendizagem listado não é conteúdo opcional
- Documentação: Tomar a lista de objetivos de aprendizagem do GDD ou documento equivalente. Localizar as partes do jogo descritas como não exigidas pelo caminho da missão, o objetivo de que cada uma trata e a forma de acesso. Marcar, para cada objetivo de aprendizagem, se ao menos um conteúdo opcional acessível por escolha do jogador trata dele. O documento mostra o total de objetivos de aprendizagem; o documento que descreve todas as partes do jogo decide também o objetivo sem conteúdo opcional
  - o documento descreve a parte do jogo, o objetivo de aprendizagem de que ela trata e a forma de acesso
  - o documento diz que a missão se conclui sem acessar essa parte
  - a parte descrita sem dizer se a missão a exige não decide o objetivo de que trata
- Vídeo: Registrar, com o instante, os conteúdos que a interface oferece fora do caminho da missão, o objetivo de aprendizagem de que cada um trata e a forma de acesso. O vídeo mostra que um conteúdo é opcional quando mostra a missão em curso concluída sem que o jogador o tenha acessado, estando ele oferecido pela interface. Cada conteúdo opcional assim confirmado faz o seu objetivo de aprendizagem contar no numerador. O vídeo, sozinho, não permite afirmar que um objetivo não tem conteúdo opcional, e o objetivo sem conteúdo opcional confirmado na gravação conta como não observado. A lista de objetivos vem do GDD ou documento equivalente
  - a interface oferece o conteúdo e o jogador o acessa, ou pode acessá-lo, por ação própria
  - a missão em curso é concluída sem que o jogador tenha acessado o conteúdo
  - o conteúdo cita ou descreve conceito, fato ou procedimento de um objetivo de aprendizagem

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a lista de objetivos de aprendizagem e as partes do jogo que o caminho da missão não exige, cada uma com o objetivo de aprendizagem de que trata e a forma de acesso. Registrar que a missão se conclui sem acessar esses conteúdos opcionais
- Design: Incluir, para cada objetivo de aprendizagem sem conteúdo opcional, uma parte do jogo (missão secundária, minijogo, texto, glossário, objeto ou área) que trate dele, sem que nenhum objetivo do caminho da missão exija o acesso a ela. Definir que o jogador acesse cada conteúdo opcional por ação própria (menu, interação ou deslocamento), e não por disparo automático
- Código: Acrescentar, fora do caminho da missão, para cada objetivo de aprendizagem sem conteúdo opcional, uma parte do jogo (missão secundária, minijogo, texto, glossário, objeto ou área) que trate dele. Remover das condições de conclusão da missão em curso a leitura do acesso a esses conteúdos opcionais. Liberar o acesso a eles por ação do jogador (menu, interação ou deslocamento), e não por disparo automático

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D25 de Carvalho (2020), da categoria Autonomia. Escolher o que explorar deixa o interesse do jogador dirigir parte da atividade. O valor diz à equipe de desenvolvimento sobre quais conteúdos o jogo só oferece o caminho exigido e ao professor que conteúdos o aluno pode aprofundar por conta própria. |
| Validade de representação do conceito | Em Vigotski a motivação é função da atividade: o sentido que o jogador atribui ao que faz orienta sua ação, e escolher o que explorar permite que o interesse dirija a atividade em vez de ser dirigido apenas pelo jogo. A escolha de conteúdo opcional acrescenta autonomia sobre o que explorar, além da autonomia sobre os meios (D24) e sobre a ordem (D03). O indicador operacionaliza «decide qual conteúdo explorar» como a fração dos objetivos de aprendizagem que têm conteúdo opcional acessível por ação do jogador. Ele verifica a existência da escolha, e não os interesses do jogador, que variam; não mede se o conteúdo opcional é bom nem se o jogador o acessa. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se uma parte do jogo trata de um objetivo de aprendizagem; em decidir se o caminho da missão exige o acesso a ela, sobretudo só com vídeo; e em separar o acesso por ação do jogador do disparo automático. As definições de conteúdo opcional e de caminho obrigatório tratam dos três. A lista de objetivos de aprendizagem vem do documento e não depende do avaliador. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança o jogo cujo GDD ou documento equivalente lista objetivos de aprendizagem. Sem essa lista o denominador é zero e o valor é 0, com o motivo registrado. O conteúdo opcional que não trata de objetivo listado fica de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada objetivo de aprendizagem que ganha um conteúdo opcional sobe o valor em 1 ÷ número de objetivos de aprendizagem. Com 4 objetivos listados, cada um vale 25 pontos percentuais. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que o jogo tenha mudado, quando a lista de objetivos de aprendizagem do documento é alterada. Sobe também quando o jogo tira do caminho da missão um conteúdo antes exigido, o que aumenta a escolha e reduz o que todo jogador vê. O segundo conteúdo opcional sobre o mesmo objetivo não muda o valor. |
| Transparência metodológica na sua construção | A fórmula e as definições de conteúdo opcional e de acesso por escolha do jogador estão neste arquivo, e a de caminho obrigatório, em catalog/definicoes.yaml. Escolhas declaradas: a unidade é o objetivo de aprendizagem; basta um conteúdo opcional por objetivo; não se exige que dois conteúdos opcionais estejam disponíveis ao mesmo tempo; o conteúdo liberado por disparo automático não conta; todo objetivo pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 conteúdos que o jogo se propõe a ensinar, tantos têm material opcional que o jogador pode ir buscar se quiser». O relatório lista os objetivos com conteúdo opcional e os sem, com a parte do jogo que serve de prova. |
| Factibilidade operacional para sua obtenção | Sem o GDD ou documento equivalente não há lista de objetivos, e o indicador não se calcula. Com o código, o custo é médio: é preciso separar o que as condições de conclusão exigem do que não exigem. Com o vídeo, só conta o conteúdo que a gravação mostra oferecido e não exigido, e a cobertura tende a ser baixa. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por objetivo de aprendizagem. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D26 — Competição

- Diretriz: O jogo deve aproximar os jogadores pela competição (Carvalho (2020), Quadro 3)
- Categoria: Socialização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada missão, o resultado do jogador entra em uma competição com comparação visível aos jogadores

**Cálculo.** missões cujo resultado entra em uma competição com comparação visível ÷ missões

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** missões observadas ÷ missões existentes

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *desafio*: cada missão ou minijogo
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *jogador*: uma pessoa que joga, e personagem não jogável não conta
- *resultado*: uma medida que o jogo atribui a cada jogador (pontuação, tempo, posição, quantidade de itens ou de desafios concluídos) e, quando o jogo atribui a medida a uma equipe identificada (nome, cor ou número) de dois ou mais jogadores, o resultado da equipe a que o jogador pertence conta como resultado desse jogador
- *competição*: uma regra do jogo que compara os resultados de dois ou mais jogadores diferentes, na mesma sessão ou em sessões diferentes, para determinar qual tem o melhor resultado (ranking, placar ou disputa); a comparação entre o resultado do jogador e o resultado anterior dele mesmo, ou o de personagem não jogável, não é competição
- *comparação visível*: aquela em que alguma tela do jogo mostra ao jogador o resultado de ao menos um outro jogador identificado (nome, apelido ou número) junto do dele, ou a ordenação dos jogadores por resultado; quando o resultado é de equipe, é aquela em que alguma tela mostra o resultado de ao menos uma outra equipe identificada junto do da equipe do jogador, ou a ordenação das equipes por resultado
- *resultado que entra em uma competição*: o resultado que o jogo atribui ao jogador na missão é o que a competição compara, ou é somado a um resultado acumulado que a competição compara (por exemplo, a pontuação da missão somada à pontuação total de um ranking geral)
- *escopo*: este indicador mede só a comparação de resultados entre jogadores: a missão em que o jogo compara os resultados sem exibir a comparação conta no denominador e não no numerador, e a colaboração entre jogadores é medida em D27

**Evidência.**

- Código: Localizar as regras que guardam um resultado por identificador de jogador ou de equipe e as comparam (ordenação, ranking, comparação de pontuações, definição de vencedor) e as telas que leem esses resultados para exibi-los. Para cada missão, verificar se o resultado que ela atribui entra em uma dessas regras e se alguma tela exibe a comparação ao jogador. O código mostra o total de missões e decide cada uma, inclusive a que não entra em competição alguma
  - existe regra que guarda um resultado por identificador de jogador ou de equipe e compara os resultados de dois ou mais jogadores diferentes, diretamente ou por suas equipes (ordenação, placar ou definição de vencedor)
  - a comparação é entre jogadores, ou entre equipes de jogadores, e não entre o jogador e o resultado anterior dele mesmo ou o de personagem não jogável
  - o resultado da missão é o que a regra compara, ou é somado ao resultado acumulado que ela compara
  - alguma tela lê esses resultados e exibe ao jogador o resultado de ao menos um outro jogador identificado junto do dele, ou a ordenação dos jogadores por resultado; quando o resultado é de equipe, o mesmo vale para as equipes
  - a regra de comparação existe, mas nenhuma tela exibe a comparação ao jogador: a missão não conta no numerador
- Documentação: Verificar no GDD ou documento equivalente as regras de competição entre jogadores, as missões cujo resultado elas comparam e as telas descritas para exibir a comparação. O documento mostra o total de missões quando lista todas; o documento que declara o jogo como de um só jogador, sem ranking entre jogadores, permite afirmar que nenhuma missão conta no numerador
  - o documento descreve regra que compara os resultados de dois ou mais jogadores diferentes (ranking, placar ou disputa) para determinar qual tem o melhor resultado
  - o documento diz de que missões vem o resultado comparado
  - o documento descreve tela que exibe ao jogador o resultado de ao menos um outro jogador identificado junto do dele, ou a ordenação dos jogadores por resultado; quando o resultado é de equipe, o mesmo vale para as equipes
  - o documento descreve a regra de comparação e nenhuma tela que a exiba ao jogador: a missão não conta no numerador
- Vídeo: Registrar, com o instante, cada tela em que aparecem resultados de mais de um jogador e a missão de que esses resultados vêm. O vídeo mostra a tela de comparação, e não a regra que a produz: sozinho, não permite afirmar que uma missão não entra em competição, e a missão sem tela de comparação gravada conta como não observada. O vídeo mostra o total de missões quando exibe uma tela que as lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - na tela registrada, o resultado de ao menos um outro jogador identificado aparece junto do resultado do jogador gravado, ou os jogadores aparecem ordenados por resultado; quando o resultado é de equipe, o mesmo vale para as equipes
  - os nomes, apelidos ou números exibidos correspondem a jogadores, e não a personagens não jogáveis; se o vídeo não permite verificar essa correspondência, a missão conta como não observada
  - a tela exibe o resultado da missão gravada, ou um resultado acumulado a que ele foi somado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a regra que compara os resultados de dois ou mais jogadores diferentes, ou de suas equipes, para determinar qual tem o melhor resultado, e as missões cujo resultado ela compara. Registrar a tela que exibe ao jogador uma comparação visível, nos termos das definições
- Design: Definir, para cada missão cujo resultado não entra em competição, uma regra que compare esse resultado entre dois ou mais jogadores diferentes, ou entre suas equipes, e não com o resultado anterior do próprio jogador nem com o de personagem não jogável. Definir uma tela que exiba ao jogador uma comparação visível, nos termos das definições
- Código: Acrescentar, quando não existe, uma regra que guarde o resultado de cada missão por identificador de jogador ou de equipe e compare os resultados de dois ou mais jogadores diferentes, ou de suas equipes (ordenação, placar ou definição de vencedor). Acrescentar uma tela que leia esses resultados e exiba ao jogador uma comparação visível, nos termos das definições

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D26 de Carvalho (2020), da categoria Socialização. A competição é um dos dois meios que as diretrizes nomeiam para aproximar os jogadores; o outro é a colaboração (D27). O valor diz à equipe de desenvolvimento em que parte do jogo o resultado de um jogador fica visível para os outros. |
| Validade de representação do conceito | Para Vigotski a interação social é a origem das funções psicológicas superiores, e na competição o resultado de outro jogador serve de referência para o próprio, o que aproxima os jogadores sem que um precise ajudar o outro. A competição produz comparação, e não necessariamente mediação por pares, que ocorre de modo mais direto na colaboração (D27) e na comunicação entre jogadores (D06, D07). O indicador operacionaliza «aproximar pela competição» como a missão cujo resultado é comparado entre jogadores diferentes e exibido a eles. Ele mede se a comparação existe e é visível; não mede se os jogadores a consultam, se ela os aproxima de fato nem se a competição é saudável para a turma. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se o resultado de uma missão entra no resultado acumulado de um ranking geral; em distinguir, só com vídeo, nomes de jogadores de nomes de personagens não jogáveis; e na contagem das missões. As definições locais e a de missão tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador sem ranking, que sai com 0%: não existe «não se aplica» por falta de recurso. Alcança todas as missões, e não os minijogos jogados à parte delas. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada missão cujo resultado passa a entrar em uma comparação visível sobe o valor em 1 ÷ número de missões. Um ranking geral que soma a pontuação de todas as missões leva o valor de 0% a 100% de uma vez. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Como basta o resultado da missão ser somado a um ranking geral, o valor tende a 0% ou a 100%, e distingue pouco o jogo com um placar ao fim de cada missão do jogo com um único ranking geral. Dividir ou fundir missões muda o valor sem que a competição tenha mudado. |
| Transparência metodológica na sua construção | A fórmula e as definições de resultado, competição e comparação visível estão neste arquivo. Escolhas declaradas: a missão em que o jogo compara sem exibir não conta; o resultado somado a um ranking geral conta para a missão de que veio; a comparação com o próprio resultado anterior ou com personagem não jogável não é competição; toda missão pesa igual. |
| Comunicabilidade ao público | Lê-se como «em tantos por cento das missões, o jogador vê o seu resultado comparado com o de outros jogadores». O relatório lista as missões que contam, com a regra de comparação e a tela que a exibe. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: a regra de comparação e a tela de ranking estão em poucos pontos do programa, e a ausência delas decide todas as missões. Com o GDD, basta a seção de multijogador ou de ranking. Com o vídeo, é preciso que a gravação mostre a tela de comparação, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D27 — Colaboração

- Diretriz: O jogo deve aproximar os jogadores pela colaboração (Carvalho (2020), Quadro 3)
- Categoria: Socialização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada missão tem objetivo compartilhado, e as ações dos jogadores participantes são interdependentes

**Cálculo.** missões com objetivo compartilhado e ações interdependentes ÷ missões

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** missões observadas ÷ missões existentes

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *jogador*: uma pessoa que joga, e personagem não jogável não conta
- *objetivo compartilhado*: o objetivo de uma missão cuja conclusão só é registrada depois da ação prevista de cada um de ao menos dois jogadores diferentes, na mesma sessão ou em sessões diferentes, e cujo êxito (cumprimento da condição de conclusão) é um só, comum a todos os jogadores participantes, e não um êxito separado por jogador, de modo que pontuações ou recompensas individuais não desfazem o objetivo compartilhado quando o êxito é um só
- *ações interdependentes*: aquelas em que a ação de ao menos um jogador participante habilita, libera, fornece ou muda, para outro jogador participante, um acesso, um recurso, uma informação ou as ações que ele pode ou precisa executar para alcançar o objetivo (por exemplo, entregar um item, abrir uma passagem, fornecer uma informação, papéis com ações complementares, em que a ação de um é condição da ação do outro); reduzir a quantidade restante de um total comum, de modo que cada jogador contribui sem que sua ação habilite, libere, forneça ou mude o que o outro pode ou precisa fazer, não é interdependência
- *escopo*: este indicador exige as duas condições na mesma missão: a missão com objetivo compartilhado e sem ações interdependentes conta no denominador e não no numerador; a exigência de ação de dois ou mais jogadores, sem as duas condições, é medida em D13, e a comparação de resultados entre jogadores, em D26

**Evidência.**

- Código: Para cada missão, localizar a condição de conclusão e verificar três pontos: se a conclusão só é registrada depois da ação prevista de cada um de dois ou mais identificadores de jogador diferentes; se o êxito é um só para o grupo (variável ou registro único) ou separado por identificador de jogador; e se a ação de um jogador escreve recurso, informação, acesso ou papel que as condições ou ações de outro jogador leem para habilitar, liberar ou mudar o que ele pode fazer. O código mostra o total de missões e decide cada uma, inclusive a que só aceita um jogador
  - a conclusão da missão só é registrada depois da ação prevista de cada um de dois ou mais identificadores de jogador diferentes
  - o êxito é um só registro comum aos jogadores participantes, e não um registro por jogador; pontuações ou recompensas individuais não alteram essa verificação
  - ao menos uma ação de um jogador escreve recurso, informação, acesso ou papel que as condições ou as ações de outro jogador participante leem para habilitar, liberar ou mudar o que ele pode fazer
  - as ações dos jogadores só reduzem um contador compartilhado, ou somam contribuições a um total comum: a missão não conta no numerador
  - a missão só aceita um identificador de jogador: não conta no numerador
- Documentação: Para cada missão descrita no GDD ou documento equivalente, verificar o objetivo, o êxito e o que a ação de cada jogador habilita, libera, fornece ou muda para os demais. O documento mostra o total de missões quando lista todas; o documento que declara o jogo como de um só jogador permite afirmar que nenhuma missão conta no numerador
  - o documento descreve que a missão só se conclui depois da ação prevista de cada um de dois ou mais jogadores diferentes
  - o documento descreve um único êxito comum aos jogadores participantes (pontuações ou recompensas individuais não alteram essa verificação)
  - o documento descreve ao menos uma ação de um jogador que habilita, libera, fornece ou muda um acesso, recurso, informação ou as ações que outro jogador participante pode ou precisa executar
  - o documento descreve objetivo compartilhado e nenhuma ação que habilite, libere, forneça ou mude o que outro jogador pode ou precisa fazer: a missão não conta no numerador
- Vídeo: Registrar cada missão em que dois ou mais jogadores diferentes atuam, na mesma gravação ou em gravações distintas: as ações de cada um, com o instante, o efeito de cada ação sobre o que os demais podem ou precisam fazer e o êxito exibido na conclusão. O vídeo não mostra que a conclusão exige mais de um jogador: sozinho, não permite afirmar que uma missão tem objetivo compartilhado nem que não tem, e a missão conta como não observada. O vídeo mostra o total de missões quando exibe uma tela que as lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - dois ou mais jogadores diferentes atuam na mesma missão, na mesma gravação ou em gravações distintas
  - o jogo exibe, na conclusão, um único êxito comum aos jogadores participantes
  - ao menos uma ação de um jogador habilita, libera, fornece ou muda um acesso, recurso, informação ou as ações que outro jogador participante pode ou precisa executar, com o instante da ação e o do efeito

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada missão, o objetivo e as ações previstas para cada um de dois ou mais jogadores. Registrar que a missão só se conclui depois da ação prevista de cada um desses jogadores e que o êxito é um só, comum aos jogadores participantes. Registrar, para ao menos uma ação de um jogador, o acesso, recurso, informação ou ação que essa ação habilita, libera, fornece ou muda para outro jogador participante
- Design: Prever, em cada missão que hoje se conclui com um só jogador ou com êxito separado por jogador, ações para dois ou mais jogadores diferentes, com conclusão só depois da ação prevista de cada um deles e um único êxito comum. Definir, em cada uma dessas missões, ao menos uma ação de um jogador que habilite, libere, forneça ou mude, para outro jogador participante, um acesso, um recurso, uma informação ou as ações que esse outro jogador pode ou precisa executar (por exemplo, entregar um item, abrir uma passagem ou papéis com ações complementares), e não apenas reduza a quantidade restante de um total comum
- Código: Criar um registro compartilhado (sessão, sala ou estado comum) que aceite dois ou mais identificadores de jogador na mesma missão. Fazer a condição de conclusão de cada missão verificar a ação prevista de cada identificador de jogador participante. Gravar o êxito da missão em um único registro comum aos jogadores participantes, e não em um registro por jogador. Acrescentar, em cada missão, ao menos uma ação de um jogador que escreva recurso, informação, acesso ou papel que as condições ou as ações de outro jogador participante leiam para habilitar, liberar ou mudar o que esse outro jogador pode fazer, e não apenas reduza um contador compartilhado

**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D13.

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D27 de Carvalho (2020), da categoria Socialização. A colaboração é o meio mais direto de um jogador mediar a ação do outro dentro do jogo. O valor diz à equipe de desenvolvimento em que parte do jogo os jogadores dependem uns dos outros, e ao professor quanto do jogo pode ser usado em atividade de grupo. |
| Validade de representação do conceito | Em Vigotski a zona de desenvolvimento proximal pode ser constituída entre pares: um jogador medeia a ação do outro ao fornecer-lhe informação, recurso ou passagem, o que só ocorre quando a ação de um habilita, libera, fornece ou muda o que o outro pode fazer. Sem o objetivo compartilhado e a interdependência das ações, a colaboração se reduz à soma de contribuições individuais. O indicador operacionaliza «aproximar pela colaboração» como a missão que reúne as duas condições: êxito único para o grupo e ao menos uma ação de um jogador que muda o que o outro pode fazer. Reduzir um total comum não conta, porque não medeia a ação do outro. Ele mede a estrutura da missão; não mede se os jogadores de fato cooperam, conversam ou aprendem um com o outro. A mediação entre pares por comunicação (D06, D07) e por ajuda (D16) fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em separar a ação que muda o que o outro pode fazer da contribuição a um total comum; em decidir se o êxito é um só quando há pontuações individuais; e na contagem das missões. As definições locais tratam dos dois primeiros, e a de missão, do terceiro. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador, que sai com 0%: não existe «não se aplica» por falta de recurso. Alcança todas as missões, e não os minijogos jogados à parte delas. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada missão que passa a ter objetivo compartilhado e ações interdependentes sobe o valor em 1 ÷ número de missões. Dar objetivo compartilhado a uma missão sem tornar as ações interdependentes não muda o valor. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Não distingue a missão com uma única ação interdependente da missão toda construída sobre papéis complementares: basta uma ação. Dividir ou fundir missões muda o valor sem que a colaboração tenha mudado; por isso a comparação entre versões deve olhar o numerador e o denominador. |
| Transparência metodológica na sua construção | A fórmula e as definições de objetivo compartilhado e de ações interdependentes estão neste arquivo. Escolhas declaradas: a missão precisa das duas condições, sem meio-termo; basta uma ação interdependente; contribuições somadas a um total comum não contam; pontuações individuais não desfazem o êxito único; toda missão pesa igual. |
| Comunicabilidade ao público | Lê-se como «em tantos por cento das missões, os jogadores têm um objetivo comum e um depende da ação do outro para alcançá-lo». O relatório lista as missões que contam e, nas que não contam, qual das duas condições faltou. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso ler a condição de conclusão de cada missão e seguir o que a ação de um jogador escreve e a de outro lê; a ausência de multijogador decide todas as missões de uma vez. Com o GDD, depende de o documento descrever as missões em grupo. O vídeo sozinho não decide nenhuma missão. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por missão e, em cada uma, nas duas condições (objetivo compartilhado; ações interdependentes). Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D28 — Curiosidade

- Diretriz: A proposta de narrativa deve despertar a curiosidade (Carvalho (2020), Quadro 3)
- Categoria: Lúdico
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** A abertura de cada missão apresenta ao menos um dispositivo cuja resolução só é exibida depois de o jogador executar ao menos uma ação do objetivo da missão

**Cálculo.** missões cuja abertura tem ao menos um dispositivo com resolução exibida só depois de uma ação do objetivo da missão ÷ missões

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** missões observadas ÷ missões existentes

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *narrativa*: a sequência de eventos, cenas, personagens e diálogos que o jogo apresenta ao jogador
- *abertura da missão*: o trecho da narrativa (texto, fala, cena ou legenda) exibido antes de o jogador poder executar a primeira ação do objetivo da missão
- *dispositivo*: um destes elementos presentes na abertura: pergunta explícita (frase interrogativa, dirigida ao jogador ou dita por personagem, sobre eventos, personagens ou mundo da narrativa e que a abertura não responde; enunciado de questão que o jogador deve responder como parte da tarefa da missão não conta, e pergunta retórica sobre o conteúdo de aprendizagem, e não sobre eventos, personagens ou mundo da narrativa, conta somente se a própria narrativa a responde em trecho liberado depois de o jogador executar ao menos uma ação do objetivo da missão), evento sem desfecho (evento narrado, como um desaparecimento, uma ameaça ou um problema, cujo desfecho a abertura não mostra; o enunciado do objetivo da própria missão, isto é, o que o jogador deve fazer, não conta como evento sem desfecho) ou informação retida (afirmação, na abertura, de que algo é desconhecido ou está oculto, como um segredo ou uma identidade ainda não revelada); a ameaça ou o evento do mundo da narrativa anunciado no texto de instrução da missão conta como evento sem desfecho, e o enunciado que só diz o que fazer não é dispositivo
- *resolução do dispositivo*: a resposta, o desfecho ou a revelação, exibida em trecho da narrativa que o jogo libera depois de o jogador executar ao menos uma ação do objetivo da missão, e nunca na abertura
- *escopo*: este indicador mede a presença do dispositivo na abertura e o ponto em que ele se resolve, e não a curiosidade do jogador, que varia de um jogador para outro; o incentivo à exploração é medido em D29

**Evidência.**

- Código: não é fonte deste indicador
- Documentação: Verificar no roteiro da narrativa, no GDD ou em documento equivalente, para cada missão, o texto ou a descrição da abertura e o texto ou a descrição da resolução, anotando em que ponto da missão a resolução é exibida. Marcar, em cada missão, se a abertura tem dispositivo com resolução depois de uma ação do objetivo. O documento mostra o total de missões quando lista todas
  - o documento traz o texto ou a descrição da abertura da missão
  - a abertura contém ao menos um dispositivo (pergunta explícita, evento sem desfecho ou informação retida)
  - o documento descreve a resolução do dispositivo em trecho que o jogo libera depois de o jogador executar ao menos uma ação do objetivo da missão, e não na abertura; o dispositivo resolvido na própria abertura não conta
  - a missão citada sem o texto nem a descrição da abertura conta como existente e não observada
- Vídeo: Registrar, em cada missão gravada, a abertura (o instante e o texto ou a fala), os dispositivos nela presentes e o trecho posterior em que aparece a resolução de cada um. O vídeo só decide a missão de que mostra a abertura inteira; quando a abertura tem dispositivo e o vídeo termina antes da resolução, a missão conta como não observada. O vídeo mostra o total de missões quando exibe uma tela que as lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - a abertura da missão aparece inteira, com texto legível ou fala audível
  - a abertura contém ao menos um dispositivo (pergunta explícita, evento sem desfecho ou informação retida)
  - a resolução do dispositivo não aparece na abertura e aparece em trecho posterior, exibido depois de o jogador executar ao menos uma ação do objetivo da missão
  - a abertura gravada inteira não contém dispositivo algum: a missão está observada e não conta no numerador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada missão, o texto ou a descrição da abertura, com ao menos um dispositivo (pergunta explícita, evento sem desfecho ou informação retida). Registrar, para cada dispositivo, o texto ou a descrição da resolução e o ponto da missão em que a resolução é exibida, depois de o jogador executar ao menos uma ação do objetivo da missão
- Design: Incluir na abertura de cada missão ao menos um dispositivo (pergunta explícita, evento sem desfecho ou informação retida) que a própria abertura não resolva. Definir, para cada dispositivo, a resolução (resposta, desfecho ou revelação) em trecho da narrativa exibido depois de o jogador executar ao menos uma ação do objetivo da missão, e nunca na abertura
- Código: não se aplica

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D28 de Carvalho (2020), da categoria Lúdico. A narrativa é o que dá ao jogador uma razão para agir antes de qualquer recompensa. O valor diz à equipe de roteiro quais aberturas de missão reescrever. |
| Validade de representação do conceito | Em Vigotski a situação imaginária define o jogo e cria uma zona de desenvolvimento, e a motivação é função da atividade; a narrativa sustenta esse papel quando deixa em aberto algo que a própria atividade resolve. A diretriz fala em despertar curiosidade, que é reação do jogador e varia entre jogadores; por isso o indicador não mede curiosidade. Ele operacionaliza a diretriz como a presença, na abertura da missão, de um dispositivo de projeto (pergunta explícita, evento sem desfecho ou informação retida) que só se resolve ao jogar. Não mede a qualidade do roteiro nem se o dispositivo interessa ao público-alvo. A motivação que vem dos desafios (D29) e das escolhas do jogador (D24, D25) fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em separar o evento sem desfecho do enunciado do objetivo da missão; em decidir onde termina a abertura; e em reconhecer a resolução quando ela vem diluída em vários trechos. As definições locais tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo e todas as missões: a missão sem narrativa alguma tem abertura sem dispositivo e não conta no numerador. Os minijogos jogados à parte das missões ficam de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada missão cuja abertura ganha um dispositivo resolvido só depois da ação sobe o valor em 1 ÷ número de missões. No jogo com uma só missão, o valor só pode ser 0% ou 100%. |
| Especificidade ao programa | O valor não muda com gráficos, dificuldade ou mecânica. Basta um dispositivo por abertura: uma pergunta protocolar acrescentada a cada missão sobe o valor sem que a narrativa tenha ficado mais instigante. Dividir ou fundir missões muda o valor sem que o roteiro tenha mudado. |
| Transparência metodológica na sua construção | A fórmula e as definições de abertura, dispositivo e resolução estão neste arquivo. Escolhas declaradas: o indicador mede o dispositivo, e não a reação do jogador; basta um dispositivo por abertura; o dispositivo resolvido na própria abertura não conta; o enunciado do objetivo da missão não é evento sem desfecho; toda missão pesa igual. |
| Comunicabilidade ao público | Lê-se como «em tantos por cento das missões, a abertura deixa algo em aberto que o jogador só descobre jogando». O relatório lista, por missão, o dispositivo encontrado e o ponto em que ele se resolve. |
| Factibilidade operacional para sua obtenção | O código não é fonte deste indicador: a narrativa não se lê nele com segurança. Com o roteiro ou o GDD, o custo é baixo quando o documento traz a abertura de cada missão. Com o vídeo, é preciso que a gravação mostre a abertura inteira e siga até a resolução, o que exige missões gravadas do início ao fim. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por missão e, entre as que contam, pelo tipo de dispositivo (pergunta explícita, evento sem desfecho, informação retida). Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D29 — Incentivo à exploração

- Diretriz: O jogo deve fornecer desafios motivadores, que estimulem o jogador a explorar (Carvalho (2020), Quadro 3)
- Categoria: Lúdico
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada cenário jogável tem ao menos um incentivo de exploração fora do caminho obrigatório

**Cálculo.** cenários jogáveis com ao menos um incentivo de exploração ÷ cenários jogáveis

- denominador zero: O jogo não tem nenhum espaço em que o jogador execute ações com uma missão em curso: não há cenário jogável

**Cobertura.** cenários jogáveis observados ÷ cenários jogáveis existentes

**Definições.**

- *cenário jogável*: cada espaço do jogo (mapa, sala ou fase) em que o jogador executa ações e em que há uma missão em curso; cenário em que nenhuma missão está em curso (hub, sandbox) não tem caminho obrigatório e não é cenário jogável
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *caminho obrigatório (caminho da missão)*: a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- *objeto interativo*: um objeto do jogo sobre o qual o jogador executa ao menos uma ação (examinar, pegar, tocar, usar, abrir, mover, combinar ou selecionar) e ao qual o jogo responde com mudança de estado ou com mensagem; o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele; objetos iguais (mesmo nome e mesma função) contam uma vez, e não são objeto interativo o objeto que o jogador apenas vê, sem ação possível, nem o elemento de interface (botão, menu, barra)
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *incentivo de exploração*: uma recompensa (item, pontos, desbloqueio ou conquista concedido pelo jogo), uma descoberta (cena, personagem, objeto interativo ou evento do cenário que não existe no caminho obrigatório; a área fora do caminho, por si só, não é descoberta) ou uma informação (texto, fala ou dado do jogo que não é apenas a descrição do objeto ou da área visitados e que cita ou descreve conceito, fato ou procedimento listado entre os objetivos de aprendizagem do GDD ou documento equivalente, ou trata de objetivo, evento ou personagem de uma missão do jogo) que o jogador obtém por ação própria fora do caminho obrigatório e não obtém seguindo apenas o caminho obrigatório
- *escopo*: este indicador mede o incentivo, e não a permissão de acesso: poder acessar áreas fora do caminho obrigatório é medido em D05, e o acesso a uma área sem recompensa, descoberta ou informação obtida não é incentivo de exploração

**Evidência.**

- Código: Listar os cenários em que há missão em curso (hub e sandbox sem missão em curso não são cenário jogável). Em cada um, localizar as recompensas (itens colecionáveis, desbloqueios, conquistas), as descobertas (cenas, personagens, objetos interativos, eventos) e as informações (textos, falas, dados) que ficam fora do caminho obrigatório. Para cada uma, verificar se nenhum objetivo ou condição de conclusão da missão exige obtê-la e se o jogador que segue apenas o caminho obrigatório não a recebe. Marcar, em cada cenário, se há ao menos um incentivo de exploração. O código mostra o total de cenários jogáveis e decide cada um, inclusive o que não tem incentivo
  - o cenário tem ao menos uma recompensa, descoberta ou informação que nenhum objetivo nem condição de conclusão da missão exige obter
  - esse incentivo não é concedido ao jogador que segue apenas o caminho obrigatório
  - a descoberta é conteúdo que não existe no caminho obrigatório, e não a área em si
  - a informação não é apenas a descrição do objeto ou da área visitados, e se relaciona a objetivo de aprendizagem listado no GDD ou a uma missão do jogo
  - o cenário sem missão em curso foi anotado como fora da contagem
- Documentação: Verificar no GDD ou documento equivalente, inclusive nos mapas, quais cenários têm missão em curso e, para cada cenário jogável, os objetivos que compõem o caminho obrigatório e as recompensas, descobertas e informações descritas como obtidas fora dele. Marcar, em cada cenário, se o documento descreve ao menos um incentivo de exploração. O documento mostra o total de cenários jogáveis quando lista todos, e só permite afirmar que um cenário não tem incentivo quando descreve tudo o que há nele
  - o documento descreve, para o cenário, ao menos uma recompensa, descoberta ou informação que nenhum objetivo da missão exige
  - o documento descreve que esse incentivo só é obtido fora do caminho obrigatório
  - a descoberta e a informação descritas se enquadram na definição de incentivo de exploração
  - o cenário citado só pelo nome, sem a descrição do que há fora do caminho obrigatório, conta como existente e não observado
- Vídeo: Registrar, com o instante, cada momento em que o jogador obtém recompensa, descoberta ou informação: o cenário, se há missão em curso nele, o que foi obtido e se o objetivo da missão em curso exigia o que foi obtido (o objetivo listado no GDD ou, sem GDD, o anunciado pelo jogo). O vídeo mostra os incentivos que o jogador gravado obteve: o cenário em que ele obtém um incentivo fora do caminho obrigatório está observado e conta no numerador; o cenário em que ele não obtém nenhum conta como não observado, porque a falta de incentivo no vídeo não prova que o jogo não o oferece. Sem código ou documentação, o total de cenários jogáveis é desconhecido, salvo quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o jogador está fora do caminho obrigatório, e nenhum objetivo da missão em curso exigia o que foi obtido
  - o que foi obtido é recompensa, descoberta ou informação nos termos da definição de incentivo de exploração
  - há missão em curso no cenário em que a obtenção ocorre
  - a obtenção exigida pelo caminho obrigatório não é incentivo de exploração
  - o cenário percorrido inteiro sem incentivo obtido conta como não observado, também quando o percurso é automático

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a lista de cenários jogáveis. Registrar, para cada cenário jogável, ao menos um incentivo de exploração (recompensa, descoberta ou informação) que nenhum objetivo da missão exige. Registrar que cada um desses incentivos só é obtido fora do caminho obrigatório
- Design: Incluir, em cada cenário jogável sem incentivo de exploração, ao menos um incentivo de exploração, nos termos das definições, fora do caminho obrigatório. Definir que nenhum objetivo nem condição de conclusão da missão exija obter esse incentivo e que o jogador que segue apenas o caminho obrigatório não o receba
- Código: Acrescentar, em cada cenário jogável sem incentivo de exploração, ao menos um incentivo de exploração, nos termos das definições, fora do caminho obrigatório e obtido por ação do jogador. Remover das condições de conclusão da missão a exigência de obter esse incentivo. Remover a concessão desse incentivo dos trechos do caminho obrigatório

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D29 de Carvalho (2020), da categoria Lúdico. Explorar é a atividade pela qual o jogador opera sobre o mundo do jogo, e o incentivo é o que dá a ele razão para sair do caminho da missão. O valor diz à equipe de desenvolvimento em quais cenários nada espera o jogador que explora. |
| Validade de representação do conceito | Em Vigotski a motivação é função da atividade e o conhecimento se constrói na atividade do sujeito sobre o meio; um cenário que permite explorar (D05), mas nada oferece fora do caminho obrigatório, dá ao jogador razão apenas para seguir a missão. O indicador operacionaliza «estimular o jogador a explorar» como o cenário jogável que tem ao menos um incentivo (recompensa, descoberta ou informação) obtido só fora do caminho obrigatório. Para que o indicador não se reduza a D05, a descoberta é conteúdo que não existe no caminho obrigatório, e não a área em si, e a informação exclui a mera descrição do objeto ou da área visitados. Ele mede a presença do incentivo; não mede a motivação do jogador, que varia, nem se o incentivo vale o desvio. O cenário sem missão em curso (hub, sandbox) não tem caminho obrigatório contra o qual medir o incentivo e fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em delimitar o caminho obrigatório de uma missão; em separar a descoberta da simples área fora do caminho; e em decidir se uma informação se relaciona a objetivo de aprendizagem ou a uma missão. As definições de caminho obrigatório e de incentivo de exploração tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que tem ao menos um espaço em que o jogador age com uma missão em curso. Não alcança o jogo sem cenário jogável: nele o denominador é zero e o valor é 0, com o motivo registrado. Hub e sandbox sem missão em curso ficam fora da contagem. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada cenário jogável que ganha um incentivo de exploração sobe o valor em 1 ÷ número de cenários jogáveis. Acrescentar um segundo incentivo a um cenário que já tem um não muda o valor. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Basta um incentivo por cenário: uma moeda escondida em cada cenário leva o valor a 100% sem que a exploração tenha ficado mais rica. O valor não distingue recompensa de informação ligada ao conteúdo. Dividir ou fundir cenários muda o valor sem que os incentivos tenham mudado. |
| Transparência metodológica na sua construção | A fórmula e a definição de incentivo de exploração estão neste arquivo, e as de cenário jogável e caminho obrigatório, em catalog/definicoes.yaml. Escolhas declaradas: basta um incentivo por cenário; os três tipos de incentivo valem o mesmo; a área fora do caminho, por si só, não é descoberta; o cenário sem missão em curso não entra; no vídeo, a falta de incentivo não prova ausência. |
| Comunicabilidade ao público | Lê-se como «em tantos por cento dos cenários do jogo, o jogador que sai do caminho da missão encontra algo que não encontraria seguindo só a missão». O relatório lista, por cenário, o incentivo encontrado. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio a alto: é preciso reconstruir o caminho obrigatório de cada missão e conferir cada item, cena e texto contra ele. Com o GDD, depende de o documento ter mapas ou descrição de cada cenário. Com o vídeo, só se confirmam os incentivos que o jogador gravado obteve, e o total de cenários continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por cenário jogável e, entre os que contam, pelo tipo de incentivo (recompensa, descoberta, informação). Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D30 — Situação realística

- Diretriz: O jogo deve colocar o jogador em uma situação realística (Carvalho (2020), Quadro 3)
- Categoria: Realismo
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O GDD ou documento equivalente nomeia um referente real para a premissa do jogo, indica ao menos um elemento da premissa que corresponde a esse referente e cita a fonte do referente

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 3

- componente `referente`: o GDD ou documento equivalente nomeia um referente real para a premissa do jogo, por nome ou descrição específica
- componente `correspondencia`: o GDD ou documento equivalente indica ao menos um elemento da premissa (papel do jogador, local, tarefa ou problema a resolver) que descreve como o mesmo elemento do referente real
- componente `fonte`: o GDD ou documento equivalente cita a fonte do referente, identificada por autoria ou endereço
- por que componentes: A premissa é uma só para o jogo inteiro: é a situação em que o jogador é colocado no início da primeira missão, e não varia de uma missão para outra, de modo que não há unidade a contar no jogo. Os três componentes separam o que liga a premissa a uma prática real em três passos verificáveis no documento, e o valor assume 0%, 33%, 67% ou 100%

**Cobertura.** componentes decididos ÷ 3; o componente está decidido quando alguma fonte o mostra presente, ou quando a documentação permite afirmar que está ausente

**Definições.**

- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *premissa do jogo*: a situação em que o jogador é colocado no início da primeira missão (papel do jogador, local, tarefa e problema a resolver)
- *referente real*: uma situação, prática, profissão, fenômeno ou projeto que existe ou ocorre fora do jogo e que o GDD ou documento equivalente identifica por nome ou descrição específica (por exemplo, um projeto de pesquisa nomeado, uma profissão, um processo ambiental documentado); não contam ambientação ou enredo fictício, lugar real usado só como pano de fundo sem que a tarefa do jogador corresponda a algo do referente, e descrição genérica como «o mundo real» ou «o dia a dia»; basta que a fonte nomeie o referente (uma espécie, um lugar, um evento ou um projeto) ou o descreva de modo específico, e não é preciso que ela declare que ele existe fora do jogo
- *correspondência da premissa ao referente real*: o GDD ou documento equivalente indica ao menos um elemento da premissa (papel do jogador, local, tarefa ou problema a resolver) que descreve como o mesmo elemento do referente (mesmo papel, local, tarefa ou problema); um elemento é o mínimo que liga a premissa ao referente, e a diretriz não fixa quantidade maior; o mesmo trecho pode provar o referente e a correspondência
- *fonte do referente*: documento externo ao jogo que o GDD ou documento equivalente cita para descrever o referente (referência bibliográfica, página do projeto ou da instituição, norma, relatório ou registro de entrevista com profissionais), identificado por autoria ou endereço; menção sem identificação, como «segundo especialistas», não é fonte; o nome de pessoa, de instituição ou de apoiador exibido na abertura ou nos créditos, sem documento citado, não é fonte do referente
- *documento equivalente neste indicador*: a tela de abertura, a tela de créditos, a tela Sobre do jogo e o que o jogo exibe no início da primeira missão (texto de instrução, fala ou cena de abertura) contam como documento equivalente para este indicador: o que o jogo exibe neles vale como registro do referente, da correspondência e da fonte
- *escopo*: este indicador mede só a premissa e o seu referente, e não se o jogo parece verossímil: a presença do conteúdo em situações do jogo é medida em D31, e os objetos do cotidiano, em D32

**Evidência.**

- Código: não é fonte deste indicador
- Documentação: Localizar no GDD ou documento equivalente a descrição da premissa do jogo e verificar três pontos: o referente real que ela nomeia, o elemento da premissa que o documento descreve como o mesmo do referente e a fonte citada para o referente. O documento que descreve a premissa decide os três componentes, como presentes ou como ausentes; o documento que não descreve a premissa não decide nenhum
  - o documento descreve a premissa do jogo (papel do jogador, local, tarefa e problema a resolver) e nomeia um referente real, por nome ou descrição específica
  - o documento indica ao menos um elemento da premissa que descreve como o mesmo elemento do referente
  - o documento cita fonte do referente, identificada por autoria ou endereço
  - a premissa é fictícia, usa lugar real só como pano de fundo ou descreve o referente de modo genérico: o componente do referente está ausente, e os outros dois também
- Vídeo: Registrar, com o instante, o início da primeira missão (ou do jogo, se não houver divisão em missões) e o que o jogo exibe nele em texto, fala ou tela, além da tela de créditos ou da tela Sobre, quando o vídeo as alcança. O vídeo mostra componente presente quando o jogo o exibe nessas telas; sozinho, não permite afirmar que um componente está ausente
  - o jogo exibe o nome ou a descrição específica do referente real
  - o jogo apresenta ao menos um elemento da premissa (papel do jogador, local, tarefa ou problema) como o mesmo elemento do referente
  - o jogo exibe a fonte do referente, identificada por autoria ou endereço, na abertura, nos créditos ou na tela Sobre

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a premissa do jogo (papel do jogador, local, tarefa e problema a resolver) e o referente real dessa premissa, por nome ou descrição específica. Registrar ao menos um elemento da premissa descrito como o mesmo elemento do referente real. Registrar a fonte do referente real, identificada por autoria ou endereço
- Design: Definir para a premissa do jogo um referente real, nos termos das definições. Definir ao menos um elemento da premissa (papel do jogador, local, tarefa ou problema a resolver) como o mesmo elemento do referente real. Incluir na tela de abertura, de créditos ou Sobre o nome ou a descrição do referente real, o elemento da premissa apresentado como o mesmo elemento do referente e a fonte do referente, identificada por autoria ou endereço
- Código: não se aplica

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D30 de Carvalho (2020), da categoria Realismo. A ligação entre o que o jogador faz no jogo e uma prática que existe fora dele é o que dá sentido social ao conteúdo. O valor diz à equipe de desenvolvimento o que falta registrar sobre a premissa, e ao professor se há uma prática real a que ele pode remeter a turma. |
| Validade de representação do conceito | Em Vigotski o desenvolvimento ocorre no contexto sócio-histórico, e os conceitos científicos ganham sentido quando se ligam à prática social em que são usados; uma premissa com referente nomeado e documentado permite ao jogador relacionar o que faz no jogo a uma prática que existe fora dele. O indicador operacionaliza «situação realística» em três componentes: existir o referente, existir a correspondência entre a premissa e ele, e existir a fonte. Ele mede o que está registrado, e não se o jogo parece verossímil, de modo que o valor não depende da impressão do avaliador. Não mede a fidelidade da correspondência nem a qualidade da fonte. A ligação com a vida fora do jogo pelo conteúdo em situação (D31) e pelos objetos do cotidiano (D32) fica de fora. |
| Confiabilidade da medida | Os três componentes se decidem por leitura do documento, e a divergência esperada é pequena. Dois avaliadores podem divergir em separar a descrição específica do referente da descrição genérica, e em decidir se um lugar real é referente ou só pano de fundo. A definição de referente real trata dos dois. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de premissa fictícia, que sai com 0%. Trata só da premissa, isto é, da situação inicial do jogo, e não de cada missão. Depende de existir GDD, documento equivalente ou tela do jogo que registre a premissa: sem nenhum deles, nenhum componente é decidido. |
| Sensibilidade às ações previstas | O valor só assume 0%, 33%, 67% e 100%. Responde a cada um dos três registros que a diretriz permite verificar (nomear o referente, indicar a correspondência, citar a fonte) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor sobe com uma mudança só de documentação: acrescentar ao GDD o nome do referente e a fonte leva o valor de 0% a 100% sem que o jogo tenha mudado. É a consequência de medir o registro, e não a impressão de realismo. O valor não distingue a premissa com um elemento correspondente da premissa toda construída sobre o referente. |
| Transparência metodológica na sua construção | Os três componentes, a justificativa da forma e as definições de premissa, referente real e fonte estão neste arquivo. Escolhas declaradas: os três componentes pesam igual; basta um elemento de correspondência; a tela de abertura, de créditos ou Sobre vale como documento equivalente; o vídeo sozinho não prova ausência; a verossimilhança percebida não entra. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 3 registros que ligam a sua premissa a uma situação real: o referente nomeado, a correspondência indicada e a fonte citada». O relatório mostra cada componente com a sua prova. |
| Factibilidade operacional para sua obtenção | O código não é fonte deste indicador. Com o GDD, o custo é baixo: basta a seção que descreve a premissa. Com o vídeo, é preciso que a gravação mostre a abertura e, de preferência, a tela de créditos ou Sobre, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos três componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D31 — Contexto real do conteúdo

- Diretriz: O jogo contextualiza o conteúdo com situações reais (Carvalho (2020), Quadro 3)
- Categoria: Realismo
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada objetivo de aprendizagem listado no GDD ou documento equivalente é apresentado em ao menos uma situação real do jogo

**Cálculo.** objetivos de aprendizagem apresentados em ao menos uma situação real do jogo ÷ objetivos de aprendizagem listados

- denominador zero: O GDD ou documento equivalente não lista objetivos de aprendizagem: não há objetivo a contar

**Cobertura.** objetivos de aprendizagem observados ÷ objetivos de aprendizagem listados

**Definições.**

- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *referente real*: uma situação, prática, profissão, fenômeno ou projeto que existe ou ocorre fora do jogo e que o GDD ou documento equivalente identifica por nome ou descrição específica
- *situação do jogo*: uma missão, um evento do jogo ou um diálogo com personagem em que há um propósito dentro do jogo (objetivo de missão, problema a resolver ou pedido de personagem); não contam como situação do jogo o verbete de glossário ou de enciclopédia, o menu de ajuda, a tela de texto de conteúdo sem personagem, evento nem problema de missão, a pergunta de quiz que só pede o nome ou a definição do conceito sem citar personagem, objeto ou problema da situação, e o material fora do jogo (livro, aula, folha de atividade)
- *situação real do jogo*: a situação do jogo que o GDD ou documento equivalente descreve como correspondente a uma situação, prática ou fenômeno real que existe ou ocorre fora do jogo (identificado por nome ou descrição específica), ou como reprodução do referente real nomeado para a premissa do jogo (D30); a situação fictícia que carrega o objetivo de aprendizagem não é situação real do jogo, e a classificação de uma situação do jogo como real vem só do GDD ou documento equivalente
- *apresentado em uma situação real do jogo*: o conceito, fato ou procedimento é mencionado, demonstrado ou exigido dentro da situação e ligado a um elemento dela (personagem, objeto, ação ou problema da missão), de modo que o jogador o encontra no curso do propósito da situação; basta uma situação real por objetivo
- *escopo*: este indicador mede a apresentação de cada objetivo em situação real do jogo: a premissa do jogo e o seu referente são medidos em D30, e os objetos do cotidiano, em D32

**Evidência.**

- Código: Com a lista de objetivos de aprendizagem do GDD ou documento equivalente e as situações que ele descreve como reais, localizar em diálogos, scripts de missão, eventos e bancos de perguntas as ocorrências de cada conceito, fato ou procedimento. Para cada ocorrência, anotar a missão, o evento ou o diálogo em que está, o elemento da situação a que se liga e se o documento descreve essa situação como real. Marcar, em cada objetivo, se há ao menos uma ocorrência em situação real do jogo. O código decide cada objetivo listado, inclusive o que não tem ocorrência alguma; a lista e a classificação de uma situação como real vêm só do documento
  - o objetivo tem ao menos uma ocorrência dentro de missão, evento ou diálogo, ligada a personagem, objeto, ação ou problema da própria situação
  - o GDD ou documento equivalente descreve essa situação como correspondente a situação, prática ou fenômeno real fora do jogo, ou como reprodução do referente da premissa
  - a ocorrência em verbete de glossário ou de enciclopédia, menu de ajuda, tela de texto sem situação ou pergunta de quiz que só pede nome ou definição não conta
  - a ocorrência em situação que o documento não descreve como real não conta
- Documentação: Localizar no GDD ou documento equivalente a lista de objetivos de aprendizagem. Para cada objetivo, verificar a missão, o evento ou o diálogo em que o documento descreve que ele é apresentado, o elemento da situação a que se liga e a situação, prática ou fenômeno real fora do jogo (ou o referente da premissa) a que o documento diz que a situação corresponde. Marcar, em cada objetivo, se o documento descreve ao menos uma situação real do jogo. A lista dá o total de objetivos
  - o documento descreve, para o objetivo, ao menos uma situação do jogo em que ele é apresentado, ligado a elemento da própria situação
  - o documento descreve essa situação como correspondente a situação, prática ou fenômeno real fora do jogo, identificado por nome ou descrição específica, ou como reprodução do referente da premissa
  - o objetivo que o documento descreve só em glossário, menu de ajuda, tela de texto sem situação, pergunta de quiz que só pede nome ou definição, material fora do jogo ou situação fictícia não conta no numerador
  - o objetivo listado sobre o qual o documento não diz onde aparece no jogo conta como existente e não observado
- Vídeo: Com a lista de objetivos de aprendizagem do GDD ou documento equivalente, registrar, com o instante, cada momento em que o jogo apresenta conceito, fato ou procedimento da lista: o objetivo correspondente, a situação em que ocorre e se o documento descreve essa situação como real. O vídeo mostra o objetivo que conta no numerador quando o exibe em situação real do jogo. O objetivo que a gravação não mostra, ou só mostra em apresentação isolada, conta como não observado, porque a falta dele no vídeo não prova que o jogo não o apresenta em outro ponto
  - o conceito, fato ou procedimento é mencionado, demonstrado ou exigido dentro de missão, evento ou diálogo, ligado a elemento da própria situação
  - o GDD ou documento equivalente descreve essa situação como real
  - a apresentação em tela de texto, glossário ou pergunta que só pede nome ou definição não conta

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a lista de objetivos de aprendizagem, com ao menos um objetivo. Registrar, para cada objetivo de aprendizagem listado, ao menos uma missão, evento ou diálogo em que o objetivo é apresentado e o elemento dessa situação (personagem, objeto, ação ou problema) a que se liga. Registrar, para cada uma dessas situações, a situação, prática ou fenômeno real fora do jogo a que corresponde, identificado por nome ou descrição específica, ou que essa missão, evento ou diálogo reproduz o referente real da premissa do jogo
- Design: Incluir cada objetivo de aprendizagem listado no GDD ou documento equivalente em ao menos uma missão, evento ou diálogo que corresponda a uma situação, prática ou fenômeno real fora do jogo ou que reproduza o referente real da premissa do jogo. Ligar, em cada uma dessas situações, o objetivo de aprendizagem a um personagem, objeto, ação ou problema da própria situação, nos termos das definições
- Código: Acrescentar ou usar, em diálogos, scripts de missão, eventos ou bancos de perguntas, para cada objetivo de aprendizagem listado no GDD ou documento equivalente, ao menos uma ocorrência dentro de uma missão, evento ou diálogo que o GDD ou documento equivalente descreve como situação real. Ligar cada uma dessas ocorrências a um personagem, objeto, ação ou problema da própria situação, e não a verbete de glossário ou de enciclopédia, menu de ajuda, tela de texto sem situação ou pergunta de quiz que só pede nome ou definição

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D31 de Carvalho (2020), da categoria Realismo. O conteúdo a aprender é a razão de ser do jogo educacional, e a situação real é o meio pelo qual ele chega ao jogador. O valor diz à equipe de desenvolvimento quais objetivos de aprendizagem ainda estão só em definição ou em situação inventada, e ao professor que parte do conteúdo o jogo mostra em uso. |
| Validade de representação do conceito | Em Vigotski os conceitos científicos se formam na relação com os conceitos cotidianos da experiência do sujeito e na prática social em que são usados. Um conceito apresentado só como definição, ou dentro de uma situação inventada sem ligação com essa prática, fica separado dessa experiência; dentro de uma situação que o GDD liga a uma prática ou fenômeno real, o jogador encontra o conceito em uso, mediado por uma situação com personagem, objeto e propósito. O indicador operacionaliza «contextualizar o conteúdo com situações reais» como o objetivo de aprendizagem apresentado em ao menos uma situação do jogo que o documento descreve como real. Basta uma situação por objetivo, porque a diretriz trata da presença da contextualização, e não de quantas vezes ela se repete. Ele não mede se a situação é fiel ao que ocorre fora do jogo nem se o jogador aprende o conceito. A premissa do jogo (D30) é medida à parte: um jogo pode ter premissa com referente real e objetivos em situações fictícias, e o inverso. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se o conceito está ligado a um elemento da situação ou só citado nela; em separar a pergunta de quiz que só pede nome ou definição da pergunta que cita personagem, objeto ou problema; e em reconhecer no documento a descrição de uma situação como real. As definições locais tratam dos três. A lista de objetivos vem do documento, o que tira da conta a divergência sobre quais são os objetivos. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança o jogo que tem GDD ou documento equivalente com lista de objetivos de aprendizagem. Não alcança o jogo sem essa lista: nele o denominador é zero e o valor é 0, com o motivo registrado. O conteúdo que o jogo traz e a lista não cita fica de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada objetivo que passa a ser apresentado em uma situação real do jogo sobe o valor em 1 ÷ número de objetivos listados. Com 4 objetivos, cada um vale 25 pontos percentuais. |
| Especificidade ao programa | O valor depende do documento em dois pontos, e pode mudar sem que o jogo mude: descrever no GDD uma situação já existente como correspondente a uma prática real faz o objetivo contar, e encurtar a lista de objetivos, tirando os que não aparecem em situação real, sobe o valor. Por isso a comparação entre versões deve olhar a lista de objetivos, e não só o percentual. O valor não distingue o objetivo apresentado uma vez do apresentado em todo o jogo. |
| Transparência metodológica na sua construção | A fórmula e as definições de situação do jogo e de situação real do jogo estão neste arquivo, e a de objetivo de aprendizagem, em catalog/definicoes.yaml. Escolhas declaradas: só a lista do documento define os objetivos; só o documento classifica uma situação como real; basta uma situação real por objetivo; glossário, menu de ajuda, tela de texto e pergunta que só pede nome ou definição não são situação do jogo; todo objetivo pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 conteúdos que o jogo se propõe a ensinar, tantos aparecem dentro de uma situação do jogo ligada a uma prática real». O relatório lista, por objetivo, a situação em que ele aparece e a prática real a que ela corresponde. |
| Factibilidade operacional para sua obtenção | O indicador exige o GDD ou documento equivalente: sem a lista de objetivos não há o que contar. Com o documento e o código, o custo é médio: busca-se cada conceito nos diálogos, scripts e bancos de perguntas. Com o documento e o vídeo, só se decidem os objetivos que a gravação mostra em situação real, e os demais ficam não observados. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por objetivo de aprendizagem e, agrupando as situações, por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D32 — Objetos do cotidiano

- Diretriz: O jogo deve ter objetos do cotidiano com os quais o jogador pode se familiarizar (Carvalho (2020), Quadro 3)
- Categoria: Realismo
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada objeto interativo do jogo é item do cotidiano do público-alvo descrito no GDD ou documento equivalente

**Cálculo.** objetos interativos que são item do cotidiano do público-alvo ÷ objetos interativos

- denominador zero: O jogo não tem objeto sobre o qual o jogador execute ação e ao qual o jogo responda: não há objeto interativo

**Cobertura.** objetos interativos observados ÷ objetos interativos existentes

**Definições.**

- *objeto interativo*: um objeto do jogo sobre o qual o jogador executa ao menos uma ação (examinar, pegar, tocar, usar, abrir, mover, combinar ou selecionar) e ao qual o jogo responde com mudança de estado ou com mensagem; o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele; objetos iguais (mesmo nome e mesma função) contam uma vez, e não são objeto interativo o objeto que o jogador apenas vê, sem ação possível, nem o elemento de interface (botão, menu, barra)
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *público-alvo*: o grupo de jogadores que o GDD ou documento equivalente descreve (faixa etária, série ou perfil), e sem essa descrição nenhum objeto pode ser classificado como item do cotidiano do público-alvo
- *item do cotidiano do público-alvo*: um objeto físico que o GDD ou documento equivalente cita pelo nome entre os objetos da rotina do público-alvo, ou entre os objetos de um local da rotina que o documento atribui ao público-alvo (casa, escola, bairro, transporte), e que o jogo representa com o nome e a função que o objeto tem fora do jogo; não contam objeto fantástico ou inventado, objeto representado com função diferente da que tem fora do jogo e objeto de ambiente especializado que o documento não atribui à rotina do público-alvo
- *escopo*: este indicador mede só os objetos sobre os quais o jogador age: o item do cotidiano que aparece só como elemento visual, sem ação possível, não entra na conta; a premissa com referente real é medida em D30, e o conteúdo em situações do jogo, em D31

**Evidência.**

- Código: Localizar os objetos do jogo que têm manipulador de evento de ação do jogador (examinar, pegar, usar, abrir, mover, combinar, selecionar) e resposta do jogo, e listar o nome e a função de cada um, contando uma vez os objetos iguais. Comparar cada objeto com a lista de itens do cotidiano que o GDD ou documento equivalente atribui ao público-alvo e marcar se é item do cotidiano. O código mostra o total de objetos interativos; a classificação como item do cotidiano vem só do documento
  - o objeto tem manipulador de evento de ação do jogador e o jogo responde com mudança de estado ou com mensagem
  - o objeto é representado com o nome e a função que tem fora do jogo e consta no documento como item do cotidiano do público-alvo
  - o objeto é fantástico, inventado, tem função diferente da que tem fora do jogo ou é de ambiente especializado que o documento não atribui à rotina do público-alvo: não conta no numerador
  - o documento foi entregue e não descreve o público-alvo nem cita itens do cotidiano: nenhum objeto conta no numerador
  - nenhum documento foi entregue: os objetos interativos contam como existentes e não observados
- Documentação: Verificar no GDD ou documento equivalente a descrição do público-alvo, a lista de itens do cotidiano dele e os objetos do jogo com a ação que o jogador executa sobre cada um. Marcar, em cada objeto interativo descrito, se é item do cotidiano do público-alvo. O documento mostra o total de objetos interativos quando lista todos os objetos sobre os quais o jogador age
  - o documento descreve o público-alvo (faixa etária, série ou perfil) e cita os itens do cotidiano dele, ou os objetos de um local da rotina atribuído a ele
  - o documento descreve a ação que o jogador executa sobre o objeto e a resposta do jogo
  - o objeto descrito é item do cotidiano do público-alvo, com o nome e a função que tem fora do jogo
  - o item do cotidiano descrito só como elemento visual, sem ação do jogador, não é objeto interativo e não entra na conta
- Vídeo: Registrar, com o instante, cada objeto sobre o qual o jogador executa ação: o nome exibido pelo jogo, a ação executada e a resposta do jogo, contando uma vez os objetos iguais. Comparar cada objeto registrado com a lista de itens do cotidiano do GDD ou documento equivalente. O vídeo só mostra os objetos com que o jogador gravado interagiu, e sem o documento não classifica nenhum como item do cotidiano. Sem código, o total de objetos interativos é desconhecido
  - o jogador executa ação sobre o objeto, e o jogo responde com mudança de estado ou com mensagem
  - o objeto é representado com o nome e a função que tem fora do jogo e consta no documento como item do cotidiano do público-alvo
  - o objeto visto sem ação do jogador conta como não observado: o vídeo não mostra se ele é interativo
  - nenhum documento foi entregue: os objetos interativos registrados contam como existentes e não observados, e não como objetos que não atendem

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente o público-alvo (faixa etária, série ou perfil) e os itens do cotidiano do público-alvo, citados pelo nome, ou os objetos de um local da rotina atribuído ao público-alvo (casa, escola, bairro, transporte). Registrar os objetos do jogo que são item do cotidiano do público-alvo, com a ação que o jogador executa sobre cada um e a resposta do jogo
- Design: Trocar objetos interativos fantásticos, inventados ou de ambiente especializado por itens do cotidiano do público-alvo, nos termos das definições, com o nome e a função que têm fora do jogo. Definir, para os itens do cotidiano que hoje aparecem só como elemento visual, ao menos uma ação do jogador (examinar, pegar, usar, abrir, mover, combinar ou selecionar) e a resposta do jogo a essa ação, com mudança de estado ou mensagem
- Código: Dar aos objetos do jogo o nome e a função de itens do cotidiano do público-alvo citados no GDD ou documento equivalente. Acrescentar, aos itens do cotidiano sem interação, um manipulador de evento de ação do jogador (examinar, pegar, usar, abrir, mover, combinar ou selecionar) que responda com mudança de estado ou mensagem

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D32 de Carvalho (2020), da categoria Realismo. Os objetos que o jogador já conhece ligam o que ele faz no jogo à sua experiência fora dele. O valor diz à equipe de desenvolvimento quanto do que o jogador manipula vem do cotidiano do público a que o jogo se destina. |
| Validade de representação do conceito | Para Vigotski os conceitos cotidianos se formam na experiência do sujeito em seu contexto sócio-histórico e são a base sobre a qual os conceitos científicos se desenvolvem; objetos que o jogador já conhece do cotidiano e com os quais age no jogo ligam a atividade a essa experiência. A familiarização vem da ação sobre o objeto, e por isso o objeto só visto não entra na conta. O indicador operacionaliza «objetos do cotidiano com os quais o jogador pode se familiarizar» como a fração dos objetos interativos que o documento atribui à rotina do público-alvo e que o jogo representa com o nome e a função que têm fora dele. Ele não mede se o jogador de fato reconhece o objeto, nem se o objeto tem relação com o conteúdo. A ligação com o cotidiano pela premissa (D30) e pelo conteúdo em situação (D31) fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se dois objetos são iguais e contam uma vez; em decidir se o objeto do jogo tem a mesma função que tem fora dele; e em reconhecer, no documento, que um local da rotina foi atribuído ao público-alvo. As definições de objeto interativo e de item do cotidiano tratam dos três. A classificação vem do documento, e não do juízo do avaliador sobre o que é cotidiano. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que tem ao menos um objeto interativo e cujo GDD ou documento equivalente descreve o público-alvo. Não alcança o jogo sem objeto interativo: nele o denominador é zero e o valor é 0, com o motivo registrado. Os elementos de interface e os objetos que o jogador só vê ficam fora da contagem. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada objeto interativo trocado por um item do cotidiano sobe o valor em 1 ÷ número de objetos interativos. Tornar interativo um item do cotidiano que era só visual também sobe o valor, porque aumenta numerador e denominador. |
| Especificidade ao programa | O valor muda sem que os objetos mudem em dois casos: quando o documento passa a citar entre os itens da rotina um objeto que o jogo já tinha, e quando o jogo remove objetos interativos que não são do cotidiano. A exigência de 100% não é o ideal de todo jogo: um jogo de laboratório tem, com razão, objetos especializados, e o valor baixo ali descreve o jogo, e não um defeito. Por isso o valor deve ser lido com a lista de objetos. |
| Transparência metodológica na sua construção | A fórmula e a definição de item do cotidiano do público-alvo estão neste arquivo, e a de objeto interativo, em catalog/definicoes.yaml. Escolhas declaradas: só o documento classifica um objeto como item do cotidiano; objetos iguais contam uma vez; o objeto só visto e o elemento de interface não entram; todo objeto pesa igual, seja central ou secundário. |
| Comunicabilidade ao público | Lê-se como «de cada 100 objetos com que o jogador interage, tantos são coisas do dia a dia do público a que o jogo se destina». O relatório lista os objetos que contam e os que não contam. |
| Factibilidade operacional para sua obtenção | O indicador exige o GDD ou documento equivalente para a classificação. Com o documento e o código, o custo é baixo a médio: os objetos interativos se listam pelos manipuladores de evento. Com o documento e o vídeo, só se decidem os objetos com que o jogador gravado interagiu, e o total continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por objeto interativo. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D33 — Adaptação ao desempenho

- Diretriz: Os desafios devem ser personalizados de acordo com o desempenho do jogador (Carvalho (2020), Quadro 3)
- Categoria: Personalização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada desafio depois do primeiro, ao menos um parâmetro do desafio é definido por regra que lê uma métrica de desempenho registrada do jogador e produz valores diferentes conforme a métrica

**Cálculo.** desafios, sem contar o primeiro, com ao menos um parâmetro ajustado por métrica de desempenho ÷ desafios, sem contar o primeiro

- denominador zero: O jogo tem um só desafio: não há desafio depois do primeiro

**Cobertura.** desafios observados ÷ desafios existentes, sem contar o primeiro desafio nos dois

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *primeiro desafio*: o desafio que o jogo apresenta primeiro a quem começa uma partida nova; quando o jogador escolhe por onde começar, o primeiro na ordem em que o jogo lista os desafios; ele fica fora do numerador e do denominador, porque antes dele não há desempenho registrado
- *métrica de desempenho*: um valor que o jogo calcula e guarda durante a partida a partir do resultado do jogador nos desafios (pontuação, número de respostas corretas ou incorretas, taxa de acerto, tempo gasto ou número de tentativas); não contam a escolha entre opções que o jogo não avalia como correta ou incorreta (medida em D34), o nível de dificuldade escolhido pelo jogador, o dado informado antes do jogo (idade, perfil) e o valor que o jogo não guarda
- *parâmetro do desafio*: um valor que define o que o jogador enfrenta no desafio: a dificuldade (nível, velocidade, tolerância a falhas), a quantidade (de itens, de perguntas, de tentativas permitidas), o tempo disponível, a meta de conclusão ou o conteúdo (qual pergunta, objetivo ou situação é apresentado); não contam o texto de feedback, a dica ou a orientação (medidos em D17 e D18), a aparência (cor, avatar, tema visual) e a pontuação ou recompensa concedida
- *ajustado por métrica de desempenho*: o desafio conta quando, no início dele ou em uma nova rodada ou tentativa dele, o valor de ao menos um parâmetro do desafio é definido por regra que lê uma métrica de desempenho registrada do jogador e produz ao menos dois valores diferentes do parâmetro para ao menos dois valores diferentes da métrica; avançar para o próximo desafio ou repetir o mesmo conforme o resultado não conta, porque nenhum valor de parâmetro do desafio apresentado difere entre os dois casos; o aumento de parâmetro por ordem fixa dos desafios, igual para todo jogador, e a escolha manual do parâmetro pelo jogador também não contam
- *regra de desempenho ou de ação*: se a regra lê resposta correta ou incorreta, tempo, pontuação ou número de tentativas, a personalização é de desempenho (D33); se lê qual opção, item, caminho ou modo de agir foi usado, é de ação (D34); a regra que lê os dois conta nas duas diretrizes
- *escopo*: a mudança só do texto de feedback conforme a ação ou o histórico do jogador é medida em D18

**Evidência.**

- Código: Listar os desafios na ordem do jogo e separar o primeiro. Localizar as variáveis que guardam métricas de desempenho (pontuação, respostas corretas e incorretas, tempo, tentativas) e as funções que definem os parâmetros de cada desafio. Para cada desafio depois do primeiro, verificar se algum parâmetro é atribuído por regra que lê uma métrica, com ao menos dois ramos ou valores. Rastrear a indireção: de cada atribuição de parâmetro, seguir para trás até as entradas que a definem, e de cada métrica guardada, seguir para frente até todos os leitores dela, atravessando apelidos de variável, estado salvo, eventos ou mensagens e tabelas de dados (JSON, arquivos de fases). O código mostra o total de desafios
  - um parâmetro do desafio é atribuído por regra que lê uma métrica de desempenho guardada, e o valor do parâmetro difere entre dois valores da métrica: o desafio conta
  - os leitores da métrica só exibem pontuação, relatório ou texto de feedback, ou só decidem entre avançar para o próximo desafio e repetir o mesmo: o desafio não conta
  - o parâmetro cresce por ordem fixa dos desafios, igual para todo jogador, ou é escolhido pelo jogador: o desafio não conta
  - o jogo não guarda nenhuma métrica de desempenho: nenhum desafio conta
- Documentação: Verificar no GDD ou documento equivalente as métricas de desempenho que o jogo registra e as regras de adaptação de cada desafio depois do primeiro: qual parâmetro muda, para qual valor da métrica e para qual valor do parâmetro. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento descreve, para o desafio, o parâmetro e a regra que o define a partir de uma métrica, com ao menos dois valores do parâmetro para dois valores da métrica: o desafio conta
  - o documento descreve o desafio e as suas regras sem nenhuma regra de adaptação, ou só com a regra que decide entre avançar e repetir: o desafio não conta
  - o desafio citado só pelo nome, sem a descrição das suas regras, conta como existente e não observado
- Vídeo: não é fonte deste indicador

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente as métricas de desempenho que o jogo registra. Registrar, para cada desafio depois do primeiro, o parâmetro definido a partir de uma métrica de desempenho e a regra que o define, com ao menos dois valores do parâmetro para dois valores da métrica
- Design: Definir ou usar ao menos uma métrica de desempenho que o jogo registre (pontuação, respostas corretas ou incorretas, tempo ou tentativas). Definir, em cada desafio depois do primeiro, uma regra que atribua a um parâmetro do desafio, nos termos das definições, valores diferentes para ao menos dois valores dessa métrica, e não apenas a decisão entre avançar para o próximo desafio e repetir o mesmo
- Código: Acrescentar ou usar o cálculo de uma métrica de desempenho do jogador (pontuação, respostas corretas ou incorretas, tempo ou tentativas) e uma variável que a guarde. Acrescentar, na função que define um parâmetro de cada desafio depois do primeiro, uma regra que leia essa métrica e atribua ao parâmetro ao menos dois valores diferentes para dois valores da métrica, e não apenas exiba pontuação, relatório ou feedback nem decida só entre avançar para o próximo desafio e repetir o mesmo

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D33 de Carvalho (2020), da categoria Personalização. Um desafio definido pelo que o jogador mostrou fazer supõe que o jogo registra e usa o desempenho dele; sem isso, o jogo pede o mesmo a todo jogador. O valor diz à equipe de desenvolvimento em que parte do jogo o desafio é igual para todo jogador e ao professor quanto o jogo se ajusta ao aluno sem a sua intervenção. |
| Validade de representação do conceito | Vigotski distingue o que a criança realiza sozinha do que realiza com auxílio. Essa distinção descreve o desenvolvimento de cada pessoa, e não uma tarefa (Chaiklin, 2011); por isso o indicador não afirma que o desafio fica na zona de desenvolvimento proximal do jogador, que não se observa no jogo. O que se observa é se o jogo usa o desempenho registrado do jogador para definir o que pede a ele em seguida: um desafio de parâmetros fixos fica igual para jogadores com desempenhos diferentes. A decisão entre avançar para o próximo desafio e repetir o mesmo não muda o que o desafio exige do jogador, e por isso não conta como personalização. O indicador operacionaliza «personalizado de acordo com o desempenho» como o desafio em que ao menos um parâmetro é definido por regra que lê uma métrica registrada. Ele mede se a regra existe; não mede se o ajuste é adequado ao jogador nem se a mudança é perceptível. A mudança só do texto de feedback é medida em D18, e o ajuste pela escolha ou ação do jogador, em D34. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em qual é o primeiro desafio, no jogo em que o jogador escolhe por onde começar; em decidir se o valor lido pela regra é métrica de desempenho ou ação do jogador; e em seguir a indireção no código até o leitor da métrica, que pode estar em tabela de dados ou em estado salvo. As definições locais e o procedimento tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo com dois ou mais desafios. Não alcança o jogo de um só desafio: nele o denominador é zero e o valor é 0, com o motivo registrado, ainda que o jogo ajuste as rodadas desse desafio ao desempenho. O primeiro desafio de todo jogo fica fora da conta. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que passa a ter um parâmetro ajustado sobe o valor em 1 ÷ (número de desafios − 1). Em um jogo com 5 desafios, cada um vale 25 pontos percentuais. O valor não responde ao número de parâmetros ajustados nem ao tamanho do ajuste: um parâmetro basta. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou texto de feedback. Sobe, sem que a personalização melhore, quando o jogo acrescenta a cada desafio uma regra mínima (dois valores de um parâmetro para dois valores da métrica), ainda que o ajuste seja irrelevante para o jogador, e quando o jogo é dividido em menos desafios, deixando de fora os que não se ajustam. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e as definições de primeiro desafio, de métrica de desempenho e de parâmetro do desafio estão neste arquivo. Escolhas declaradas: o primeiro desafio não entra na conta; um parâmetro ajustado basta para o desafio contar; avançar ou repetir conforme o resultado não conta; o vídeo não é fonte, porque uma gravação não mostra que outro desempenho levaria a outro valor do parâmetro. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, sem contar o primeiro, tantos mudam conforme o desempenho do jogador». O relatório lista, por desafio, o parâmetro ajustado, a métrica lida e a prova. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é alto: é preciso seguir cada métrica até os seus leitores e cada parâmetro até as suas entradas, atravessando estado salvo e tabelas de dados. Com o GDD, o custo é baixo quando o documento descreve as regras de adaptação, o que é raro. O vídeo não é fonte deste indicador. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D34 — Adaptação às ações

- Diretriz: Os desafios devem ser personalizados de acordo com as ações do jogador (Carvalho (2020), Quadro 3)
- Categoria: Personalização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Em cada desafio depois do primeiro, ao menos um parâmetro do desafio é definido por regra que lê uma ação anterior do jogador e produz valores diferentes conforme a ação

**Cálculo.** desafios, sem contar o primeiro, com ao menos um parâmetro ajustado por ação anterior do jogador ÷ desafios, sem contar o primeiro

- denominador zero: O jogo tem um só desafio: não há desafio depois do primeiro

**Cobertura.** desafios observados ÷ desafios existentes, sem contar o primeiro desafio nos dois

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *primeiro desafio*: o desafio que o jogo apresenta primeiro a quem começa uma partida nova; quando o jogador escolhe por onde começar, o primeiro na ordem em que o jogo lista os desafios; ele fica fora do numerador e do denominador, porque antes dele não há ação anterior guardada
- *ação anterior do jogador*: uma escolha ou ação deliberada do jogador, feita antes do desafio ou da rodada que ela ajusta, que o jogo guarda (em variável, marcador de estado, inventário ou histórico) e cujo valor identifica qual opção, item, caminho ou modo de agir o jogador usou (escolha de diálogo, objeto ou personagem escolhido, caminho seguido, forma de resolver uma situação), sendo caminho seguido a sequência de opções ou ramos que o jogador escolheu; não contam o valor que mede o resultado do jogador (pontuação, respostas corretas ou incorretas, tempo, tentativas), medido em D33, e a seleção direta, por menu, do próprio desafio ou do seu nível de dificuldade
- *parâmetro do desafio*: um valor que define o que o jogador enfrenta no desafio: a dificuldade (nível, velocidade, tolerância a falhas), a quantidade (de itens, de perguntas, de tentativas permitidas), o tempo disponível, a meta de conclusão ou o conteúdo (qual pergunta, objetivo ou situação é apresentado); não contam o texto de feedback, a dica ou a orientação (medidos em D17 e D18), a aparência (cor, avatar, tema visual) e a pontuação ou recompensa concedida
- *ajustado por ação anterior do jogador*: o desafio conta quando, no início dele ou em uma nova rodada ou tentativa dele, o valor de ao menos um parâmetro do desafio é definido por regra que lê o valor de uma ação anterior do jogador e produz ao menos dois valores diferentes do parâmetro para ao menos dois valores diferentes da ação; a mudança só do enredo, da aparência ou do texto de feedback não conta, e a ramificação apenas entre avançar para o próximo desafio e repetir o mesmo também não; a missão X no lugar da missão Y conta só se o objetivo, os itens, a quantidade ou o tempo diferem entre elas, e não se diferem só no enredo
- *regra de desempenho ou de ação*: se a regra lê resposta correta ou incorreta, tempo, pontuação ou número de tentativas, a personalização é de desempenho (D33); se lê qual opção, item, caminho ou modo de agir foi usado, é de ação (D34); a regra que lê os dois conta nas duas diretrizes
- *escopo*: a mudança só do texto de feedback conforme a ação ou o histórico do jogador é medida em D18, e a escolha direta do que jogar, em D03

**Evidência.**

- Código: Listar os desafios na ordem do jogo e separar o primeiro. Localizar as variáveis, os marcadores de estado e os históricos que guardam escolhas e ações do jogador (escolha de diálogo, objeto ou personagem escolhido, caminho seguido) e as funções que definem os parâmetros de cada desafio. Para cada desafio depois do primeiro, verificar se algum parâmetro é atribuído por regra que lê o valor guardado, com ao menos dois ramos ou valores. Rastrear a indireção: de cada atribuição de parâmetro, seguir para trás até as entradas que a definem, e de cada escolha ou ação guardada, seguir para frente até todos os leitores dela, atravessando apelidos de variável, estado salvo, eventos ou mensagens e tabelas de dados (JSON, arquivos de fases). O código mostra o total de desafios
  - um parâmetro do desafio é atribuído por regra que lê uma ação anterior guardada, e o valor do parâmetro difere entre dois valores da ação: o desafio conta
  - os leitores da ação guardada só alteram enredo, aparência ou texto de feedback, ou só decidem entre avançar para o próximo desafio e repetir o mesmo: o desafio não conta
  - o jogo guarda só métricas de desempenho ou só a seleção direta do desafio ou do seu nível de dificuldade: nenhum desafio conta
- Documentação: Verificar no GDD ou documento equivalente as escolhas e ações do jogador que o jogo guarda e as regras que ligam cada uma a um parâmetro de cada desafio depois do primeiro: qual parâmetro muda, para qual valor da ação e para qual valor do parâmetro. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento descreve, para o desafio, o parâmetro e a regra que o define a partir de uma ação anterior, com ao menos dois valores do parâmetro para dois valores da ação: o desafio conta
  - o documento descreve o desafio e as suas regras sem nenhuma regra desse tipo, ou só com ramificação entre avançar e repetir ou com missões que diferem só no enredo: o desafio não conta
  - o desafio citado só pelo nome, sem a descrição das suas regras, conta como existente e não observado
- Vídeo: O vídeo só mostra que um desafio conta, e só por par de ocorrências comparáveis: uma gravação mostra o que o jogador gravado fez, e não que outra ação levaria a outro valor do parâmetro. Registrar, com o instante, duas ocorrências do mesmo ponto de decisão com ações anteriores diferentes (na mesma gravação ou em gravações distintas) e o valor observável do parâmetro do desafio que vem depois, em cada uma. O desafio sem par de ocorrências fica como não observado. O vídeo mostra o total de desafios quando exibe uma tela que os lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - no par registrado, o valor do parâmetro do desafio difere entre as duas ocorrências: o desafio conta
  - no par registrado, o valor do parâmetro não difere: o par não prova que o jogo não personaliza, e o desafio fica como não observado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente as escolhas e ações do jogador que o jogo guarda. Registrar, para cada desafio depois do primeiro, o parâmetro definido a partir de uma ação anterior do jogador e a regra que o define, com ao menos dois valores do parâmetro para dois valores da ação
- Design: Definir ou usar ao menos uma ação anterior do jogador que o jogo guarde (escolha de diálogo, objeto ou personagem escolhido, caminho seguido ou forma de resolver uma situação). Definir, em cada desafio depois do primeiro, uma regra que atribua a um parâmetro do desafio, nos termos das definições, valores diferentes para ao menos dois valores dessa ação, e não apenas mudança de enredo, aparência ou texto de feedback nem a decisão entre avançar para o próximo desafio e repetir o mesmo
- Código: Acrescentar ou usar uma variável, marcador de estado ou histórico que guarde uma ação anterior do jogador (escolha de diálogo, objeto ou personagem escolhido, caminho seguido ou forma de resolver uma situação). Acrescentar, na função que define um parâmetro de cada desafio depois do primeiro, uma regra que leia esse valor guardado e atribua ao parâmetro ao menos dois valores diferentes para dois valores da ação, e não apenas altere enredo, aparência ou texto de feedback nem decida só entre avançar para o próximo desafio e repetir o mesmo

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D34 de Carvalho (2020), da categoria Personalização. Quando o desafio seguinte reflete o que o jogador escolheu fazer, a escolha passa a ter consequência no jogo. O valor diz à equipe de desenvolvimento em que parte do jogo as escolhas do jogador não mudam o que ele enfrenta depois. |
| Validade de representação do conceito | Em Vigotski o sujeito aprende agindo sobre o meio por meio de instrumentos e signos; quando o desafio seguinte reflete o que o jogador escolheu fazer, e não só o resultado que obteve, a escolha passa a ter consequência na atividade. A ramificação entre avançar e repetir, e a missão que difere só no enredo, não mudam o que o desafio exige do jogador, e por isso não contam como personalização. O indicador operacionaliza «personalizado de acordo com as ações» como o desafio em que ao menos um parâmetro é definido por regra que lê uma ação anterior guardada (qual opção, item, caminho ou modo de agir). Ele mede se a regra existe; não mede se a consequência é coerente com a escolha nem se o jogador a percebe. O ajuste pelo resultado é medido em D33, a mudança só do texto de feedback, em D18, e a escolha direta do que jogar, em D03. |
| Confiabilidade da medida | Dois avaliadores podem divergir em quatro pontos: em qual é o primeiro desafio, no jogo em que o jogador escolhe por onde começar; em decidir se o valor lido pela regra é ação do jogador ou métrica de desempenho; em decidir se duas missões alternativas diferem no que exigem ou só no enredo; e em seguir a indireção no código até o leitor da ação guardada. As definições locais e o procedimento tratam dos quatro. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo com dois ou mais desafios. Não alcança o jogo de um só desafio: nele o denominador é zero e o valor é 0, com o motivo registrado, ainda que as rodadas desse desafio mudem conforme as ações do jogador. O primeiro desafio de todo jogo fica fora da conta. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que passa a ter um parâmetro ajustado por ação anterior sobe o valor em 1 ÷ (número de desafios − 1). Em um jogo com 5 desafios, cada um vale 25 pontos percentuais. O valor não responde ao número de escolhas lidas nem ao tamanho do ajuste: um parâmetro basta. |
| Especificidade ao programa | O valor não muda com gráficos nem com ramificação só de enredo. Sobe, sem que a personalização melhore, quando o jogo acrescenta a cada desafio uma regra mínima que lê uma escolha qualquer, ainda que a consequência seja irrelevante, e quando o jogo é dividido em menos desafios. Com vídeo como única fonte, só se observa o desafio que conta, de modo que o valor tende a 100% com cobertura baixa; a leitura depende da cobertura. |
| Transparência metodológica na sua construção | A fórmula e as definições de primeiro desafio, de ação anterior do jogador e de parâmetro do desafio estão neste arquivo. Escolhas declaradas: o primeiro desafio não entra na conta; um parâmetro ajustado basta para o desafio contar; a diferença só de enredo não conta; o vídeo só prova que o desafio conta, por par de ocorrências, e nunca que não conta. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, sem contar o primeiro, tantos mudam conforme o que o jogador escolheu ou fez antes». O relatório lista, por desafio, o parâmetro ajustado, a ação lida e a prova. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é alto: é preciso seguir cada escolha guardada até os seus leitores e cada parâmetro até as suas entradas. Com o GDD, o custo é baixo quando o documento descreve as consequências das escolhas, o que é raro. Com o vídeo, o custo é alto e a cobertura é baixa: é preciso gravar duas vezes o mesmo ponto de decisão, com ações diferentes, para cada desafio. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D35 — Criação de desafios

- Diretriz: O jogo deve permitir que o jogador crie desafios para outros jogadores (Carvalho (2020), Quadro 3)
- Categoria: Personalização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogador cria um desafio, e o jogo o disponibiliza a outro jogador, que o joga

**Cálculo.** componentes presentes ÷ componentes decididos, em uma lista de 2

- componente `criacao`: o jogador cria um desafio: monta-o com ao menos um elemento de conteúdo que o jogo não fornece pronto e com a condição de conclusão definida por ele, e o jogo o guarda como desafio jogável
- componente `outro_jogador`: outro jogador joga o desafio criado: o jogo o guarda em armazenamento compartilhado entre jogadores e oferece a outro jogador uma ação para abri-lo e jogá-lo
- por que componentes: A criação de desafios é uma mecânica do jogo inteiro: existe ou não existe, e não varia de uma missão para outra. Contada por missão, daria sempre 0% ou 100%. Os dois componentes separam criar o desafio de fazê-lo chegar a outro jogador, e o valor assume 0%, 50% ou 100%

**Cobertura.** componentes decididos ÷ 2; o componente está decidido quando alguma fonte o mostra presente, ou quando o código ou a documentação permitem afirmar que está ausente

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *desafio criado pelo jogador*: um desafio que o jogador monta com ao menos um elemento de conteúdo que o jogo não fornece pronto (pergunta ou resposta digitadas, elementos do desafio posicionados ou combinados pelo jogador, ou regra montada por ele) e com a condição de conclusão definida por ele (resposta correta, ponto de chegada ou meta); não contam escolher um desafio pronto, alterar só a dificuldade, a aparência ou a ordem de desafios prontos, e construir objeto ou estrutura sem condição de conclusão (medido em D12)
- *outro jogador*: uma pessoa diferente do autor do desafio que joga e que o jogo identifica por uma identidade de jogador diferente da do autor (perfil, conta ou nome de usuário, local ou remota); o compartilhamento no mesmo dispositivo conta só se o desafio fica guardado sob uma identidade de jogador diferente da do autor, e passar o dispositivo a outra pessoa sem guardar o desafio sob outra identidade não conta; outra instalação ou outro dispositivo que abre o desafio por código, arquivo ou servidor de compartilhamento conta como identidade de jogador distinta da do autor; o próprio autor e o personagem não jogável não contam
- *disponibilização a outro jogador*: o jogo disponibiliza o desafio criado a outro jogador quando o guarda em armazenamento compartilhado entre jogadores (servidor, arquivo ou código de compartilhamento) e oferece ao outro jogador uma ação do jogo para abri-lo (lista, convite, importação ou código) e jogá-lo; o desafio que só o autor pode abrir não é disponibilizado
- *escopo*: este indicador mede a criação de desafio com condição de conclusão e a sua chegada a outro jogador: a construção de objeto ou estrutura que persiste, sem exigir que outro a jogue, é medida em D12, e a troca de mensagens ou registros entre jogadores, em D07

**Evidência.**

- Código: Localizar o editor ou a lógica de criação de desafio, a gravação do desafio criado (arquivo, registro ou código de compartilhamento), o armazenamento compartilhado entre jogadores e o carregador que abre no jogo o desafio criado por outro jogador. O código decide os dois componentes, como presentes ou como ausentes
  - existe lógica em que o jogador define ao menos um elemento de conteúdo e a condição de conclusão de um desafio, e o jogo guarda o resultado como desafio jogável: o primeiro componente está presente
  - o desafio criado é gravado em armazenamento compartilhado entre jogadores, e existe lógica que o lista, importa ou abre para um jogador diferente do autor e o executa como desafio jogável: o segundo componente está presente
  - o desafio criado só pode ser aberto pelo autor: o primeiro componente está presente e o segundo, ausente
  - não há editor nem lógica de criação de desafio, ou o jogador só escolhe ou configura desafios prontos: os dois componentes estão ausentes
- Documentação: Verificar no GDD ou documento equivalente a mecânica de criação de desafio: o que o jogador define, como o desafio é compartilhado e como outro jogador o abre e o joga. O documento que descreve todas as mecânicas do jogo e não traz criação de desafio permite afirmar os dois componentes ausentes
  - o documento descreve o que o jogador define ao criar o desafio (elemento de conteúdo e condição de conclusão)
  - o documento descreve como o desafio criado chega a outro jogador (armazenamento compartilhado e ação de abri-lo) e que o outro jogador o joga
  - o documento descreve a criação e diz que só o autor joga o desafio: o primeiro componente está presente e o segundo, ausente
- Vídeo: Registrar, com o instante, o momento em que o jogador cria um desafio e o momento em que outro jogador abre e joga um desafio criado, na mesma gravação ou em gravações distintas. O vídeo mostra componente presente; sozinho, não permite afirmar que um componente está ausente, porque a falta da criação na gravação não prova que o jogo não a oferece
  - o jogador define elemento de conteúdo e condição de conclusão de um desafio, e o jogo o guarda: o primeiro componente está presente
  - um jogador abre e joga, dentro do jogo, o desafio que o vídeo mostra ter sido criado por jogador diferente, ou um desafio de que o jogo exibe como autor um jogador diferente de quem o abre: o segundo componente está presente

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a mecânica de criação de desafio, com o elemento de conteúdo e a condição de conclusão que o jogador define. Registrar como o desafio criado chega a outro jogador, com o armazenamento compartilhado entre jogadores e a ação que abre o desafio criado, e que o outro jogador joga esse desafio
- Design: Definir uma mecânica em que o jogador crie um desafio, nos termos das definições, com ao menos um elemento de conteúdo e a condição de conclusão definidos por ele. Definir que o jogo guarde o desafio criado em armazenamento compartilhado entre jogadores (servidor, arquivo ou código de compartilhamento). Definir uma ação do jogo (lista, convite, importação ou código) pela qual outro jogador, nos termos das definições, abra e jogue o desafio criado
- Código: Acrescentar ou usar um editor ou lógica de criação em que o jogador defina ao menos um elemento de conteúdo e a condição de conclusão de um desafio e que guarde o resultado como desafio jogável. Acrescentar a gravação do desafio criado em armazenamento compartilhado entre jogadores (servidor, arquivo ou código de compartilhamento). Acrescentar uma lógica que liste, importe ou abra o desafio criado para um jogador com identidade de jogador diferente da do autor e o execute como desafio jogável

**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: D07.

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D35 de Carvalho (2020), da categoria Personalização. Criar um desafio para um par é uma das poucas formas de o jogador assumir, dentro do jogo, o papel de quem organiza a tarefa do outro. O valor diz à equipe de desenvolvimento se o jogo tem a mecânica de criação e se o que o jogador cria chega a outro jogador. |
| Validade de representação do conceito | Em Vigotski a interação social entre pares cria a zona de desenvolvimento proximal, e quem cria um desafio para outro assume o papel de organizar a tarefa do par e antecipar o que ele consegue fazer, o que é uma forma de mediação entre jogadores. Um elemento de conteúdo definido pelo jogador é o mínimo que distingue o desafio criado de um desafio pronto, e a diretriz não fixa quantidade maior. O indicador operacionaliza «criar desafios para outros jogadores» em dois componentes: o jogador criar um desafio com condição de conclusão, e o desafio chegar a outro jogador, que o joga. Ele mede a mecânica que o jogo oferece; não mede se os jogadores a usam, a qualidade dos desafios criados nem se eles tratam do conteúdo a ser aprendido. |
| Confiabilidade da medida | Os dois componentes são verificáveis no código, e a divergência esperada é pequena. Dois avaliadores podem divergir em decidir se configurar um desafio pronto com muitas opções é criar um desafio, e em decidir se quem joga no mesmo dispositivo é outro jogador. As definições locais de desafio criado e de outro jogador tratam dos dois. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Aplica-se a todo jogo, inclusive ao de um só jogador e ao que não tem editor, que saem com 0%: não existe «não se aplica» por falta de recurso. Trata do jogo inteiro, e não de cada missão. |
| Sensibilidade às ações previstas | O valor só assume 0%, 50% e 100%. Responde às duas mudanças que a diretriz pede (criar a mecânica de criação; fazer o desafio criado chegar a outro jogador) e a nenhuma mudança menor que essas. |
| Especificidade ao programa | O valor só muda quando um dos dois componentes muda. Não distingue o editor que só permite digitar uma pergunta do editor completo de fases, nem o compartilhamento por servidor do compartilhamento por código copiado à mão. |
| Transparência metodológica na sua construção | Os dois componentes, a justificativa da forma e as definições de desafio criado e de outro jogador estão neste arquivo. Escolhas declaradas: o desafio que só o autor joga vale metade; um elemento de conteúdo definido pelo jogador basta; o recurso é avaliado no jogo inteiro, sem contagem por missão; o vídeo sozinho não prova ausência. |
| Comunicabilidade ao público | Lê-se como «o jogo tem tantos dos 2 componentes da criação de desafios»: 0% é sem criação, 50% é desafio que só o autor joga, 100% é desafio criado que outro jogador joga. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo: basta procurar o editor e o carregador de desafios criados, e a ausência deles decide os dois componentes. Com o GDD, basta a descrição das mecânicas. Com o vídeo, é preciso gravação da criação e gravação de outro jogador abrindo o desafio, e ele não decide ausência. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe nos dois componentes, cada um com a sua prova. Não se decompõe por missão, por jogador nem por turma. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D36 — Organização de informações

- Diretriz: O jogador deve organizar informações (Carvalho (2020), Quadro 3)
- Categoria: Organização
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** O jogador organiza cada informação coletável, e o estado organizado persiste e é consultado depois

**Cálculo.** informações coletáveis sobre as quais o jogador executa uma operação de organização, com o estado organizado guardado e consultado depois ÷ informações coletáveis

- denominador zero: O jogo não tem informação coletável: nada relativo a objetivo de aprendizagem é obtido por ação do jogador e guardado pelo jogo

**Cobertura.** informações coletáveis observadas ÷ informações coletáveis existentes

**Definições.**

- *informação coletável*: cada item, dado, texto, imagem ou medida, relativo a ao menos um objetivo de aprendizagem listado no GDD ou documento equivalente, que o jogador pode obter por ação própria e que o jogo guarda (inventário, diário, caderno ou painel) para consulta ou uso posterior; é relativo a um objetivo quando o GDD ou documento equivalente, ou a marcação do item no código (campo, identificador ou etiqueta de objetivo), o associa a esse objetivo; cada informação distinta conta uma vez: informações de conteúdo diferente contam em separado, ainda que sejam do mesmo tipo, e as cópias de uma mesma informação contam como uma
- *objetivo de aprendizagem*: cada conceito, fato ou procedimento listado como conteúdo a ser aprendido no GDD ou documento equivalente, e só essa lista define os objetivos avaliados
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *desafio*: cada missão ou minijogo
- *sessão de jogo*: o período contínuo entre o jogador iniciar o jogo, ou carregar um estado salvo, e encerrá-lo (fechar o jogo ou voltar ao menu inicial)
- *operação de organização*: uma ação do jogador que define, para a informação, a categoria, o grupo, a posição, a ordem ou o rótulo com que o jogo a guarda, escolhido pelo jogador entre ao menos duas possibilidades oferecidas pelo jogo (classificar em categorias, agrupar, ordenar, posicionar em mapa, quadro, diário ou inventário, rotular); não contam o preenchimento automático de inventário, diário ou lista em que o jogo decide a posição, o grupo e a ordem (a coleta é medida em D11), a ordenação aplicada por regra fixa do jogo, mesmo quando acionada por botão do jogador, e o texto livre digitado em campo de anotação sem categoria, grupo, posição ou ordem escolhidos pelo jogador (a produção de texto é medida em D09)
- *estado organizado*: o conjunto de categorias, grupos, posições, ordens ou rótulos resultante das operações de organização do jogador; o estado organizado persiste quando o jogo o mantém guardado depois de o jogador sair da tela ou do momento em que operou, até o fim da sessão de jogo ou até o jogador desfazê-lo
- *consulta posterior*: o jogador abrir ou ver o estado organizado, ou uma missão ou desafio ler esse estado, depois de o jogador ter saído da tela ou do momento em que operou
- *informação que conta*: a informação coletável conta quando o jogo oferece ao jogador uma operação de organização sobre ela, o estado organizado persiste e há consulta posterior; a que o jogador organiza sem que o estado persista, ou sem consulta posterior, não conta
- *escopo*: este indicador mede a operação do jogador e a persistência e a consulta do resultado, e não a coleta da informação, medida em D11

**Evidência.**

- Código: Listar as informações coletáveis: os itens que o jogador obtém por ação própria, que o jogo guarda e que o código, o GDD ou documento equivalente associam a objetivo de aprendizagem. Localizar as mecânicas de inventário, diário, caderno, mapa, quadro, classificação ou agrupamento e, em cada uma, o trecho que grava a categoria, o grupo, a posição, a ordem ou o rótulo. Para cada informação coletável, verificar se esse dado é escolhido pelo jogador entre ao menos duas possibilidades ou definido pelo jogo, se fica em estrutura que sobrevive à saída da tela (estado global ou dado de salvamento) e se há tela, painel ou leitura em missão ou desafio que o exibe ou lê depois. O código mostra o total de informações coletáveis
  - uma ação do jogador grava, para a informação, categoria, grupo, posição, ordem ou rótulo escolhido entre ao menos duas possibilidades
  - o dado gravado fica em estrutura que sobrevive à saída da tela ou do momento da operação, e não é descartado ao fechá-la
  - existe tela, painel ou leitura em missão ou desafio que exibe ou lê o estado organizado em momento posterior à operação
  - o jogo decide a posição, o grupo e a ordem sem escolha do jogador, descarta o estado ao fechar a tela ou nunca o exibe nem lê depois: a informação não conta
- Documentação: Listar as informações coletáveis que o GDD ou documento equivalente descreve e, para cada uma, verificar a mecânica de organização: o que o jogador faz com ela (classificar, agrupar, ordenar, posicionar, rotular), quem escolhe a categoria, o grupo, a posição, a ordem ou o rótulo, se o estado organizado fica guardado e onde é consultado depois. O documento mostra o total de informações coletáveis quando traz a lista completa delas
  - o documento descreve uma operação em que o jogador escolhe categoria, grupo, posição, ordem ou rótulo para a informação, entre ao menos duas possibilidades
  - o documento descreve que o estado organizado fica guardado depois de o jogador sair da tela ou do momento da operação, e a tela, o painel, a missão ou o desafio que o exibe ou lê depois
  - o documento descreve inventário, diário ou lista preenchidos automaticamente, sem escolha do jogador: a informação não conta
  - a informação que o documento cita sem dizer o que o jogador faz com ela conta como existente e não observada
- Vídeo: O vídeo não decide se um item é relativo a objetivo de aprendizagem: isso vem do código ou da documentação. Registrar, com o instante, cada operação do jogador sobre uma informação coletável (o que ele escolhe, entre quais possibilidades) e cada momento posterior em que o estado organizado aparece de novo, depois de ele sair da tela ou do momento em que operou. A informação conta quando o vídeo mostra a operação e a reaparição. A informação que o vídeo não mostra sendo organizada fica como não observada, porque a falta da operação na gravação não prova que o jogo não a oferece. Sem código ou documentação, o total de informações coletáveis é desconhecido
  - o jogador escolhe categoria, grupo, posição, ordem ou rótulo para a informação, entre ao menos duas possibilidades oferecidas pelo jogo
  - o estado organizado aparece de novo em momento posterior, depois de o jogador sair da tela ou do momento em que operou

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada informação coletável, a operação de organização que o jogador executa sobre ela e a categoria, o grupo, a posição, a ordem ou o rótulo que ele escolhe entre ao menos duas possibilidades. Registrar que o estado organizado fica guardado depois de o jogador sair da tela ou do momento da operação. Registrar a tela, o painel, a missão ou o desafio que exibe ou lê o estado organizado depois da operação
- Design: Definir, para cada informação coletável que o jogo guarda sem escolha do jogador, uma operação de organização, nos termos das definições, com escolha do jogador entre ao menos duas possibilidades, e não preenchimento automático nem texto livre. Definir que o estado organizado fique guardado depois de o jogador sair da tela ou do momento da operação. Incluir uma tela, painel, missão ou desafio que exiba ou leia o estado organizado depois da operação
- Código: Acrescentar ou usar, para cada informação coletável, uma ação do jogador que grave a categoria, o grupo, a posição, a ordem ou o rótulo escolhido por ele entre ao menos duas possibilidades. Trocar a estrutura que guarda esse dado, quando descartada ao fechar a tela, por estado global ou dado de salvamento. Acrescentar ou usar uma tela, painel ou leitura em missão ou desafio que exiba ou leia o estado organizado depois da operação

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D36 de Carvalho (2020), única da categoria Organização. Organizar o que coletou é o passo em que o jogador deixa de acumular itens e passa a relacioná-los. O valor diz à equipe de desenvolvimento que parte das informações do jogo o jogador só guarda, sem estruturar, e ao professor se o jogo pede do aluno classificação, agrupamento ou ordenação. |
| Validade de representação do conceito | Em Vigotski, a memória mediada e a atenção voluntária, funções psicológicas superiores, se apoiam em signos e instrumentos externos, e organizar informações em categorias, grupos ou ordem é operar com esses signos; os conceitos científicos, por sua vez, formam-se como parte de um sistema de relações, e não como itens soltos. Quando o jogo preenche sozinho o inventário ou o diário, o sistema é do jogo e o jogador apenas o consulta. O indicador operacionaliza «organizar informações» como a informação coletável cuja estrutura (categoria, grupo, posição, ordem ou rótulo) é escolhida pelo jogador, persiste e é consultada depois. Ele mede se a operação existe e tem consequência; não mede se a organização feita pelo jogador é correta nem se ele a usa para aprender. A informação que o jogo fornece sem coleta do jogador fica de fora. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na lista das informações coletáveis (o que é relativo a objetivo de aprendizagem); em decidir se uma ação do jogador é operação de organização ou só ordenação por regra fixa do jogo; e em decidir se a reaparição do estado é consulta posterior. As definições tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que tem ao menos uma informação coletável. Não alcança o jogo em que nada relativo a objetivo de aprendizagem é coletado e guardado, o que inclui o jogo em que nem a documentação nem o código associam os itens coletados a um objetivo de aprendizagem: nele o denominador é zero e o valor é 0, com o motivo registrado. Não alcança a organização de informações que o jogo fornece prontas, sem coleta. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada informação coletável que passa a ser organizada pelo jogador, com persistência e consulta, sobe o valor em 1 ÷ número de informações coletáveis. Quando uma só mecânica (um diário com categorias) recebe todas as informações, o valor passa de 0% a 100% em um passo. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem que a organização tenha melhorado, quando o jogo reduz o número de informações coletáveis, deixando só as que o jogador organiza. Uma operação mínima (escolher entre duas categorias) conta tanto quanto um quadro de relações. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e as definições de operação de organização, de estado organizado e de consulta posterior estão neste arquivo, e a de informação coletável, em catalog/definicoes.yaml. Escolhas declaradas: a informação conta pela operação que o jogo oferece, e não pelo que o jogador gravado fez; sem persistência ou sem consulta posterior, a informação não conta, sem meio-termo; o preenchimento automático e o texto livre sem estrutura não contam; toda informação pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 informações que o jogador coleta, tantas são organizadas por ele, ficam guardadas assim e voltam a ser consultadas». O relatório lista as informações que contam e as que não contam, com a prova de cada uma. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: é preciso listar as informações coletáveis e seguir, em cada mecânica de inventário ou diário, quem escolhe a estrutura, onde ela é guardada e quem a lê depois. Com o GDD, depende de o documento descrever a mecânica de organização. Com o vídeo, só se observa a informação que o jogador gravado organiza e reabre, e o total continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por informação coletável e, agrupando-as, por mecânica de organização (diário, mapa, quadro) e por objetivo de aprendizagem. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D37 — Situação-problema explícita

- Diretriz: O jogo, suas missões e mini jogos devem apresentar a situação-problema ao jogador de maneira explícita (Carvalho (2020), Quadro 3)
- Categoria: Resolução de problemas
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** A abertura de cada desafio apresenta a situação-problema ao jogador, em texto ou fala, declarando o estado inicial e o objetivo antes de o jogador poder executar a primeira ação do objetivo

**Cálculo.** desafios cuja abertura declara, em texto ou fala, o estado inicial e o objetivo antes de o jogador poder executar a primeira ação do objetivo ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *situação-problema*: uma situação com estado inicial, objetivo e mais de uma ação possível, cuja resolução exige uma decisão do jogador, e não apenas a repetição de uma mesma ação; escolher entre alternativas prontas, sem estado inicial a ser transformado pelas ações do jogador, não conta como situação-problema
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *abertura do desafio*: o trecho de texto, fala ou legenda exibido antes de o jogador poder executar a primeira ação do objetivo da missão ou do minijogo; a abertura apresenta a situação-problema quando declara, em texto ou fala, o estado inicial (o que há ou ocorre no ponto de partida) e o objetivo (o que o jogador deve alcançar ou resolver); não contam como declaração o título ou o nome sozinho, a instrução de controles ou de interface sozinha (teclas, botões), a ilustração, o ícone ou a cena sem texto nem fala, e o objetivo declarado só depois de o jogador executar uma ação do objetivo
- *fala*: áudio cujo conteúdo é determinável por transcrição, legenda, roteiro, GDD ou audição no vídeo
- *escopo*: este indicador mede só se o estado inicial e o objetivo são declarados antes da ação: o número de ações possíveis e a decisão do jogador, que a abertura não declara, e portanto se o desafio é de fato uma situação-problema, são medidos em D01, e a abertura com dispositivo de curiosidade, em D28

**Evidência.**

- Código: Listar as missões e os minijogos e, em cada um, localizar o texto, a legenda ou a fala exibidos antes de a primeira ação do objetivo poder ser executada (scripts de abertura, caixas de diálogo de início, painéis de missão). Verificar se esse trecho declara o estado inicial e o objetivo, e se o objetivo só é declarado depois de uma ação do jogador. O código mostra o total de desafios
  - existe abertura em texto ou fala, exibida antes de o jogador poder executar a primeira ação do objetivo
  - a abertura declara o estado inicial e o objetivo, e não se limita a título, instrução de controles ou cena sem texto nem fala
  - o desafio sem abertura, ou cuja abertura só declara o objetivo depois de uma ação do jogador, não conta
  - a abertura em arquivo de áudio sem transcrição: o conteúdo não pode ser lido no código, e o desafio conta como existente e não observado
- Documentação: Verificar no GDD, no roteiro ou em documento equivalente, para cada missão e cada minijogo, o texto ou a fala de abertura e o que ele declara. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento traz o texto ou a fala de abertura do desafio, e ela declara o estado inicial e o objetivo antes da primeira ação do objetivo
  - o documento descreve o início do desafio sem abertura, ou com abertura que não declara estado inicial e objetivo: o desafio não conta
  - o desafio cuja abertura o documento não descreve conta como existente e não observado
- Vídeo: Registrar o início de cada missão e de cada minijogo gravado desde o começo: o texto ou a fala exibido antes da primeira ação do objetivo, transcrito, e o instante da primeira ação. A abertura é exibida antes de o jogador agir, e por isso o vídeo decide tanto o desafio que conta como o que não conta. O desafio cuja abertura não foi gravada inteira, ou que o jogador gravado pulou antes de ela ser exibida inteira, fica como não observado. O vídeo mostra o total de desafios quando exibe uma tela que os lista (seleção de fases, mapa ou contador), ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o texto ou a fala exibido antes da primeira ação do objetivo declara o estado inicial e o objetivo
  - o desafio começa sem texto nem fala, ou só com título, instrução de controles ou cena muda: não conta
  - o vídeo sem áudio, em desafio cuja abertura é falada e sem legenda: o conteúdo não é determinável, e o desafio fica como não observado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a lista de missões e minijogos. Registrar, para cada missão e minijogo, o texto ou a fala de abertura e que essa abertura declara o estado inicial e o objetivo antes da primeira ação do objetivo
- Design: Incluir, em cada missão e minijogo sem abertura ou cuja abertura não declara o estado inicial e o objetivo, um texto ou fala de abertura que os declare, nos termos das definições. Definir que essa abertura seja exibida antes de o jogador poder executar a primeira ação do objetivo
- Código: Acrescentar ou usar, em cada missão e minijogo, um script de abertura, caixa de diálogo de início ou painel de missão que exiba em texto, legenda ou fala transcrita o estado inicial e o objetivo, e não só título, instrução de controles ou cena sem texto nem fala. Acrescentar uma condição que impeça a primeira ação do objetivo antes de essa abertura ser exibida

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D37 de Carvalho (2020), única da categoria Resolução de problemas. O jogador só resolve um problema que sabe qual é: sem a abertura, age por tentativa. O valor diz à equipe de desenvolvimento quais missões e minijogos começam sem dizer ao jogador de onde ele parte e aonde deve chegar. |
| Validade de representação do conceito | Para Vigotski a atividade humana é mediada por signos, e a palavra, escrita ou falada, organiza a atenção voluntária e a intenção do sujeito antes da ação. O desafio que começa sem declarar o estado inicial e o objetivo leva o jogador a agir por tentativa, sem saber que problema deve resolver; declará-los em texto ou fala é a mediação mínima que permite planejar a ação. O indicador operacionaliza «apresentar a situação-problema de maneira explícita» como a abertura que declara estado inicial e objetivo antes da primeira ação do objetivo. Ele mede só a apresentação; não mede se o desafio é de fato uma situação-problema (D01), se a declaração é clara para a idade do jogador nem se ele a lê ou ouve. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos desafios (o que é missão e o que é só trecho de missão); em decidir qual é a primeira ação do objetivo, que delimita a abertura; e em decidir se uma frase curta declara o estado inicial ou só o objetivo. As definições de missão, de minijogo e de abertura do desafio tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: o jogo sem divisão em missões conta como uma única missão, de modo que sempre há ao menos um desafio. Alcança a abertura de cada missão e minijogo, e não o que o jogo declara depois, no meio do desafio. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que ganha abertura com estado inicial e objetivo sobe o valor em 1 ÷ número de desafios. Em um jogo com 5 desafios, cada abertura vale 20 pontos percentuais; no jogo com uma só missão, o valor só pode ser 0% ou 100%. |
| Especificidade ao programa | O valor não muda com gráficos nem com dificuldade. Sobe, sem que o jogador entenda melhor o problema, quando o jogo acrescenta a cada abertura uma frase protocolar que cita estado inicial e objetivo, e quando o jogo é dividido em menos missões. O indicador não distingue a abertura que o jogador pode pular da que ele é obrigado a ver. |
| Transparência metodológica na sua construção | A fórmula e a definição de abertura do desafio estão neste arquivo, e as de missão, minijogo, desafio e situação-problema, em catalog/definicoes.yaml. Escolhas declaradas: a abertura precisa declarar os dois, estado inicial e objetivo, sem meio-termo; a declaração só vale em texto ou fala, e não em imagem; o objetivo declarado depois da primeira ação do objetivo não conta; todo desafio pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 missões e minijogos, tantos começam dizendo ao jogador qual é a situação e o que ele deve alcançar». O relatório lista os desafios que contam e os que não contam, com o texto da abertura de cada um. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é baixo quando as aberturas são texto; a fala sem transcrição não se lê. Com o GDD ou o roteiro, o custo é baixo quando o documento traz o texto de abertura de cada missão. Com o vídeo, o custo é baixo por desafio, porque a abertura está no começo, mas é preciso que cada desafio tenha sido gravado desde o início. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, separando os tipos, por missões e por minijogos. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D38 — Informação escrita

- Diretriz: O jogo deve fornecer informações escritas ao jogador (Carvalho (2020), Quadro 3)
- Categoria: Linguagem
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada conteúdo fornecido ao jogador (instrução de missão, diálogo com personagem não jogável e descrição de objeto interativo) tem forma escrita, isto é, texto na tela e não apenas áudio

**Cálculo.** conteúdos fornecidos com forma escrita ÷ conteúdos fornecidos

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** conteúdos fornecidos observados ÷ conteúdos fornecidos existentes

**Definições.**

- *conteúdo fornecido*: cada instrução de missão (o que o jogo diz ao jogador, em texto ou em áudio, sobre o que fazer na missão), cada diálogo com personagem não jogável (a sequência de falas de um ou mais personagens dirigidas ao jogador, iniciada por interação do jogador ou por evento da missão) e cada descrição de objeto interativo (o que o jogo diz, em texto ou em áudio, sobre o que o objeto é ou faz, quando o jogador interage com ele); a instrução conta uma por missão, mesmo quando o jogo não a fornece, e não são conteúdo fornecido o texto que é apenas o nome do objeto ou da missão nem o diálogo ou a descrição que o jogo não fornece em forma alguma
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *objeto interativo*: um objeto do jogo sobre o qual o jogador executa ao menos uma ação (examinar, pegar, tocar, usar, abrir, mover, combinar ou selecionar) e ao qual o jogo responde com mudança de estado ou com mensagem; o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele; objetos iguais (mesmo nome e mesma função) contam uma vez, e não são objeto interativo o objeto que o jogador apenas vê, sem ação possível, nem o elemento de interface (botão, menu, barra)
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *forma escrita*: texto exibido na tela e legível sem áudio (balão, caixa de diálogo, painel, legenda, inclusive a legenda que o jogador pode ativar nas opções, e texto embutido em imagem) que contém todas as ações, nomes e números que o áudio do mesmo conteúdo informa; não contam como forma escrita o ícone, o pictograma, a ilustração e a animação sem texto
- *conteúdo sem forma escrita*: o que o jogo fornece só em áudio (fala, narração ou som) e a instrução de missão que o jogo não fornece em forma alguma
- *escopo*: este indicador mede só se o que o jogo fornece existe por escrito: a produção de texto pelo jogador é medida em D09

**Evidência.**

- Código: Listar a instrução de cada missão, os diálogos com personagem não jogável e as descrições de objetos interativos. Em cada conteúdo fornecido, verificar se existe texto exibido na tela (campo de texto, caixa de diálogo, legenda, imagem com texto) e se há áudio sem texto correspondente. Verificar se a legenda é ativável nas opções e se o texto contém as ações, os nomes e os números do áudio. A missão sem instrução entra na lista como instrução não fornecida. O código mostra o total de conteúdos fornecidos
  - o conteúdo tem texto na tela que contém as ações, os nomes e os números do áudio do mesmo conteúdo, quando há áudio: tem forma escrita
  - o conteúdo só toca áudio, sem texto nem legenda ativável, ou a missão não tem instrução: não tem forma escrita
  - a legenda ativável pelo jogador nas opções vale como forma escrita
- Documentação: Verificar no GDD ou documento equivalente a instrução de cada missão, os diálogos com personagem não jogável e as descrições de objetos interativos, e se cada um é descrito com texto na tela, só com áudio ou com ambos. O documento mostra o total de conteúdos fornecidos quando lista todas as missões, todos os diálogos e todas as descrições
  - o documento descreve o conteúdo com texto na tela: tem forma escrita
  - o documento descreve o conteúdo só com áudio, ou descreve a missão sem instrução: não tem forma escrita
  - o conteúdo citado sem o meio em que é fornecido conta como existente e não observado
- Vídeo: Registrar, com o instante, em cada missão gravada desde a abertura, a instrução (texto, áudio ou nenhuma) e, nos diálogos e descrições exibidos, se há texto na tela, só áudio ou ambos, anotando quais ações, nomes e números cada meio informa. O vídeo só mostra os diálogos e as descrições que o jogador gravado acionou: os demais ficam como não observados, e sem código ou documentação o total de conteúdos fornecidos é desconhecido. Antes de marcar um conteúdo como sem forma escrita, conferir no código ou na documentação se há legenda ativável; sem essas fontes, vale o que o vídeo mostra
  - o conteúdo aparece com texto na tela que contém as ações, os nomes e os números do áudio: tem forma escrita
  - o conteúdo é só falado ou narrado, sem texto na tela: não tem forma escrita
  - a missão gravada desde a abertura até a primeira ação, sem instrução em texto nem em áudio: instrução não fornecida, sem forma escrita
  - o conteúdo cuja apresentação não foi gravada inteira fica como não observado

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente a instrução de cada missão, os diálogos com personagem não jogável e as descrições de objetos interativos. Registrar que cada um deles é fornecido com texto na tela que contém as ações, os nomes e os números do áudio do mesmo conteúdo, quando há áudio
- Design: Incluir, em cada missão sem instrução, uma instrução em forma escrita, nos termos das definições. Incluir forma escrita em cada instrução de missão, diálogo com personagem não jogável e descrição de objeto interativo fornecidos só em áudio. Incluir no texto na tela de cada conteúdo as ações, os nomes e os números que o áudio informa e o texto omite
- Código: Acrescentar, em cada missão sem instrução, um campo de texto, caixa de diálogo ou painel que exiba a instrução da missão. Acrescentar texto na tela (caixa de diálogo, legenda ou painel) a cada instrução de missão, diálogo com personagem não jogável e descrição de objeto interativo que só toca áudio. Trocar o texto de cada conteúdo que omite ações, nomes ou números do áudio por um texto que os contenha

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D38 de Carvalho (2020), única da categoria Linguagem. O que o jogo diz por escrito fica disponível para releitura; o que diz só em áudio depende da memória de quem ouviu. O valor diz à equipe de desenvolvimento quais instruções, diálogos e descrições existem só em áudio, ou não existem, e ao professor quanto o jogo expõe o aluno à linguagem escrita. |
| Validade de representação do conceito | Em Vigotski, a linguagem escrita é um sistema de signos que medeia o pensamento e, ao contrário da fala, permanece disponível para releitura, o que apoia a memória mediada e a atenção voluntária do aprendiz ao longo da atividade. Instrução, diálogo ou descrição fornecidos só em áudio obrigam o jogador a reter o que ouviu, sem poder consultá-lo de novo. O indicador operacionaliza «fornecer informações escritas» sobre o conteúdo pelo qual o jogo media a ação do jogador: a instrução de cada missão, os diálogos com personagem não jogável e as descrições de objetos interativos. Ele mede se o texto existe e cobre o que o áudio informa; não mede se o texto é correto, adequado ao leitor ou lido. O texto de menus, placares e mensagens de resposta à ação fica de fora, e a escrita do próprio jogador é medida em D09. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos diálogos (onde termina uma sequência de falas e começa outra); em decidir se um texto é descrição de objeto ou só o nome dele; e em decidir se o texto na tela contém todas as ações, nomes e números do áudio. As definições de conteúdo fornecido e de forma escrita tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: a instrução conta uma por missão, mesmo quando o jogo não a fornece, de modo que sempre há ao menos um conteúdo no denominador. O jogo sem diálogos nem descrições é medido só pelas instruções de missão. Não alcança outros textos do jogo (menus, placares, mensagens de resposta à ação). |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada conteúdo que ganha texto na tela sobe o valor em 1 ÷ número de conteúdos fornecidos. No jogo com muitos diálogos e descrições, cada um pesa pouco; no jogo sem eles, cada instrução de missão pesa muito. |
| Especificidade ao programa | O valor não muda com gráficos nem com dificuldade. Sobe, sem que o jogador receba mais informação escrita, quando o jogo remove um diálogo ou uma descrição que só existia em áudio, porque o que não é fornecido não entra na conta; a instrução de missão não tem essa saída, porque conta mesmo quando falta. O jogo todo em texto, sem áudio algum, sai com 100%. Por isso a comparação entre versões deve olhar o numerador e o denominador, e não só o percentual. |
| Transparência metodológica na sua construção | A fórmula e a definição de forma escrita estão neste arquivo, e a de conteúdo fornecido, em catalog/definicoes.yaml. Escolhas declaradas: instruções, diálogos e descrições entram em uma só razão, com peso igual por conteúdo, e não em três razões; a missão sem instrução conta contra o jogo, e o diálogo ou a descrição ausente não conta; a legenda ativável vale como forma escrita; o texto que omite ações, nomes ou números do áudio não vale. |
| Comunicabilidade ao público | Lê-se como «de cada 100 instruções, diálogos e descrições que o jogo fornece, tantos estão por escrito na tela». O relatório lista os conteúdos sem forma escrita, com a prova de cada um. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: os textos se listam por busca, mas é preciso parear cada áudio com o seu texto. Com o GDD, depende de o documento dizer o meio de cada conteúdo. Com o vídeo, só se observam os diálogos e as descrições que o jogador gravado acionou, o total continua desconhecido, e a gravação com a legenda desativada pode esconder a forma escrita. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por conteúdo fornecido e, agrupando, por tipo (instrução, diálogo, descrição) e por missão. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D39 — Percepção de detalhes

- Diretriz: O mundo do jogo deve exigir do jogador a percepção de detalhes (Carvalho (2020), Quadro 3)
- Categoria: Atenção
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada desafio exige ao menos um detalhe do cenário jogável que não é sinalizado explicitamente

**Cálculo.** desafios que exigem ao menos um detalhe do cenário jogável não sinalizado explicitamente ÷ desafios

- denominador zero: não ocorre (todo jogo tem ao menos uma missão)

**Cobertura.** desafios observados ÷ desafios existentes

**Definições.**

- *desafio*: cada missão ou minijogo
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *cenário jogável*: cada espaço do jogo (mapa, sala ou fase) em que o jogador executa ações e em que há uma missão em curso; cenário em que nenhuma missão está em curso (hub, sandbox) não tem caminho obrigatório e não é cenário jogável
- *caminho obrigatório (caminho da missão)*: a sequência de objetivos exigidos para completar a missão em curso, e fora do caminho obrigatório é tudo o que nenhum desses objetivos exige
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *detalhe*: um elemento visível de um cenário jogável (objeto, forma, cor, posição, quantidade, inscrição ou mudança de estado de um objeto) cujo valor ou cuja presença o jogador precisa para resolver o desafio; não são detalhe o elemento da interface (menu, painel, inventário, barra de status) nem o texto do enunciado da questão ou da instrução do jogo
- *o desafio exige o detalhe*: a condição de conclusão do desafio depende do valor ou da presença do detalhe (uma resposta, um código ou uma ação sobre o elemento), e o jogo não fornece a mesma informação por outro meio, isto é, por texto, fala, dica ou item que a informe; acertar por tentativas repetidas, sem essa informação, não é outro meio
- *sinalizado explicitamente*: o jogo dá ao elemento, antes de o jogador agir sobre ele, ao menos um destes sinais: marcador (ícone, seta, ponto em mapa ou bússola), destaque (brilho, contorno, mudança de cor, animação ou partícula no elemento, exibidos desde o início ou por proximidade) ou instrução, dica ou fala que cita o elemento e informa onde ele está ou qual valor deve ser lido dele; a instrução que só nomeia a categoria do que procurar («procure pistas») não sinaliza o elemento, e o realce exibido só depois de o jogador apontar o cursor para o elemento ou tocá-lo não é sinalização

**Evidência.**

- Código: Listar os desafios e, em cada um, verificar se a condição de conclusão lê o valor, a presença ou a interação com um elemento do cenário jogável (comparação com atributo de objeto, código digitado que consta em inscrição, objeto que precisa ser achado, mudança de estado a observar). Em cada elemento exigido, verificar se existe marcador, destaque ou instrução, dica ou fala que o cite e informe onde está ou o valor a ler, e se o jogo fornece a mesma informação por outro meio (texto, fala, dica, item). O código mostra o total de desafios
  - a condição de conclusão depende de um elemento do cenário jogável que não tem marcador nem destaque (componente, ícone, contorno, brilho, partícula ou animação que o assinale antes da ação do jogador), que nenhum texto, dica ou fala cita informando onde está ou qual valor ler, e cuja informação o jogo não fornece por outro meio: o desafio conta
  - todo elemento de que a conclusão depende é sinalizado, ou a informação dele é fornecida por outro meio: o desafio não conta
  - nenhuma condição de conclusão do desafio depende de elemento do cenário jogável: o desafio não conta
- Documentação: Verificar no GDD ou documento equivalente, para cada desafio, se a conclusão depende de um elemento do cenário jogável, qual é o detalhe exigido e o que o jogo apresenta ao jogador sobre ele. O documento mostra o total de desafios quando lista todas as missões e todos os minijogos
  - o documento descreve um desafio cuja conclusão depende de um detalhe, identifica o detalhe e diz que ele é deixado para o jogador perceber, sem marcador, destaque, instrução, dica ou fala que o aponte, e sem que a informação seja fornecida por outro meio: o desafio conta
  - o documento descreve que todo detalhe do desafio tem marcador, destaque, instrução ou dica que o aponta, ou descreve a resolução sem dependência de elemento do cenário jogável: o desafio não conta
  - o desafio citado só pelo nome, sem a descrição de como se resolve, conta como existente e não observado
- Vídeo: Registrar, com o instante, cada desafio gravado do início à conclusão, o elemento do cenário jogável sobre o qual o jogador agiu ou do qual leu um valor para resolvê-lo e, nos instantes anteriores à ação, os marcadores e destaques exibidos sobre esse elemento e os textos ou falas que o citem informando onde ele está ou qual valor deve ser lido dele. O vídeo mostra a sinalização quando ela aparece; não prova que ela não existe, porque a dica que o jogador gravado não pediu não aparece. O desafio resolvido por um detalhe que nenhum sinal visto ou ouvido sinaliza explicitamente conta, e a prova anota que pode haver dica não pedida. O desafio de que o vídeo mostra só um trecho fica como não observado. O vídeo mostra o total de desafios quando exibe uma tela que os lista, ou quando a gravação percorre o jogo do início ao fim (docs/regras.md, 3.1)
  - o jogador resolve o desafio agindo sobre um elemento do cenário jogável ou lendo um valor nele, e, antes da ação, nenhum marcador ou destaque visto o assinala e nenhum texto ou fala visto ou ouvido o cita informando onde ele está ou qual valor ler: o desafio conta
  - o vídeo mostra sinal que aponta o elemento antes da ação do jogador: esse detalhe é sinalizado e não faz o desafio contar
  - o texto, a fala ou a imagem que só nomeia ou mostra o elemento, ou a categoria dele, sem dizer onde ele está nem qual valor ler (a instrução «procure pistas», a ilustração do elemento em uma cena anterior), não sinaliza o elemento
  - o desafio é gravado do início à conclusão e resolvido sem ação sobre elemento do cenário jogável nem leitura de valor nele: o desafio não conta

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente, para cada desafio, o detalhe do cenário jogável de que a conclusão depende. Registrar que esse detalhe é deixado para o jogador perceber, sem marcador, destaque, instrução, dica ou fala que o aponte, e que a informação desse detalhe não é fornecida por outro meio
- Design: Definir, em cada desafio que não exige detalhe, uma condição de conclusão que dependa do valor ou da presença de um detalhe do cenário jogável, nos termos das definições. Definir que esse detalhe não tenha marcador, destaque nem instrução, dica ou fala que informe onde ele está ou qual valor ler dele. Definir que o jogo não forneça a informação desse detalhe por texto, fala, dica ou item
- Código: Acrescentar ou usar, em cada desafio, uma condição de conclusão que leia o valor, a presença ou a interação com um elemento do cenário jogável. Remover o marcador (ícone, seta, ponto em mapa ou bússola) e o contorno, brilho, mudança de cor, partícula ou animação que assinalem esse elemento sem que o jogador aponte o cursor para ele ou o toque. Remover os textos, dicas e falas que citem esse elemento informando onde está ou qual valor ler dele. Remover o texto, a fala, a dica ou o item que forneça por outro meio a informação que esse elemento contém

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D39 de Carvalho (2020), única da categoria Atenção. O desafio que depende de um detalhe não sinalizado entrega ao jogador a tarefa de decidir o que é relevante no que vê. O valor diz à equipe de desenvolvimento em que parte do jogo os marcadores fazem essa seleção no lugar do jogador. |
| Validade de representação do conceito | A atenção voluntária é, em Vigotski, uma função psicológica superior que se forma pela mediação de signos: o sujeito aprende a dirigir a atenção ao que o meio e o outro lhe indicam. Um desafio que exige notar um detalhe não sinalizado dá ao jogador a tarefa de selecionar sozinho o que é relevante no cenário, o que exercita essa função, ao passo que seguir marcadores só a delega ao jogo. O indicador operacionaliza «exigir a percepção de detalhes» como o desafio cuja conclusão depende de um elemento visível que o jogo não sinaliza e cuja informação não é dada por outro meio. Ele mede se a exigência existe; não mede a dificuldade de perceber o detalhe nem se o detalhe se relaciona com o conteúdo a ser aprendido. A aprendizagem também ocorre em desafios sinalizados: valor baixo indica onde o jogo dirige a atenção do jogador, e não que o desafio seja ruim. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: em decidir se a conclusão depende do elemento ou se o jogo dá a mesma informação por outro meio; em decidir se um realce é sinalização ou só resposta ao cursor; e, com vídeo, em afirmar a falta de sinalização, que a gravação não prova. As três definições locais tratam dos dois primeiros, e o procedimento do vídeo, do terceiro. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo: sempre há ao menos um desafio. No jogo sem espaço em que o jogador age, como o de perguntas e respostas em tela única, nenhum desafio depende de elemento do cenário jogável, e o valor é 0% por medida, e não por falta de unidade. Alcança só os elementos visíveis; o detalhe sonoro fica de fora. |
| Sensibilidade às ações previstas | O valor responde à mudança que a diretriz pede: cada desafio que passa a exigir um detalhe não sinalizado sobe o valor em 1 ÷ número de desafios. Um detalhe por desafio basta: o valor não responde ao número de detalhes nem ao quanto é difícil notá-los. |
| Especificidade ao programa | O valor não muda com narrativa nem com texto de feedback. Sobe, sem que o jogo exija mais atenção, quando um marcador é removido de um elemento óbvio, e quando o jogo é dividido em menos desafios. Desce quando o jogo acrescenta dicas ou marcadores de acessibilidade, ainda que opcionais: o indicador não distingue a sinalização que o jogador pode desligar da que é fixa. Por isso valor alto não é meta a perseguir isoladamente. |
| Transparência metodológica na sua construção | A fórmula e as definições de detalhe, de exigência e de sinalização explícita estão neste arquivo. Escolhas declaradas: um detalhe não sinalizado basta para o desafio contar; a informação fornecida por outro meio anula a exigência; o realce que só aparece sob o cursor não é sinalização; com vídeo, a falta de sinal visto vale como não sinalizado, com a ressalva anotada na prova; todo desafio pesa igual. |
| Comunicabilidade ao público | Lê-se como «de cada 100 desafios do jogo, tantos só se resolvem notando algo que o jogo não aponta». O relatório lista, por desafio, o detalhe exigido e a prova, e os desafios em que todo detalhe é sinalizado. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio a alto: é preciso ler a condição de conclusão de cada desafio e procurar, para cada elemento exigido, marcadores, destaques e textos que o citem. Com o GDD, depende de o documento descrever como cada desafio se resolve. Com o vídeo, é preciso gravação de cada desafio do início à conclusão, e a falta de sinalização fica com ressalva. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por desafio e, agrupando, por missões, por minijogos e por cenário jogável. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |

### D40 — Aprender com o erro

- Diretriz: O jogo deve viabilizar o aprendizado também pelos erros do jogador com mensagens textuais, sons e animações (Carvalho (2020), Quadro 3)
- Categoria: Aprendizado
- Modalidade: deve
- Aplicabilidade: —

**O que mede.** Cada resposta a erro usa texto, som e animação e carrega informação sobre o erro

**Cálculo.** média, por resposta a erro, de (componentes presentes ÷ 3) × (1 se a condição é satisfeita, 0 se não)

- componente `texto`: texto: palavras escritas exibidas na tela em consequência do erro
- componente `som`: som: efeito sonoro, música ou fala audíveis, disparados pelo erro; a fala que lê em voz alta um texto conta como som, além de o texto contar como texto
- componente `animacao`: animação: mudança visual em movimento, de posição, forma, cor ou tamanho, de elemento do jogo ou da interface, disparada pelo erro e que se desenrola no tempo; a imagem estática, como um ícone fixo, não conta
- condição: a resposta carrega informação sobre o erro em ao menos uma das modalidades usadas; a resposta que só tem sinal de falha vale 0, com qualquer número de modalidades
- denominador zero: O jogo não avalia nenhuma ação do jogador como incorreta: não há erro possível e, portanto, não há resposta a erro

**Cobertura.** respostas a erro observadas ÷ respostas a erro existentes

**Definições.**

- *resposta a erro*: tudo o que o jogo exibe ou toca em consequência de um erro, do momento em que o avalia até o jogador poder agir de novo; conta-se uma resposta por tipo de erro, isto é, por ramo ou condição que o jogo avalia como incorreta em cada missão, minijogo ou tipo de interação
- *erro*: uma ação do jogador que o jogo avalia como incorreta em relação ao objetivo da missão ou do desafio (resposta errada, objeto ou ordem errados, violação de regra) e à qual responde, e não são erro a inação do jogador nem o esgotamento do tempo sem ação incorreta
- *missão*: uma unidade do jogo com objetivo e condição de conclusão próprios (fase, capítulo ou nível, quando têm objetivo e condição de conclusão próprios), e o jogo sem divisão em missões conta como uma única missão
- *minijogo*: uma atividade com regras, objetivo e condição de conclusão próprios, jogada dentro de uma missão ou à parte dela
- *desafio*: cada missão ou minijogo
- *GDD ou documento equivalente*: o documento de design do jogo (GDD) ou outro documento de projeto que acompanha o jogo e descreve seu conteúdo (roteiro, guia do professor, plano de aula, mapa de nível ou especificação); material de divulgação ou de loja não conta
- *modalidade*: cada um dos três componentes (texto, som, animação); a resposta usa uma modalidade quando ao menos um elemento dela pertence a essa modalidade
- *informação sobre o erro*: o que estava incorreto (cita ou mostra qual resposta, objeto ou ação estava incorreto, ou por quê) ou o que fazer em seguida (ação, conteúdo a rever ou dica específica ao erro), comunicado por ao menos uma das modalidades usadas (texto ou fala que o diz, animação que mostra o elemento incorreto ou o efeito do erro)
- *sinal de falha*: o que só indica que houve erro (mensagem como «Incorreto» ou «Tente novamente», X ou cor vermelha fixos, buzina ou outro efeito sonoro sem fala, piscar da tela, perda de pontos) e não é informação sobre o erro
- *escopo*: este indicador mede as modalidades da resposta e a presença de informação sobre o erro: a orientação da próxima ação em todas as mensagens, de ação correta ou incorreta, é medida em D17, e a variação da mensagem conforme a ação ou o histórico do jogador, em D18

**Evidência.**

- Código: Localizar os ramos de erro de cada missão, minijogo e tipo de interação (as condições avaliadas como incorretas e os seus manipuladores de evento). Cada ramo é um tipo de erro e tem uma resposta a erro. Em cada resposta, listar o que é exibido (texto), tocado (som, fala) e animado, e marcar se ao menos uma modalidade usada comunica o que estava incorreto ou o que fazer em seguida. O código mostra o total de respostas a erro
  - a resposta exibe palavras na tela: texto presente
  - a resposta toca efeito sonoro, música ou fala: som presente
  - a resposta dispara mudança visual em movimento: animação presente
  - ao menos uma modalidade cita ou mostra o que estava incorreto, ou diz o que fazer em seguida: a resposta carrega informação sobre o erro
  - a resposta só tem sinal de falha: não carrega informação sobre o erro
  - a fala sem transcrição conta como som, mas não prova que a resposta carrega informação sobre o erro; se nenhuma outra modalidade a carrega, a resposta conta como existente e não observada
- Documentação: Verificar no GDD ou documento equivalente a especificação da resposta a cada tipo de erro: o texto, o som e a animação previstos e o que cada um comunica. O documento mostra o total de respostas a erro quando lista todos os tipos de erro
  - o documento descreve, para o tipo de erro, o que a resposta exibe, toca e anima
  - o documento traz o texto ou a fala da resposta, ou descreve o que a animação mostra
  - a resposta descrita só como «feedback de erro», sem as modalidades, conta como existente e não observada
- Vídeo: Registrar o instante de cada erro cometido pelo jogador gravado e, na resposta do jogo, as modalidades usadas (texto exibido, som ou fala audíveis, animação), transcrevendo o texto e a fala e descrevendo a animação. O vídeo só mostra as respostas aos erros que o jogador cometeu: a falta de erro no vídeo não prova que o jogo não responde. Sem código ou documentação, o total de respostas a erro é desconhecido
  - o texto da resposta é legível e a fala é audível no trecho citado
  - a animação é descrita pelo que muda na tela
  - o vídeo sem áudio não decide a modalidade som: a resposta conta como não observada

**Recomendação** (apresentada quando o valor é menor que 100%).

- Documentação: Registrar no GDD ou documento equivalente os tipos de erro e, em cada um, a resposta em texto, som e animação. Registrar, em cada tipo de erro, a modalidade que comunica o que estava incorreto ou o que fazer em seguida
- Design: Definir ao menos um tipo de erro do jogador com resposta do jogo. Definir, para cada tipo de erro, uma resposta com texto, som e animação. Incluir em cada resposta, em ao menos uma das modalidades usadas, informação sobre o erro, nos termos das definições, e não só sinal de falha
- Código: Acrescentar, em cada ramo de erro de missão, minijogo e interação, as modalidades que faltam (texto exibido, som ou fala tocados, animação disparada pelo erro). Acrescentar ou usar, em cada ramo de erro, ao menos uma modalidade que comunique o que estava incorreto ou o que fazer em seguida, e não só sinal de falha. Acrescentar a transcrição de cada fala usada para comunicar essa informação

**Ficha.**

| Propriedade | Avaliação |
|---|---|
| Relevância para a agenda política | Responde à diretriz D40 de Carvalho (2020), da categoria Aprendizado. A resposta do jogo ao erro define se o jogador recebe informação sobre o que rever ou só o aviso de que errou. O valor diz à equipe de desenvolvimento quais respostas a erro enriquecer e em que modalidade. |
| Validade de representação do conceito | Para Vigotski, a criança realiza com auxílio o que ainda não realiza sozinha. O erro indica um ponto em que o jogador ainda não realiza a ação sozinho, e a resposta ao erro é o apoio que o próprio jogo oferece nesse ponto; esse apoio não equivale à ajuda de uma pessoa. Som de falha ou X sinalizam que houve erro sem dizer o que rever, e uma resposta em um único canal fica sem alternativa quando o jogador não a percebe. O indicador operacionaliza a diretriz em dois passos, os que ela nomeia: a resposta precisa carregar informação sobre o erro, e a razão de cada resposta é a fração das três modalidades que ela usa. Ele não mede se a informação é correta nem se o jogador a aproveita. |
| Confiabilidade da medida | Dois avaliadores podem divergir em três pontos: na contagem dos tipos de erro (o que é um ramo distinto); em separar informação sobre o erro de sinal de falha, em mensagens curtas; e em decidir se uma mudança visual é animação disparada pelo erro. As definições locais tratam dos três. Valor medido de concordância (kappa ou ICC): a medir depois do piloto. |
| Cobertura populacional | Alcança todo jogo que avalia alguma ação do jogador como incorreta e responde a ela. Não alcança o jogo em que o jogador não consegue errar: nele o denominador é zero e o valor é 0, com o motivo registrado. |
| Sensibilidade às ações previstas | O valor responde às duas mudanças que a diretriz pede. Acrescentar uma modalidade a uma resposta que informa sobre o erro sobe o valor em 1 ÷ (3 × respostas a erro). Trocar o sinal de falha por informação sobre o erro, em uma resposta, leva essa resposta de 0 à fração das modalidades que ela usa. |
| Especificidade ao programa | O valor não muda com gráficos, narrativa ou dificuldade. Muda, sem ganho de informação, quando o jogo acrescenta som ou animação que só sinalizam a falha a uma resposta que já informa por texto: a fórmula conta a modalidade usada, e não o que cada modalidade comunica. Remover um ramo de erro cuja resposta é pobre sobe o valor; por isso a comparação entre versões deve olhar o número de respostas a erro. |
| Transparência metodológica na sua construção | A fórmula, os três componentes, a condição e as definições estão neste arquivo e em catalog/definicoes.yaml. Escolhas declaradas: a resposta que só sinaliza a falha vale 0, com qualquer número de modalidades; as três modalidades pesam igual; basta uma modalidade carregar a informação; conta-se uma resposta por tipo de erro, e não por ocorrência. |
| Comunicabilidade ao público | Lê-se como «em média, cada resposta a erro do jogo usa tantos por cento das três modalidades (texto, som, animação), contando só as respostas que dizem o que estava incorreto ou o que fazer». O relatório mostra, por resposta, as modalidades usadas e se ela informa. |
| Factibilidade operacional para sua obtenção | Com o código, o custo é médio: os ramos de erro são localizáveis, mas é preciso seguir cada um até o que exibe, toca e anima, e a fala sem transcrição não se lê. Com o GDD, depende de o documento especificar a resposta a cada tipo de erro, o que é raro. Com o vídeo, é preciso áudio e que o jogador gravado erre, e o total de respostas continua desconhecido. |
| Periodicidade na sua atualização | O indicador é recalculado a cada avaliação; não há série periódica. Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue. |
| Desagregabilidade populacional e territorial | O valor se decompõe por resposta a erro, por modalidade e, agrupando as respostas, por missão ou minijogo. Não se decompõe por jogador nem por turma: o vygolint avalia o jogo, e não quem joga. |
| Comparabilidade da série histórica | Duas avaliações do mesmo jogo são comparáveis quando usam a mesma versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável quando as coberturas são altas. |
