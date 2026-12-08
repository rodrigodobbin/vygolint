---
name: vygolint-indicador
description: Use when filling in one vygolint indicator from code, documentation or gameplay video evidence - how to read the indicator's definitions, formula, procedures and signs, list its units or components, record for each one whether it meets and the proof per source, and write the avaliacao.yaml entry
---

# Preencher um indicador do vygolint

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

Entrada: um id de indicador (ex.: `D17`), as fontes disponíveis e, quando houver, `inventario.md` e `registro_video.yaml` (ver `vygolint-avaliar` e `vygolint-video`). Saída: a entrada YAML do indicador para `avaliacao.yaml`.

Você conta as unidades ou os componentes do indicador e registra, para cada um, se atende e a prova. Você não atribui valor: o script `scripts/vygolint_report.py` conta, divide e calcula a cobertura, o índice da categoria, os conflitos, os avisos de consistência e a recomendação.

## 1. Leia o indicador inteiro

1. Abra `${VYGOLINT_ROOT}/catalog/Dnn.yaml` e leia o mapa `indicador`. A versão impressa está em `${VYGOLINT_ROOT}/docs/catalogo.md`, seção `### Dnn — nome`.
2. Leia primeiro as **Definições**. No YAML, `definicoes.glossario` lista chaves de `${VYGOLINT_ROOT}/catalog/definicoes.yaml`; `definicoes.locais` define termos só deste indicador; `definicoes.termos_comuns` marca palavras usadas no sentido corrente, que não carregam a definição do glossário. O termo que serve de unidade traz, no glossário, o que conta e o que não conta.
3. Leia o `enunciado` (o que o indicador mede) e o cálculo. `numerador` diz o que faz um item atender; `denominador` diz o que se conta. `calculo` e `forma` decidem a forma da entrada:

| No catálogo | O que você registra | Indicadores |
|---|---|---|
| `calculo: razao`, `forma: unidades` | `total` e `unidades`, cada uma com `atende` por fonte | a maioria |
| `calculo: razao`, `forma: componentes` | `componentes`, um por chave da lista do catálogo, com `presente` por fonte | D06, D07, D14, D15, D16, D19, D30, D35 |
| `calculo: razao`, `forma: tempo` | `tempo`, com os trechos passivos em segundos | D10 |
| `calculo: media_por_unidade`, com `item` | cada unidade com o `total` e os `itens` dela | D17 |
| `calculo: media_por_unidade`, com `componentes` | cada unidade com os `componentes` dela e, se houver, a `condicao` | D40 |
| `calculo: media_de_partes` | `partes`, com um bloco por parte, na forma de cada parte | D03, D22 |

4. Leia `evidencia`: para cada fonte (`codigo`, `documentacao`, `video`), um `procedimento` e uma lista de `sinais`. Fonte `null` não serve para este indicador.
5. Leia `cobertura`: ela diz o que é o total de itens existentes e que fonte pode mostrá-lo.
6. Leia `denominador_zero`, quando existe: é o caso em que o jogo não tem nenhuma unidade. `null` quer dizer que isso não pode ocorrer (todo jogo tem ao menos uma missão).
7. Ignore `recomendacao`, `ficha` e `depende_de`: não decidem nada na entrada, e o script os usa.
8. Aplique as definições igual nas três fontes. "Missão" no código é a mesma "missão" do vídeo.

O esqueleto de `avaliacao.yaml` (`scripts/vygolint_scaffold.py`) traz, em comentário acima de cada id, o cálculo, a unidade, as fontes do contexto que o indicador aceita e um modelo de entrada preenchida na forma certa.

## 2. Liste os itens e o total

1. As unidades vêm de `inventario.md`, que tem uma tabela por unidade (missão, desafio, cenário jogável, objetivo de aprendizagem, ponto de feedback e as demais). Use a mesma lista e os mesmos nomes em todos os indicadores que contam a mesma unidade; não reconte por indicador.
2. `total` diz quantas unidades existem no jogo: `{valor, fonte, prova}`. A fonte do total pode ser qualquer uma do contexto, mesmo uma que o indicador não aceita como evidência (o código mostra quantos desafios existem). O vídeo mostra o total em dois casos:
   - quando exibe o número (tela de seleção com 10 fases, contador "3/10");
   - quando a gravação percorre o jogo do início ao fim, e só para o que está no caminho do jogo: missões, minijogos, desafios, cenários jogáveis, transições, pontos de seleção e tempo. O que depende do que o jogador faz dentro da missão (respostas a erro, pontos de feedback, mensagens, objetos interativos, situações de troca, pontos de entrada de linguagem, informações coletáveis, conteúdos fornecidos) só tem total por código ou documentação.
