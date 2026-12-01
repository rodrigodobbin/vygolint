# vygolint — Adequação à proposta "Diretrizes como indicadores"

Data: 2026-11-30
Status: em implementação (regras escritas em `docs/regras.md`; definições das unidades e vocabulário em `catalog/definicoes.yaml`; critérios do catálogo, scripts e skills ainda no modelo 0.4.0; decisões registradas na seção 5)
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
- Renomear `evidencia.<fonte>.indicadores` para `evidencia.<fonte>.sinais` nos 112 blocos (5.9, item 1) e, depois, a chave `criterios:` para `indicadores:`, com identificador `D17` em vez de `D17.1` (5.9, item 5).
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
- Termos novos (10): erro, resposta a erro, ponto de feedback, mensagem de feedback (D17), transição, ponto de seleção, situação de troca, ponto de entrada de linguagem (D09), informação coletável, objeto interativo. "Atividade", que estava nesta lista, não foi criado: D03 usa "desafio" (5.12, item 1).
- `unidade: true` marca o termo que serve de denominador de algum indicador (14 termos); o build exige `exemplos` e `contraexemplos` nesses termos. "Erro" não é mais denominador (5.9, item 7), mas traz exemplos e contraexemplos, porque define "resposta a erro".
- Vocabulário do método na lista `vocabulario` do mesmo arquivo, sem gatilhos, com o texto de `docs/regras.md`, seção 1 (5.12, item 2).
- Ficam como definição local, para a etapa do catálogo: a unidade de D38 (instrução de missão, diálogo com NPC e descrição de objeto interativo) e a informação coletada ou organizada de D36.

### 4.4 Arquivos da avaliação

- `avaliacao.yaml`: a chave `criterios:` passa a `indicadores:` (5.9, item 5); por indicador, a lista de unidades ou de componentes (identificador e, por fonte usada, atende ou não e a prova). O agente continua sem calcular; o script calcula indicador, índice e cobertura e detecta as divergências entre fontes (decisão 5.5).
- Saem os valores `atendido`, `parcial`, `nao_atendido` e `nao_avaliado`; fica `fora_do_contexto` (D22). Nenhum valor é atribuído: todo número sai de contagem (5.9, item 3).
- `justificativa_conflito` passa a ser por unidade e obrigatória quando vídeo e GDD divergem e não há código que decida; vem junto com o resultado adotado para a unidade, que por padrão é o pior e pode ser o outro quando a justificativa o sustenta (5.7, item 4).
- Entra, por indicador, o total de unidades com a prova da fonte que o mostra, ou a marca de total desconhecido (5.7, item 1).
- `inventario.md`: hoje lista missões, minijogos, cenários jogáveis e objetivos de aprendizagem; passa a listar toda unidade usada como denominador.
- `resultado.yaml`: numerador, denominador, valor (de 0 a 1) e cobertura por indicador; índice e cobertura por categoria; lista de conflitos entre fontes, com a marca das unidades decididas por justificativa. O percentual é só apresentação e não é gravado.

### 4.5 Scripts (`scripts/vygolint_catalog/`)

- `levels.py`: remover.
- `validate.py`, `lint.py`, `build.py`, `render.py`: schema novo; validar que todo indicador tem a ficha completa, conferir que as propriedades comuns têm texto idêntico nos 40 arquivos e imprimir a ficha (5.9, item 6); regenerar `docs/catalogo.md` e `docs/catalogo.tex`.
- `report.py`: cálculo do indicador, do índice da categoria e das coberturas; indicador 0 com cobertura 0; denominador zero; total desconhecido; cobertura de indicador de componentes; média das duas razões de D22; resolução de conflito por unidade (código primeiro; entre vídeo e GDD, o resultado adotado pelo avaliador com `justificativa_conflito` obrigatória, e o pior resultado como padrão) e seção "Fontes em conflito", que traz o resultado adotado e a justificativa; aviso de consistência de `depende_de`; saída em percentual com numerador e denominador.
- `html.py` e `relatorio_template.html`: radar dos 12 índices de categoria com a cobertura; saem nível, bloqueios e parciais; entram "o que mudar" (valor baixo, cobertura alta), "Fontes em conflito" (fontes envolvidas e o que divergiu), o rótulo "sem evidência" e o bloco "Para avaliar" por indicador com cobertura abaixo de 1, no lugar da tabela "fontes a entregar" (decisão 5.8). O `relatorio.md` traz o mesmo conteúdo.
- `scaffold.py`, `status.py`, `merge.py`: 40 entradas e inventário ampliado.
- `diff.py`: comparar por diferença de indicador, de índice e de cobertura, e não por grau.
- Depois do piloto: concordância entre avaliadores (kappa ou ICC) a partir de dois ou mais `resultado.yaml` (5.7, item 7).
- Atualizar todos os testes em `tests/` e o exemplo em `docs/exemplo/`.

