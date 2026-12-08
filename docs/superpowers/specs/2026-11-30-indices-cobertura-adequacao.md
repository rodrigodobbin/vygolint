# vygolint — Adequação à proposta "Diretrizes como indicadores"

Data: 2026-11-30
Status: implementado; piloto feito só com vídeo (5.18) e refeito com as decisões de 5.19, a repetir com GDD e código se existirem. Regras em `docs/regras.md`; definições e vocabulário em `catalog/definicoes.yaml`; os 40 indicadores em `catalog/D01.yaml` … `D40.yaml`, com versão legível em `docs/catalogo.md`; scripts, skills, manifestos e textos no modelo de indicadores, versão 0.5.0; modelo de graus e níveis removido (5.16, 5.17); decisões registradas na seção 5; resultado e pendências do piloto em `docs/experimentos/2026-12-02-piloto-indicadores.md`
Branch: `feat/indices-cobertura`
Vocabulário: seção 7. Base metodológica: seção 8.

## 1. Origem

A orientadora enviou, em novembro de 2026, a proposta de trabalho "Diretrizes como indicadores: índices para medir quanto um jogo educacional segue as 40 diretrizes sociointeracionistas de Carvalho (2020)" (INTERA, UFABC; 14 slides, para discussão com o grupo). Este documento registra o que a proposta diz, o que ela muda no vygolint 0.4.0, as decisões tomadas a partir dela e a base metodológica adotada.

## 2. O que a proposta diz

A proposta está descrita com o vocabulário da seção 7 (indicador é a medida por diretriz; índice é a síntese por categoria), e não com os termos dos slides.

### 2.1 Críticas ao instrumento atual

1. **Atendido, parcial e não atendido escondem o quanto.** Dois jogos com 10 missões, avaliados em D17: no jogo A, 1 dos 10 erros recebe orientação; no jogo B, 9 dos 10. Os dois saem "parcial". Com indicador numérico, A teria 0,1 e B teria 0,9.
2. **A falta de evidência muda de regra.** A Corrida Antártica foi avaliada só por vídeo. O vídeo não mostra o jogador digitando e o relatório diz "não avaliado" (D09); o vídeo também não mostra mensagens para outros jogadores e o relatório diz "não atendido" (D07). O mesmo caso recebeu dois tratamentos.
3. **Os níveis invertem a teoria.** Comunicação síncrona (D06), missões em grupo (D13), competição (D26) e colaboração (D27) estão no AAA; um jogo sem interação entre pessoas chega ao AA.

### 2.2 Modelo proposto

Diretriz → indicador (medida, de 0 a 1, de uma propriedade que se observa no jogo) → cobertura (quanto das unidades as fontes mostraram). Todo indicador é publicado com a sua cobertura.

Três tipos de indicador, 40 no total:

| Tipo | Quantos | Definição |
|---|---|---|
| P, proporção | 29 | unidades que atendem ÷ total de unidades; a unidade muda por indicador (missão, cenário, erro, transição, objetivo de aprendizagem) |
| E, escala | 9 | 0, 0,5 ou 1 para recurso que o jogo tem ou não como um todo |
| T, tempo | 1 | D10: tempo ativo ÷ tempo total da sessão |
| P+E | 1 | D22: proporção de desafios com mediação documentada, junto com escala do painel do professor |

Regra única para a falta de evidência: ela baixa a cobertura, nunca o indicador. O quadrante "indicador baixo, cobertura baixa" substitui o "não avaliado".

| | Cobertura alta | Cobertura baixa |
|---|---|---|
| Indicador alto | o jogo faz (conclusão firme) | faz no que vimos (confirmar com GDD, código ou mais partidas) |
| Indicador baixo | o jogo não faz (é o que mudar no design) | quase não vimos (falta fonte, não necessariamente recurso) |

### 2.3 Os 40 indicadores da proposta

| Dir. | Indicador | Cálculo proposto | Tipo |
|---|---|---|---|
| D01 | Resolução de problemas | missões cuja conclusão exige decisão do jogador ÷ missões | P |
| D02 | Transposição de conceitos | objetivos cobrados em situação com estrutura diferente da introdução ÷ objetivos listados | P |
| D03 | Autorregulação | média de três partes: escolhas entre atividades ÷ pontos de seleção; transições pelo jogador ÷ transições; atividades sem tempo obrigatório ÷ atividades | P |
| D04 | Interação com objetos | cenários com objeto interativo ligado a um objetivo ÷ cenários | P |
| D05 | Exploração livre | cenários com áreas ou objetos fora do caminho acessíveis ÷ cenários jogáveis | P |
| D06 | Comunicação síncrona | 0 não há · 0,5 só mensagens prontas ou emotes · 1 mensagem livre | E |
| D07 | Comunicação assíncrona | 0 não há · 0,5 só lê ou só deixa mensagem · 1 lê e deixa | E |
| D08 | Troca com mecanismos | situações em que a entrada do jogador muda a saída ÷ situações de troca | P |
| D09 | Linguagem escrita | 0 não escreve · 0,5 compõe mensagem por seleção · 1 digita texto livre | E |
| D10 | Comportamento ativo | tempo ativo ÷ tempo total da sessão | T |
| D11 | Coleta de informações | informações coletadas e usadas depois ÷ informações coletáveis | P |
| D12 | Construção | 0 não há · 0,5 combina sem o resultado persistir · 1 gera artefato persistente | E |
| D13 | Missões em grupo | missões que exigem ação de 2 ou mais jogadores ÷ missões | P |
| D14 | Comentários para outros | 0 não há · 0,5 comentário solto · 1 comentário ligado a um local ou objeto | E |
| D15 | Ferramentas de comunicação | ferramentas distintas ÷ 4 (síncrona por texto, síncrona por voz, assíncrona, sinais) | P |
| D16 | Pedir ajuda a jogadores | 0 não há · 0,5 a ajuda vem só do sistema · 1 o pedido chega a outro jogador | E |
| D17 | Feedback construtivo | erros com mensagem que orienta a próxima ação ÷ erros | P |
| D18 | Feedback individualizado | pontos de feedback com mensagem que depende da ação ou do histórico ÷ pontos de feedback | P |
| D19 | Ferramentas mentais | média, por desafio, das funções psicológicas superiores exigidas ÷ 5 | P |
| D20 | Pistas (diretriz "pode") | desafios com pista que não entrega a solução ÷ desafios | P |
| D21 | Simulações (diretriz "pode") | desafios com demonstração que não substitui o jogador ÷ desafios | P |
| D22 | Professor como mediador | só em sala de aula: desafios com momento de mediação documentado ÷ desafios, junto com o painel do professor (0, 0,5 ou 1) | P+E |
| D23 | Reflexão crítica | objetivos com ao menos um dilema que tem consequência narrativa ÷ objetivos | P |
| D24 | Escolha de recursos | desafios com 2 ou mais recursos alternativos válidos ÷ desafios | P |
| D25 | Escolha de conteúdo | objetivos com conteúdo opcional acessível por escolha do jogador ÷ objetivos | P |
| D26 | Competição | 0 não há · 0,5 compara sem mostrar · 1 comparação visível aos jogadores | E |
| D27 | Colaboração | missões com objetivo compartilhado e ações interdependentes ÷ missões | P |
| D28 | Curiosidade | missões cuja abertura tem pergunta ou ameaça resolvida só depois da ação ÷ missões | P |
| D29 | Incentivo à exploração | cenários com recompensa fora do caminho obrigatório ÷ cenários | P |
| D30 | Situação realística | pontos ÷ 3: referente real nomeado, correspondência com a premissa indicada, fonte citada | E |
| D31 | Contexto real do conteúdo | objetivos apresentados em situação real ÷ objetivos | P |
| D32 | Objetos do cotidiano | objetos interativos do cotidiano do público-alvo ÷ objetos interativos | P |
| D33 | Adaptação ao desempenho | desafios com parâmetro ajustado por métrica de desempenho ÷ desafios, sem contar o primeiro | P |
| D34 | Adaptação às ações | desafios com parâmetro ajustado por ação anterior do jogador ÷ desafios, sem contar o primeiro | P |
| D35 | Criação de desafios | 0 não há · 0,5 só o autor joga · 1 outro jogador joga | E |
| D36 | Organização de informações | informações que o jogador organiza, com resultado guardado e consultado depois ÷ informações coletadas | P |
| D37 | Situação-problema explícita | missões e minijogos com estado inicial e objetivo declarados na abertura ÷ missões e minijogos | P |
| D38 | Informação escrita | instruções, diálogos e descrições com texto na tela ÷ instruções, diálogos e descrições | P |
| D39 | Percepção de detalhes | desafios que exigem um detalhe do cenário não sinalizado ÷ desafios | P |
| D40 | Aprender com o erro | média, por resposta a erro, de (modalidades usadas ÷ 3) × (1 se informa sobre o erro, 0 se não) | P |

A escala de três degraus (tipo E) foi substituída por cálculo na decisão 5.9, item 3, e o cálculo de D17 mudou na decisão 5.9, item 7.

### 2.4 Agregação

1. Índice da categoria: média dos indicadores da categoria, com a cobertura média ao lado.
2. Resultado do jogo: perfil das 12 categorias (por exemplo, gráfico radar), sempre com a cobertura.
3. Sem índice geral nem níveis por enquanto; número único ou níveis A, AA e AAA só depois de validar os pesos entre categorias. (Decisão 5.9, item 4: os níveis A, AA e AAA foram descartados em definitivo.)
4. D20 e D21 ("pode") entram no perfil sem baixar a média de quem não as tem. D22 só conta com uso declarado em sala de aula. (Revisto na decisão 5.4.)

### 2.5 Decisões que a proposta deixa para o grupo

1. **Denominador zero.** Sem objetivos de aprendizagem listados, D02, D23, D25 e D31 não têm denominador. Sugestão dela: indicador 0, com o motivo registrado.
2. **Pesos.** Entre indicadores e categorias, por Delphi com especialistas.
3. **Validação.** Concordância entre avaliadores humanos (kappa ou ICC) e entre humanos e o avaliador automático.

### 2.6 Próximos passos da proposta

1. Definir as unidades (missão, cenário, desafio, erro, transição, ponto de feedback), com exemplos e contraexemplos.
2. Pilotar na Corrida Antártica: recalcular os 40 indicadores com vídeo, GDD e código e comparar com o relatório atual, só com vídeo.
3. Ajustar o vygolint: trocar graus e níveis por indicador e cobertura e gerar o perfil por categoria no relatório.

## 3. Diferença para o vygolint 0.4.0

| Aspecto | 0.4.0 | Modelo novo |
|---|---|---|
| O que se avalia | 43 critérios (D03 tem 3, D22 tem 2) | 40 indicadores, um por diretriz |
| Resultado por diretriz | grau atribuído: atendido, parcial, não atendido | valor do indicador, calculado, de 0 a 1, com cobertura |
| Forma do cálculo | nenhuma; o avaliador escolhe o grau | razão: numerador ÷ denominador, contados pelo avaliador e divididos pelo script |
| Falta de evidência | `nao_avaliado`, conta como não atendido para o nível | indicador 0 com cobertura 0, rótulo "sem evidência" e bloco "Para avaliar" |
| Resultado por categoria | contagem de graus | índice da categoria (média dos indicadores) e cobertura da categoria |
| Resultado do jogo | nível A, AA, AAA ou sem conformidade | perfil dos 12 índices de categoria, sem nível e sem nota única |
| Ordenação entre diretrizes | matriz essencialidade × viabilidade | nenhuma; pesos iguais até o Delphi |
| Diretrizes "pode" | nunca geram critério A | contam como as demais (decisão 5.4) |
| D22 fora de sala de aula | `fora_do_contexto` | igual |
| Apresentação | grau e nível | percentual, com numerador e denominador ao lado |
| Palavra "indicadores" no catálogo | sinais de evidência por fonte (`evidencia.<fonte>.indicadores`) | o campo passa a `sinais`; "indicador" fica reservado à medida por diretriz |

## 4. Lista de adequação

### 4.1 Regras (`docs/conformidade.md`)

Feito em 2026-12-01: as regras novas estão em `docs/regras.md` (5.11). `docs/conformidade.md` ficou com uma nota de transição e sai em 4.8. A lista abaixo é o que o documento novo cobre.

- Remover as seções 1 (nível de cada critério), 3 (diretriz) e 4 (jogo).
- Trocar a seção 2 (graus) por: indicador por diretriz, calculado como razão, com as três formas de denominador (unidades do jogo, componentes de uma lista fixa, tempo) e a cobertura ao lado.
- Incluir o vocabulário da seção 7.
- Escrever a regra única da falta de evidência; remover "não avaliado conta como não atendido".
- Escrever a agregação: índice da categoria como média aritmética dos indicadores; cobertura da categoria como média das coberturas; declarar que a média é compensatória e que os pesos são iguais (seção 8.2).
- D20 e D21 contam como qualquer indicador (decisão 5.4); sai a regra "pode nunca gera A"; manter a regra de D22.
- Indicador vale 0 quando a cobertura é 0, declarado como regra de imputação (decisão 5.2 e seção 8.2).
- Fontes em conflito: código vale mais que vídeo e GDD; entre vídeo e GDD vale o pior resultado, salvo justificativa do avaliador, que é obrigatória nos dois casos; toda divergência vai para a seção do relatório (decisões 5.5 e 5.7, item 4).
- Cobertura: total de unidades mostrado por qualquer fonte com prova; total desconhecido conta 0; em indicador de componentes, componentes decididos ÷ componentes (5.7, item 1, e 5.9, item 3).
- Corte de 0,5 (50%) para indicador, índice e cobertura na leitura em quadrante, como convenção provisória (5.7, item 3).
- Denominador zero dá indicador 0 com motivo registrado (5.7, item 7).
- Rótulo "sem evidência" e bloco "Para avaliar" para todo indicador com cobertura abaixo de 1 (decisão 5.8).
- Apresentação em percentual, com numerador e denominador ao lado (5.9, item 3).
- Escrever a leitura em quadrante valor × cobertura.
- Renomear o arquivo para `docs/regras.md` e reescrever a cláusula com "aderência" e "indicadores", mantendo "não classifica o jogo como sociointeracionista" (4.8; 5.9, item 5).

