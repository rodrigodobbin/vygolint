# Piloto do modelo de indicadores na Corrida Antártica

Data: 2026-12-02. Jogo: Corrida Antártica (vídeo de 1 min 55 s). Catálogo: 40 indicadores, 12 categorias. vygolint 0.5.0. Spec: `docs/superpowers/specs/2026-11-30-indices-cobertura-adequacao.md`, seção 4.7.

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

## 1. O que foi feito, e o que diverge do planejado

A spec pede o piloto com vídeo, GDD e código. **O piloto foi feito só com vídeo**: o GDD e o código do jogo não estão na máquina da avaliação. As consequências são duas.

- A fonte é a mesma da avaliação feita na versão 0.2.0 do vygolint (2026-11-06, modelo de graus e níveis). A diferença entre os dois relatórios vem do modelo e de leituras do avaliador, e não de fonte nova.
- O piloto não exercita o que depende de mais de uma fonte: conflito entre fontes, total de unidades vindo do código, cobertura alta em indicadores que o vídeo não decide. Esses pontos continuam sem teste em jogo real.

Passos, pela skill `vygolint-avaliar`:

1. Esqueleto com `--fontes video`, `--sala-de-aula false`.
2. Registro de vídeo refeito no formato novo, a partir do registro de 2026-11-06 e conferido de novo nas seis folhas de contato; áudio medido de novo (nenhuma fala).
3. Inventário das 14 unidades.
4. Os 40 indicadores preenchidos em quatro partes, por quatro subagentes que não viam a conversa nem a avaliação antiga (Interação; Mediação; Autonomia a Realismo; Personalização a Aprendizado), e juntados por `vygolint_juntar.py`.
5. Relatório com `--strict`: saiu `OK`, sem nenhum aviso.

Os quatro subagentes somaram cerca de 759 mil tokens; três terminaram em menos de 4 minutos e um em cerca de 10. Cada um conferiu a sua parte em uma cópia do esqueleto antes de entregar, e nenhuma parte foi recusada pelo validador.

Arquivos do piloto (fora deste repositório, na pasta do jogo): `vygolint-out-indicadores/avaliacao.yaml`, `inventario.md`, `registro_video.yaml`, `registro_audio_file.yaml`, `relatorio.md`, `relatorio.html`, `resultado.yaml`, `sensibilidade.md` e `partes/`. A avaliação antiga está em `vygolint-out/`.

## 2. Resultado

Os números desta seção e das seções 3 e 4 são os da primeira execução. A seção 7 traz as decisões tomadas depois dela e os números da reexecução.

Dos 40 indicadores: 12 calculados, 25 sem evidência, 2 com denominador zero (D33, D34) e 1 fora do contexto (D22). Nenhum conflito entre fontes (há uma só) e nenhum aviso de consistência.

| Categoria | Índice | Cobertura | Indicadores | Leitura |
|---|---|---|---|---|
| Interação | 11% | 27% | 15 | quase não vimos |
| Mediação | 16% | 0% | 7 | quase não vimos |
| Autonomia | 0% | 0% | 2 | quase não vimos |
| Socialização | 0% | 0% | 2 | quase não vimos |
| Lúdico | 50% | 50% | 2 | o jogo faz |
| Realismo | 33% | 22% | 3 | quase não vimos |
| Personalização | 0% | 67% | 3 | o jogo não faz |
| Organização | 0% | 0% | 1 | quase não vimos |
| Resolução de problemas | 100% | 100% | 1 | o jogo faz |
| Linguagem | 100% | 0% | 1 | faz no que vimos |
| Atenção | 100% | 100% | 1 | o jogo faz |
| Aprendizado | 67% | 0% | 1 | faz no que vimos |

Indicadores calculados:

