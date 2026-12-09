# Regras de aderência do vygolint

> O resultado de uma avaliação vygolint **mede a aderência do jogo aos indicadores do
> vygolint, derivados das diretrizes de Carvalho (2020)**, e **não classifica o jogo como
> sociointeracionista**. Carvalho (2020, seção 4.4 e considerações finais) alerta que
> rotular o jogo e ordenar as diretrizes pode distorcer a teoria de Vigotski. Por isso o
> vygolint não ordena as diretrizes, não atribui nível e não resume o jogo em um número
> único: o resultado é um perfil.

Este documento substitui `docs/conformidade.md`, do modelo de graus e níveis da versão 0.4.0.

## 1. Vocabulário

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

O vocabulário segue a literatura de indicadores: o indicador é a medida individual e o
índice é a síntese de indicadores (Jannuzzi, 2005; Nardo et al., 2008). A mesma tabela está
em `catalog/definicoes.yaml` (`vocabulario`) e é impressa em `docs/catalogo.md`.

## 2. Indicador

### 2.1 Todo valor é calculado

O avaliador não atribui valor. Ele registra, para cada indicador, as unidades ou os
componentes que examinou, se cada um atende e a prova. O script conta e divide.

O valor do indicador é uma razão:

> valor = itens observados que atendem ÷ itens observados

Item é a unidade ou o componente, conforme a forma do indicador (2.2). Item observado é
aquele sobre o qual ao menos uma fonte usada permite decidir se atende ou não (3.1). O item
que nenhuma fonte mostrou não entra no valor: ele reduz a cobertura (seção 3).

### 2.2 Formas

O catálogo declara, em cada indicador, a forma do denominador:

| Forma | Denominador | Quando se usa | Exemplos |
|---|---|---|---|
| Unidades | unidades do jogo, contadas | a propriedade varia entre missões, cenários, desafios ou pontos do jogo | D01, D13, D26 |
| Componentes | itens de uma lista fixa do catálogo | o recurso é do jogo inteiro, existe ou não existe, e não varia entre missões; ou a diretriz fala do conjunto das unidades, e basta uma para o componente estar presente (D19) | D06, D15, D19, D30 |
| Tempo | tempo total das partes avaliadas | D10: tempo ativo ÷ tempo total, em que tempo ativo é o tempo total menos a soma dos trechos passivos | D10 |

Alguns indicadores são média de razões, e o catálogo diz quais são as partes:

- média de razões independentes: D03 (três razões) e D22 (duas razões);
- média, por unidade, de uma razão interna: D17 (por ponto de feedback, mensagens que
  orientam a próxima ação ÷ mensagens do ponto) e D40.

O indicador na forma de componentes só assume os valores que a lista permite (com dois
componentes: 0%, 50% e 100%). O catálogo registra, nesses indicadores, por que o recurso
não é contável no jogo. O valor fino não é meta: mede-se fino onde a medição existe.

### 2.3 Casos sem valor calculável

- **Nenhum item observado.** O indicador vale 0, com cobertura 0. É uma regra de imputação,
  e não uma medida: o relatório marca o indicador como **sem evidência** (seção 7).
- **Denominador zero.** Quando as fontes mostram que o jogo não tem nenhuma unidade do
  denominador (por exemplo, nenhum objetivo de aprendizagem listado, para D02, D23, D25 e
  D31; nenhum erro possível, para D40), o indicador vale 0 e o relatório registra o motivo.
  A cobertura conta 1: a fonte que prova que não há unidade mostrou o denominador inteiro.
  O total zero precisa de prova, como qualquer total (seção 10). O total de objetivos de
  aprendizagem, zero ou não, só vem da documentação: só a lista do GDD ou documento
  equivalente os define, e o vídeo e o código não mostram quantos são nem que não há
  nenhum. Sem essa lista entre as fontes, o total é desconhecido (3.2), e o script recusa
  outra fonte nesse total.
- **Fora do contexto.** O indicador cuja `aplicabilidade` não é satisfeita no contexto
  declarado da avaliação (D22, quando o jogo não é aplicado em sala de aula) não é
  calculado, não entra no índice da categoria e é listado no relatório com a razão. O
  contexto de uso é declarado no início da avaliação.

Não existe "não se aplica" por ausência de recurso. O jogo sem multijogador tem valor 0 em
D06. As diretrizes de redação "pode" (D20, D21) são calculadas como as demais: sem o
recurso, o valor é 0, e 0 entra no índice. `modalidade` registra a redação de Carvalho
(2020) e não altera o cálculo.

### 2.4 Apresentação