### 4.2 Catálogo (`catalog/D01.yaml` … `D40.yaml`, `catalog/schema.yaml`)

- Fundir D03.1, D03.2 e D03.3 em um indicador (média de três razões) e D22.1 e D22.2 em um indicador (média de duas razões).
- Schema: saem `nivel` e a `escala` de três descritores; `nivel_justificativa` é desmontado (a essencialidade, a viabilidade e o que o texto diz sobre nível saem; a parte teórica do texto vai para `ficha.validade`); entram a `ficha` do indicador (5.9, item 6), `forma` (unidades, componentes ou tempo), `unidade` ou `componentes`, `numerador` e `denominador`; indicador na forma de componentes traz também a justificativa da forma.
- Renomear `evidencia.<fonte>.indicadores` para `evidencia.<fonte>.sinais` nos 112 blocos (5.9, item 1) e trocar a lista `criterios:` pelo mapa `indicador:`, identificado pelo `id` da diretriz (5.9, item 5, revisto em 5.13).
- Reescrita por grupo:
  - **Indicadores de recurso, antes escala de três degraus (8):** D09, D12 e D26 passam a ser contados no jogo; D06, D07, D14, D16 e D35 viram proporção de dois componentes, com a justificativa de por que o recurso não é contável no jogo registrada no indicador (5.9, item 3).
  - **Já universais ("cada", "todo"), viram proporção sem mudar de sentido (10):** D01, D02, D04, D05, D18, D28, D29, D31, D37, D38.
  - **D17:** a unidade passa de erro a ponto de feedback, e o valor é a média, por ponto, de mensagens que orientam a próxima ação ÷ mensagens do ponto (5.9, item 7).
  - **Hoje existenciais ("ao menos um"), mudam de sentido (14):** D08, D11, D13, D20, D21, D23, D24, D25, D27, D32, D33, D34, D36, D39. A exigência sobe de "existe um" para "fração do total".
  - **Fórmula nova (5):** D03 (média de três razões), D15 (ferramentas ÷ 4), D19 (média de funções ÷ 5), D30 (componentes ÷ 3), D40 (modalidades ÷ 3 × informa).
  - **D10:** o limite de 120 segundos por trecho passivo vira tempo ativo ÷ tempo total (decisão 5.3); tempo ativo é o tempo total menos a soma dos trechos passivos.
  - **D22:** média simples de duas razões, a de desafios com mediação documentada e a de componentes do painel do professor (5.7, item 5).
- `modalidade` fica só como registro da redação de Carvalho (2020), sem efeito no cálculo (decisão 5.4).
- Reescrever procedimentos e sinais por fonte para contar unidades ou decidir componentes, e não para classificar grau. O procedimento é reproduzido no bloco "Para avaliar" do relatório (decisão 5.8) e precisa ser legível para quem não é avaliador.
- `depende_de`: perde a função de rebaixar grau e vira aviso de consistência (por exemplo, D13 > 0 com D06 = 0 e D07 = 0 gera aviso). Sai a dependência de D40 em D17 (5.7, item 6).
- `recomendacao`: manter o texto; o gatilho passa a ser indicador menor que 1.
- Ficha do indicador, completa, com as 12 propriedades de Jannuzzi (seção 8.1), em cada um dos 40 indicadores; o mesmo conteúdo vai para a dissertação (5.9, item 6). `ficha.validade` reaproveita a parte teórica de `nivel_justificativa.texto` do catálogo 0.4.0.

### 4.3 Definições (`catalog/definicoes.yaml`)

Feito em 2026-12-01 (decisões em 5.12). A lista abaixo é o que o arquivo passou a ter.

- Já existiam como termo compartilhado: missão, minijogo, desafio, cenário jogável, caminho obrigatório, situação-problema, GDD ou documento equivalente, objetivo de aprendizagem, sessão de jogo.
- Termos novos (11): erro, resposta a erro, ponto de feedback, mensagem de feedback (D17), transição, ponto de seleção, situação de troca, ponto de entrada de linguagem (D09), informação coletável, objeto interativo e, na etapa do catálogo, conteúdo fornecido (D38). "Atividade", que estava nesta lista, não foi criado: D03 usa "desafio" (5.12, item 1).
- `unidade: true` marca o termo que serve de denominador de algum indicador (14 termos); o build exige `exemplos` e `contraexemplos` nesses termos. "Erro" não é mais denominador (5.9, item 7), mas traz exemplos e contraexemplos, porque define "resposta a erro".
- Vocabulário do método na lista `vocabulario` do mesmo arquivo, sem gatilhos, com o texto de `docs/regras.md`, seção 1 (5.12, item 2).
- Acrescentado na etapa do catálogo (5.13): "conteúdo fornecido", a unidade de D38 (instrução de missão, diálogo com personagem não jogável e descrição de objeto interativo). D36 usa "informação coletável" como unidade.

### 4.4 Arquivos da avaliação

Feito em 2026-12-02 (decisões em 5.15). O formato está em `docs/regras.md`, seção 10; o exemplo, em `docs/exemplo-indicadores/`.

- `avaliacao.yaml`: a chave `criterios:` passa a `indicadores:` (5.9, item 5); por indicador, a lista de unidades ou de componentes (identificador e, por fonte usada, atende ou não e a prova). O agente continua sem calcular; o script calcula indicador, índice e cobertura e detecta as divergências entre fontes (decisão 5.5).
- Saem os valores `atendido`, `parcial`, `nao_atendido` e `nao_avaliado`; fica `fora_do_contexto` (D22). Nenhum valor é atribuído: todo número sai de contagem (5.9, item 3).
- `justificativa_conflito` passa a ser por unidade e obrigatória quando vídeo e GDD divergem e não há código que decida; vem junto com o resultado adotado para a unidade, que por padrão é o pior e pode ser o outro quando a justificativa o sustenta (5.7, item 4).
- Entra, por indicador, o total de unidades com a prova da fonte que o mostra, ou a marca de total desconhecido (5.7, item 1).
- `inventario.md`: hoje lista missões, minijogos, cenários jogáveis e objetivos de aprendizagem; passa a listar toda unidade usada como denominador.
- `resultado.yaml`: numerador, denominador, valor (de 0 a 1) e cobertura por indicador; índice e cobertura por categoria; lista de conflitos entre fontes, com a marca das unidades decididas por justificativa. O percentual é só apresentação e não é gravado.

### 4.5 Scripts (`scripts/vygolint_catalog/`)

Feito em 2026-12-02, em módulos novos ao lado dos 0.4.0 (5.15, item 1); `levels.py` e os módulos antigos saíram na etapa 4.8 (5.16). A concordância entre avaliadores continua para depois do piloto.

- `levels.py`: remover.
- `validate.py`, `lint.py`, `build.py`, `render.py`: schema novo; validar que todo indicador tem a ficha completa, conferir que as propriedades comuns têm texto idêntico nos 40 arquivos e imprimir a ficha (5.9, item 6); regenerar `docs/catalogo.md` e `docs/catalogo.tex`.
- `report.py`: cálculo do indicador, do índice da categoria e das coberturas; indicador 0 com cobertura 0; denominador zero; total desconhecido; cobertura de indicador de componentes; média das duas razões de D22; resolução de conflito por unidade (código primeiro; entre vídeo e GDD, o resultado adotado pelo avaliador com `justificativa_conflito` obrigatória, e o pior resultado como padrão) e seção "Fontes em conflito", que traz o resultado adotado e a justificativa; aviso de consistência de `depende_de`; saída em percentual com numerador e denominador.
- `html.py` e `relatorio_template.html`: radar dos 12 índices de categoria com a cobertura; saem nível, bloqueios e parciais; entram "o que mudar" (valor baixo, cobertura alta), "Fontes em conflito" (fontes envolvidas e o que divergiu), o rótulo "sem evidência" e o bloco "Para avaliar" por indicador com cobertura abaixo de 1, no lugar da tabela "fontes a entregar" (decisão 5.8). O `relatorio.md` traz o mesmo conteúdo.
- `scaffold.py`, `status.py`, `merge.py`: 40 entradas e inventário ampliado.
- `diff.py`: comparar por diferença de indicador, de índice e de cobertura, e não por grau.
- Depois do piloto: concordância entre avaliadores (kappa ou ICC) a partir de dois ou mais `resultado.yaml` (5.7, item 7).
- Atualizar todos os testes em `tests/` e o exemplo em `docs/exemplo/`.

### 4.6 Skills e textos

Feito em 2026-12-02 (5.17).

- `using-vygolint`, `vygolint-avaliar`, `vygolint-criterio`: trocar "graduar" por "contar unidades e registrar a prova de cada uma"; adotar o vocabulário da seção 7.
- `vygolint-criterio` passa a `vygolint-indicador` (5.9, item 5); atualizar as referências nas outras skills, nos manifestos e nos testes.
- Cláusula nova em todos os lugares onde o texto fixo aparece (4.8).
- `vygolint-video`: `registro_video.yaml` passa a registrar as unidades contáveis e o tempo ativo (D10).
- `README.md`, manifestos de plugin, `CITATION.cff`, `GEMINI.md`: tirar "43 critérios" e "níveis A, AA, AAA".
- `CHANGELOG.md` e versão: mudança incompatível com 0.4.0.

### 4.7 Piloto

Feito em 2026-12-02, só com vídeo (5.18): o GDD e o código do jogo não estavam na máquina da avaliação.

- Recalcular os 40 indicadores da Corrida Antártica com vídeo, GDD e código e comparar com o relatório atual, só com vídeo.
- Análise de sensibilidade (seção 8.2, passo 7): recalcular o perfil com regras alternativas (indicador sem evidência fora da média em vez de 0; média geométrica em vez de aritmética; peso igual por indicador em vez de por categoria) e registrar quanto o perfil muda.

### 4.8 Remoção do modelo de níveis (decisão 5.9, item 4)

Feito em 2026-12-02 para catálogo, regras, scripts, testes, exemplo e origem declarada do modelo (5.16); skills, manifestos e metadados saem com 4.6.

Os níveis A, AA e AAA foram descartados em definitivo. Tudo o que se apoia neles, ou no modelo de conformidade das WCAG de onde vieram, sai ou é revisto. Levantamento de 2026-11-30 no repositório, fora de `docs/superpowers/`:

- **Origem declarada do modelo:** `NOTICE` (item 2, "WCAG") e `README.md` (item "Níveis" da seção de fontes) dizem que a divisão em níveis segue as WCAG; os dois trechos saem. `tests/test_manifests.py` exige a palavra "WCAG" no `NOTICE` e precisa mudar junto.
- **Catálogo:** `nivel` e, dentro de `nivel_justificativa`, a essencialidade, a viabilidade e as frases sobre nível, nos 40 arquivos `catalog/D*.yaml` (a parte teórica do texto fica, em `ficha.validade`); `catalog/schema.yaml`; `docs/catalogo.md` e `docs/catalogo.tex` gerados.
- **Regras:** `docs/conformidade.md` inteiro, substituído por `docs/regras.md` (5.11, item 6); junto com ele, as 14 referências ao arquivo em `README.md`, `report.py`, três skills e dois arquivos de teste.
- **Scripts:** `levels.py` inteiro; trechos de `validate.py`, `report.py`, `render.py`, `html.py`, `diff.py`, `scaffold.py` e `relatorio_template.html`.
- **Testes:** `tests/test_levels.py` inteiro; trechos de `test_report.py`, `test_validate.py`, `test_diff.py`, `test_render.py`, `helpers.py` e outros.
- **Exemplo:** `docs/exemplo/` (avaliação, relatórios e `resultado.yaml`), a regenerar.
- **Skills:** as quatro em `skills/`.
- **Manifestos e metadados:** `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.kimi-plugin/`, `gemini-extension.json`, `CITATION.cff`.
- **Histórico:** `CHANGELOG.md` e `docs/experimentos/` descrevem versões passadas e ficam como estão.

Termos herdados do mesmo modelo, trocados na decisão 5.9, item 5:

- **"Conformidade" vira "aderência".** No modelo novo o resultado é uma medida de quanto o jogo segue as diretrizes, e não uma conformidade por nível. "Relatório de conformidade" passa a "relatório de aderência"; `docs/conformidade.md` passa a `docs/regras.md`.
- **"Critério" vira "indicador".** A chave `criterios:` do catálogo e de `avaliacao.yaml` passa a `indicadores:` (o nome fica livre depois que `evidencia.<fonte>.indicadores` vira `sinais`); a skill `vygolint-criterio` passa a `vygolint-indicador`; os identificadores `D17.1` passam a `D17`, porque há um indicador por diretriz.
- **Cláusula.** De "expressa conformidade com os critérios do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista" para "mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista". A segunda parte não muda. A cláusula é texto fixo, repetido em `README.md`, nas skills, no modelo do relatório e nos testes; todos mudam juntos.
- **"Sem conformidade"**, "bloqueios" e "parciais" do relatório: saem com os níveis.

## 5. Decisões

As decisões 5.1 a 5.5 foram tomadas com a orientadora em 2026-11-30; as demais, pelo autor, na mesma data, salvo onde o texto traz outra. O texto usa o vocabulário da seção 7. O autor tem liberdade para divergir da proposta; as diferenças estão reunidas em 5.10.

### 5.1 Definição operacional de cobertura