| ID | Valor | Contagem | Cobertura |
|---|---|---|---|
| D01 | 100% | 1 de 1 desafio | 100% |
| D03 | 33% | média de 3 partes: duas com denominador zero, uma com 1 de 1 | 100% |
| D10 | 35% | 40 s ativos de 115 s | 100% |
| D13 | 0% | 0 de 1 missão | 100% |
| D17 | 10% | captura: 1 de 5 mensagens; conclusão: 0 de 6 | 0% (total de pontos desconhecido) |
| D18 | 100% | 1 de 1 ponto de feedback observado | 0% (total desconhecido) |
| D28 | 100% | 1 de 1 missão | 100% |
| D30 | 100% | 2 de 2 componentes decididos, de uma lista de 3 | 67% |
| D37 | 100% | 1 de 1 desafio | 100% |
| D38 | 100% | 1 de 1 conteúdo fornecido | 0% (total desconhecido) |
| D39 | 100% | 1 de 1 desafio | 100% |
| D40 | 67% | 2 respostas a erro, cada uma com 2 de 3 modalidades | 0% (total desconhecido) |

## 3. Comparação com a avaliação de graus e níveis

A avaliação de 2026-11-06 tinha 43 critérios: 8 atendidos, 3 parciais, 8 não atendidos, 22 não avaliados e 2 fora do contexto; nível "sem conformidade". O script de comparação recusa o arquivo antigo, porque as duas medidas não são a mesma; a comparação abaixo é descritiva.

| Antes (grau) | Agora | Diretrizes | O que explica |
|---|---|---|---|
| atendido | 100% | D01, D18, D28, D37, D38, D39 | mesma leitura. Em D18 e D38 a cobertura é 0%, porque o total de unidades é desconhecido |
| atendido | 35%, cobertura 100% | D10 | muda a medida: antes, nenhum trecho passivo acima de 120 s; agora, tempo ativo ÷ tempo total. Dos 115 s, 75 s são telas de abertura, cartões e cutscenes |
| atendido | sem evidência | D08 | muda a leitura: em novembro, o cartão de instrução seguido do movimento do jogador contou como troca; pela definição de situação de troca, mover o pinguim não é resposta, escolha nem item, e o inventário não listou nenhuma |
| parcial | 10% | D17 | muda a medida: fração de mensagens que orientam, por ponto de feedback. Só 1 de 11 mensagens orienta |
| parcial | 100%, cobertura 67% | D30 | o componente ausente (fonte do referente) deixa de baixar o valor: o vídeo não decide ausência, e ele passa a reduzir a cobertura |
| não atendido, parcial e não avaliado (3 critérios) | 33%, cobertura 100% | D03 | três critérios viram um indicador de três partes. Duas partes têm denominador zero (nenhum ponto de seleção, nenhuma transição) e valem 0 |
| não atendido por falta de evidência | sem evidência | D02, D31, D32, D36 | sem GDD não há objetivos de aprendizagem nem descrição do público. Antes isso era "não atendido"; agora é total desconhecido, com cobertura 0 |
| não atendido | sem evidência | D19 | antes, os componentes que o vídeo não mostrava contavam como ausentes; agora a unidade só conta com todos os componentes decididos, e formação de conceitos é indecidível sem a lista de objetivos |
| não atendido | 0%, denominador zero | D34 | o jogo tem um só desafio: não há desafio depois do primeiro. Vale 0 com cobertura de 100% |
| não atendido por dependência (declarado atendido) | 67% | D40 | a dependência de D17 deixou de rebaixar o resultado; a medida passou de "ao menos duas modalidades" a modalidades usadas ÷ 3 |
| não avaliado | 0%, cobertura 100% | D13 | o vídeo mostra a missão concluída por um só jogador; antes, um só jogador gravado era falta de evidência |
| não avaliado | 0%, denominador zero | D33 | como D34 |
| não avaliado | sem evidência | D04 a D07, D09, D11, D12, D14 a D16, D20, D21, D23 a D27, D29, D35 | mesma leitura, com outro nome: valor 0 com cobertura 0 |
| fora do contexto | fora do contexto | D22 | sem mudança |

Três movimentos resumem a diferença.

- O que era "não atendido por falta de evidência" passou a "sem evidência" (D02, D19, D31, D32, D36). É a segunda crítica da orientadora, aplicada.
- O que era "não avaliado" e o vídeo de fato mostra passou a ter valor (D13, D33).
- Onde a medida deixou de ser um limiar e passou a ser uma fração, o número mudou muito (D10, D17, D40).

## 4. Análise de sensibilidade

Gerada por `scripts/vygolint_sensibilidade.py`, que recalcula o perfil com cada regra alternativa.