O valor é guardado de 0 a 1 e apresentado em percentual (0,72 aparece como 72%), sempre com
o numerador e o denominador ao lado. O mesmo vale para o índice e para a cobertura. Nenhum
valor é apresentado sem a cobertura.

## 3. Cobertura

### 3.1 Definição

> cobertura = itens observados ÷ itens existentes

- **Unidades.** Unidade observada é aquela para a qual ao menos uma fonte usada mostra se
  atende ou não. O total de unidades existentes vale quando alguma fonte o mostra com
  prova, inclusive o vídeo (tela de seleção com 10 fases, contador "3/10").
- **Total mostrado pela gravação inteira.** A gravação que percorre o jogo do início ao
  fim mostra o total das unidades que estão no caminho do jogo: missões, minijogos,
  desafios, cenários jogáveis, transições, pontos de seleção e o tempo. Ela não mostra o
  total das unidades que dependem do que o jogador faz dentro da missão (respostas a erro,
  pontos de feedback, mensagens, objetos interativos, situações de troca, pontos de entrada
  de linguagem, informações coletáveis e conteúdos fornecidos): o jogador gravado não fez
  tudo, e nelas o total só vem de código ou de documentação.
- **Componentes.** Componente decidido é aquele que alguma fonte mostra presente, ou que
  código ou documentação permitem afirmar ausente. O vídeo sozinho não decide ausência,
  salvo no indicador em que o catálogo traz `video_decide_ausencia`: em D19, o vídeo que
  mostra todos os desafios do jogo, cada um do início à conclusão, decide que nenhum exige
  a função. A cobertura é componentes decididos ÷ componentes da lista.
- **Tempo (D10).** Tempo observado ÷ tempo total do jogo, quando alguma fonte mostra o
  total; sem isso, vale a regra do total desconhecido.
- **Média de razões.** A cobertura é a média das coberturas das partes; em D17, mensagens
  observadas ÷ mensagens existentes.
- **Denominador zero.** Quando uma fonte mostra que o jogo não tem nenhuma unidade (2.3), a
  cobertura conta 1. O valor 0 com cobertura 1 lê-se "o jogo não faz" (seção 8), e não
  "quase não vimos".

### 3.2 Total desconhecido

Quando nenhuma fonte mostra o total de unidades existentes, o valor é calculado sobre as
unidades vistas, a cobertura do indicador conta 0 e o relatório escreve "N unidades vistas,
total desconhecido".

### 3.3 Regra única para a falta de evidência

A falta de evidência reduz a cobertura e não reduz o valor. Há uma exceção, declarada: sem
nenhum item observado não há o que dividir, e o indicador vale 0 (2.3). É por isso que o
valor nunca é lido sem a cobertura.

### 3.4 O termo na literatura

A cobertura do vygolint não é a cobertura de Jannuzzi (2005). Lá, cobertura é uma das
propriedades desejáveis de um indicador social e é territorial ou populacional: quanto da
população ou do território o indicador representa. Aqui, cobertura é quanto do jogo as
fontes mostraram. Os dois conceitos são análogos (que parte do universo a medida alcança),
e não o mesmo: o de Jannuzzi qualifica o indicador; o do vygolint qualifica cada valor
medido em uma avaliação, e muda de uma avaliação para outra conforme as fontes entregues.
Na ficha do indicador (seção 6), a propriedade "cobertura" tem o sentido de Jannuzzi.

Na construção de índices (Nardo et al., 2008), o lugar da cobertura é o tratamento do dado
faltante: ela deixa visível, ao lado de cada número, quanto do valor se apoia em itens
observados e onde entrou a imputação por zero (2.3).

## 4. Fontes e provas

- O avaliador registra, por item e por fonte usada (código, documentação, vídeo), se o item
  atende e a prova.
- Uma fonte só pode ser usada se existe na `evidencia` do indicador e no contexto declarado
  da avaliação.
- Prova: `arquivo:linha — trecho`, `documento p. N — trecho` ou
  `arquivo hh:mm:ss[-hh:mm:ss] — observação` (vídeo).

### 4.1 Fontes em conflito

Há conflito quando duas fontes usadas dão resultados diferentes para o mesmo item.

| Conflito | Resultado do item |
|---|---|
| código contra vídeo, ou código contra documentação | vale o código, porque é o que está escrito no jogo |
| vídeo contra documentação, sem código que decida | vale o pior resultado (o item não atende), salvo justificativa |