**Pergunta.** O slide diz "quanto das unidades as fontes mostraram". A cobertura é um número (unidades observadas ÷ unidades existentes) ou uma faixa (alta, baixa)?

**Decisão.** Número: unidades observadas ÷ unidades existentes.

**Consequência.** A cobertura da categoria é a média das coberturas dos seus indicadores, como no slide 12. "Alta" e "baixa" no quadrante da seção 2.2 passam a ser leitura do número, com corte em 0,5 (5.7, item 3). As regras para o total de unidades desconhecido, como na avaliação só por vídeo, e para os indicadores de componentes estão em 5.7, item 1, e 5.9, item 3.

### 5.2 Indicador com cobertura zero

**Pergunta.** Quando nenhuma fonte mostra nenhuma unidade, o indicador vale 0 ou fica indefinido?

**Decisão.** Vale 0.

**Consequência.** O indicador sem evidência entra no índice da categoria com valor 0 e cobertura 0. O índice da categoria de uma avaliação com poucas fontes fica mais baixo, e é a cobertura ao lado que diz ao leitor que o motivo é falta de fonte (quadrante "quase não vimos"). O relatório não pode apresentar indicador nem índice sem a cobertura. Na literatura, isso é imputação de dado faltante por zero e precisa ser declarado como regra (seção 8.2, passo 3).

### 5.3 D10 por fração de tempo

**Pergunta.** O catálogo atual usa um limite absoluto de 120 segundos por trecho passivo; a proposta usa tempo ativo ÷ tempo total. A fração é aceita?

**Decisão.** Sim. O indicador vai de 0 a 1 e a fração é a medida natural: 0 é 0% do tempo ativo e 1 é 100%.

**Consequência.** D10 passa a tempo ativo ÷ tempo total da sessão. A definição local de "trecho passivo" do catálogo continua servindo: tempo ativo é o tempo total menos a soma dos trechos passivos. O texto de `catalog/D10.yaml` que justificava o limite absoluto sai. Limitação a registrar no catálogo, como já se faz hoje com o trecho pulado: medida só por vídeo, a fração depende da gravação (duração da sessão e ritmo do jogador gravado), e duas gravações do mesmo jogo podem dar valores diferentes; código ou GDD com a duração dos trechos reduzem essa diferença.

### 5.4 Regra das diretrizes "pode"

**Pergunta.** D20 e D21 entram no índice de Mediação quando o jogo não tem pista nem simulação?

**Decisão.** Entram e baixam o índice. D20 e D21 são diretrizes: se o jogo não tem o recurso, o indicador é 0, e 0 conta na média. Esta decisão revê o item 4 do slide 12 (seção 2.4).

**Consequência.** Não há regra especial para a modalidade "pode" no cálculo. `modalidade` continua no catálogo só como registro da redação de Carvalho (2020). As fórmulas de D20 e D21 ficam como na seção 2.3 (÷ desafios).

### 5.5 Fontes em conflito

**Pergunta.** Qual fonte decide cada unidade quando código, GDD e vídeo divergem?

**Decisão.** Duas partes:

1. O relatório ganha uma seção **Fontes em conflito**, que lista cada divergência com as fontes envolvidas (GDD e vídeo, código e GDD, código e vídeo) e o que divergiu, para que o usuário ajuste o jogo ou a documentação.
2. Para gerar o indicador vale o critério de hoje: o vídeo prevalece sobre a documentação. (Revisto no item 4 de 5.7: entre vídeo e GDD vale o pior resultado.)

**Consequência.** `avaliacao.yaml` registra, por unidade, o resultado em cada fonte usada, para o script detectar a divergência. A ordem entre as fontes foi fechada depois, no item 4 de 5.7: o código vale mais que vídeo e GDD, e entre vídeo e GDD vale o pior resultado. Esse item revê a parte 2 desta decisão. D10 mantém o desempate próprio para a duração de um trecho (código, depois GDD, depois vídeo), que já punha o código em primeiro.

### 5.6 Observação para a discussão de pesos

- Cinco das 12 categorias têm um único indicador (D36, D37, D38, D39, D40). No perfil, cada um pesa o mesmo que a categoria Interação inteira, com 15 indicadores. O manual da seção 8.2 descreve o mesmo efeito no sentido inverso: peso igual por indicador dá peso maior à categoria com mais indicadores.
- As diretrizes sociais D06, D07, D13, D14 e D15 estão em Interação e D16 em Mediação, não em Socialização (D26, D27). Um jogo de um jogador só zera o índice de Socialização, mas ainda alcança cerca de 0,67 (67%) no de Interação (10 de 15 indicadores não dependem de outro jogador).

### 5.7 Pontos residuais (decididos em 2026-11-30)

Detalhes que as cinco decisões não fechavam. Decididos pelo autor depois da conversa com a orientadora. O item 4 revê uma decisão tomada com ela (5.5).

1. **Cobertura com total desconhecido.** O total de unidades vale quando qualquer fonte o mostra com prova, inclusive o vídeo (tela de seleção com 10 fases, contador "3/10"). Quando nenhuma fonte mostra o total, o indicador é calculado sobre as unidades vistas, a cobertura do indicador conta 0 na média da categoria e o relatório escreve "N unidades vistas, total desconhecido", com o bloco "Para avaliar" (5.8).
2. **Cobertura dos indicadores de recurso.** Substituído por 5.9, item 3. A regra original era binária (1 quando código ou GDD foi usado, ou quando o vídeo mostra o recurso; 0 quando só há vídeo e ele não mostra). Com os indicadores de recurso calculados, a cobertura passa a componentes decididos ÷ componentes nos de componentes, e a unidades observadas ÷ unidades existentes nos contados no jogo. Nos dois casos extremos o resultado é o da regra binária; no meio muda (em D07, só com vídeo que mostra o jogador lendo e não deixando mensagem, a cobertura era 1 e passa a 0,5). Substituição confirmada pelo autor.
3. **Corte entre alto e baixo.** 0,5 (50%) para o indicador, para o índice e para a cobertura, declarado como convenção provisória do vygolint, a rever depois do piloto.
4. **Ordem entre as fontes em conflito.** Por unidade:
   - código diverge de vídeo ou de GDD: vale o código, porque é o que está escrito no jogo;
   - vídeo diverge de GDD, sem código que decida: o avaliador é obrigado a escrever a `justificativa_conflito` da unidade (o que o vídeo mostra, o que o GDD diz e a causa provável da divergência, por exemplo GDD desatualizado, recurso cortado ou gravação de outra versão) e a declarar o resultado adotado para a unidade. O padrão é o pior resultado (a unidade conta como não atendendo); a justificativa pode sustentar o outro resultado, e nesse caso diz por que a fonte favorável vale.

   Toda divergência continua indo para a seção "Fontes em conflito" (5.5), que diz que as fontes divergiram, quais são e, no caso de vídeo contra GDD, o resultado adotado e a justificativa. O script recusa a avaliação que tem divergência entre vídeo e GDD, sem código, e não traz a justificativa. Como o resultado dessas unidades passa a depender do juízo do avaliador, `resultado.yaml` marca cada unidade decidida por justificativa, para que a análise de concordância (2.5, item 3) possa separá-las (acréscimo confirmado pelo autor). O segundo caso revê a parte 2 da decisão 5.5, que dizia "vídeo prevalece sobre a documentação"; a revisão foi confirmada pelo autor em 2026-11-30. As duas regras só diferem quando o vídeo mostra a unidade atendendo e o GDD diz que não atende: pela regra de 5.5 a unidade contava sempre; por esta, só conta quando a justificativa do avaliador sustenta o vídeo. É a regra do vygolint 0.4.0 ("vale o pior grau, salvo justificativa escrita") aplicada por unidade.
5. **D22.** Média simples de duas razões: desafios com momento de mediação documentado ÷ desafios, e componentes do painel do professor atendidos ÷ componentes (5.9, item 3). A cobertura de D22 é a média das duas coberturas. O total continua em 40 indicadores.
6. **`depende_de`.** Vira aviso de consistência: indicador dependente com valor maior que 0 e todos os pré-requisitos de um grupo com valor 0 gera aviso, sem mudar valor. A dependência de D40 em D17, declarada no catálogo 0.4.0, sai, porque uma resposta a erro pode informar sobre o erro sem orientar a próxima ação (retirada confirmada pelo autor). Ficam: D13, D15 e D16 em D06 ou D07; D27 em D13; D35 em D07.
7. **Decisões da seção 2.5.**
   - Denominador zero: indicador 0 com o motivo registrado, como ela sugeriu, e o bloco "Para avaliar" dizendo o que falta. Caso de borda: no jogo em que o jogador não consegue errar, o total de erros é 0. D40, cuja diretriz trata de aprender com o erro, sai com valor 0. D17 deixou de depender do erro (5.9, item 7). D18 nunca dependeu: o denominador dele é o ponto de feedback, que existe sem erro.
   - Pesos: peso igual entre indicadores dentro da categoria e entre categorias no perfil, por enquanto; nenhum campo de peso no catálogo antes do Delphi.
   - Validação: `resultado.yaml` expõe numerador e denominador por indicador; o script de concordância (kappa ou ICC) fica para depois do piloto.

### 5.8 Indicador sem evidência e bloco "Para avaliar"

**Pergunta.** Sem o grau `nao_avaliado`, ainda existe o caso "não avaliado"? E o relatório diz o que falta para avaliar?

**Decisão.** O grau some, a situação continua, e o relatório passa a tratá-la de modo explícito:

1. Indicador cujo valor 0 vem de falta de evidência leva o rótulo textual **sem evidência** ao lado do número, para que o leitor não leia o 0 como "o jogo não faz". O rótulo não é grau e não entra em cálculo.
2. Todo indicador com cobertura abaixo de 1 ganha um bloco **Para avaliar**, com:
   - a fonte que falta, entre as que o indicador aceita e que não foram usadas;
   - o que essa fonte precisa mostrar, reproduzido de `evidencia.<fonte>.procedimento` do catálogo (o relatório não inventa texto, como já ocorre com as recomendações);
   - as unidades não vistas, quando o total é conhecido.

Os quatro casos e o que o bloco traz em cada um:

| Caso | Exemplo | Bloco "Para avaliar" |
|---|---|---|
| Cobertura 0 | nenhuma fonte mostrou nenhuma unidade | fonte que falta e o que ela precisa mostrar |
| Cobertura parcial | o vídeo mostrou 2 de 10 erros | unidades não vistas e a fonte que as mostraria |
| Total desconhecido | só vídeo, não se sabe quantas unidades existem | entregar código ou GDD para contar as unidades |
| Denominador zero | GDD sem lista de objetivos de aprendizagem (D02, D23, D25, D31) | listar os objetivos de aprendizagem no GDD ou documento equivalente |

**Consequência.** A tabela "fontes a entregar" do `relatorio.html` atual (`scripts/vygolint_catalog/html.py`), que hoje só nomeia a fonte, é substituída por esse bloco. O indicador com total desconhecido não recebe cobertura inventada: sai como sem evidência suficiente, com a instrução do que entregar. Os procedimentos do catálogo passam a ser lidos pelo usuário do relatório, e não só pelo avaliador; a reescrita de 4.2 precisa deixá-los legíveis fora de contexto.

### 5.9 Vocabulário, cálculo e base metodológica

Quatro decisões tomadas depois de comparar o modelo com a literatura de indicadores (seção 8).

1. **"Indicadores" do catálogo vira "sinais".** A palavra já estava em uso no catálogo para os sinais de evidência que o avaliador confere por fonte (`evidencia.<fonte>.indicadores`, 112 blocos). O campo passa a `sinais`, e "indicador" fica reservado à medida por diretriz.
2. **Vocabulário alinhado à literatura.** Indicador é a medida individual, uma por diretriz; índice é a síntese de vários indicadores, um por categoria. Os slides usavam "indicador" para a propriedade e "índice" para o número por diretriz; a troca muda os nomes e não muda o cálculo. Definições na seção 7. Este documento não mantém os termos dos slides em nenhuma seção.
3. **Todo indicador é calculado, e o valor é qualquer número de 0 a 1.** Nenhum valor é atribuído pelo avaliador. A escala de três degraus (0, 0,5 ou 1) da proposta sai: os oito indicadores de recurso e a parte de escala de D22 passam a ser calculados a partir de componentes de uma lista fixa (componentes presentes ÷ componentes decididos; ver 5.11, item 1), a mesma forma que a proposta já usa em D15 (÷ 4) e D30 (÷ 3). O valor é guardado de 0 a 1 e apresentado em percentual (0,72 aparece como 72%), sempre com numerador e denominador ao lado; o mesmo vale para o índice da categoria e para a cobertura.

   Compatibilidade com a base metodológica (seção 8): a mudança não a contraria e a reforça. Com todos os indicadores em razão, a média da categoria deixa de misturar uma escala ordinal de três degraus com proporções; os valores já nascem no intervalo de 0 a 1, que é o resultado esperado do passo de normalização; e o percentual é só mudança de escala na apresentação.

   Cobertura do indicador de componentes: componentes decididos ÷ componentes. Um componente está decidido quando alguma fonte o mostra presente, ou quando código ou GDD permitem afirmar que está ausente; o vídeo sozinho não decide ausência.

   Granularidade (decidida em 2026-11-30). O valor fino não é meta: 72% foi exemplo de que o indicador não fica preso a 0, 0,5 e 1. A regra é medir fino onde a medição existe e aceitar poucos valores onde isso é justificável, com a justificativa registrada no catálogo, em cada indicador. Aplicada às diretrizes que tratam de um recurso do jogo:

   **Contados no jogo**, porque o recurso varia entre missões, desafios ou pontos do jogo:

   | Dir. | Cálculo | O que deixa de contar como meio-termo |
   |---|---|---|
   | D09 | pontos de entrada de linguagem em que o jogador digita texto livre ÷ pontos de entrada de linguagem | ponto em que o jogador só compõe mensagem por seleção conta no denominador e não no numerador |
   | D12 | desafios em que o jogador gera, por combinação de elementos, um artefato que persiste ÷ desafios | desafio em que a combinação não persiste não conta no numerador |
   | D26 | missões com comparação entre jogadores visível a eles ÷ missões | missão em que o jogo compara sem exibir não conta no numerador |

   Nestas três, a pergunta muda de "o jogo tem o recurso?" para "em que fração do jogo o recurso aparece?", e a exigência sobe, como nas 14 diretrizes "ao menos um" de 4.2.

   **Por componentes**, porque o recurso é do sistema inteiro, existe ou não existe, e não varia entre missões; contá-lo por missão daria sempre 0 ou 1, e um valor mais fino não teria o que medir:

   | Dir. | Componentes | Valores possíveis |
   |---|---|---|
   | D06 | há canal de mensagens entre jogadores durante a sessão; o canal aceita conteúdo livre (texto digitado ou voz) | 0%, 50%, 100% |
   | D07 | o jogador lê mensagens ou registros de outros; o jogador deixa mensagens ou registros para outros | 0%, 50%, 100% |
   | D14 | comentário de um jogador é exibido a outro; o comentário está ligado a um local ou objeto | 0%, 50%, 100% |
   | D16 | existe ação explícita de pedir ajuda; o pedido chega a outro jogador | 0%, 50%, 100% |
   | D35 | o jogador cria um desafio; outro jogador o joga | 0%, 50%, 100% |
   | D22 (painel) | mostra o resultado por desafio, por jogador ou por grupo; mostra ao menos um dado de dificuldade | 0%, 50%, 100% |

   Os componentes vêm dos degraus da proposta e dos descritores do catálogo 0.4.0, e reproduzem os três valores dela; a diferença é que o valor sai de contagem com prova por componente, e não de escolha do avaliador. D15 (÷ 4) e D30 (÷ 3) já tinham essa forma na proposta.