### 4.6 Skills e textos

- `using-vygolint`, `vygolint-avaliar`, `vygolint-criterio`: trocar "graduar" por "contar unidades e registrar a prova de cada uma"; adotar o vocabulário da seção 7.
- `vygolint-criterio` passa a `vygolint-indicador` (5.9, item 5); atualizar as referências nas outras skills, nos manifestos e nos testes.
- Cláusula nova em todos os lugares onde o texto fixo aparece (4.8).
- `vygolint-video`: `registro_video.yaml` passa a registrar as unidades contáveis e o tempo ativo (D10).
- `README.md`, manifestos de plugin, `CITATION.cff`, `GEMINI.md`: tirar "43 critérios" e "níveis A, AA, AAA".
- `CHANGELOG.md` e versão: mudança incompatível com 0.4.0.

### 4.7 Piloto

- Recalcular os 40 indicadores da Corrida Antártica com vídeo, GDD e código e comparar com o relatório atual, só com vídeo.
- Análise de sensibilidade (seção 8.2, passo 7): recalcular o perfil com regras alternativas (indicador sem evidência fora da média em vez de 0; média geométrica em vez de aritmética; peso igual por indicador em vez de por categoria) e registrar quanto o perfil muda.

### 4.8 Remoção do modelo de níveis (decisão 5.9, item 4)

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
   - Os nomes e a redação das 12 propriedades são conferidos no Quadro 1 do artigo antes de os campos serem criados.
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

## 6. Ordem sugerida

1. Regras e vocabulário (4.1, seção 7). Feito: `docs/regras.md`.
2. Definições das unidades (4.3). Feito: `catalog/definicoes.yaml`.
3. Catálogo (4.2), com a ficha de cada indicador; antes, conferir no Quadro 1 de Jannuzzi (2005) os nomes das 12 propriedades.
4. Arquivos e scripts (4.4, 4.5).
5. Remoção do que resta do modelo de níveis (4.8).
6. Skills e textos (4.6).
7. Piloto com análise de sensibilidade (4.7).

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
- **Propriedades desejáveis.** O artigo lista 12, entre elas relevância social, validade, confiabilidade, cobertura, sensibilidade, especificidade, transparência metodológica, comunicabilidade, factibilidade, periodicidade, desagregabilidade e comparabilidade. Formam a ficha de cada um dos 40 indicadores, no catálogo e na dissertação (5.9, item 6). Confiabilidade é o que a validação por kappa ou ICC mede. A lista exata e a redação de cada propriedade devem ser conferidas no Quadro 1 do artigo antes de citar.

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
| 7. Incerteza e sensibilidade | recalcular o piloto com regras alternativas (4.7) | a fazer |
| 8. Volta aos dados | relatório por indicador, com unidades e provas | previsto (4.5) |
| 9. Ligação com outros indicadores | comparação com avaliação humana, kappa ou ICC (2.5, item 3) | depois do piloto |
| 10. Visualização | radar dos 12 índices com a cobertura | previsto (4.5) |

Escolhas que o manual pede para declarar e justificar, e que as regras (4.1) e o relatório devem trazer:

- **Imputação por zero (passo 3).** O manual trata a imputação como recurso arriscado, que precisa ficar visível. No vygolint ela fica visível de três modos: a cobertura ao lado de todo número, o rótulo "sem evidência" e o bloco "Para avaliar" (5.8).
- **Média aritmética (passo 6).** É compensatória: um indicador alto compensa um baixo na mesma categoria. A média geométrica reduz essa compensação e pune o desequilíbrio. A escolha pela aritmética deve ser dita e testada na análise de sensibilidade.
- **Pesos iguais (passo 6).** O manual observa que peso igual não é ausência de peso e que, com indicadores agrupados em dimensões, peso igual em um nível gera peso desigual no outro. É o efeito descrito em 5.6. O Delphi previsto corresponde aos métodos de peso por opinião de especialistas que o manual descreve.

### 8.3 Fontes a conferir antes de citar

Encaixam no modelo, mas o texto original não foi lido neste levantamento (norma paga ou fonte primária não encontrada):

- ISO/IEC 25023:2016 (SQuaRE, medição da qualidade de produto de software): define medidas de qualidade por função de medição sobre elementos de medida.
- ISO/IEC/IEEE 15939:2017 (processo de medição): modelo de informação de medição, com medida básica, medida derivada e indicador.
- LAZARSFELD, Paul F. (1958): passagem do conceito às dimensões, aos indicadores e ao índice.

### 8.4 Fora da base

O relatório do W3C sobre métricas de acessibilidade (Vigo, Brajnik e O Connor, 2012), levantado como precedente por tratar da passagem de níveis para métrica contínua, não é usado (decisão 5.9, item 4): o vygolint deixa de se apoiar nas WCAG.