3. Quando nenhuma fonte mostra o total, escreva `total: desconhecido`. O valor sai calculado sobre o que foi visto, e a cobertura conta 0.
4. A unidade que existe e que nenhuma fonte mostrou entra na lista com `fontes: {}`: ela reduz a cobertura, e não o valor. O total pode ser maior que a lista.
5. `total` com `valor: 0` só vale com prova de que o jogo não tem a unidade, e só onde o catálogo traz `denominador_zero`. A lista fica vazia. O documento que não foi entregue não prova que não há objetivos de aprendizagem: nesse caso o total é `desconhecido`. O total de objetivos de aprendizagem (D02, D23, D25, D31), zero ou não, só aceita `fonte: documentacao`: vídeo e código não mostram a lista, e o script recusa outra fonte.
6. No indicador de componentes não há total: a lista é a do catálogo, e a entrada tem uma chave por componente.
7. Alguns indicadores restringem a unidade no denominador (D33 e D34 contam os desafios depois do primeiro). Neles o `total` segue o `denominador` do catálogo, e não o número de linhas da tabela do inventário; o inventário avisa quais são.

## 3. Examine cada item em cada fonte

Faça, para cada fonte não nula no indicador e disponível no contexto (`contexto.fontes` de `avaliacao.yaml`):

1. Execute o `procedimento` daquela fonte.
2. Para cada item, decida pelos `sinais` e pelo `numerador` se ele atende, e registre `atende: true` ou `atende: false` (no componente, `presente`), com a prova.
3. Registre a fonte só no item que ela mostra. Se o vídeo não chega a uma missão, a missão fica sem a fonte `video`; não escreva `false` por falta de evidência. "Não vimos" reduz a cobertura; "vimos que não atende" reduz o valor.
4. No indicador de componentes, o vídeo registra presença, e não ausência: a gravação mostra o que o jogador gravado fez, não tudo o que o jogo oferece. `presente: false` vem de código ou de documentação. Dentro de uma unidade observada (D40) o vídeo decide os dois lados, porque ali ele mostra a unidade inteira. D19 é a exceção entre os indicadores de componentes: o catálogo traz `video_decide_ausencia`, e o vídeo registra `presente: false` em uma função quando mostra todos os desafios do jogo, cada um do início à conclusão, e nenhum a exige; se algum desafio não aparece inteiro, a função não encontrada fica com `fontes: {}`.
5. Em D40, a unidade só conta com os três componentes e a `condicao` decididos. Se a fonte não permite decidir todos, liste a unidade só com o `nome`: ela existe e não foi observada. Registre na `observacao` da unidade o que a fonte mostrou dos componentes que se decidem e qual ficou por decidir: a unidade só com o nome não tem outro lugar para isso.
6. Em D17, cada ponto de feedback traz o `total` de mensagens de feedback dele e os `itens` (uma mensagem por item).
7. Em D10, registre tempo, em segundos:
   - com vídeo, `fora_dos_trechos`: o tempo gravado fora dos trechos passivos, com a prova;
   - sem vídeo, `declarado`: a duração de jogo que a documentação declara para as partes descritas. As duas bases não convivem na mesma entrada;
   - `trechos`: um por trecho passivo, com `segundos` por fonte, que é o comprimento integral do trecho (o tempo que o jogo leva para exibi-lo inteiro, e não o tempo que o jogador gravado ficou nele; ver `vygolint-video`). O trecho pulado de comprimento não determinado entra com `fontes: {}`;
   - `total_do_jogo`: `desconhecido`, ou `{segundos, fonte, prova}` quando uma fonte mostra a duração do jogo inteiro. Na gravação que percorre o jogo do início ao fim, é o tempo fora dos trechos mais a soma dos comprimentos integrais;
   - ficam fora de todos esses tempos as telas de abertura antes do menu (logotipos), o menu inicial e a tela final de reiniciar ou sair: o tempo conta do instante em que o jogador inicia o jogo no menu até o fim do desfecho;
   - atenção à forma: `fora_dos_trechos` e `declarado` levam `prova` (um texto), e cada fonte de um trecho leva `provas` (lista).