4. **W3C fora da base; níveis descartados em definitivo.** As métricas de acessibilidade do W3C, levantadas como precedente, não entram na base metodológica. Os níveis A, AA e AAA não voltam, nem depois da validação dos pesos (revê o item 3 da seção 2.4). Tudo o que se apoia neles sai ou é revisto: inventário na seção 4.8.
5. **"Critério" vira "indicador"; "conformidade" vira "aderência".** Os dois termos vinham do modelo de níveis. A troca alcança a chave do catálogo e de `avaliacao.yaml`, o nome da skill, o nome do arquivo de regras e a cláusula, cuja redação nova está em 4.8. Muda um texto que o vygolint 0.4.0 trata como fixo; a parte "não classifica o jogo como sociointeracionista" fica igual.
6. **Ficha completa de cada indicador, no catálogo e na dissertação.** Cada um dos 40 indicadores traz, no catálogo, a avaliação dele em cada uma das 12 propriedades de Jannuzzi (seção 8.1); a dissertação reproduz as fichas. O catálogo guarda a ficha porque o vygolint continua a evoluir depois da defesa, e a justificativa de cada indicador precisa acompanhar o indicador. Consequências:
   - `ficha.validade` (por que o indicador mede a diretriz) reaproveita a parte teórica de `nivel_justificativa.texto`; a spec previa apagar o campo inteiro, e passa a apagar só o que trata de nível.
   - `ficha.confiabilidade` começa com texto (o que pode fazer dois avaliadores divergirem) e recebe o valor medido depois da validação por kappa ou ICC.
   - Os nomes e a redação das 12 propriedades são conferidos no Quadro 1 do artigo antes de os campos serem criados. Conferido em 2026-12-01 (5.13).
   - O build valida que todo indicador tem a ficha completa, e `docs/catalogo.md` a imprime.
   - As 12 propriedades são escritas em cada arquivo `catalog/D*.yaml`, inclusive aquelas cuja resposta é a mesma para os 40 indicadores (por exemplo, periodicidade e desagregabilidade, pensadas para estatística social). Cada arquivo se lê sozinho, sem depender de outro. O custo é manter 40 cópias iguais desses textos; o build confere que as propriedades declaradas como comuns têm texto idêntico nos 40 arquivos.
7. **D17 passa a contar pontos de feedback.** A diretriz fala de feedback construtivo para as ações do jogador, e o cálculo anterior só contava erros; no jogo sem erro possível, D17 saía 0 por causa do recorte do indicador, e não do jogo. A unidade passa a ser o ponto de feedback. Regra do numerador, decidida em 2026-12-01:
   - **Mensagens examinadas:** todas as que o jogo exibe no ponto de feedback em resposta a ação do jogador, inclusive a de acerto. O catálogo já diz, na fundamentação de D17, que o feedback que só sinaliza acerto ou erro é reforço, e não mediação; um "Parabéns!" sozinho é esse caso.
   - **Pontuação do ponto:** fração, e não tudo ou nada. Cada ponto vale mensagens que orientam a próxima ação ÷ mensagens do ponto.
   - **Cálculo:** D17 = média, por ponto de feedback, de (mensagens que orientam a próxima ação ÷ mensagens do ponto). É a forma que a proposta já usa em D19 e D40.
   - **"Orienta a próxima ação":** a mensagem diz o que fazer em seguida (uma ação, um conteúdo a rever, o próximo objetivo). Explicar por que a ação estava certa ou errada, sem dizer o que fazer, não conta em D17; isso é medido em D40.
   - **Cobertura:** mensagens observadas ÷ mensagens existentes. O vídeo que só mostra o jogador acertando cobre parte das mensagens de cada ponto.

   Exemplo com três pontos de feedback: perguntas (acerto "Correto!", que não orienta; erro "Releia a placa da entrada", que orienta) vale 0,5; quebra-cabeça (acerto e erro orientam) vale 1; coleta (só "Muito bem!") vale 0. D17 = (0,5 + 1 + 0) ÷ 3 = 0,5, apresentado como 50%. Pela regra "todas orientam" seria 33%; por "ao menos uma", 67%.

   Consequências:
   - A regra é mais exigente que o catálogo 0.4.0 e que a proposta, que só olhavam o erro: o jogo que orienta no erro e só elogia no acerto fica perto de 50%, e não em 100%.
   - Muda o cálculo da proposta (erros com orientação ÷ erros) e o enunciado do catálogo 0.4.0 ("toda ação incorreta do jogador recebe mensagem").
   - "Ponto de feedback", hoje definição local de D18, vira termo compartilhado (4.3). D17 e D18 passam a ter a mesma unidade: D17 mede se a mensagem orienta; D18, se ela varia conforme a ação ou o histórico.
   - A regra de D18 que exige duas ocorrências comparáveis no vídeo continua só de D18.
   - "Mensagem de feedback" entra nas definições (4.3), com a regra de quando duas exibições são a mesma mensagem.
### 5.10 Diferenças em relação à proposta

Registro do que este documento decide de modo diferente dos slides, para a redação da dissertação. Não são pendências.

| Ponto | Proposta | Decisão |
|---|---|---|
| Vocabulário | "indicador" é a propriedade; "índice" é o número por diretriz | indicador é a medida por diretriz; índice é a síntese por categoria (5.9, item 2) |
| Recurso que o jogo tem ou não | escala atribuída de 0, 0,5 ou 1 | valor calculado: contado no jogo em D09, D12 e D26; proporção de componentes em D06, D07, D14, D16, D35 e no painel de D22 (5.9, item 3) |
| D20 e D21 ("pode") | não baixam a média de quem não as tem | contam como as demais (5.4) |
| Níveis A, AA e AAA | suspensos até a validação dos pesos | descartados em definitivo (5.9, item 4) |
| Apresentação | número de 0 a 1 | percentual, com numerador e denominador (5.9, item 3) |
| D17 | erros com mensagem que orienta ÷ erros | média, por ponto de feedback, de mensagens que orientam ÷ mensagens do ponto, contando também a mensagem de acerto (5.9, item 7) |
| D03, terceira razão | atividades sem tempo obrigatório ÷ atividades | desafios sem limite de tempo obrigatório ÷ desafios; "atividade" não é termo definido (5.12, item 1) |

### 5.11 Decisões tomadas ao escrever as regras (2026-12-01)

Lacunas que a redação de `docs/regras.md` obrigou a fechar. A primeira foi confirmada pelo autor; as demais foram informadas a ele junto com o documento.

1. **O valor divide pelos itens observados, e não pelo total existente.** Valor = itens observados que atendem ÷ itens observados; cobertura = itens observados ÷ itens existentes. Com 10 pontos de feedback, 2 vistos e 1 atendendo, o valor é 50% e a cobertura é 20%. É o exemplo da proposta ("1 de 2 = 0,5") e a aplicação direta de "a falta de evidência baixa a cobertura, nunca o valor". Vale também para componentes: o valor é componentes presentes ÷ componentes decididos, o que corrige a redação de 5.9, item 3, que dividia pela lista inteira. Em D07, só com vídeo que mostra o jogador lendo mensagem, o valor é 100% com cobertura 50% ("faz no que vimos"), e não 50%.
2. **Cobertura de D10.** Tempo observado ÷ tempo total do jogo, quando alguma fonte mostra o total; sem isso, vale a regra do total desconhecido (5.7, item 1).
3. **O valor 0,5 conta como alto** na leitura em quadrante (5.7, item 3).
4. **Recomendação só para indicador com alguma evidência.** O indicador sem evidência recebe o bloco "Para avaliar" (5.8), e não recomendação.
5. **Formato campo a campo de `avaliacao.yaml`.** `docs/regras.md` diz o que o arquivo registra e remete ao esqueleto de `vygolint_scaffold.py`; o desenho das chaves é feito na etapa dos scripts (4.4, 4.5).
6. **`docs/regras.md` foi criado ao lado de `docs/conformidade.md`, e não por renomeação.** Enquanto os scripts, o catálogo e as skills aplicam as regras 0.4.0, o arquivo antigo continua descrevendo o que o código faz, e as referências a ele continuam verdadeiras. Ele sai na etapa de remoção do modelo de níveis (4.8). O resultado final é o de 5.9, item 5.

### 5.12 Decisões tomadas ao escrever as definições (2026-12-01)

Os itens 1 e 2 foram decididos pelo autor, avisado de que a sugestão contrariava a seção 4.3. Os demais foram informados a ele junto com o arquivo.

1. **"Atividade" não vira termo; D03 usa "desafio".** No catálogo 0.4.0, "atividade" em D03 é só missão ou minijogo, a mesma extensão de "desafio" ("cada missão ou minijogo"). Criar o termo daria dois nomes para a mesma definição, e o gatilho "atividade" obrigaria 19 arquivos do catálogo a declarar sentido corrente, porque a palavra aparece neles no sentido de Vigotski (atividade do sujeito). A terceira razão de D03 passa a ser desafios sem limite de tempo obrigatório ÷ desafios. Revê a lista de 4.3.
2. **Vocabulário do método também em `catalog/definicoes.yaml`.** Fica em uma lista separada, `vocabulario`, sem gatilhos, impressa no começo de `docs/catalogo.md`. O texto é o de `docs/regras.md`, seção 1, e um teste confere que os dois são iguais. A lista traz os 11 termos da tabela de regras (os 7 de 4.3 mais valor do indicador, perfil, aderência e fonte), para que a conferência seja de tabela inteira.
3. **Marca `em_transicao`.** Os dez termos novos entram no glossário com `em_transicao: true`: enquanto os critérios 0.4.0 não são reescritos, o build não exige a chave no critério que usa o gatilho (sem isso, "erro" sozinho quebraria 11 arquivos). `docs/catalogo.md` marca esses termos com †. A marca sai na etapa do catálogo (4.2), quando cada indicador passa a listar os termos que usa. É o mesmo arranjo de 5.11, item 6.
4. **O que conta uma vez.** Para que código, documentação e vídeo contem a mesma coisa, as definições dizem quando duas ocorrências são a mesma unidade: a mesma transição (mesma origem e mesmo destino), a mesma tela de seleção, a mesma situação de troca, o mesmo ponto de entrada de linguagem e os objetos iguais (mesmo nome e mesma função) contam uma vez; resposta a erro conta uma por tipo de erro, como no critério D40 do catálogo 0.4.0.
5. **Transição.** É a passagem de uma missão ou minijogo para outra missão ou minijogo, com ou sem tela intermediária. O primeiro início depois de abrir o jogo e o reinício depois de uma falha não são transição. O jogo com uma só missão não tem transição: a segunda razão de D03 cai na regra do denominador zero.
6. **Ponto de seleção.** É a tela, o menu, o mapa ou o hub que mostra missões ou minijogos e em que o jogador inicia um deles, ainda que só haja uma opção. A tela "Continuar" e a passagem automática não são ponto de seleção. O jogo linear sem tela de seleção não tem ponto de seleção: a primeira razão de D03 cai na regra do denominador zero.
7. **Objeto interativo.** As duas definições locais do catálogo 0.4.0 (D32, mais completa, e D38) foram unificadas na redação de D32, com "examinar" entre as ações. O elemento de interface (botão, menu, barra) fica fora, para não entrar no denominador de D32.
8. **Mensagem de feedback.** Duas exibições são a mesma mensagem quando têm o mesmo texto ou a mesma fala, ou quando só muda um valor que o jogo insere em um mesmo modelo de frase (nome, pontuação, número da tentativa, item citado). A regra serve à contagem de D17; em D18, a variação por número da tentativa continua contando como individualização, porque D18 compara o conteúdo e não conta mensagens.
9. **Situação de troca e ponto de entrada de linguagem.** A fala que só emite informação, em que o jogador apenas avança, não é situação de troca. A escolha de opção avaliada como certa ou errada não é ponto de entrada de linguagem, como já dizem as definições locais de D09. Nos dois casos, o jogo sem nenhuma unidade cai na regra do denominador zero.