| Categoria | Indicadores | Sem evidência | Regra do vygolint | Sem evidência fora da média | Média geométrica |
|---|---|---|---|---|---|
| Interação | 15 | 11 | 11% | 42% (+31 p.p.) | 0% (−11 p.p.) |
| Mediação | 7 | 5 | 16% | 55% (+39 p.p.) | 0% (−16 p.p.) |
| Autonomia | 2 | 2 | 0% | sem índice | 0% |
| Socialização | 2 | 2 | 0% | sem índice | 0% |
| Lúdico | 2 | 1 | 50% | 100% (+50 p.p.) | 0% (−50 p.p.) |
| Realismo | 3 | 2 | 33% | 100% (+67 p.p.) | 0% (−33 p.p.) |
| Personalização | 3 | 1 | 0% | 0% | 0% |
| Organização | 1 | 1 | 0% | sem índice | 0% |
| Resolução de problemas | 1 | 0 | 100% | 100% | 100% |
| Linguagem | 1 | 0 | 100% | 100% | 100% |
| Atenção | 1 | 0 | 100% | 100% | 100% |
| Aprendizado | 1 | 0 | 67% | 67% | 67% |

- **Indicador sem evidência fora da média.** Quatro categorias mudam, em até 67 p.p. (Realismo); Mediação e Realismo cruzam o corte de 50%, e três categorias ficam sem índice. Com uma só fonte, esta é a escolha de que o perfil mais depende: 25 dos 39 indicadores estão sem evidência.
- **Média geométrica.** Quatro categorias mudam, e todas vão a 0%, porque em cada uma há ao menos um indicador que vale 0. Lúdico cruza o corte. Com tantos indicadores em 0 por falta de evidência, a média geométrica não distingue categorias: ela só é informativa combinada com a regra anterior.
- **Peso por indicador ou por categoria.** O perfil não muda, porque não há índice geral. Medida só para o teste: a média dos 12 índices é 40%, e a dos 39 indicadores é 22%. A diferença de 18 p.p. vem das quatro categorias de um só indicador, três delas em 100%.

Leitura do conjunto: neste piloto a regra "sem evidência vale 0" define o perfil mais do que o jogo. O relatório já diz isso pela cobertura e pelo rótulo "quase não vimos", mas o índice sozinho não. A análise confirma a decisão de nunca apresentar valor sem cobertura (`docs/regras.md`, 2.4), e mostra que ela precisa ser repetida com GDD e código, quando a falta de evidência for menor.

## 5. O que o piloto mostrou sobre o método

### 5.1 Indicadores de uma só unidade são binários

O jogo tem uma missão, um desafio e um cenário. Nos indicadores cuja unidade é uma dessas, o valor só pode ser 0% ou 100%, e uma leitura do avaliador decide tudo. Os subagentes registraram a leitura alternativa em sete deles:

| ID | Adotado | Leitura alternativa |
|---|---|---|
| D01 | 100%: o jogador decide a altura a cada objeto | 0%: a única ação é o deslocamento vertical, repetido |
| D18 | 100%: a mensagem cita o predador | 0% ou não observado: o predador muda com a fase, e não com a ação |
| D28 | 100%: a ameaça da skua é o dispositivo narrativo | 0%: a frase é enunciado do objetivo |
| D30 | 100%: a cutscene descreve um fenômeno real | sem evidência: é só o enredo, e nenhuma tela diz que ele é real |
| D37 | 100%: as legendas da abertura declaram o estado inicial | 0%: o estado do ponto de partida jogável não é declarado |
| D39 | 100%: a altura de cada alimento não é sinalizada | 0%: os balões e a instrução seriam sinalização |
| D03 (ritmo) | atende: não há contador | não observado: "Não demore" e "saiu a tempo" sugerem temporizador oculto |

Três categorias têm um só indicador com uma só unidade (Resolução de problemas, Atenção, Linguagem): o índice inteiro delas depende de uma leitura. É o caso em que a concordância entre avaliadores mais importa, e ela ainda não foi medida.

### 5.2 Decisões de contagem que as definições não fecham

