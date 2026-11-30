# vygolint — Adequação à proposta "Diretrizes como indicadores"

Data: 2026-11-30
Status: levantamento (nada implementado; as cinco pendências da seção 5 foram decididas com a orientadora em 2026-11-30, mais a decisão 5.8 e os pontos residuais de 5.7; resta levar a ela o caso de borda do item 7 de 5.7)
Branch: `feat/indices-cobertura`

## 1. Origem

A orientadora enviou, em novembro de 2026, a proposta de trabalho "Diretrizes como indicadores: índices para medir quanto um jogo educacional segue as 40 diretrizes sociointeracionistas de Carvalho (2020)" (INTERA, UFABC; 14 slides, para discussão com o grupo). Este documento registra o que a proposta diz, o que ela muda no vygolint 0.4.0 e o que falta decidir antes de implementar.

## 2. O que a proposta diz

### 2.1 Críticas ao instrumento atual

1. **Atendido, parcial e não atendido escondem o quanto.** Dois jogos com 10 missões, avaliados em D17: no jogo A, 1 dos 10 erros recebe orientação; no jogo B, 9 dos 10. Os dois saem "parcial". Com índice, A teria 0,1 e B teria 0,9.
2. **A falta de evidência muda de regra.** A Corrida Antártica foi avaliada só por vídeo. O vídeo não mostra o jogador digitando e o relatório diz "não avaliado" (D09); o vídeo também não mostra mensagens para outros jogadores e o relatório diz "não atendido" (D07). O mesmo caso recebeu dois tratamentos.
3. **Os níveis invertem a teoria.** Comunicação síncrona (D06), missões em grupo (D13), competição (D26) e colaboração (D27) estão no AAA; um jogo sem interação entre pessoas chega ao AA.

### 2.2 Modelo proposto

Diretriz → indicador (a propriedade que se observa) → índice (número de 0 a 1) → cobertura (quanto das unidades as fontes mostraram). Todo índice é publicado com a sua cobertura.

Três tipos de índice, 40 indicadores no total:

| Tipo | Quantos | Definição |
|---|---|---|
| P, proporção | 29 | unidades que atendem ÷ total de unidades; a unidade muda por indicador (missão, cenário, erro, transição, objetivo de aprendizagem) |
| E, escala | 9 | 0, 0,5 ou 1 para recurso que o jogo tem ou não como um todo |
| T, tempo | 1 | D10: tempo ativo ÷ tempo total da sessão |
| P+E | 1 | D22: proporção de desafios com mediação documentada, junto com escala do painel do professor |

Regra única para a falta de evidência: ela baixa a cobertura, nunca o índice. O quadrante "índice baixo, cobertura baixa" substitui o "não avaliado".

| | Cobertura alta | Cobertura baixa |
|---|---|---|
| Índice alto | o jogo faz (conclusão firme) | faz no que vimos (confirmar com GDD, código ou mais partidas) |
| Índice baixo | o jogo não faz (é o que mudar no design) | quase não vimos (falta fonte, não necessariamente recurso) |

### 2.3 Os 40 índices

| Dir. | Indicador | Índice | Tipo |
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

### 2.4 Agregação

1. Índice da categoria: média dos índices dos seus indicadores, com a cobertura média ao lado.
2. Resultado do jogo: perfil das 12 categorias (por exemplo, gráfico radar), sempre com a cobertura.
3. Sem índice geral nem níveis por enquanto; número único ou níveis A, AA e AAA só depois de validar os pesos entre categorias.
4. D20 e D21 ("pode") entram no perfil sem baixar a média de quem não as tem. D22 só conta com uso declarado em sala de aula.

### 2.5 Decisões que a proposta deixa para o grupo

1. **Denominador zero.** Sem objetivos de aprendizagem listados, D02, D23, D25 e D31 não têm denominador. Sugestão dela: índice 0, com o motivo registrado.
2. **Pesos.** Entre indicadores e categorias, por Delphi com especialistas.
3. **Validação.** Concordância entre avaliadores humanos (kappa ou ICC) e entre humanos e o avaliador automático.

### 2.6 Próximos passos da proposta

1. Definir as unidades (missão, cenário, desafio, erro, transição, ponto de feedback), com exemplos e contraexemplos.
2. Pilotar na Corrida Antártica: recalcular os 40 índices com vídeo, GDD e código e comparar com o relatório atual, só com vídeo.
3. Ajustar o vygolint: trocar graus e níveis por índice e cobertura e gerar o perfil por categoria no relatório.

## 3. Diferença para o vygolint 0.4.0