### 5.13 Formato do indicador no catálogo (aprovado pelo autor em 2026-12-01)

O formato foi mostrado em um indicador completo, D17, e aprovado. O catálogo novo é escrito em `catalog/indicadores/` (um arquivo por diretriz e o `schema.yaml` do formato), ao lado do catálogo 0.4.0, que continua em `catalog/D*.yaml` enquanto os scripts de avaliação o usam. Na etapa de remoção do modelo de níveis (4.8), os arquivos novos tomam o lugar dos antigos. É o mesmo arranjo de 5.11, item 6, e de 5.12, item 3.

**Campos do indicador.**

| Campo | Conteúdo | Observação |
|---|---|---|
| `nome` | nome curto, usado no relatório e no radar | campo novo |
| `enunciado` | a propriedade medida, escrita como o jogo que tem valor 100% | mantém o nome do campo 0.4.0 |
| `forma` | `unidades`, `componentes` ou `tempo` | `docs/regras.md`, 2.2 |
| `calculo` | `razao`, `media_por_unidade` (D17, D19, D40) ou `media_de_partes` (D03, D22) | |
| `unidade` | chave do glossário com `unidade: true` | na forma de componentes, entra `componentes` (lista fixa, cada um com `chave` e `texto`) e `justificativa_da_forma` |
| `item` | chave do glossário do que se conta dentro de cada unidade | só em `media_por_unidade`; quando o que se conta em cada unidade é uma lista fixa (D19, D40), entra `componentes` no lugar de `item`, e `condicao` quando a razão da unidade é multiplicada por uma condição (D40) |
| `numerador`, `denominador` | texto do que se conta | o relatório os imprime ao lado do percentual |
| `partes` | lista de razões, cada uma com `chave`, `nome`, `forma` e os campos de cálculo da sua forma | só em `media_de_partes` |
| `cobertura` | como se conta a cobertura deste indicador | sentido de `docs/regras.md`, seção 3 |
| `denominador_zero` | o motivo que o relatório escreve quando o jogo não tem nenhuma unidade | o relatório não inventa texto |
| `definicoes` | `glossario`, `locais`, `termos_comuns` | como no 0.4.0 |
| `evidencia.<fonte>` | `procedimento` (como contar, e o que a fonte mostra do total) e `sinais` | era `indicadores` |
| `recomendacao` | uma por via; apresentada quando o valor é menor que 1 | como no 0.4.0 |
| `depende_de` | aviso de consistência | não muda valor |
| `ficha` | as 12 propriedades | abaixo |

Saem `nivel`, `nivel_justificativa` e `escala`.

**Ficha.** Doze campos, na ordem e com os nomes do Quadro 1. As propriedades foram escritas para indicadores sociais; a tabela diz a pergunta que cada campo responde no vygolint, para que os 40 indicadores sejam escritos do mesmo modo.

| Campo | Redação do Quadro 1 | Pergunta respondida na ficha |
|---|---|---|
| `relevancia` | Relevância para a agenda política | A que diretriz e a que necessidade de quem usa o relatório o indicador responde? |
| `validade` | Validade de representação do conceito | Por que o indicador mede a diretriz, e o que da diretriz ele não mede? |
| `confiabilidade` | Confiabilidade da medida | O que pode fazer dois avaliadores divergirem? Depois da validação, o valor de kappa ou ICC. |
| `cobertura_populacional` | Cobertura populacional | A que jogos e a que parte do jogo o indicador se aplica, e o que fica de fora? |
| `sensibilidade` | Sensibilidade às ações previstas | Quanto o valor muda quando o jogo muda na direção que a diretriz pede? |
| `especificidade` | Especificidade ao programa | O valor muda por motivo que não é o que a diretriz pede? |
| `transparencia_metodologica` | Transparência metodológica na sua construção | Que escolhas subjetivas o cálculo embute? |
| `comunicabilidade` | Comunicabilidade ao público | Como se lê o valor em uma frase? |
| `factibilidade` | Factibilidade operacional para sua obtenção | Quanto custa obter o valor com cada fonte? |
| `periodicidade` | Periodicidade na sua atualização | Quando o indicador é recalculado? |
| `desagregabilidade` | Desagregabilidade populacional e territorial | Em que partes do jogo o valor se decompõe? |
| `comparabilidade` | Comparabilidade da série histórica | Entre que avaliações o valor é comparável? |

O campo da quarta propriedade chama-se `cobertura_populacional`, a redação do quadro, para não se confundir com a cobertura do valor medido (`docs/regras.md`, 3.4), que fica no campo `cobertura` do indicador.

Propriedades propostas como comuns, com texto idêntico nos 40 arquivos (5.9, item 6): `periodicidade` e `comparabilidade`. As outras dez variam por indicador.

**Chave `indicador:`, no singular.** A decisão 5.9, item 5, mandava trocar `criterios:` por `indicadores:`. Como há sempre um indicador por diretriz, a lista teria sempre um elemento, com o mesmo `id` da diretriz. O autor, avisado de que a sugestão contrariava aquela redação, aprovou a chave no singular, com um mapa e sem `id` próprio: o identificador do indicador é o da diretriz. Revê 5.9, item 5, e 4.2.

**Propriedades comuns.** `periodicidade` e `comparabilidade` têm texto idêntico nos 40 arquivos (aprovado pelo autor); o build confere.

**Unidade sempre no glossário.** Para que todo termo que serve de unidade tenha exemplos e contraexemplos (`docs/regras.md`, seção 5), a unidade de um indicador é sempre uma chave do glossário. Revê o último item de 4.3: a unidade de D38 deixa de ser definição local e entra no glossário.

**Ajustes feitos ao aplicar o formato.**

- `denominador_zero` é `null` quando o jogo sempre tem ao menos uma unidade (missão e desafio: o jogo sem divisão em missões conta como uma missão).
- O gatilho do glossário passa a casar só em início de palavra: "erro" casa em "erros" e não em "interrompido". Vale também para o catálogo 0.4.0, que continua válido sem alteração.
- `scripts/build_catalog.py --indicadores` valida o catálogo novo e gera `docs/indicadores.md`, a versão legível, com a ficha de cada indicador em tabela.

**O que os primeiros indicadores deixaram à vista.**

- **D01.** A unidade é o desafio (missão ou minijogo), como no critério 0.4.0, e não só a missão, como na tabela 2.3. O código continua fora das fontes de D01.
- **D03.** No jogo de uma só missão, sem minijogos e sem tela de seleção, duas das três partes têm denominador zero e valem 0: D03 não passa de 33%. A regra aplicada é a de 5.7, item 7 (denominador zero vale 0). A alternativa, tirar da média a parte sem unidade, mudaria aquela decisão; o autor confirmou em 2026-12-02 que a parte sem unidade vale 0 e fica na média. A escolha da ordem das ações dentro de uma missão, que dava "parcial" no critério D03.1, deixa de contar. A documentação só é fonte da terceira parte, como no 0.4.0.
- **D40.** O critério 0.4.0 pedia ao menos duas modalidades; pela fórmula da proposta, a resposta que informa sobre o erro vale a fração das três modalidades que usa (só texto: 33%). A resposta que só sinaliza a falha vale 0 com qualquer número de modalidades. A fala sem transcrição conta como som, mas não prova que a resposta informa.

**O que o piloto deixou à vista sobre D17.**

- O jogo cujo feedback é só sonoro ou visual não tem ponto de feedback: D17 sai 0 por denominador zero, com o motivo.
- Remover uma mensagem que não orienta sobe o valor sem que a orientação melhore. A ficha registra isso em `especificidade`, e a recomendação manda reescrever, e não remover.
- "Tente novamente" não orienta, como já é sinal de falha no critério D40 do catálogo 0.4.0.
- A fala sem texto nem transcrição, no código, conta como mensagem existente e não observada: reduz a cobertura, e não o valor. No critério D40 do 0.4.0, o som de conteúdo indeterminado contava contra o jogo.

### 5.14 O que os 40 indicadores mudam e o que falta conferir (2026-12-01)

Os 40 arquivos de `catalog/indicadores/` validam e têm versão legível em `docs/indicadores.md`. Formas: 27 razões de unidades, 7 de componentes (D06, D07, D14, D15, D16, D30, D35), 1 de tempo (D10), 3 médias por unidade (D17, D19, D40) e 2 médias de partes (D03, D22). As fontes aceitas por indicador são as mesmas do catálogo 0.4.0; um teste confere.

**Regras de leitura que se repetem nos indicadores.** São aplicação de `docs/regras.md`, seção 3, e mudam o que o vídeo fazia no 0.4.0:

- O vídeo que não mostra uma unidade a deixa não observada: reduz a cobertura, e não o valor. No 0.4.0, em vários critérios, o vídeo "só confirmava" outra fonte ou contava contra o jogo.
- O conteúdo que não se pode ler (fala sem transcrição, vídeo sem áudio, item citado só pelo nome) deixa a unidade existente e não observada.
- O meio-termo dos critérios 0.4.0 (o descritor "parcial") não conta no numerador.

**Pontos a conferir pelo autor.** Em todos, o indicador segue a decisão registrada; o que se lista é a consequência. Desde 2026-12-08 a comparação com a 0.4.0 não é mais critério de conferência (5.20, item 7).

| Indicador | Ponto |
|---|---|
| D03 | Jogo de uma só missão, sem tela de seleção: duas partes com denominador zero valem 0, e o indicador não passa de 33%. **Decidido pelo autor em 2026-12-02: vale 0**, como em 5.7, item 7; a parte sem unidade não sai da média. |
| D10 | A fração de tempo (5.3) depende do ritmo do jogador gravado: quem demora nas partes ativas sobe o valor. O limite de 120 segundos do 0.4.0 evitava isso. O código mede trechos passivos, mas não dá o tempo total: só com código, nenhum tempo conta como observado. |
| D13 | A diretriz diz "permite"; o indicador conta a missão que exige dois ou mais jogadores. Jogo com grupo opcional sai 0%. |
| D15 | No 0.4.0, duas ferramentas distintas já bastavam; com quatro componentes, chat de texto mais voz dá 50%. Cada ferramenta conta em um só componente. |
| D19 | Sai o limiar "ao menos duas funções": o desafio com duas vale 40%, e 100% pede as cinco em todo desafio. A ficha diz que 100% não é meta. |
| D22 | O denominador da primeira parte passa a ser todos os desafios, e não só os descritos no documento. |
| D25 | Sai a exigência de dois conteúdos opcionais de objetivos diferentes ao mesmo tempo; um conteúdo opcional já conta para o seu objetivo, como na fórmula da proposta. |
| D26 | Um ranking geral, que soma o resultado de todas as missões, leva o valor de 0% a 100% de uma vez. |
| D30 | Referente real nomeado, sem correspondência com a premissa, era "não atendido" e passa a 33%. Só documentar leva de 0% a 100% sem o jogo mudar. |
| D32, D39 | A fração penaliza jogos em que 100% não é desejável: o jogo de laboratório tem objetos especializados (D32); o jogo que sinaliza os detalhes por acessibilidade sai baixo (D39). As fichas dizem que valor alto não é meta isolada. |
| D33, D34 | O jogo de um só desafio com rodadas adaptativas sai 0 por denominador zero (o denominador não conta o primeiro desafio); no 0.4.0 seria atendido. "Primeiro desafio" ganhou definição local. |
| D36 | A unidade é a informação coletável: a informação que o jogo fornece sem coleta, que o critério 0.4.0 aceitava, fica fora. |
| D38 | `denominador_zero` é nulo: a instrução conta uma por missão mesmo quando o jogo não a fornece, de modo que sempre há unidade. |
| D40 | O critério 0.4.0 pedia ao menos duas modalidades; pela fórmula, a resposta que informa vale a fração das três que usa. |
| D08, D09, D17, D38, D40 | Remover uma unidade pobre (uma pergunta de enfeite, uma fala pronta, um "Parabéns!", um diálogo só em áudio, um ramo de erro) sobe o valor. As fichas registram em `especificidade`, e as recomendações mandam melhorar a unidade, e não removê-la. |

**Lacuna no glossário.** "Informação coletável" não diz se dez itens do mesmo tipo (dez fichas de animais) contam como um ou como dez. "Objeto interativo" diz (objetos iguais contam uma vez). Fica para decidir antes do piloto. Decidido em 2026-12-08 (5.20, item 1).

**Indicadores que mantêm o sentido do critério 0.4.0:** D01, D02, D04, D05, D06, D07, D14, D16, D18, D28, D29, D31, D35, D37, D38. Os que passam de "ao menos um" a fração do total: D08, D11, D13, D20, D21, D23, D24, D25, D27, D32, D33, D34, D36, D39 (4.2), além de D09, D12 e D26 (5.9, item 3).

### 5.15 Decisões tomadas ao escrever os scripts (2026-12-02)

O formato de `avaliacao.yaml` ficou para esta etapa (5.11, item 5). As escolhas abaixo foram feitas na implementação e informadas ao autor junto com os scripts; o item 4 foi decidido por ele.