No segundo caso o avaliador é obrigado a escrever a `justificativa_conflito` do item (o que
o vídeo mostra, o que a documentação diz e a causa provável da divergência, por exemplo
documento desatualizado, recurso cortado ou gravação de outra versão) e a declarar o
resultado adotado. A justificativa pode sustentar o resultado favorável, e nesse caso diz
por que a fonte favorável vale. A avaliação com esse conflito e sem a justificativa é
recusada.

Todo conflito é relatado (seção 9), também aquele que o código decide.

D10 tem desempate próprio para a duração de um trecho: vale o código; sem código, a
documentação; sem ambos, a medida do vídeo.

## 5. Definições

Todo termo que decide se um item atende, ou o que conta como unidade, tem definição
apontável. As compartilhadas existem uma vez em `catalog/definicoes.yaml` e aparecem no
bloco **Definições** de cada indicador que as usa; as específicas de um indicador ficam em
`definicoes.locais`. O termo que serve de unidade é marcado com `unidade: true` e traz
exemplos (o que conta) e contraexemplos (o que não conta, com o motivo); a definição diz
também quando duas ocorrências são a mesma unidade e contam uma vez. O avaliador aplica a
definição impressa no indicador, igual para código, documentação e vídeo. Uma palavra marcada como "sentido corrente" não carrega a definição do glossário.

## 6. Ficha e recomendações

**Ficha.** Todo indicador traz, no catálogo, a avaliação dele em dez das 12 propriedades
desejáveis de um indicador (Jannuzzi, 2005, Quadro 1), entre elas a validade, que diz por
que o indicador mede a diretriz. As outras duas, periodicidade e comparabilidade, decorrem
do método e têm a mesma avaliação para todo indicador; por isso são declaradas uma vez, em
`catalog/schema.yaml` (`ficha.do_metodo`), e impressas na seção "Propriedades do método" de
`docs/catalogo.md`:

- **Periodicidade.** O indicador é recalculado a cada avaliação; não há série periódica.
  Cabe nova avaliação a cada versão do jogo e sempre que uma fonte nova é entregue.
- **Comparabilidade.** Duas avaliações do mesmo jogo são comparáveis quando usam a mesma
  versão do catálogo; a diferença de fontes aparece na cobertura, e o script de comparação
  mostra a diferença de valor e de cobertura. Entre jogos diferentes, o valor é comparável
  quando as coberturas são altas.

O quadro de Jannuzzi serve para escolher entre indicadores candidatos, marcando as
propriedades a que cada um adere. O vygolint tem um indicador por diretriz e usa as
propriedades como roteiro de declaração: cada uma recebe um texto que diz em que medida o
indicador a atende e onde ele falha.

**Recomendações.** Todo indicador traz, no catálogo, uma recomendação por via
(`documentacao`, `design`, `codigo`): o que fazer para o valor chegar a 1, nos termos dos
seus sinais. A via é `null` quando não contribui. O relatório reproduz o texto do catálogo
e o contextualiza com os itens que não atendem; não inventa recomendação nova. As vias são
complementares: `design` muda o projeto e `documentacao` registra a mudança no GDD ou
documento equivalente.

## 7. Índice da categoria e perfil

- **Índice da categoria:** média aritmética dos valores dos indicadores da categoria. Entram
  os indicadores com valor imputado 0 (2.3); não entram os que estão fora do contexto.
- **Cobertura da categoria:** média das coberturas dos mesmos indicadores.
- **Perfil:** os 12 índices, cada um com a sua cobertura. É o resultado do jogo.

Escolhas declaradas (Nardo et al., 2008):

- **Pesos iguais.** Todo indicador pesa o mesmo dentro da categoria, e toda categoria pesa
  o mesmo no perfil. Como as categorias têm números diferentes de indicadores, um indicador
  de categoria pequena pesa mais no perfil que um de categoria grande.
- **Média aritmética.** É compensatória: um indicador alto compensa um baixo na mesma
  categoria.
- **Imputação por zero.** O indicador sem evidência entra na média com 0. O índice de uma
  avaliação com poucas fontes fica mais baixo, e a cobertura ao lado diz que o motivo é
  falta de fonte.
- **Sem índice geral e sem níveis.** O vygolint não resume o perfil em um número e não
  classifica o jogo em níveis.

## 8. Leitura

O valor e a cobertura são lidos juntos. O corte entre alto e baixo é 0,5 (50%) para os
dois, e 0,5 conta como alto. É uma convenção provisória do vygolint.

| | Cobertura alta | Cobertura baixa |
|---|---|---|
| Valor alto | o jogo faz: as fontes mostram a maior parte dos itens | faz no que vimos: confirmar com mais fontes |
| Valor baixo | o jogo não faz: é o que mudar | quase não vimos: falta fonte, não necessariamente recurso |