8. Em vídeo, o que você afirma sobre áudio vem do registro (`som` e `fala` de cada evento, ver `vygolint-video`): `fala` é fala de conteúdo determinado, e serve onde o indicador aceita "texto ou fala" ou compara o texto com o áudio; `som: nao` prova que o evento não tem som; `som: inicia` sem `fala` é som de conteúdo não determinado (efeito ou música disparado pelo evento); `som: continua` é fundo e não conta como resposta ao evento. Sem registro de áudio, não afirme nada sobre som ou fala e diga isso na `observacao`.

Formato das `provas` (uma lista de textos por fonte, ao menos um; texto livre após o travessão):

| Fonte | Formato | Exemplo |
|---|---|---|
| codigo | `arquivo:linha — trecho ou resumo` | `src/feedback.js:42 — erro exibe "Tente de novo" sem próxima ação` |
| documentacao | `documento p. N — trecho` ou `documento, seção X — trecho` | `docs/gdd.pdf p. 12 — tabela de erros com mensagem orientadora` |
| video | `arquivo hh:mm:ss[-hh:mm:ss] — observação` | `gameplay/sessao1.mp4 00:04:10-00:06:30 — missão 2 resolvida repetindo a mesma ação` |

Use como `nome` de cada unidade ou item o nome curto da segunda coluna da tabela do inventário, igual em todos os indicadores; o texto literal e a descrição vão nas provas.

Cite só arquivos que estão nos artefatos da fonte (`contexto.artefatos` de `avaliacao.yaml`: o próprio arquivo ou um arquivo dentro de uma pasta declarada), com o caminho escrito como lá; o script avisa quando uma prova aponta para fora. A prova do `total` segue o mesmo formato.

Use `observacao` dentro de uma fonte (opcional) para o que ajuda a ler as provas. O item (unidade, componente, condição ou trecho) também aceita uma `observacao` própria, opcional: é onde se escreve por que um item listado não foi observado, quando a entrada tem outros itens vistos.

## 4. Fontes em conflito

Registre o que cada fonte mostra, também quando elas divergem sobre o mesmo item. Não iguale os resultados para evitar o conflito: o relatório lista todo conflito.

1. Código contra vídeo, ou código contra documentação: vale o código. O script decide e relata; você não escreve nada além dos resultados e das provas.
2. Vídeo contra documentação, sem código no item: escreva no item `justificativa_conflito` e `resultado_adotado` (`true` ou `false`). A justificativa diz que as duas fontes divergiram, o que o vídeo mostra, o que a documentação diz e a causa provável (documento desatualizado, recurso cortado, gravação de outra versão). Sem os dois campos, o script recusa a avaliação.
3. Não escreva esses campos no item sem divergência, nem no item em que o código decide: o script também recusa.
4. Em D10, a divergência é de duração: registre os `segundos` de cada fonte. O desempate é do script (código, depois documentação, depois vídeo).

## 5. Sem evidência, denominador zero e fora do contexto

1. **Nenhum item observado.** Quando as fontes disponíveis não mostram se nenhum item atende, escreva a `observacao` da entrada (qual fonte faltou ou o que as fontes não mostraram) e registre o que se sabe sobre o que existe:
   - o total é conhecido (o inventário traz a lista e a prova): mantenha `total` com a prova e liste cada unidade com `fontes: {}`;
   - o total não é conhecido e nenhuma unidade é conhecida: `total: desconhecido` e `unidades: []`;
   - o total não é conhecido, mas o inventário lista unidades que existem (os objetos com que o jogador interagiu, em D32): `total: desconhecido` e cada unidade listada com `fontes: {}`. Não tire da entrada a unidade que existe;
   - nos componentes: `fontes: {}` em cada um.

   Em todos esses casos o script calcula valor 0 com cobertura 0 e marca o indicador como "sem evidência". Não invente item para evitar o zero.