| Aspecto | 0.4.0 | Proposta |
|---|---|---|
| Unidade de avaliação | 43 critérios (D03 tem 3, D22 tem 2) | 40 indicadores, um por diretriz |
| Resultado por unidade | grau: atendido, parcial, não atendido | índice de 0 a 1, com cobertura |
| Falta de evidência | `nao_avaliado`, conta como não atendido para o nível | baixa a cobertura, não mexe no índice |
| Resultado do jogo | nível A, AA, AAA ou sem conformidade | perfil das 12 categorias, sem nível e sem nota única |
| Ordenação entre diretrizes | matriz essencialidade × viabilidade | nenhuma; pesos por Delphi no futuro |
| Diretrizes "pode" | nunca geram critério A | entram no perfil sem baixar a média (revisto em 5.4: contam como as demais) |
| D22 fora de sala de aula | `fora_do_contexto` | igual |

## 4. Lista de adequação

### 4.1 Regras (`docs/conformidade.md`)

- Remover as seções 1 (nível de cada critério), 3 (diretriz) e 4 (jogo).
- Trocar a seção 2 (graus) por: índice por indicador, os três tipos (P, E, T) e a cobertura ao lado.
- Escrever a regra única da falta de evidência; remover "não avaliado conta como não atendido".
- Escrever a agregação: índice da categoria como média dos índices; cobertura da categoria como média das coberturas.
- D20 e D21 contam como qualquer indicador (decisão 5.4); sai a regra "pode nunca gera A"; manter a regra de D22.
- Índice 0 quando a cobertura é 0 (decisão 5.2).
- Fontes em conflito: código vale mais que vídeo e GDD; entre vídeo e GDD vale o pior resultado, salvo justificativa do avaliador, que é obrigatória nos dois casos; toda divergência vai para a seção do relatório (decisões 5.5 e 5.7, item 4).
- Cobertura: total de unidades mostrado por qualquer fonte com prova; total desconhecido conta 0; índice do tipo E tem cobertura binária (5.7, itens 1 e 2).
- Corte de 0,5 para índice e cobertura na leitura em quadrante, como convenção provisória (5.7, item 3).
- Denominador zero dá índice 0 com motivo registrado (5.7, item 7).
- Rótulo "sem evidência" e bloco "Para avaliar" para todo indicador com cobertura abaixo de 1 (decisão 5.8).
- Escrever a leitura em quadrante índice × cobertura.
- Ajustar a cláusula: mantém "não classifica o jogo como sociointeracionista"; sai a menção a níveis.

### 4.2 Catálogo (`catalog/D01.yaml` … `D40.yaml`, `catalog/schema.yaml`)

- Fundir D03.1, D03.2 e D03.3 em um indicador (média de três partes) e D22.1 e D22.2 em um indicador (P+E).
- Schema: saem `nivel`, `nivel_justificativa` e a `escala` de três descritores; entram `tipo` (P, E, T), `unidade`, `numerador` e `denominador`, ou os degraus 0, 0,5 e 1.
- Reescrita por grupo:
  - **Escala, com mapeamento direto da `escala` atual (8):** D06, D07, D09, D12, D14, D16, D26, D35.
  - **Já universais ("cada", "todo"), viram proporção sem mudar de sentido (11):** D01, D02, D04, D05, D17, D18, D28, D29, D31, D37, D38.
  - **Hoje existenciais ("ao menos um"), mudam de sentido (14):** D08, D11, D13, D20, D21, D23, D24, D25, D27, D32, D33, D34, D36, D39. A exigência sobe de "existe um" para "fração do total".
  - **Fórmula nova (5):** D03 (média de três razões), D15 (ferramentas ÷ 4), D19 (média de funções ÷ 5), D30 (pontos ÷ 3), D40 (modalidades ÷ 3 × informa).
  - **D10:** o limite de 120 segundos por trecho passivo vira tempo ativo ÷ tempo total (decisão 5.3); tempo ativo é o tempo total menos a soma dos trechos passivos.
  - **D22:** média simples da proporção e da escala (5.7, item 5).
- `modalidade` fica só como registro da redação de Carvalho (2020), sem efeito no cálculo (decisão 5.4).
- Reescrever procedimentos e indicadores por fonte para contar unidades, e não para classificar grau. O procedimento é reproduzido no bloco "Para avaliar" do relatório (decisão 5.8) e precisa ser legível para quem não é avaliador.
- `depende_de`: perde a função de rebaixar grau e vira aviso de consistência (por exemplo, D13 > 0 com D06 = 0 e D07 = 0 gera aviso). Sai a dependência de D40 em D17 (5.7, item 6).
- `recomendacao`: manter o texto; o gatilho passa a ser índice menor que 1.