- **Sem evidência.** O indicador cujo valor 0 vem de nenhum item observado leva o rótulo
  "sem evidência" ao lado do número. O rótulo não entra em cálculo.
- **Para avaliar.** Todo indicador com cobertura abaixo de 1 traz o que falta para avaliá-lo:

| Caso | O que o relatório traz |
|---|---|
| Cobertura 0 | a fonte que falta, entre as que o indicador aceita, e o que ela precisa mostrar |
| Cobertura parcial | os itens não vistos e a fonte que os mostraria |
| Total desconhecido | entregar código ou documentação para contar as unidades |

O que a fonte precisa mostrar é reproduzido de `evidencia.<fonte>.procedimento` do
catálogo; o relatório não inventa esse texto.

O indicador de denominador zero não entra aqui, porque a cobertura dele é 1 (3.1): nada
falta ver. Ele vai para "o que mudar" (seção 9), com o motivo do catálogo, que diz o que
precisa existir para haver denominador (por exemplo, a lista de objetivos de aprendizagem
no GDD ou documento equivalente).

- **Consistência.** `depende_de` é lista de grupos de indicadores. O indicador com valor
  maior que 0 em que, em algum grupo, todos os indicadores de que depende valem 0 gera um
  aviso de consistência. O aviso não muda valor.

## 9. Relatório

O relatório é gerado por `scripts/vygolint_report.py` a partir de `avaliacao.yaml` (seção
10); o avaliador não o edita.

Todo relatório contém, nesta ordem:

1. a cláusula do início deste documento;
2. o perfil: os 12 índices de categoria com a cobertura de cada um (em gráfico radar no
   `relatorio.html`). O perfil marca, em cada categoria, os indicadores em que itens foram
   vistos e o total é desconhecido: a cobertura deles conta 0 (3.2), e a marca distingue
   esse caso daquele em que nada foi visto;
3. por categoria, os indicadores: valor em percentual, numerador e denominador, cobertura e
   a leitura da seção 8;
4. o que mudar: os indicadores com valor abaixo de 1 e alguma evidência (a prova de que o
   jogo não tem nenhuma unidade conta como evidência), começando pelos de valor baixo e
   cobertura alta, cada um com a `recomendacao` do catálogo na via que cabe à
   evidência disponível (código avaliado: `codigo`; só documentação: `documentacao` e
   `design`; só vídeo: `design` e `codigo`; documentação e vídeo: as três; via escolhida
   nula: as demais não nulas), contextualizada pelos itens que não atendem. No indicador de
   denominador zero, a recomendação vem depois de uma frase fixa: o jogo não tem nenhuma
   unidade do que o indicador conta, e a recomendação só se aplica quando houver ao menos
   uma;
5. para avaliar: os blocos da seção 8, para todo indicador com cobertura abaixo de 1;
6. fontes em conflito: cada divergência, com as fontes envolvidas, o que divergiu, o
   resultado adotado e, entre vídeo e documentação, a justificativa;
7. avisos de consistência e indicadores fora do contexto, com a razão;
8. provas por indicador.

O `relatorio.html` apresenta o mesmo conteúdo em página navegável. Ele não acrescenta
valor, índice nem recomendação fora do catálogo.

## 10. Arquivos da avaliação

`avaliacao.yaml` é escrito pelo avaliador (agente ou humano), um por jogo:

- `jogo`, `avaliador`, `data` (AAAA-MM-DD);
- `contexto.sala_de_aula` (true ou false: decide a aplicabilidade de D22), `contexto.fontes`
  (subconjunto de `codigo`, `documentacao`, `video`), `contexto.artefatos` (fonte → lista de
  caminhos de arquivo ou de pasta; uma pasta põe no escopo todos os arquivos dentro dela, de
  modo que todo vídeo e todo documento do escopo deve ser analisado, e estar no escopo não
  faz de um documento GDD ou documento equivalente), `contexto.fontes_externas` (opcional:
  fonte → lista de textos, para fonte usada que não está na máquina da avaliação);