2. **Denominador zero.** Quando uma fonte prova que o jogo não tem nenhuma unidade (seção 2, item 5), o valor é 0 com cobertura de 100%, e o relatório lê "o jogo não faz". É diferente do caso anterior: aqui há prova. A `observacao` da entrada é opcional aqui: a prova do total já diz por que não há unidade. O mesmo vale no indicador de partes (D03, D22) quando ao menos uma parte tem item observado ou total zero provado; ela só é exigida quando nenhuma parte tem nem um nem outro. Onde uma parte ficou sem item observado, escreva o motivo na `observacao` do item, ou na da entrada.
3. **Fora do contexto.** Use `fora_do_contexto: true` com `razao` só quando a diretriz tem `aplicabilidade` não nula e o contexto declarado não a satisfaz (hoje só D22, com `sala_de_aula: false`). Falta de recurso nunca é fora do contexto: o jogo sem multijogador é medido em D06.

## 6. Proibições

- Não registrar valor, percentual, índice, cobertura nem recomendação na entrada.
- Não decidir `atende` por nome de arquivo, nome de função ou intenção declarada sem o comportamento que a realiza.
- Não usar evidência negativa de documentação para afirmar presença: o documento não proibir X não prova que o jogo faz X. A documentação prova só o que descreve.
- Não contar como missão, minijogo, desafio, cenário jogável ou outra unidade o que não satisfaz a definição impressa no indicador.
- Não deixar de listar a unidade que não atende, nem a que não foi vista: tirar unidade da lista muda o valor e a cobertura.
- Não decidir pelo ritmo do jogador gravado: tempos em vídeo seguem o conteúdo (ver `vygolint-video`).
- Não rotular o jogo (sociointeracionista, behaviorista ou outro) em provas, observações ou razões.

## 7. Entrada YAML

Grave sob `indicadores:` em `avaliacao.yaml`, com dois espaços de recuo antes do id. O id já existe no esqueleto: substitua as linhas sob ele pela entrada, sem duplicar o id e mantendo o comentário acima.

Unidades (duas vistas, uma existente e não vista; o total vem do código, que D01 não aceita como evidência dos itens):

```yaml
  D01:
    total: {valor: 3, fonte: codigo, prova: "src/missoes.js:10 — lista com as 3 missões"}
    unidades:
      - nome: "Missão 1: coleta de amostras"
        fontes:
          documentacao: {atende: true, provas: ["docs/gdd.pdf p. 6 — a missão pede que o jogador escolha o instrumento para cada amostra"]}
          video: {atende: true, provas: ["gameplay/sessao1.mp4 00:00:40-00:03:50 — o jogador escolhe o instrumento e testa hipóteses"]}
      - nome: "Missão 2: balança"
        fontes:
          video:
            atende: false
            provas: ["gameplay/sessao1.mp4 00:04:10-00:06:30 — missão resolvida repetindo a mesma ação"]
            observacao: "o GDD não descreve a missão 2"
      - nome: "Missão 3: laboratório"
        fontes: {}
```

Componentes (um presente, um sem fonte que decida):

```yaml
  D06:
    componentes:
      canal:
        fontes:
          codigo: {presente: true, provas: ["src/rede/chat.js:12 — canal de mensagens entre jogadores na sessão"]}
      conteudo_livre: {fontes: {}}
```

Vídeo e documentação divergem, sem código:

```yaml
  D29:
    total: {valor: 2, fonte: documentacao, prova: "docs/gdd.pdf p. 4 — lista dos 2 cenários"}
    unidades:
      - nome: "Floresta"
        justificativa_conflito: "o vídeo e o GDD divergem: o GDD descreve área secreta na floresta (p. 9), e a gravação percorre o cenário inteiro sem ela; o GDD é anterior à versão gravada, e a área parece ter sido cortada"
        resultado_adotado: false
        fontes:
          documentacao: {atende: true, provas: ["docs/gdd.pdf p. 9 — área secreta atrás da cachoeira"]}
          video: {atende: false, provas: ["gameplay/sessao1.mp4 00:08:00-00:11:20 — cenário percorrido, sem área além do caminho da missão"]}
      - nome: "Laboratório"
        fontes: {}
```

Nenhum item observado, e fora do contexto:

```yaml
  D26:
    total: desconhecido
    unidades: []
    observacao: "não há código; o vídeo e o GDD não mostram ranking nem comparação entre jogadores"
  D22:
    fora_do_contexto: true
    razao: "o jogo não é aplicado em sala de aula no contexto declarado"
```

As formas de D03, D10, D17, D22 e D40 estão no modelo em comentário do esqueleto. Ponha entre aspas toda prova, razão, observação e justificativa. Mais regras: `${VYGOLINT_ROOT}/docs/regras.md`, seções 2 a 4 e 10.