### 4.3 Definições (`catalog/definicoes.yaml`)

- Já existem como termo compartilhado: missão, minijogo, desafio, cenário jogável, caminho obrigatório, situação-problema, objetivo de aprendizagem, sessão de jogo.
- Faltam como termo compartilhado: erro, transição, ponto de feedback, ponto de seleção, situação de troca, informação coletável, objeto interativo, resposta a erro, atividade.
- Acrescentar `exemplos` e `contraexemplos` a cada termo que serve de unidade.

### 4.4 Arquivos da avaliação

- `avaliacao.yaml`: por indicador, a lista de unidades (identificador e, por fonte usada, atende ou não e a prova) ou o degrau da escala por fonte. O agente continua sem calcular; o script calcula índice e cobertura e detecta as divergências entre fontes (decisão 5.5).
- Saem os valores `atendido`, `parcial`, `nao_atendido` e `nao_avaliado`; fica `fora_do_contexto` (D22).
- `justificativa_conflito` passa a ser por unidade e obrigatória quando vídeo e GDD divergem e não há código que decida; vem junto com o resultado adotado para a unidade, que por padrão é o pior e pode ser o outro quando a justificativa o sustenta (5.7, item 4).
- Entra, por indicador, o total de unidades com a prova da fonte que o mostra, ou a marca de total desconhecido (5.7, item 1).
- `inventario.md`: hoje lista missões, minijogos, cenários jogáveis e objetivos de aprendizagem; passa a listar toda unidade usada como denominador.
- `resultado.yaml`: numerador, denominador, índice e cobertura por indicador; índice e cobertura por categoria; lista de conflitos entre fontes, com a marca das unidades decididas por justificativa.

### 4.5 Scripts (`scripts/vygolint_catalog/`)

- `levels.py`: remover.
- `validate.py`, `lint.py`, `build.py`, `render.py`: schema novo; regenerar `docs/catalogo.md` e `docs/catalogo.tex`.
- `report.py`: cálculo de índice, cobertura e média por categoria; índice 0 com cobertura 0; denominador zero; total desconhecido; cobertura binária do tipo E; média das duas partes de D22; resolução de conflito por unidade (código primeiro; entre vídeo e GDD, o resultado adotado pelo avaliador com `justificativa_conflito` obrigatória, e o pior resultado como padrão) e seção "Fontes em conflito", que traz o resultado adotado e a justificativa; aviso de consistência de `depende_de`.
- `html.py` e `relatorio_template.html`: radar das 12 categorias com a cobertura; saem nível, bloqueios e parciais; entram "o que mudar" (índice baixo, cobertura alta), "Fontes em conflito" (fontes envolvidas e o que divergiu), o rótulo "sem evidência" e o bloco "Para avaliar" por indicador com cobertura abaixo de 1, no lugar da tabela "fontes a entregar" (decisão 5.8). O `relatorio.md` traz o mesmo conteúdo.
- `scaffold.py`, `status.py`, `merge.py`: 40 entradas e inventário ampliado.
- `diff.py`: comparar por diferença de índice e de cobertura, e não por grau.
- Depois do piloto: concordância entre avaliadores (kappa ou ICC) a partir de dois ou mais `resultado.yaml` (5.7, item 7).
- Atualizar todos os testes em `tests/` e o exemplo em `docs/exemplo/`.

### 4.6 Skills e textos

- `using-vygolint`, `vygolint-avaliar`, `vygolint-criterio`: trocar "graduar" por "contar unidades e registrar a prova de cada uma".
- `vygolint-video`: `registro_video.yaml` passa a registrar as unidades contáveis e o tempo ativo (D10).
- `README.md`, manifestos de plugin, `CITATION.cff`, `GEMINI.md`: tirar "43 critérios" e "níveis A, AA, AAA".
- `CHANGELOG.md` e versão: mudança incompatível com 0.4.0.

### 4.7 Piloto

- Recalcular os 40 índices da Corrida Antártica com vídeo, GDD e código e comparar com o relatório atual, só com vídeo.

## 5. Decisões tomadas com a orientadora (2026-11-30)

Além das três decisões da seção 2.5, a comparação com o vygolint mostrou cinco pontos sem os quais não dava para implementar. Cada um está abaixo com a pergunta, a decisão e a consequência para a implementação.

### 5.1 Definição operacional de cobertura

**Pergunta.** O slide diz "quanto das unidades as fontes mostraram". A cobertura é um número (unidades observadas ÷ unidades existentes) ou uma faixa (alta, baixa)?