- **Ponto de feedback.** A definição admite contar a missão como um ponto ou cada tipo de interação como um ponto. Adotado: por tipo de interação (captura por predador; conclusão do trajeto).
- **Mensagem de feedback.** As legendas da cutscene exibida depois do erro foram contadas como mensagens, porque o jogo as exibe em resposta à ação. Isso leva D17 de 1 em 2 para 1 em 5 no ponto de captura. A definição não trata de sequência narrativa nem de frases quase iguais ("seus filhotes" e "os filhotes" contaram como uma).
- **Objeto interativo.** Orca e foca ficaram fora: o jogador não executa ação sobre elas. A lista de ações da definição (examinar, pegar, usar…) não cobre o contato com um inimigo.
- **Total mostrado pelo vídeo.** Adotado: a gravação que vai da abertura à tela final mostra o total do que está no caminho do jogo (missões, desafios, cenários, transições, pontos de seleção, tempo), e não o total do que depende de ações do jogador (respostas a erro, pontos de feedback, objetos interativos). A regra não está escrita em `docs/regras.md`; 3.1 só dá os exemplos da tela de seleção e do contador.
- **`total_do_jogo` em D10.** Adotado: 115 s, a duração da gravação. Dois trechos passivos (35 s) só existem porque o pinguim foi alcançado; a duração do jogo depende do percurso.
- **Telas de abertura e menu em D10.** Os 10 s de logotipos entraram como trecho passivo, e os 6 s de menu, como tempo ativo. O catálogo não diz se o que vem antes da missão conta.

### 5.3 Cobertura 0 com itens vistos

Em D17 foram vistas 11 mensagens, em D40 duas respostas a erro, em D18 e D38 uma unidade; a cobertura dos quatro é 0%, porque o total é desconhecido (`docs/regras.md`, 3.2). Mediação sai com índice de 16% e cobertura de 0%, e Linguagem com 100% e 0%. O relatório escreve "N vistas, total desconhecido", mas no perfil e no radar o número é o mesmo do indicador em que nada foi visto. A regra foi decidida; o piloto mostra o custo dela com fonte única.

### 5.4 Denominador zero

- D33 e D34 saem com 0% e cobertura de 100%, lidos como "o jogo não faz", e a recomendação do catálogo fala de "cada desafio depois do primeiro", que o jogo não tem. Para esse caso a recomendação não diz o que fazer. É o ponto que a spec já apontava em 5.14.
- D33 não aceita vídeo como evidência, e o total zero veio do vídeo, que é fonte do contexto. A regra permite; o resultado é um indicador com cobertura de 100% em uma avaliação em que nenhuma fonte dele existe.
- D03 sai com 33% e cobertura de 100%, como decidido para o jogo de missão única.

### 5.5 O corte de 50%

Lúdico tem índice de 50% e cobertura de 50% e é lido como "o jogo faz": um indicador em 100% (D28) e um sem evidência (D29). O valor exato no corte conta como alto, por regra; aqui a leitura afirma mais do que as fontes mostram.

### 5.6 Lacunas da skill, do esqueleto e do catálogo

Relatadas pelos subagentes, que só tinham os arquivos:

1. A skill diz, na seção 5, que sem item observado a entrada fica com `total: desconhecido` e `unidades: []`, e, na seção 2, que a unidade existente e não vista entra com `fontes: {}` e o total provado. Falta dizer qual vale quando o total é conhecido e nada foi observado. O validador aceita as duas, e a cobertura é 0 nas duas.
2. A unidade listada sem fonte não aceita `observacao` própria: o motivo de um item não ter sido observado não tem onde ser escrito quando a entrada tem outros itens observados.
3. O modelo de D19 no esqueleto mostra a unidade não observada só com `nome`, e os outros modelos, com `fontes: {}`; a diferença não é explicada.
4. Em D10, `fora_dos_trechos` usa `prova` (um texto) e os trechos usam `provas` (lista); só o modelo do esqueleto mostra isso.
5. Em D02, D23, D25 e D31, o modelo do esqueleto mostra o total com fonte `video`, que o vídeo nunca dá para objetivo de aprendizagem.
6. O inventário lista D33 e D34 sob "Desafio", sem avisar que neles o denominador são os desafios depois do primeiro.
7. D19: sem lista de objetivos, formação de conceitos é indecidível ou ausente? Pela leitura adotada, D19 fica sempre sem evidência em avaliação só de vídeo.
8. D30: a definição de referente real não diz se a tela precisa declarar que o referente é real, nem se créditos, consultor e logotipos contam como fonte.
9. D28: a ameaça escrita no cartão de instrução é dispositivo narrativo ou enunciado do objetivo?
10. D32: o sinal "sem documento, os objetos contam como existentes e não observados" só está na evidência de código; no vídeo fica aberta a leitura de que não atendem.
11. D34: o procedimento de vídeo diz que o vídeo mostra o total "quando exibe uma tela que os lista", mais estreito que a skill.
12. D17: o sinal "mensagem cortada ou ilegível" não cobre a legenda que o próprio jogo exibe cortada e que continua legível.
13. D03 (ritmo): os sinais não cobrem pressão de tempo anunciada em texto sem contador, nem fase que termina sozinha sem encerrar a missão.
14. D05 e D29: com rolagem automática e sem como sair do trajeto, o cenário foi visto inteiro; "não observado" ou "não atende"?