- `indicadores`: uma entrada por indicador do catálogo (os 40), na forma que o catálogo
  declara para ele:
  - **unidades:** `total` e `unidades`; cada unidade tem `nome` e, por fonte usada, `atende`
    (true ou false) e `provas`;
  - **componentes:** `componentes`, com uma entrada por componente da lista do catálogo e,
    por fonte usada, `presente` (true ou false) e `provas`; o vídeo registra presença, e não
    ausência (3.1), salvo no indicador em que o catálogo traz `video_decide_ausencia` (D19);
  - **média por unidade:** cada unidade traz os seus `itens` e o `total` deles (D17), ou os
    seus `componentes` e, quando o catálogo a tem, a `condicao` (D40); nesta segunda
    forma a unidade só conta como observada com tudo decidido;
  - **média de partes:** `partes`, com um bloco por parte, na forma da parte;
  - **tempo (D10):** `tempo`, com o tempo gravado fora dos trechos passivos
    (`fora_dos_trechos`, medido no vídeo) ou, sem vídeo, a duração de jogo declarada
    (`declarado`, da documentação); o `total_do_jogo`; e os `trechos` passivos, cada um com
    o comprimento integral em segundos por fonte;
  - `total` é o texto `desconhecido` ou um mapa com `valor`, `fonte` e `prova`; o total
    pode vir de qualquer fonte do contexto. O item listado sem fonte existe e não foi
    observado;
  - `justificativa_conflito` e `resultado_adotado` (true ou false), no item em que vídeo e
    documentação divergem sem código que decida;
  - `observacao` da entrada, obrigatória quando nenhum item foi observado: qual fonte
    faltou, ou o que as fontes não mostraram. Cada item (unidade, componente, condição ou
    trecho) aceita também uma `observacao` própria, opcional: por que ele não foi
    observado, ou o que ajuda a ler as suas provas;
  - `fora_do_contexto: true` com `razao`, no lugar dos itens, quando a aplicabilidade não é
    satisfeita.

O avaliador não registra valor, índice nem cobertura: isso é do script. O formato campo a
campo é o do esqueleto gerado por `scripts/vygolint_scaffold.py`, que traz,
em comentário, um modelo de entrada preenchida para cada indicador.

`inventario.md` lista as unidades do jogo que servem de denominador (missões, minijogos,
cenários jogáveis, objetivos de aprendizagem, pontos de feedback e as demais), e uma linha
por arquivo de documentação e de vídeo do escopo; a coluna `Classificação` da tabela de
documentação diz se cada documento é documento equivalente, não conta ou não abriu.

`resultado.yaml` é escrito pelo script: por indicador, numerador, denominador, valor e
cobertura; por categoria, índice, cobertura e o número de indicadores com itens vistos e
total desconhecido; os conflitos entre fontes, com a marca dos itens decididos por
justificativa. Os números são gravados de 0 a 1. Serve à comparação
entre avaliações e à medida de concordância entre avaliadores.

`scripts/vygolint_report.py <pasta>/avaliacao.yaml` valida o arquivo contra o catálogo,
confere o lugar citado em cada prova e a cobertura do escopo (todo vídeo do escopo com
registro ou prova, todo documento do escopo com prova ou classificado em `inventario.md`),
aplica as seções 2 a 8 e escreve `relatorio.md`, `relatorio.html` e `resultado.yaml`.
Problemas de prova e de escopo são avisos e não mudam valor; `--strict` os trata como erro,
e a execução final de uma entrega é com `--strict`. `--status` não valida nem gera nada:
diz quantos indicadores faltam e qual é o próximo.

`scripts/vygolint_diff.py <antes>/resultado.yaml <depois>/resultado.yaml` compara duas
avaliações do mesmo jogo pela diferença de valor e de cobertura de cada indicador e de cada
índice. A comparação não diz por que um número mudou; isso cabe ao avaliador. Ela aponta,
em seção própria, o indicador cujo valor subiu enquanto o número de unidades contadas caiu:
remover do jogo uma unidade que não atende sobe o valor sem que o jogo tenha melhorado, e o
avaliador confere, no inventário das duas avaliações, se a unidade foi melhorada, removida
ou só deixou de ser observada.

## Referências

- CARVALHO, Diego Marques. *Diretrizes para o desenvolvimento de jogos educacionais digitais
  embasados na teoria sociointeracionista de Lev Semionovich Vigotski*. Dissertação
  (Mestrado em Ciência da Computação), Universidade Federal do ABC, 2020.
- JANNUZZI, Paulo de Martino. Indicadores para diagnóstico, monitoramento e avaliação de
  programas sociais no Brasil. *Revista do Serviço Público*, Brasília, v. 56, n. 2,
  p. 137-160, abr./jun. 2005.
- NARDO, Michela; SAISANA, Michaela; SALTELLI, Andrea; TARANTOLA, Stefano; HOFFMAN, Anders;
  GIOVANNINI, Enrico. *Handbook on Constructing Composite Indicators: Methodology and User
  Guide*. Paris: OECD Publishing, 2008.