**Decisão.** Número: unidades observadas ÷ unidades existentes.

**Consequência.** A cobertura da categoria é a média das coberturas dos seus indicadores, como no slide 12. "Alta" e "baixa" no quadrante da seção 2.2 passam a ser leitura do número, com corte em 0,5 (5.7, item 3). As regras para o total de unidades desconhecido, como na avaliação só por vídeo, e para os índices do tipo E estão em 5.7, itens 1 e 2.

### 5.2 Índice com cobertura zero

**Pergunta.** Quando nenhuma fonte mostra nenhuma unidade, o índice vale 0 ou fica indefinido?

**Decisão.** Vale 0.

**Consequência.** O indicador sem evidência entra na média da categoria com índice 0 e cobertura 0. A média da categoria de uma avaliação com poucas fontes fica mais baixa, e é a cobertura ao lado que diz ao leitor que o motivo é falta de fonte (quadrante "quase não vimos"). O relatório não pode apresentar índice sem a cobertura.

### 5.3 D10 por fração de tempo

**Pergunta.** O catálogo atual usa um limite absoluto de 120 segundos por trecho passivo; a proposta usa tempo ativo ÷ tempo total. A fração é aceita?

**Decisão.** Sim. O índice vai de 0 a 1 e a fração é a medida natural: 0 é 0% do tempo ativo e 1 é 100%.

**Consequência.** D10 passa a tempo ativo ÷ tempo total da sessão. A definição local de "trecho passivo" do catálogo continua servindo: tempo ativo é o tempo total menos a soma dos trechos passivos. O texto de `catalog/D10.yaml` que justificava o limite absoluto sai. Limitação a registrar no catálogo, como já se faz hoje com o trecho pulado: medida só por vídeo, a fração depende da gravação (duração da sessão e ritmo do jogador gravado), e duas gravações do mesmo jogo podem dar índices diferentes; código ou GDD com a duração dos trechos reduzem essa diferença.

### 5.4 Regra das diretrizes "pode"

**Pergunta.** D20 e D21 entram na média de Mediação quando o jogo não tem pista nem simulação?

**Decisão.** Entram e baixam a média. D20 e D21 são diretrizes: se o jogo não tem o recurso, o índice é 0, e 0 conta na média. Esta decisão revê o item 4 do slide 12 (seção 2.4).

**Consequência.** Não há regra especial para a modalidade "pode" no cálculo. `modalidade` continua no catálogo só como registro da redação de Carvalho (2020). As fórmulas de D20 e D21 ficam como na seção 2.3 (÷ desafios).

### 5.5 Fontes em conflito

**Pergunta.** Qual fonte decide cada unidade quando código, GDD e vídeo divergem?

**Decisão.** Duas partes:

1. O relatório ganha uma seção **Fontes em conflito**, que lista cada divergência com as fontes envolvidas (GDD e vídeo, código e GDD, código e vídeo) e o que divergiu, para que o usuário ajuste o jogo ou a documentação.
2. Para gerar o índice vale o critério de hoje: o vídeo prevalece sobre a documentação. (Revisto no item 4 de 5.7: entre vídeo e GDD vale o pior resultado.)

**Consequência.** `avaliacao.yaml` registra, por unidade, o resultado em cada fonte usada, para o script detectar a divergência. A ordem entre as fontes foi fechada depois, no item 4 de 5.7: o código vale mais que vídeo e GDD, e entre vídeo e GDD vale o pior resultado. Esse item revê a parte 2 desta decisão. D10 mantém o desempate próprio para a duração de um trecho (código, depois GDD, depois vídeo), que já punha o código em primeiro.

### 5.6 Observação para a discussão de pesos

- Cinco das 12 categorias têm um único indicador (D36, D37, D38, D39, D40). No perfil, cada um pesa o mesmo que a categoria Interação inteira, com 15 indicadores.
- As diretrizes sociais D06, D07, D13, D14 e D15 estão em Interação e D16 em Mediação, não em Socialização (D26, D27). Um jogo de um jogador só zera Socialização, mas ainda alcança cerca de 0,67 em Interação (10 de 15 indicadores não dependem de outro jogador).

### 5.7 Pontos residuais (decididos em 2026-11-30)

Detalhes que as cinco decisões não fechavam. Decididos pelo autor depois da conversa com a orientadora. O item 4 revê uma decisão tomada com ela (5.5) e o item 7 traz um caso de borda para levar a ela.