1. **Módulos novos ao lado dos 0.4.0.** Mesmo arranjo de 5.11, item 6, de 5.12, item 3, e de 5.13. Os scripts de linha de comando leem o modelo no próprio arquivo: `avaliacao.yaml` com a chave `indicadores` segue o modelo novo, e com `criterios`, o 0.4.0; `vygolint_diff.py` faz o mesmo com `resultado.yaml` e recusa comparar um de cada modelo; `vygolint_scaffold.py` gera o esqueleto novo com `--indicadores`. Os módulos antigos saem em 4.8.

   | Função | Módulo novo | Módulo 0.4.0, a remover |
   |---|---|---|
   | formato e validação de `avaliacao.yaml` | `avaliacao.py` | parte de `report.py` |
   | valor, cobertura, índice, conflitos, "Para avaliar" | `calculo.py` | parte de `report.py`, `levels.py` |
   | `relatorio.md` e `resultado.yaml` | `relatorio.py` | `report.py` |
   | `relatorio.html` com radar | `relatorio_html.py`, `relatorio_aderencia_template.html` | `html.py`, `relatorio_template.html` |
   | esqueleto e inventário | `esqueleto.py` | `scaffold.py` |
   | andamento (`--status`) | `andamento.py` | `status.py` |
   | junção de partes | `juntar.py` | `merge.py` |
   | comparação | `comparar.py` | `diff.py` |

   `lint.py` é um só e lê os dois formatos.
2. **Formato da entrada, por forma do indicador.** Unidades: `total` e `unidades`, cada uma com `nome` e, por fonte, `atende` e `provas`. Componentes: `componentes`, com `presente` e `provas`. Média por unidade: `itens` e `total` dentro de cada unidade (D17), ou `componentes` e `condicao` dentro de cada unidade (D19, D40). Média de partes: `partes`. D10: `tempo`. O texto completo está em `docs/regras.md`, seção 10. A entrada repete o total e a lista de unidades em cada indicador que usa a mesma unidade, para que cada entrada se leia sozinha.
3. **Regras que o formato obrigou a fechar.**
   - **Total de qualquer fonte.** O total de unidades pode ter prova de uma fonte que o indicador não aceita como evidência (o código mostra quantos desafios existem, mesmo em D01).
   - **Item existente e não observado.** A unidade listada sem fonte existe e não foi vista: reduz a cobertura e aparece pelo nome em "Para avaliar". O total pode ser maior que a lista; a diferença aparece como "existentes e não listados".
   - **Vídeo e ausência de componente.** No indicador de componentes, a avaliação que registra `presente: false` pelo vídeo é recusada, porque o vídeo sozinho não decide ausência (`docs/regras.md`, 3.1). Dentro de uma unidade observada (D19, D40), o vídeo decide, porque ali ele mostra a unidade inteira.
   - **Unidade de D19 e de D40.** Só conta como observada com todos os componentes decididos (e a condição, em D40); a entrada decidida pela metade é recusada. O valor da unidade divide pela lista inteira (÷ 5, ÷ 3), como na fórmula do catálogo.
   - **Cobertura de D17.** Mensagens observadas ÷ mensagens existentes só tem total quando todos os pontos de feedback estão listados, cada um com o total de mensagens; fora disso, vale a regra do total desconhecido.
   - **D10.** Com vídeo, o avaliador mede o tempo gravado fora dos trechos passivos, e o script soma os comprimentos integrais para obter o total; sem vídeo, vale a duração declarada na documentação, e o tempo ativo é ela menos os trechos. As duas bases não convivem na mesma avaliação. A divergência de duração entre fontes entra em "Fontes em conflito" quando é de 1 segundo ou mais.
   - **Observação obrigatória.** O indicador sem nenhum item observado exige `observacao` (qual fonte faltou, ou o que as fontes não mostraram), como a `razao` do grau "não avaliado" do 0.4.0. O esqueleto a traz com a marca `PREENCHER`, que o lint aponta.
   - **Fora do contexto nos dois sentidos.** Com `sala_de_aula` falso, D22 tem de vir como `fora_do_contexto`; a entrada com itens é recusada.
   - **Conflito só onde há.** `justificativa_conflito` e `resultado_adotado` são recusados no item sem divergência entre vídeo e documentação, ou em que o código decide.
   - **Ordem de "O que mudar".** Valor baixo e cobertura alta; depois valor baixo e cobertura baixa; depois valor alto, com cobertura alta e então baixa; dentro de cada grupo, do menor valor para o maior.
   - **Indicador de partes.** É "sem evidência" quando nenhuma parte tem item observado; a parte com denominador zero aparece com o motivo, em "Para avaliar".
4. **Cobertura do denominador zero: conta 1 (decidido pelo autor em 2026-12-02).** `docs/regras.md` não dizia quanto vale a cobertura quando o jogo não tem nenhuma unidade (0 ÷ 0). A primeira versão dos scripts aplicava a leitura literal da seção 8, que listava o denominador zero entre os casos de cobertura abaixo de 1, e contava 0: o jogo de missão única saía com D03 em 33% e cobertura de 33%, lido como "quase não vimos", embora as fontes tivessem mostrado tudo. O autor, avisado de que a troca mudava a seção 8, decidiu que a cobertura conta 1 quando uma fonte prova que o total é zero. Consequências:
   - O valor continua 0 (5.7, item 7; em D03, a parte sem unidade continua na média).
   - D03 de missão única sai com 33% e cobertura de 100%, lido como "o jogo não faz".
   - O GDD que não lista objetivos de aprendizagem deixa de baixar a cobertura de D02, D23, D25 e D31 e a da categoria; o jogo sem erro possível sai com D40 em 0% e cobertura de 100%.
   - O indicador de denominador zero sai do bloco "Para avaliar" e entra em "O que mudar", com o motivo do catálogo e a recomendação. Revê o quarto caso da tabela de 5.8, a parte "bloco Para avaliar" de 5.7, item 7, e a tabela da seção 8 de `docs/regras.md`; 5.11, item 4, passa a contar a prova do total zero como evidência.
   - O total zero só vale com prova de uma fonte do contexto. Sem a fonte (GDD não entregue), o total é desconhecido e o indicador fica sem evidência, com cobertura 0. Por isso o motivo de denominador zero de D02, D23, D25 e D31 no catálogo perdeu o trecho "ou não foi entregue": o documento não entregue não prova que não há objetivos.
   - No indicador de partes, a parte com denominador zero tem cobertura 1 e conta como evidência: D03 com duas partes de denominador zero e a terceira não vista sai calculado, com valor 0% e cobertura de 67%.
5. **Pendências desta etapa.** O esqueleto novo cita a skill `vygolint-indicador`, que só passa a existir em 4.6. A versão gravada em `avaliador` continua 0.4.0 até a mudança de versão. O relatório HTML foi conferido no navegador em tema claro; a largura de celular não foi conferida.

### 5.16 Decisões tomadas na remoção do modelo de níveis (2026-12-02)

Execução de 4.8. O autor autorizou o passo; as escolhas abaixo foram feitas na implementação e informadas a ele.

1. **O catálogo novo ocupou o lugar do antigo.** Os 40 arquivos de `catalog/indicadores/` passaram a `catalog/D01.yaml` … `D40.yaml`, e o esquema, a `catalog/schema.yaml`; a pasta `catalog/indicadores/` deixou de existir. `docs/indicadores.md` passou a `docs/catalogo.md`. Os 43 critérios, com nível, justificativa do nível e escala de grau, ficam só no histórico do git (versão 0.4.0).
2. **Módulos removidos.** `levels.py`, `report.py`, `html.py`, `relatorio_template.html`, `scaffold.py`, `status.py`, `merge.py`, `diff.py`, `catalog.py` e `render.py`, com `tests/test_levels.py`, `test_report.py`, `test_scaffold.py`, `test_status.py`, `test_merge.py`, `test_diff.py` e `test_catalog.py`. Os nomes dos módulos novos de 5.15, item 1, foram mantidos: `indicadores.py` carrega e valida o catálogo (`load_indicadores`), e `render_indicadores.py` gera `docs/catalogo.md` e `docs/catalogo.tex`. `validate.py` ficou com a leitura de YAML, a validação de `definicoes.yaml` e o lint do glossário.
3. **Opções de transição removidas.** `build_catalog.py --indicadores` e `vygolint_scaffold.py --indicadores` deixaram de existir: o comando sem opção faz o que a opção fazia. As linhas de comando não detectam mais o modelo pelo arquivo.
4. **Arquivo da 0.4.0 é recusado com mensagem própria.** `vygolint_report.py` recusa o `avaliacao.yaml` com a chave `criterios`, e `vygolint_diff.py` recusa o `resultado.yaml` com o mapa `criterios`; os dois dizem que o arquivo é da versão 0.4.0. Consequência para o piloto (4.7): a comparação com o relatório atual da Corrida Antártica, feito na 0.4.0, não sai de `vygolint_diff.py`; os dois modelos não têm a mesma medida, e a comparação é descritiva.
5. **`docs/catalogo.tex`.** A tabela resumo para a dissertação continua sendo gerada, agora com as colunas ID, Categoria, Diretriz e Indicador (o nome do indicador), no lugar da coluna de critérios com nível. A fórmula não entra na tabela, porque usa os sinais ÷ e ×, que dependem do preâmbulo do documento LaTeX.
6. **Marca `em_transicao`.** Saiu de `catalog/definicoes.yaml` (11 termos) e do validador; o campo agora é recusado como desconhecido. O sinal † e a nota sobre termos em transição saíram de `docs/catalogo.md`.
7. **Exemplo.** `docs/exemplo/` recebeu o conteúdo de `docs/exemplo-indicadores/`, que deixou de existir. O exemplo da 0.4.0 fica no histórico do git.
8. **Testes.** Os testes do lint de provas, do build, da renderização e do lint do glossário foram reescritos sobre o modelo de indicadores, com os mesmos comportamentos. Saíram dois testes de `test_indicadores.py` que comparavam o catálogo novo com o antigo (fontes de evidência e campos da diretriz iguais), porque o antigo não existe mais; a conferência valeu durante a migração. A suíte tem 350 testes (eram 487 com os dois modelos).
9. **`NOTICE` e `README.md`.** Saíram o item "WCAG" do `NOTICE` e o item "Níveis" do `README.md`; a declaração de autoria dos dois passou a falar de indicadores; as referências a `docs/conformidade.md` passaram a `docs/regras.md`; a seção "Como funciona o nível" do `README.md` virou "Como funciona o cálculo".
10. **O que ficou para 4.6.** As quatro skills ainda descrevem o fluxo da 0.4.0 (graus, 43 critérios, `docs/conformidade.md`, que não existe mais), e por isso não servem para avaliar um jogo até serem reescritas. O mesmo vale para a abertura, a tabela de arquivos e a tabela do fluxo do `README.md`, para os manifestos, `CITATION.cff`, `GEMINI.md`, a versão (0.4.0) e o `CHANGELOG.md`. `tests/test_skills.py` e `tests/test_manifests.py` ainda conferem esse texto antigo e mudam junto.

### 5.17 Decisões tomadas ao reescrever as skills e os textos (2026-12-02)

Execução de 4.6. O autor autorizou o passo; as escolhas abaixo foram feitas na implementação e informadas a ele.

1. **Versão 0.5.0, com data de 2026-12-02.** A mudança é incompatível com a 0.4.0; como a versão ainda é anterior à 1.0, a incompatibilidade sobe o segundo número. A versão vale para o pacote, os manifestos, `CITATION.cff` e o `CHANGELOG.md`. O número e a data são do autor: se a versão só sair depois do piloto, a data muda nos dois arquivos.
2. **`vygolint-indicador`.** A pasta `skills/vygolint-criterio/` passou a `skills/vygolint-indicador/`. A skill ensina a ler a forma do indicador no catálogo, a listar as unidades a partir do inventário, a registrar `atende` ou `presente` por fonte com a prova, a separar "não vimos" (item sem fonte, reduz a cobertura) de "vimos que não atende" (`false`, reduz o valor) e a escrever o conflito entre vídeo e documentação. A justificativa do conflito diz, por regra da skill, que as duas fontes divergiram.
3. **`vygolint-avaliar`.** O passo 2 (inventário) passou a fixar as unidades e o total de cada uma antes de qualquer indicador, e pede que cada tabela diga se a lista é o jogo inteiro e que fonte mostra isso: é o que decide entre `total` com prova e `total: desconhecido`. A entrega apresenta o perfil (índice e cobertura de cada categoria, sempre juntos), proíbe somar ou tirar média dos 12 índices e proíbe apresentar cobertura baixa como defeito do jogo.
4. **Experimento com subagentes.** Os números de `docs/experimentos/2026-11-06-subagente-por-categoria.md` foram medidos na 0.4.0, com graus. A skill os cita dizendo isso e que a concordância no modelo de indicadores não foi medida. A revisão depois da junção ganhou um item: a mesma unidade tem de ter a mesma lista e o mesmo total em todas as partes.
5. **`vygolint-video`.** O registro ganhou tipos de evento para as unidades contadas (`cenario`, `selecao`, `transicao`, `erro`, `entrada`, `coleta`, além dos que existiam), o campo `comprimento` em cada evento `passivo` (o comprimento integral, em segundos, ou `nao_determinado` no trecho pulado) e dois campos no topo: `tempo_fora_dos_trechos_passivos` e `percorre_o_jogo_inteiro`. D10 lê os dois primeiros; o último decide se o vídeo mostra totais. Nenhum script lê esses campos: o registro é lido pelo agente, e o lint só usa o campo `video`.
6. **Testes das skills.** Os exemplos em YAML de `vygolint-indicador` e de `vygolint-avaliar` são validados pelo validador real de `avaliacao.yaml`; a cláusula das skills é comparada com a que o relatório imprime; um teste recusa, nas quatro skills, as palavras do modelo de graus (`nao_avaliado`, `grau:`, ids `Dnn.k`, `docs/conformidade.md`, bloqueio); o exemplo de registro de vídeo é conferido como YAML, com a conta do tempo fora dos trechos passivos.
7. **Manifestos.** A descrição em inglês passou a "Adherence evaluation of educational games with 40 socio-interactionist indicators: value, coverage and a profile of 12 category indices"; a palavra-chave `conformance` passou a `indicators`.
8. **A nota de transição saiu de `docs/regras.md`**, que agora só diz que substitui `docs/conformidade.md`. A pendência de 5.15, item 5, sobre a skill citada no esqueleto, está resolvida.
9. **O que não foi feito.** As skills não foram executadas em um jogo real: isso é o piloto (4.7). O relatório HTML continua sem conferência em largura de celular. Os documentos de `docs/experimentos/` e os planos e specs anteriores descrevem a 0.4.0 e ficam como estão.