### 5.7 Achados sobre os scripts

- `vygolint_juntar.py` contava como pendente a linha de comentário do esqueleto que cita `observacao: "PREENCHER"`; corrigido.
- O validador não recusou nenhuma entrada dos subagentes, e `--strict` saiu sem avisos na primeira execução.
- O relatório HTML do piloto foi gerado e não foi conferido no navegador.

## 6. O que fica para decidir

1. Repetir o piloto com GDD e código, se existirem, para exercitar conflito entre fontes e reduzir a falta de evidência.
2. Fechar as decisões de contagem de 5.2 no glossário e em `docs/regras.md`.
3. Medir a concordância entre avaliadores, a começar pelos indicadores de 5.1.
4. Decidir se o perfil distingue "total desconhecido com itens vistos" de "nada visto" (5.3).
5. Escrever a recomendação do caso de denominador zero (5.4) e rever o corte exato de 50% (5.5).
6. Corrigir as lacunas de 5.6 na skill, no esqueleto e no catálogo.

## 7. Decisões tomadas depois do piloto e reexecução

No mesmo dia o autor decidiu os pontos das seções 5 e 6 que não dependiam de material novo. As decisões estão na spec, seção 5.19. O piloto foi refeito com elas, sobre o mesmo registro e o mesmo inventário, revistos onde a decisão os alcançava.

### 7.1 O que foi decidido

| Ponto | Decisão | Onde ficou |
|---|---|---|
| Ponto de feedback (5.2) | conta-se por tipo de interação dentro da missão | glossário |
| Mensagem de feedback (5.2) | as legendas de uma mesma cena contam como uma mensagem; telas ou cenas diferentes, como mensagens diferentes | glossário |
| Objeto interativo (5.2) | o contato do personagem com o objeto conta como ação quando o jogo responde a ele | glossário |
| Total mostrado pelo vídeo (5.2) | a gravação do início ao fim mostra o total do que está no caminho do jogo, e não o do que depende de ações do jogador | `docs/regras.md`, 3.1 |
| D10: abertura e menu (5.2) | ficam fora do tempo avaliado, como a tela final | D10 |
| D03, ritmo (5.6, item 13) | pressão de tempo anunciada sem contador visível: o vídeo sozinho não decide | D03 |
| D05 e D29 (5.6, item 14) | percurso automático sem tentativa de sair do caminho: não observado | D05, D29 |
| D19 sem lista de objetivos (5.6, item 7) | formação de conceitos fica por decidir, e o desafio, não observado | D19 |
| D30 (5.6, item 8) | basta a fonte nomear o referente; nome de pessoa ou instituição nos créditos não é fonte | D30 |
| D28 (5.6, item 9) | a ameaça anunciada no texto de instrução conta como evento sem desfecho | D28 |
| Cobertura 0 com itens vistos (5.3) | o número não muda; o perfil passa a listar, por categoria, os indicadores com itens vistos e total desconhecido | relatórios |
| Corte de 50% (5.5) | mantido | — |
| Recomendação no denominador zero (5.4) | frase fixa antes da recomendação do catálogo | relatórios |
| D33 com cobertura de 100% (5.4) | mantido | — |
| Lacunas 1 a 6, 10 a 12 de 5.6 | corrigidas: a skill diz o que vale com total conhecido e nada visto; todo item aceita `observacao`; o esqueleto explica a unidade de D19, não mostra total de objetivo de aprendizagem vindo de vídeo e avisa o denominador de D33 e D34; os sinais de D17, D32 e D34 foram ajustados | skill, validador, esqueleto, catálogo |