1. **Cobertura com total desconhecido.** O total de unidades vale quando qualquer fonte o mostra com prova, inclusive o vídeo (tela de seleção com 10 fases, contador "3/10"). Quando nenhuma fonte mostra o total, o índice é calculado sobre as unidades vistas, a cobertura do indicador conta 0 na média da categoria e o relatório escreve "N unidades vistas, total desconhecido", com o bloco "Para avaliar" (5.8).
2. **Cobertura dos índices do tipo E.** Binária: 1 quando código ou GDD foi usado, ou quando o vídeo mostra o recurso; 0 quando só há vídeo e ele não mostra o recurso. Limitação a registrar no catálogo: o vídeo que mostra o degrau 0,5 (por exemplo, só emotes) não prova que o degrau 1 não existe.
3. **Corte entre alto e baixo.** 0,5 para o índice e para a cobertura, declarado como convenção provisória do vygolint, a rever depois do piloto.
4. **Ordem entre as fontes em conflito.** Por unidade:
   - código diverge de vídeo ou de GDD: vale o código, porque é o que está escrito no jogo;
   - vídeo diverge de GDD, sem código que decida: o avaliador é obrigado a escrever a `justificativa_conflito` da unidade (o que o vídeo mostra, o que o GDD diz e a causa provável da divergência, por exemplo GDD desatualizado, recurso cortado ou gravação de outra versão) e a declarar o resultado adotado para a unidade. O padrão é o pior resultado (a unidade conta como não atendendo); a justificativa pode sustentar o outro resultado, e nesse caso diz por que a fonte favorável vale.

   Toda divergência continua indo para a seção "Fontes em conflito" (5.5), que diz que as fontes divergiram, quais são e, no caso de vídeo contra GDD, o resultado adotado e a justificativa. O script recusa a avaliação que tem divergência entre vídeo e GDD, sem código, e não traz a justificativa. Como o resultado dessas unidades passa a depender do juízo do avaliador, `resultado.yaml` marca cada unidade decidida por justificativa, para que a análise de concordância (2.5, item 3) possa separá-las. O segundo caso revê a parte 2 da decisão 5.5, que dizia "vídeo prevalece sobre a documentação"; a revisão foi confirmada pelo autor em 2026-11-30. As duas regras só diferem quando o vídeo mostra a unidade atendendo e o GDD diz que não atende: pela regra de 5.5 a unidade contava sempre; por esta, só conta quando a justificativa do avaliador sustenta o vídeo. É a regra do vygolint 0.4.0 ("vale o pior grau, salvo justificativa escrita") aplicada por unidade.
5. **D22.** Média simples da proporção e da escala; a cobertura de D22 é a média das duas coberturas. O total continua em 40 indicadores.
6. **`depende_de`.** Vira aviso de consistência: indicador dependente com índice maior que 0 e todos os pré-requisitos de um grupo com índice 0 gera aviso, sem mudar índice. A dependência de D40 em D17 sai, porque uma resposta a erro pode informar sobre o erro sem orientar a próxima ação. Ficam: D13, D15 e D16 em D06 ou D07; D27 em D13; D35 em D07.
7. **Decisões da seção 2.5.**
   - Denominador zero: índice 0 com o motivo registrado, como ela sugeriu, e o bloco "Para avaliar" dizendo o que falta. **A levar à orientadora:** no jogo em que o jogador não consegue errar, o total de erros é 0, e D17, D18 e D40 saem com índice 0.
   - Pesos: peso igual entre indicadores e entre categorias por enquanto; nenhum campo de peso no catálogo antes do Delphi.
   - Validação: `resultado.yaml` expõe numerador e denominador por indicador; o script de concordância (kappa ou ICC) fica para depois do piloto.

### 5.8 Indicador sem evidência e bloco "Para avaliar"

Decisão adicional, de 2026-11-30, tomada depois das cinco anteriores.

**Pergunta.** Sem o grau `nao_avaliado`, ainda existe o caso "não avaliado"? E o relatório diz o que falta para avaliar?

**Decisão.** O grau some, a situação continua, e o relatório passa a tratá-la de modo explícito:

1. Indicador cujo índice 0 vem de falta de evidência leva o rótulo textual **sem evidência** ao lado do número, para que o leitor não leia o 0 como "o jogo não faz". O rótulo não é grau e não entra em cálculo.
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

## 6. Ordem sugerida

1. Levar à orientadora o jogo sem erro possível (5.7, item 7) e informar a revisão da regra entre vídeo e GDD (5.7, item 4). Nenhum dos dois impede começar pelas regras e definições.
2. Regras (4.1).
3. Definições das unidades (4.3).
4. Catálogo (4.2).
5. Arquivos e scripts (4.4, 4.5).
6. Skills e textos (4.6).
7. Piloto (4.7).