### 5.18 Piloto na Corrida Antártica (2026-12-02)

Execução de 4.7. O relato completo, com o perfil, a comparação com a avaliação de graus e níveis, a análise de sensibilidade e as lacunas encontradas, está em `docs/experimentos/2026-12-02-piloto-indicadores.md`. Decisões tomadas na execução e informadas ao autor:

1. **Só vídeo.** 4.7 pede vídeo, GDD e código; só o vídeo estava na máquina. O piloto foi feito com ele, e a divergência está dita no relato. Ficam sem teste em jogo real o conflito entre fontes, o total vindo do código e a cobertura com mais de uma fonte.
2. **Pasta própria.** A avaliação está em `vygolint-out-indicadores/`, na pasta do jogo; a de novembro, em `vygolint-out/`, não foi tocada.
3. **Registro de vídeo.** Refeito no formato de 5.17, item 5, a partir do registro de novembro e conferido nas folhas de contato; os quadros não foram extraídos de novo.
4. **Total mostrado pelo vídeo.** A gravação que vai da abertura à tela final mostra o total do que está no caminho do jogo (missão, desafio, cenário, transição, ponto de seleção, tempo), e não o do que depende de ações do jogador (resposta a erro, ponto de feedback, objeto interativo, entre outros), que fica desconhecido. A regra foi adotada no inventário do piloto e não está em `docs/regras.md`.
5. **Passo 3 em partes.** Quatro subagentes, sem acesso à conversa nem à avaliação antiga, preencheram os 40 indicadores a partir do registro e do inventário. Cada um devolveu as leituras alternativas e as lacunas da skill, que estão no relato (5.1 e 5.6).
6. **Script novo.** `scripts/vygolint_sensibilidade.py` (módulo `sensibilidade.py`, com testes) recalcula o perfil com as três regras alternativas de 4.7. Não muda o relatório.
7. **Correção.** `vygolint_juntar.py` contava como entrada pendente a linha de comentário do esqueleto que cita o marcador; corrigido.
8. **Comparação com a avaliação antiga.** Descritiva, por diretriz, como previsto em 5.16, item 4.

O relato termina com seis pontos a decidir (seção 6 dele); nenhum foi decidido aqui.

### 5.19 Decisões do autor depois do piloto (2026-12-02)

O autor recebeu, em quatro blocos, as lacunas e os pontos em aberto do relato do piloto, com uma recomendação em cada um e o aviso do que tocava em decisão anterior, e aceitou todas as recomendações. O efeito no piloto está na seção 7 do relato.

1. **Correções sem escolha de método.** A skill `vygolint-indicador` diz o que vale quando o total é conhecido e nada foi observado (unidade listada com `fontes: {}` e total provado). O esqueleto explica a unidade não observada de D19 e D40, não mostra total de objetivo de aprendizagem vindo de vídeo e avisa, no inventário, os indicadores cujo denominador restringe a unidade (D33, D34). A skill documenta `prova` e `provas` em D10. Os sinais de vídeo de D17 (legenda que o próprio jogo corta), D32 (sem documento, objetos existentes e não observados) e D34 (total pela gravação inteira) foram ajustados.
2. **`observacao` por item.** Unidade, componente, condição e trecho aceitam uma `observacao` própria, opcional. Revê 5.15, item 2, que só previa a da entrada e a de cada fonte.
3. **Contagem.**
   - Ponto de feedback: cada tipo de interação com mensagem, dentro da missão ou do minijogo; a missão com um só tipo conta como um ponto. Refina a definição aprovada em 5.12.
   - Mensagem de feedback: as legendas ou falas de uma mesma cena, sem ação do jogador entre elas, contam como uma mensagem. Refina a definição aprovada em 5.12.
   - Objeto interativo: o contato do personagem do jogador com o objeto conta como ação quando o jogo responde a ele.
   - Total mostrado pela gravação inteira: vale para o que está no caminho do jogo (missões, minijogos, desafios, cenários jogáveis, transições, pontos de seleção, tempo) e não para o que depende de ações do jogador. Estende `docs/regras.md`, 3.1.
   - D10: as telas de abertura antes do menu, o menu inicial e a tela final ficam fora das partes avaliadas.
   - D03, ritmo: pressão de tempo anunciada sem contador visível deixa o desafio não observado no vídeo.
   - D05 e D29: percurso automático sem tentativa de sair do caminho é não observado; o vídeo não decide a restrição.
   - D19: sem lista de objetivos de aprendizagem, formação de conceitos não se decide, e o desafio fica não observado. Mantém a regra de 5.15, item 3 (a unidade só conta com tudo decidido).
   - D30: basta a fonte nomear ou descrever o referente; nome de pessoa, instituição ou apoiador nos créditos não é fonte do referente; o mesmo trecho pode provar referente e correspondência.
   - D28: a ameaça ou o evento anunciado no texto de instrução conta como evento sem desfecho.
4. **Leitura e apresentação.**
   - Cobertura com total desconhecido: o número continua 0 (`docs/regras.md`, 3.2; decisão 5.1). O perfil ganha a coluna "Itens vistos, total desconhecido", com os ids, e o radar marca a categoria; `resultado.yaml` guarda a contagem por categoria.
   - Corte de 50%: mantido, com 50% contando como alto.
   - Denominador zero: o relatório escreve, antes da recomendação do catálogo, que o jogo não tem nenhuma unidade do que o indicador conta e que a recomendação só se aplica quando houver ao menos uma.
   - D33 com cobertura de 100% por total zero vindo de fonte que o indicador não aceita: mantido.
5. **Segunda execução.** Os 40 indicadores foram refeitos do esqueleto vazio por quatro subagentes novos, com a skill e o catálogo revistos e o mesmo inventário: nenhum indicador mudou de valor, de cobertura nem de estado (relato, seção 8). O resultado mede reprodução com o mesmo inventário e o mesmo modelo, e não concordância entre avaliadores. A execução relatou nove lacunas novas (relato, 8.3). Sete foram corrigidas na skill, no esqueleto, no inventário e nos sinais de D04 e D11, sem mudar cálculo (relato, 8.4); o inventário passou a ter uma coluna de nome curto por unidade.
6. **D39 e D30, decididos pelo autor.** Em D39 vale a definição local: só sinaliza o marcador, o destaque ou o texto ou fala que cita o elemento e diz onde ele está ou qual valor ler; nomear ou ilustrar o elemento não sinaliza, e o sinal de vídeo passou a dizer o mesmo que o de código. Em D30, o que o jogo exibe no início da primeira missão conta como documento equivalente para o indicador. O piloto não muda (relato, 8.5).
7. **Continuam abertos.** Repetir o piloto com GDD e código; medir a concordância entre avaliadores.

### 5.20 Decisões do autor depois da versão 0.5.0 (2026-12-08)

O autor recebeu a lista do que ficou pendente depois da 0.5.0 e decidiu quatro pontos, aceitando a recomendação em cada um.

1. **Informação coletável: o que conta uma vez.** Cada informação distinta conta uma vez. Informações de conteúdo diferente contam em separado, ainda que sejam do mesmo tipo (dez fichas de animais diferentes são dez), e as cópias de uma mesma informação contam como uma (dez peixes iguais são um). É a mesma regra de "objeto interativo", em que objetos iguais contam uma vez. Fecha a lacuna de 5.14 e o segundo ponto de divergência da ficha de D11; vale para D11 e D36. A contagem por tipo foi descartada porque esconde a informação coletada e nunca usada, que é o que D11 mostra. Não muda o piloto, em que o total de informações coletáveis é desconhecido.
2. **Total de objetivos de aprendizagem só da documentação.** Só a lista do GDD ou documento equivalente define os objetivos de aprendizagem. O script passa a recusar, em D02, D23, D25 e D31, o total (zero ou não) cuja fonte não é a documentação; sem essa lista entre as fontes, o total é desconhecido, e o indicador fica sem evidência, e não com denominador zero. Antes, o validador aceitava o total zero provado por vídeo, o que dava cobertura de 100% sem que nenhuma fonte tivesse mostrado a lista. Não revê 5.19, item 4 (D33): lá o total é de desafios, que o vídeo mostra. Não muda o piloto nem o exemplo, que já seguiam a regra.
3. **Inventários do piloto.** Os `inventario.md` das duas execuções ficam no formato de três colunas em que foram escritos, como registro do que foi rodado. O formato de quatro colunas vale para as próximas avaliações; o autor prevê outros jogos para testar.
4. **Script de concordância.** Fica para quando houver um segundo avaliador. As duas execuções do piloto são idênticas e não testariam o script, e a regra de pareamento das unidades depende de uma decisão de protocolo ainda não tomada: os avaliadores partem do mesmo inventário ou cada um faz o seu.
5. **Relatório HTML.** É feito para ser lido no desktop; o layout em tela de celular não é requisito.
6. **D40, jogo sem erro possível.** Mantido: o jogo que não avalia nenhuma ação do jogador como incorreta sai com denominador zero, valor 0 e cobertura de 100% em D40, e a categoria Aprendizado, que só tem esse indicador, sai com 0%. Razão do autor: mesmo no jogo de exploração livre, o jogo deve informar ao jogador que o que ele faz, ou fez, não leva a nada, isto é, que ele está errando; o jogo que nunca informa isso não viabiliza o aprendizado pelo erro. Fecha o ponto que estava reservado para a orientadora.
7. **A versão 0.4.0 deixa de ser termo de comparação.** Os critérios da 0.4.0 foram descontinuados, e os indicadores são validados contra a 0.5.0: contra o texto da diretriz, a definição do indicador e `docs/regras.md`. A tabela de 5.14 fica como registro de 2026-12-01; a diferença de resultado em relação a um critério da 0.4.0 não é, por si, ponto a conferir. As fichas de D08, D09, D10, D27 e D32 deixaram de citar o catálogo 0.4.0. Dos pontos de 5.14, continuam por conferir os que são consequência do indicador como está escrito: D10 (o valor depende do ritmo do jogador gravado), D13 (a diretriz diz "permite", e o indicador conta a missão que exige dois ou mais jogadores), D19 (100% pede as cinco funções em todo desafio), D26 (um ranking geral leva o valor de 0% a 100%), D32 (jogo em que 100% não é desejável), D38 (sempre há unidade) e o efeito de remover uma unidade pobre (D08, D09, D17, D38, D40).
8. **Fichas para validação.** As 40 fichas foram reunidas em uma página gerada do catálogo, com leitura por propriedade e por indicador, para o autor validar com a orientadora, a começar pela validade.
9. **Pontos de 5.14 decididos pelo autor.** Os sete pontos que restavam do item 7 foram apresentados com uma sugestão em cada um.
   - **D13, "permite".** O indicador passa a contar a missão em que dois ou mais jogadores podem atuar, mesmo quando ela também pode ser concluída por um só. A missão que só se conclui com a ação de cada jogador continua medida em D27. Com o vídeo, a gravação com um só jogador só decide que a missão não admite outro quando percorre o jogo do início ao fim e nenhuma tela oferece a entrada de outro jogador. **Diverge da proposta da orientadora**, cuja fórmula era "missões que exigem ação de 2 ou mais jogadores ÷ missões" (seção 2.3); o autor foi avisado e decidiu pelo texto da diretriz.
   - **D19, no jogo inteiro.** O indicador deixa de ser a média, por desafio, das funções exigidas ÷ 5 e passa a ser funções exigidas por ao menos um desafio ÷ funções decididas, na forma de componentes: a diretriz fala dos desafios no plural, e o jogo em que cada desafio exercita uma função diferente proporciona as cinco. A função está ausente quando a fonte descreve ou mostra todos os desafios e nenhum a exige. Para isso o catálogo ganhou o campo `video_decide_ausencia`, que só D19 usa: o vídeo que mostra todos os desafios, cada um do início à conclusão, decide a ausência. Sem lista de objetivos de aprendizagem, só o componente formação de conceitos fica por decidir, e os outros quatro são decididos; isso revê 5.19, item 3 (D19), em que o desafio inteiro ficava não observado. O sugerido era manter a média por desafio e levar a pergunta à orientadora; o autor escolheu a medida no jogo inteiro. **Diverge da proposta da orientadora** ("média, por desafio, das funções psicológicas superiores exigidas ÷ 5") e, para D19, do sentido de 4.2 (de "existe um" para fração do total). O formato da entrada de D19 em `avaliacao.yaml` muda de `total` e `unidades` para `componentes`.
   - **D10, D26, D32 e D38.** Mantidos. D10: a fração de tempo é a decisão 5.3, com a dependência do ritmo registrada na ficha. D26: a diretriz é do jogo inteiro, e o ranking geral a atende. D32: o valor descreve o jogo, e não há isenção por tipo de jogo (5.19 e decisão de 2026-12-02). D38: a instrução que falta continua contando, o que impede a saída por remoção.
   - **Remoção de unidade pobre (D08, D09, D17, D38, D40).** O cálculo não muda. `vygolint_diff.py` ganha a seção "Valor subiu com menos unidades", que aponta o indicador, ou a parte, cujo valor subiu enquanto o total de unidades existentes caiu (ou, com total desconhecido, as unidades observadas). A comparação continua sem dizer por que o número mudou.
   - **Efeito no piloto.** As duas execuções do piloto foram feitas com D13 e D19 na forma anterior. A entrada de D19 nesses `avaliacao.yaml` não é mais aceita, e D13 e D19 precisam ser refeitos para o piloto valer no catálogo atual.