Ficam abertos os dois pontos que dependem de material: repetir o piloto com GDD e código e medir a concordância entre avaliadores.

### 7.2 O que mudou no resultado

| ID | Primeira execução | Reexecução | Decisão que mudou |
|---|---|---|---|
| D03 | 33%, cobertura 100% | 0%, cobertura 67% | ritmo passa a não observado; as outras duas partes seguem com denominador zero |
| D10 | 35% (40 s de 115 s) | 34% (33 s de 98 s) | abertura, menu e tela final fora do tempo |
| D17 | 10% (captura 1 de 5; conclusão 0 de 6) | 17% (captura 1 de 3; conclusão 0 de 3) | legendas de uma cena contam como uma mensagem |
| D32 | sem evidência, 3 objetos listados | sem evidência, 5 objetos listados | orca e foca entram como objetos interativos |

Os outros 36 indicadores não mudaram. O relatório saiu de novo com `--strict` sem avisos: 12 calculados, 25 sem evidência, 2 com denominador zero, 1 fora do contexto.

| Categoria | Índice | Cobertura | Itens vistos, total desconhecido | Leitura |
|---|---|---|---|---|
| Interação | 9% | 24% | — | quase não vimos |
| Mediação | 17% | 0% | D17, D18 | quase não vimos |
| Autonomia | 0% | 0% | — | quase não vimos |
| Socialização | 0% | 0% | — | quase não vimos |
| Lúdico | 50% | 50% | — | o jogo faz |
| Realismo | 33% | 22% | — | quase não vimos |
| Personalização | 0% | 67% | — | o jogo não faz |
| Organização | 0% | 0% | — | quase não vimos |
| Resolução de problemas | 100% | 100% | — | o jogo faz |
| Linguagem | 100% | 0% | D38 | faz no que vimos |
| Atenção | 100% | 100% | — | o jogo faz |
| Aprendizado | 67% | 0% | D40 | faz no que vimos |

A análise de sensibilidade quase não muda: sem evidência fora da média, a maior diferença continua de 67 p.p. (Realismo), com média de 20 p.p.; a média geométrica zera as mesmas quatro categorias; a média dos 12 índices é 40%, e a dos 39 indicadores, 21%.

### 7.3 O que a reexecução não testou

A reexecução aplicou as decisões às entradas que elas alcançavam; os quatro subagentes não refizeram os 40 indicadores com a skill e o catálogo novos. Isso foi feito em seguida, na segunda execução (seção 8).

## 8. Segunda execução, com a skill e o catálogo revistos

Os 40 indicadores foram preenchidos de novo, do esqueleto vazio, por quatro subagentes novos, nos mesmos quatro grupos. Eles leram a skill, o catálogo e as regras já com as decisões de 5.19, e não tinham acesso à primeira execução nem às partes uns dos outros. O inventário e o registro de vídeo foram os mesmos da reexecução (seção 7). A pasta é `vygolint-out-indicadores-2/`, ao lado da primeira.

### 8.1 Resultado

O relatório saiu com `--strict` sem avisos: 12 calculados, 25 sem evidência, 2 com denominador zero, 1 fora do contexto. `vygolint_diff.py` entre a reexecução (7.2) e a segunda execução: **nenhum dos 40 indicadores mudou de valor, de cobertura nem de estado**, e os 12 índices são os mesmos.

- D03 e D10 saíram como nas decisões (ritmo não observado; 33 s de 98 s) sem instrução no pedido aos subagentes: eles aplicaram os sinais novos do catálogo.
- Nos sete indicadores de uma só unidade em que uma leitura decide o valor (5.1), os subagentes novos adotaram a mesma leitura dos primeiros e registraram a mesma alternativa.
- Os quatro subagentes somaram cerca de 724 mil tokens e terminaram em menos de 4 minutos cada.

### 8.2 O que essa igualdade mede, e o que não mede

Mede que o preenchimento é reproduzível quando o inventário, o registro de vídeo, o catálogo e o modelo que avalia são os mesmos: dois grupos de agentes sem contato chegaram às mesmas 40 entradas.

Não mede concordância entre avaliadores. O registro de vídeo e o inventário já trazem decisões de quem os escreveu (o que é um ponto de feedback, quais mensagens existem, o que conta como objeto), e os dois grupos partiram deles. Os avaliadores são instâncias do mesmo modelo, com o mesmo pedido. A dúvida de 5.1 continua: outro avaliador, humano ou outro modelo, pode adotar a leitura alternativa, e em indicador de uma só unidade isso leva de 100% a 0%.

### 8.3 Lacunas novas

Relatadas pelos subagentes da segunda execução. As duas primeiras pediam decisão do autor, tomada em seguida (8.5); as outras sete foram corrigidas (8.4).

1. **D39.** O sinal de vídeo ("nenhum texto visto antes da ação se refere a esse elemento") e a definição local de "sinalizado explicitamente" ("cita o elemento e informa onde ele está") não coincidem, e neste jogo dão resultados opostos. Falta dizer qual prevalece e se a ilustração do elemento em uma cutscene conta como dica.
2. **D30.** A definição local de "documento equivalente neste indicador" cita a tela de abertura, os créditos e a tela Sobre, e não o início da primeira missão, que o procedimento de vídeo manda registrar. Não fica claro se o texto exibido ali prova componente; a leitura decide entre 100% e sem evidência.
3. **D19.** A unidade listada só pelo nome não tem onde registrar o que a fonte mostra dos quatro componentes que se decidem; a informação se perde.
4. **D33.** O esqueleto traz a entrada com total desconhecido e a observação "nenhuma fonte do contexto", enquanto o comentário acima anuncia o denominador zero. Não há modelo de denominador zero para o indicador sem fonte aceita no contexto.
5. **Skill, seção 5.** Falta o caso "total desconhecido, com unidades conhecidas e não observadas" (D32): a skill diz lista vazia, e o sinal de D32 e a proibição de tirar unidade pedem a lista.
6. **Skill.** Não diz se a entrada de média de partes precisa de `observacao` quando mistura parte com denominador zero provado e parte sem item observado (D03), nem se a entrada de denominador zero aceita `observacao`.
7. **Esqueleto de D10.** O modelo só mostra `total_do_jogo: desconhecido`; a forma com segundos, fonte e prova só está na skill.
8. **D04 e D11.** O texto de denominador zero e o procedimento de código tratam do GDD que não lista objetivos, e não do caso sem GDD nem código.
9. **Inventário.** As tabelas de mensagem de feedback e de conteúdo fornecido misturam nome e descrição na mesma célula; falta um nome curto para repetir nas entradas.

Achado de precisão, sem efeito no resultado: a 1 quadro por segundo, os limites dos trechos passivos de D10 têm folga de até 1 s (00:00:38 e 00:00:44 ainda mostram jogo nas folhas).

### 8.4 Correção das lacunas 3 a 9

| Lacuna | Correção |
|---|---|
| 3. D19 | a skill manda registrar, na `observacao` da unidade listada só pelo nome, o que a fonte mostrou dos componentes que se decidem e qual ficou por decidir |
| 4. D33 | no indicador sem fonte aceita no contexto e com caso de denominador zero, o esqueleto avisa que o total pode vir de qualquer fonte e mostra a forma da entrada de total zero |
| 5. Skill, seção 5 | entra o caso de total desconhecido com unidades conhecidas e não observadas: `total: desconhecido` e as unidades listadas com `fontes: {}` |
| 6. `observacao` da entrada | a skill diz que ela é opcional no denominador zero e no indicador de partes em que alguma parte tem item observado ou total zero provado, como o validador já fazia |
| 7. Esqueleto de D10 | o comentário traz a forma de `total_do_jogo` e a diferença entre `prova` e `provas` |
| 8. D04 e D11 | sinal de vídeo para o caso sem GDD nem código: cenário não observado em D04; nenhuma unidade listada e total desconhecido em D11 |
| 9. Inventário | cada tabela de unidade tem uma coluna de nome curto, que se repete no campo `nome` das entradas, e outra para a descrição ou o texto literal |