10. **Terceira execução do piloto e "função exigida" em D19.** Em 2026-12-08, D13 e D19 foram refeitos na Corrida Antártica, em `vygolint-out-indicadores-3/` (`docs/experimentos/2026-12-02-piloto-indicadores.md`, seção 9): D13 segue em 0% com cobertura de 100%; D19 passou de sem evidência a 75% (3 de 4), com cobertura de 80%; o índice de Mediação foi de 17% a 27%. O piloto mostrou que a definição local de função exigida (o desafio não pode ser concluído sem a operação) e o procedimento de vídeo (o elemento que atende ao teste aparece no desafio) davam leituras diferentes para memória e linguagem. O autor decidiu pela leitura do elemento presente: a função é exigida por um desafio quando ele contém um elemento que atende ao teste do componente, sem prova de que o desafio não possa ser concluído sem a operação. Isso revê a definição aprovada no item 9; a sugestão foi apresentada com esse aviso. A definição local, a recomendação de design e a ficha de D19 foram reescritas; o cálculo e o resultado da terceira execução não mudam.
11. **Versão 0.6.0.** As mudanças dos itens 1 a 10 saem como 0.6.0, por decisão do autor em 2026-12-08. O número sobe no segundo dígito porque duas delas tornam inválidas avaliações escritas na 0.5.0: a entrada de D19 em `avaliacao.yaml` (item 9) e o total de objetivos de aprendizagem só por documentação (item 2). Os indicadores continuam validados contra o catálogo vigente, e não contra o da 0.4.0 (item 7). As fontes da seção 8 foram revistas na mesma data: Lazarsfeld (1958) foi lido e passou a 8.3; as duas normas ISO saíram da base (8.4).

## 6. Ordem sugerida

1. Regras e vocabulário (4.1, seção 7). Feito: `docs/regras.md`.
2. Definições das unidades (4.3). Feito: `catalog/definicoes.yaml`.
3. Catálogo (4.2), com a ficha de cada indicador. Feito: Quadro 1 de Jannuzzi (2005) conferido, formato aprovado (5.13) e os 40 indicadores escritos em `catalog/indicadores/` (5.14, com os pontos a conferir).
4. Arquivos e scripts (4.4, 4.5). Feito: formato de `avaliacao.yaml`, cálculo, relatório em Markdown e HTML com radar, `resultado.yaml`, esqueleto, andamento, junção de partes, comparação e exemplo (5.15).
5. Remoção do que resta do modelo de níveis (4.8). Feito: catálogo, scripts, testes, exemplo, `docs/conformidade.md`, `NOTICE` e os trechos do `README.md` listados em 4.8 (5.16); skills, manifestos e metadados ficam para o passo 6.
6. Skills e textos (4.6). Feito: as quatro skills, `README.md`, manifestos, `CITATION.cff`, `CHANGELOG.md` e versão 0.5.0 (5.17).
7. Piloto com análise de sensibilidade (4.7). Feito só com vídeo: `docs/experimentos/2026-12-02-piloto-indicadores.md` (5.18). Falta repeti-lo com GDD e código.

## 7. Vocabulário

Adotado na decisão 5.9, item 2, a partir de Jannuzzi (2005) e do manual OCDE/JRC (2008), descritos na seção 8.

| Termo | Definição no vygolint |
|---|---|
| Diretriz | Enunciado normativo de Carvalho (2020) sobre o que o jogo deve fazer. São 40. A diretriz não é mensurável; ela é operacionalizada por um indicador. |
| Indicador | Medida que operacionaliza uma diretriz. Tem uma propriedade observada, um numerador, um denominador e um valor. Um por diretriz, 40 no total. |
| Valor do indicador | Numerador ÷ denominador, de 0 a 1, sempre calculado. Apresentado em percentual. |
| Unidade | Elemento contado do jogo que serve de denominador: missão, cenário jogável, desafio, ponto de feedback, objetivo de aprendizagem e os demais de `catalog/definicoes.yaml`. |
| Componente | Item de uma lista fixa, definida no catálogo, que serve de denominador quando a diretriz trata de um recurso do jogo como um todo. |
| Índice | Síntese de vários indicadores em um número. No vygolint, o índice da categoria: média aritmética dos indicadores da categoria. São 12. Não há índice geral do jogo. |
| Cobertura | Quanto do denominador as fontes mostraram: unidades observadas ÷ unidades existentes, ou componentes decididos ÷ componentes. Acompanha todo indicador; a cobertura da categoria é a média das coberturas dos seus indicadores. |
| Perfil | O resultado do jogo: os 12 índices de categoria, cada um com a sua cobertura. |
| Sinal | O que o avaliador procura em uma fonte para decidir se uma unidade atende ou se um componente está presente (`evidencia.<fonte>.sinais`). Era "indicador" no catálogo 0.4.0. |
| Fonte | De onde vem a evidência: código, documentação (GDD ou documento equivalente) ou vídeo. |
| Aderência | O que a avaliação mede: quanto o jogo segue as diretrizes, expresso pelos indicadores e pelos índices. Substitui "conformidade". |

Termos que saem: grau, nível, critério (vira indicador) e conformidade (vira aderência).

## 8. Base metodológica

### 8.1 Jannuzzi: conceito e propriedades do indicador

JANNUZZI, Paulo de Martino. Indicadores para diagnóstico, monitoramento e avaliação de programas sociais no Brasil. *Revista do Serviço Público*, Brasília, v. 56, n. 2, p. 137-160, abr./jun. 2005. O mesmo autor desenvolve o tema no livro *Indicadores Sociais no Brasil: conceitos, fontes de dados e aplicações*, que não foi consultado para este levantamento.

O que o artigo fornece:

- **Conceito.** Indicador é medida usada para operacionalizar um conceito abstrato; ele traduz em termos operacionais as dimensões de interesse definidas por escolhas teóricas anteriores. É a base de "a diretriz não é mensurável, o indicador é".
- **Indicador analítico e indicador sintético.** O analítico mede uma dimensão (taxa de evasão escolar); o sintético, ou índice, resume várias dimensões em uma medida (IDH). É a base do vocabulário da seção 7.
- **Ressalvas ao indicador sintético.** O artigo discute os limites de resumir o "social" em um número. Sustenta a decisão de não ter índice geral do jogo.
- **Propriedades desejáveis.** O Quadro 1 do artigo (p. 140) lista 12, com esta redação: relevância para a agenda política; validade de representação do conceito; confiabilidade da medida; cobertura populacional; sensibilidade às ações previstas; especificidade ao programa; transparência metodológica na sua construção; comunicabilidade ao público; factibilidade operacional para sua obtenção; periodicidade na sua atualização; desagregabilidade populacional e territorial; comparabilidade da série histórica. Formam a ficha de cada um dos 40 indicadores, no catálogo e na dissertação (5.9, item 6). Confiabilidade é o que a validação por kappa ou ICC mede. Lista conferida no Quadro 1 em 2026-12-01 (5.13); a versão anterior deste item dizia "relevância social", que não é a redação do quadro.

Ressalva: a "cobertura" de Jannuzzi é territorial ou populacional (quanto da população o indicador representa); a do vygolint é análoga (quanto do jogo as fontes mostraram), e não a mesma. O texto final deve dizer isso. Registrado em `docs/regras.md`, seção 3.4, em 2026-12-01; a linha de cobertura do vocabulário de regras passou a trazer a fórmula.

### 8.2 Manual OCDE/JRC: construção de índice

NARDO, Michela; SAISANA, Michaela; SALTELLI, Andrea; TARANTOLA, Stefano; HOFFMAN, Anders; GIOVANNINI, Enrico. *Handbook on Constructing Composite Indicators: Methodology and User Guide*. Paris: OECD Publishing, 2008. ISBN 978-92-64-04345-9.

O manual define o indicador composto como o que se forma quando indicadores individuais são reunidos em um índice, e propõe dez passos (Tabela 1). Situação de cada passo no vygolint:

| Passo do manual | No vygolint | Situação |
|---|---|---|
| 1. Marco teórico | Vigotski; 40 diretrizes e 12 categorias de Carvalho (2020) | feito |
| 2. Seleção de dados | um indicador por diretriz; fontes código, GDD e vídeo | em curso (4.2, 4.3) |
| 3. Imputação de dado faltante | indicador sem evidência vale 0 (5.2); total desconhecido dá cobertura 0 (5.7, item 1) | decidido; declarar |
| 4. Análise multivariada | correlação entre indicadores (por exemplo, os que dependem de multijogador) | só com vários jogos avaliados |
| 5. Normalização | todo indicador nasce de 0 a 1, por ser razão (5.9, item 3) | resolvido por construção |
| 6. Pesos e agregação | pesos iguais; média aritmética; Delphi previsto (5.7, item 7) | decidido; declarar |
| 7. Incerteza e sensibilidade | recalcular o piloto com regras alternativas (4.7) | feito no piloto só com vídeo (5.18); a repetir com mais fontes |
| 8. Volta aos dados | relatório por indicador, com unidades e provas | previsto (4.5) |
| 9. Ligação com outros indicadores | comparação com avaliação humana, kappa ou ICC (2.5, item 3) | depois do piloto |
| 10. Visualização | radar dos 12 índices com a cobertura | previsto (4.5) |

Escolhas que o manual pede para declarar e justificar, e que as regras (4.1) e o relatório devem trazer:

- **Imputação por zero (passo 3).** O manual trata a imputação como recurso arriscado, que precisa ficar visível. No vygolint ela fica visível de três modos: a cobertura ao lado de todo número, o rótulo "sem evidência" e o bloco "Para avaliar" (5.8).
- **Média aritmética (passo 6).** É compensatória: um indicador alto compensa um baixo na mesma categoria. A média geométrica reduz essa compensação e pune o desequilíbrio. A escolha pela aritmética deve ser dita e testada na análise de sensibilidade.
- **Pesos iguais (passo 6).** O manual observa que peso igual não é ausência de peso e que, com indicadores agrupados em dimensões, peso igual em um nível gera peso desigual no outro. É o efeito descrito em 5.6. O Delphi previsto corresponde aos métodos de peso por opinião de especialistas que o manual descreve.

### 8.3 Lazarsfeld: do conceito ao índice

LAZARSFELD, Paul F. Evidence and Inference in Social Research. *Daedalus*, Cambridge, v. 87, n. 4, p. 99-130, 1958. Disponível em acesso aberto em https://www.jstor.org/stable/20026465. Lido por inteiro em 2026-12-08; até então constava aqui como fonte a conferir.

O que o artigo fornece:

- **Do conceito ao índice (seção I, p. 100-105).** A passagem do conceito ao índice empírico tem quatro passos: a imagem inicial do conceito, a especificação do conceito em dimensões, a escolha de indicadores observáveis para cada dimensão e a combinação dos indicadores em índices. Sustenta a cadeia diretriz, indicador, índice e perfil, ao lado de Jannuzzi (8.1) e do manual (8.2).
- **Relação de probabilidade (p. 102-104).** Cada indicador tem só uma relação de probabilidade com o conceito, e nenhum o representa por inteiro. Sustenta a cláusula: o resultado mede a aderência aos indicadores, e não classifica o jogo.
- **Intercambialidade dos índices (seção II, p. 105-109).** Dois índices razoáveis do mesmo conceito não classificam os casos do mesmo modo, mas levam a relações parecidas com uma variável externa. O preço é que a classificação nunca é pura, e o pesquisador não deve iludir o leitor sobre a incerteza que resta. Sustenta a análise de sensibilidade (passo 7 do manual) e a leitura do valor sempre com a cobertura e as provas.
- **Propriedades de coletivos (seção III, p. 109-117).** O artigo distingue a propriedade analítica, obtida por operação sobre uma propriedade de cada membro (uma média, uma proporção), da propriedade global, que não depende de informação sobre os membros. Leitura do vygolint, e não do artigo: o indicador de unidades (missões que atendem ÷ missões) é do primeiro tipo, com o jogo como coletivo e as unidades como membros; o indicador de componentes (o jogo tem canal de comunicação) é do segundo.

Ressalvas:

- O artigo trata de pesquisa por levantamento, com pessoas e atitudes, e não de avaliação de artefato. Serve como fundamento da cadeia do conceito ao índice, e não como método do vygolint.
- O artigo defende muitos indicadores para cada dimensão, justamente porque cada um é falho. O vygolint tem um indicador por diretriz. O texto final deve dizer isso; o que o vygolint tem a oferecer em troca é a ficha de cada indicador (8.1), com a validade e a especificidade declaradas.
- O artigo admite um índice geral único quando a decisão o exige. Ele não sustenta a recusa de nota única, que vem das ressalvas de Jannuzzi e do manual.
- As seções IV (análise de relações estatísticas) e V (modelos matemáticos) não tocam no vygolint.

### 8.4 Fora da base

O relatório do W3C sobre métricas de acessibilidade (Vigo, Brajnik e O Connor, 2012), levantado como precedente por tratar da passagem de níveis para métrica contínua, não é usado (decisão 5.9, item 4): o vygolint deixa de se apoiar nas WCAG.

As normas ISO/IEC 25023:2016 (SQuaRE, medição da qualidade de produto de software) e ISO/IEC/IEEE 15939:2017 (processo de medição) constavam como fontes a conferir e saíram da lista por decisão do autor em 2026-12-08. O texto completo é pago e não foi lido; a prévia gratuita da plataforma da ISO só abre com o aceite de termos de uso que vedam o processamento do conteúdo por sistema de IA, e por isso também não foi lida. O que se sabia delas vinha de citação de terceiros. Não devem ser citadas como fundamento do vygolint.