As correções não mudam cálculo nem resultado. O inventário das duas execuções do piloto ficou no formato anterior, de três colunas.

### 8.5 Decisões sobre D39 e D30

O autor decidiu as duas lacunas que dependiam dele.

- **D39.** Vale a definição local de "sinalizado explicitamente": só sinaliza o marcador, o destaque ou o texto ou fala que cita o elemento e diz onde ele está ou qual valor ler. O texto, a fala ou a imagem que só nomeia ou mostra o elemento, ou a categoria dele, não sinaliza. O procedimento e os sinais de vídeo passaram a usar a mesma redação do código.
- **D30.** O que o jogo exibe no início da primeira missão (texto de instrução, fala ou cena de abertura) conta como documento equivalente para este indicador, ao lado da tela de abertura, dos créditos e da tela Sobre.

As duas decisões confirmam a leitura que os subagentes adotaram nas duas execuções: D39 e D30 continuam em 100%, e o resultado do piloto não muda. Consequência que fica registrada: só com vídeo, a abertura que nomeia coisas reais já leva D30 a 100%, com cobertura de 67%, porque o vídeo não decide a falta da fonte do referente.

## 9. Terceira execução: D13 e D19 no catálogo depois da 0.5.0

D13 e D19 mudaram de definição depois da 0.5.0 (spec, 5.20, item 9), e as duas execuções anteriores não valiam mais para eles. Em 2026-12-08 os dois foram refeitos, com o vídeo e o registro da segunda execução; as outras 38 entradas foram copiadas da segunda execução sem alteração. A pasta é `vygolint-out-indicadores-3/`, ao lado das outras duas.

### 9.1 Resultado

O relatório saiu com `--strict` sem avisos: 13 calculados, 24 sem evidência, 2 com denominador zero, 1 fora do contexto. `vygolint_diff.py` entre a segunda e a terceira execução:

| | Segunda execução | Terceira execução |
|---|---|---|
| D13 | 0%, cobertura 100% | 0%, cobertura 100% |
| D19 | sem evidência (0%, cobertura 0%) | 75% (3 de 4), cobertura 80% (4 de 5) |
| Índice de Mediação | 17%, cobertura 0% | 27%, cobertura 11% |

Nenhum outro indicador e nenhuma outra categoria mudou.

- **D13.** O número é o mesmo, e a base é outra: a gravação percorre o jogo do início ao fim, o menu só traz "Iniciar", "Créditos" e "Sair", e nenhuma tela oferece a entrada de outro jogador. Fica registrado que o vídeo não mostra o dispositivo de entrada: um segundo controle sem tela própria não apareceria.
- **D19.** Memória, atenção voluntária e linguagem saíram presentes; planejamento, ausente (a gravação mostra o único desafio do início à conclusão, e a única ação é deslocar o pinguim na vertical); formação de conceitos ficou por decidir, porque nenhuma fonte traz a lista de objetivos de aprendizagem.

### 9.2 Achado: duas leituras de "função exigida"

A definição local dizia que a função é exigida quando o desafio não pode ser concluído sem a operação do componente. O procedimento e os sinais de vídeo pediam menos: que o elemento que atende ao teste apareça no desafio. No piloto as duas leituras se separam em memória e em linguagem: a barra sobe a cada contato com alimento, e o jogador pode redescobrir pelo efeito o que os balões mostraram; as fases 2 e 3 terminam em ataque, e o jogo segue adiante sem a leitura dos cartões. Uma gravação de uma só sessão não prova que a missão não se conclui sem a operação. Pela leitura estrita, as duas funções ficariam por decidir, e D19 sairia com 50% (1 de 2) e cobertura de 40%.

O autor decidiu pela leitura do elemento presente: a função é exigida por um desafio quando ele contém um elemento que atende ao teste do componente, sem prova de que o desafio não possa ser concluído sem a operação. A definição local, a recomendação de design e a ficha de D19 (validade, especificidade e transparência metodológica) foram reescritas. O resultado da terceira execução não muda com a decisão: as três funções já estavam marcadas pelo procedimento, e as observações de memória e de linguagem registram que o jogador pode contornar o elemento.
