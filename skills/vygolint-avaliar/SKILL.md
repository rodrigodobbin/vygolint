---
name: vygolint-avaliar
description: Use when asked to evaluate an educational game with vygolint, to measure it with the vygolint indicators (derived from the Carvalho (2020) guidelines) or to produce a vygolint adherence report - orchestrates context, inventory of units, per-indicator counting, avaliacao.yaml and the report script
---

# Avaliar um jogo com o vygolint

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

Use esta skill quando pedirem "avalie este jogo com o vygolint" ou um relatório de aderência. Ao final, o usuário recebe uma pasta com `avaliacao.yaml`, `relatorio.md`, `relatorio.html` e `resultado.yaml`.

**Divisão de trabalho.** Você conta, indicador a indicador, as unidades ou os componentes, registra se cada um atende e a prova, e grava isso em `avaliacao.yaml`. O script `scripts/vygolint_report.py` valida o arquivo e calcula o valor e a cobertura de cada indicador, o índice e a cobertura de cada uma das 12 categorias e o perfil; resolve os conflitos entre fontes, aplica a aplicabilidade e escolhe as recomendações. O agente nunca calcula valor, índice nem cobertura: registra itens e provas e roda o script. Não há nota única do jogo nem nível.

`${VYGOLINT_ROOT}` é a raiz do plugin (ver `using-vygolint`). Regras completas de cálculo, cobertura, leitura e relatório: `${VYGOLINT_ROOT}/docs/regras.md`.

## Passo 1 — Contexto

1. Leia do pedido o que já foi dito; pergunte ao usuário só o que faltar, numa única mensagem:
   - Qual é o nome do jogo?
   - O jogo é aplicado em sala de aula (com professor mediando)? Responda sim ou não.
   - Onde está o código-fonte (pasta ou repositório), se houver?
   - Onde está a documentação (GDD, roteiro, guia do professor, plano de aula), se houver?
   - Onde estão os vídeos de gameplay, se houver?
2. Considere fonte disponível só a que o usuário apontou e que você consegue abrir. Material de divulgação ou de loja não é documentação.
3. Pare e avise o usuário se não houver nenhuma fonte.
4. Gere o esqueleto de `avaliacao.yaml` na pasta de saída (`vygolint-out` no diretório de trabalho, ou a pasta que o usuário indicar; chame-a de `<pasta>` daqui em diante). O script cria a pasta:

```bash
"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_scaffold.py" --jogo "Nome do jogo" --sala-de-aula false \
  --fontes codigo,documentacao,video \
  --artefato codigo=./src --artefato documentacao=docs/gdd.pdf --artefato documentacao=docs/guia-professor.md \
  --artefato video=gameplay/sessao1.mp4 \
  --avaliador "Claude Code (claude-fable-5-1)" --out vygolint-out
```

5. Em `--fontes`, liste só as fontes disponíveis; dê ao menos um `--artefato fonte=caminho` por fonte (repita a opção para cada caminho). Escreva os caminhos relativos ao diretório de trabalho: as provas citam os mesmos caminhos.
   - O artefato é um arquivo ou uma pasta. **Uma pasta põe no escopo todos os arquivos dentro dela**: `--artefato documentacao=docs` significa que todo documento em `docs/` deve ser lido, e `--artefato video=gameplay` que todo vídeo em `gameplay/` deve virar registro. O esqueleto lista, em comentário sob cada fonte, os arquivos de vídeo e de documentação que entraram no escopo.
   - Estar no escopo não é contar como evidência: todo documento do escopo é lido e classificado no inventário (passo 2), e só o que é GDD ou documento equivalente serve de prova. Material de divulgação ou de loja é lido, listado como "não conta" e não é citado.
   - Para código, a pasta delimita onde as provas podem apontar; não há conferência arquivo a arquivo. Aponte a pasta do código do jogo, não a raiz com dependências e binários.
   - Fonte que você usou mas não está nesta máquina (repositório sem cópia local, documento visto em outra sessão): `--externa fonte="descrição"`. Ela entra em `contexto.fontes_externas` e fica fora das conferências do script.
6. Em `--avaliador`, escreva o harness e o modelo; o script acrescenta a versão do vygolint e a data de hoje.
7. O esqueleto sai com o cabeçalho e as 40 entradas do catálogo, uma por indicador, na ordem dos ids. Acima de cada id há um comentário com o que o indicador mede, o cálculo, a unidade, as fontes do contexto que ele aceita e um modelo de entrada preenchida. A entrada em si sai vazia:
   - sem item e com `observacao: "PREENCHER"` nos indicadores que alguma fonte do contexto pode mostrar;
   - sem item e com a observação já escrita nos indicadores que nenhuma fonte do contexto aceita;
   - `fora_do_contexto: true` com `razao` nos indicadores de diretriz com `aplicabilidade` (hoje D22) quando `--sala-de-aula false`.
8. O script cria também `<pasta>/inventario.md`, com uma tabela por unidade que serve de denominador (passo 2) e uma linha por arquivo de documentação e de vídeo do escopo, tudo marcado `PREENCHER`.
9. O script recusa sobrescrever um `avaliacao.yaml` existente e mantém um `inventario.md` que já exista. Se a sessão caiu, não rode de novo: retome os arquivos que existem (passos 2 e 3). Use `--force` só para descartar a avaliação e recomeçar; ele regrava os dois.

## Passo 2 — Inventário

O inventário fixa, uma vez, as unidades que os indicadores contam. O total de cada tabela é o `total` de todos os indicadores que usam aquela unidade; por isso ele é feito antes de qualquer indicador.

1. Código: liste módulos, cenas, telas, manipuladores de entrada (handlers) e de rede, persistência e textos exibidos ao jogador.
2. Documentação: liste os documentos e suas seções; identifique o GDD ou documento equivalente (definição em `${VYGOLINT_ROOT}/catalog/definicoes.yaml`, chave `documentacao_equivalente`) e a lista de objetivos de aprendizagem.
3. Vídeo: para cada arquivo de vídeo do escopo (os listados no cabeçalho do esqueleto), aplique a skill `vygolint-video` e obtenha `<pasta>/registro_video.yaml` (um por vídeo; com mais de um vídeo, `<pasta>/registro_video_<nome>.yaml`). O campo `video` de cada registro traz o caminho do arquivo como está nos artefatos. A skill grava também `<pasta>/registro_audio_<nome>.yaml` (trechos com som e, havendo reconhecedor de fala, a transcrição).
4. Leia `${VYGOLINT_ROOT}/catalog/definicoes.yaml` antes de contar qualquer coisa: cada unidade traz o que conta e o que não conta.
5. Preencha `<pasta>/inventario.md`, que o esqueleto criou: troque cada `PREENCHER` e acrescente linhas às tabelas. Não renomeie a coluna `Classificação` nem tire as crases dos caminhos: o script lê essa tabela. Seções:
   - uma tabela por unidade (missão, desafio, cenário jogável, objetivo de aprendizagem, resposta a erro, ponto de feedback, mensagem de feedback, transição, ponto de seleção, situação de troca, ponto de entrada de linguagem, informação coletável, objeto interativo, conteúdo fornecido), com a definição impressa e os indicadores que a usam. Cada item tem um nome curto (segunda coluna), que é o `nome` repetido igual nas entradas de `avaliacao.yaml`; a descrição ou o texto literal (terceira coluna: a frase da mensagem, o texto da instrução); e onde aparece (`arquivo:linha`, `documento p. N` ou `vídeo hh:mm:ss`);
   - diga, em cada tabela, se a lista é o jogo inteiro e qual fonte mostra isso, ou se é só o que as fontes mostraram. No primeiro caso o `total` dos indicadores é o número de linhas, com essa prova; no segundo é `desconhecido`. O código e a documentação podem mostrar o total de qualquer unidade. A gravação que vai da abertura à tela final mostra o total só do que está no caminho do jogo (missões, minijogos, desafios, cenários jogáveis, transições, pontos de seleção e tempo), e não o do que depende de ações do jogador (respostas a erro, pontos de feedback, mensagens, objetos interativos e as demais unidades);
   - onde a tabela traz um aviso «Atenção: em Dnn o denominador é…», o `total` desses indicadores segue a regra citada (em D33 e D34, os desafios depois do primeiro), e não o número de linhas;
   - onde o jogo não tem a unidade, apague a tabela e escreva "Nenhum observado" e o que mostra isso. Só há total zero quando uma fonte prova a ausência (o GDD não lista objetivos de aprendizagem); a fonte que não chegou a mostrar a unidade não prova nada;
   - Fontes lidas: na tabela de documentação, uma linha por documento do escopo, com a `Classificação` (`documento equivalente`; `não conta` e o motivo, como material de divulgação; ou `não abriu`); na de vídeo, uma linha por vídeo com o registro correspondente; em código, o que foi lido em cada pasta;
   - Fontes que não foi possível abrir.
6. Use essas listas, com os mesmos nomes, em todos os indicadores que contam a unidade; não recontar por indicador evita contagens divergentes.

## Passo 3 — Indicadores

1. São 40 indicadores, um por diretriz, de D01 a D40: `ls "${VYGOLINT_ROOT}"/catalog/D*.yaml`.
2. Para cada indicador, em ordem:
   1. Leia `${VYGOLINT_ROOT}/catalog/Dnn.yaml` inteiro e o comentário do esqueleto acima do id.
   2. Leia o bloco **Definições** do indicador em `${VYGOLINT_ROOT}/docs/catalogo.md` (seção `### Dnn — nome`), onde o texto do glossário já vem impresso.
   3. Se a diretriz tem `aplicabilidade` não nula e o contexto não a satisfaz (hoje só D22, quando `sala_de_aula: false`), o esqueleto já traz `fora_do_contexto: true` com `razao`: confira e passe ao próximo.
   4. Aplique a skill `vygolint-indicador` e obtenha a entrada.
   5. Substitua, em `<pasta>/avaliacao.yaml`, as linhas sob o id pela entrada obtida; mantenha o comentário e a ordem dos ids. Nenhuma `observacao` pode continuar `"PREENCHER"`.
   6. Confira que o arquivo continua YAML válido: `"${VYGOLINT_PYTHON}" -c "import sys, yaml; yaml.safe_load(open(sys.argv[1], encoding='utf-8'))" <pasta>/avaliacao.yaml`.
3. Grave após cada indicador. Para saber onde parou (nesta sessão ou depois de uma queda), rode `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_report.py" <pasta>/avaliacao.yaml --status`: ele imprime quantos indicadores estão preenchidos, a contagem por categoria com os ids que faltam, os `PREENCHER` que sobraram no cabeçalho e no `inventario.md`, e a linha `Próximo: Dnn (categoria)`. Retome nesse indicador. O `--status` não valida nem gera nada; só procura o marcador do esqueleto.
4. Todo indicador do catálogo precisa de entrada. Quando nenhuma fonte mostra nenhum item, a entrada fica vazia, com a `observacao` que diz qual fonte faltou ou o que as fontes não mostraram; o script a calcula como 0 com cobertura 0 e a marca "sem evidência".
5. Não grave valor, percentual, cobertura, recomendação nem nota de dependência: o script os calcula ou tira do catálogo.

Entradas de exemplo (formato de `${VYGOLINT_ROOT}/docs/regras.md`, seção 10; mais formas em `vygolint-indicador` e em `${VYGOLINT_ROOT}/docs/exemplo/avaliacao.yaml`):

```yaml
  D01:
    total: {valor: 2, fonte: documentacao, prova: "docs/gdd.pdf p. 5 — lista das 2 missões"}
    unidades:
      - nome: "Missão 1: coleta de amostras"
        fontes:
          video: {atende: true, provas: ["gameplay/sessao1.mp4 00:00:40-00:03:50 — o jogador escolhe o instrumento e testa hipóteses"]}
      - nome: "Missão 2: balança"
        fontes:
          documentacao: {atende: false, provas: ["docs/gdd.pdf p. 12 — missão 2 descrita como sequência de cliques sem estado inicial"]}
          video: {atende: false, provas: ["gameplay/sessao1.mp4 00:04:10-00:06:30 — missão 2 resolvida repetindo a mesma ação"]}
  D22:
    fora_do_contexto: true
    razao: "o jogo não é aplicado em sala de aula no contexto declarado"
  D06:
    componentes:
      canal: {fontes: {}}
      conteudo_livre: {fontes: {}}
    observacao: "não há código nem vídeo com dois jogadores; a documentação não cita multijogador"
```

### Passo 3 em partes, com subagentes (opcional)

Em harness com subagentes, o passo 3 pode ser dividido: cada subagente preenche um grupo de indicadores e grava um arquivo; um script junta os arquivos. Os passos 1, 2, 4 e 5 continuam com você. O modo foi testado na versão 0.4.0, que atribuía graus a critérios: com um jogo só de vídeo, um subagente por categoria deu os mesmos graus da avaliação em sequência em 32 de 43 casos; os 12 subagentes somaram cerca de 1,2 milhão de tokens e terminaram em pouco mais de 4 minutos (`${VYGOLINT_ROOT}/docs/experimentos/2026-11-06-subagente-por-categoria.md`). A concordância no modelo de indicadores ainda não foi medida, e o custo da avaliação em sequência também não.

1. Termine antes os passos 1 e 2. Os subagentes contam a partir de `inventario.md` e dos registros; sem eles, cada um reconta e reassiste por conta própria, e os totais divergem.
2. Divida os indicadores. Um subagente gasta dezenas de milhares de tokens só para ler a skill, as regras e os registros, mesmo para um indicador. Agrupe as categorias pequenas: por exemplo, Interação; Mediação; Autonomia, Socialização, Lúdico e Realismo; Personalização, Organização, Resolução de problemas, Linguagem, Atenção e Aprendizado. A categoria de cada diretriz está no campo `categoria` de `${VYGOLINT_ROOT}/catalog/Dnn.yaml`.
3. Entregue a cada subagente, por escrito, tudo de que ele precisa; ele não vê esta conversa:
   - a lista exata dos ids que ele preenche;
   - o caminho de `${VYGOLINT_ROOT}/skills/vygolint-indicador/SKILL.md`, para ler inteiro e seguir (não conte com a skill estar carregada nele), e os de `${VYGOLINT_ROOT}/catalog/`, `${VYGOLINT_ROOT}/docs/catalogo.md` e `${VYGOLINT_ROOT}/docs/regras.md`;
   - o contexto do cabeçalho: `sala_de_aula`, `fontes` e `artefatos`, com os caminhos como estão em `avaliacao.yaml`;
   - os caminhos de `inventario.md`, de cada `registro_video*.yaml` e `registro_audio_*.yaml`, e da pasta de quadros;
   - a instrução de usar as unidades do inventário com os mesmos nomes e o mesmo total, sem acrescentar nem tirar unidade por conta própria;
   - o arquivo de saída: `<pasta>/partes/<nome>.yaml`, um mapa cujas chaves de topo são os ids (sem `indicadores:` em volta), cada um com a entrada no formato de `vygolint-indicador`;
   - o que responder: uma linha por indicador com quantos itens atendem e quantos foram vistos, as dúvidas, e os **achados**, descritos no item 4.
4. Os fatos vêm do registro e do inventário, que são os mesmos para todos. O subagente pode abrir quadros para conferir, mas, se vir algo que o registro não traz ou contradiz (inclusive uma unidade que falta no inventário), não deve só usá-lo nas provas: deve relatar o achado na resposta, com o instante e o que viu. No teste, dois subagentes olharam as mesmas folhas e descreveram uma barra que crescia sozinha; um terceiro mediu quadro a quadro e mostrou que ela só subia em degraus. Sem o relato, o relatório final sairia com provas que se contradizem.
5. Não deixe um subagente ler a parte de outro, nem um `avaliacao.yaml` já preenchido.
6. Junte as partes: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_juntar.py" <pasta>/avaliacao.yaml`. O script lê `<pasta>/partes/*.yaml`, confere cada id contra o catálogo, recusa id repetido em duas partes e grava cada entrada no lugar do bloco do esqueleto, mantendo cabeçalho e comentários. Parte com o nome de uma categoria (`mediacao.yaml`) ganha uma nota se faltar indicador dela. Com erro, o script não altera o arquivo.
7. Revise antes do passo 4, porque ninguém além de você viu o conjunto:
   - confira cada achado no vídeo; se procede, corrija `registro_video.yaml` e `inventario.md` e refaça os indicadores que citam aquele fato ou contam aquela unidade;
   - leia as dúvidas de cada subagente e decida os casos em que ele mesmo apontou a leitura alternativa;
   - compare indicadores que contam a mesma unidade em partes diferentes (os desafios em D01, D12 e D24; os pontos de feedback em D17 e D18): a lista, os nomes e o `total` têm de ser os mesmos;
   - compare indicadores que julgam o mesmo fato (os erros do jogador em D17 e D40) e alinhe as provas;
   - confira "não vimos" contra "vimos que não atende" pela regra de `vygolint-indicador` (seção 3, item 3): o item sem fonte reduz a cobertura, e o item com `atende: false` reduz o valor.

## Passo 4 — Relatório

1. Rode: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_report.py" <pasta>/avaliacao.yaml`
2. Saída esperada: `OK: perfil de 12 categorias, N indicadores calculados, ... -> <pasta>/relatorio.md, <pasta>/relatorio.html, <pasta>/resultado.yaml`. O `relatorio.html` é a mesma avaliação em página navegável (Perfil, com o gráfico de radar dos 12 índices e da cobertura; Indicadores; O que mudar; Para avaliar; Fontes em conflito; Avisos; Provas), gerada do mesmo `avaliacao.yaml`; abre no navegador sem servidor.
3. Se aparecer `ModuleNotFoundError: No module named 'yaml'`, você rodou um interpretador sem PyYAML: use o de `VYGOLINT_PYTHON` (ver `using-vygolint`). Se a linha `VYGOLINT_PYTHON` veio vazia, peça ao usuário para instalar o PyYAML como ela indica e rode de novo; não instale por conta própria.
4. Se o script sair com código 1, ele lista um erro por linha e não gera nada. Corrija `avaliacao.yaml` e rode de novo até sair `OK`:

| Erro | O que fazer |
|---|---|
| `Dnn: indicador sem entrada` | Preencha o indicador; se nenhuma fonte mostra item, deixe a entrada vazia com `observacao`. |
| `Dnn: nenhum item observado; escreva em observacao ...` | Escreva na `observacao` da entrada qual fonte faltou ou o que as fontes não mostraram. |
| `Dnn: ... fonte F não existe na evidencia do indicador` | Retire a fonte F do item: o indicador não a aceita. Ela ainda pode ser a fonte do `total`. |
| `Dnn: ... fonte F não está em contexto.fontes` | Retire a fonte F da entrada, ou acrescente F ao cabeçalho se ela de fato foi usada. |
| `Dnn: ... fonte F precisa de provas` | Escreva ao menos uma prova com lugar (`arquivo:linha`, `documento p. N`, `vídeo hh:mm:ss`). |
| `Dnn: ... vídeo e documentação divergem e não há código que decida; escreva justificativa_conflito` | Escreva `justificativa_conflito` e `resultado_adotado` no item (ver `vygolint-indicador`, seção 4). |
| `Dnn: total ausente` ou `total deve ser "desconhecido" ou mapa` | Escreva `total: desconhecido`, ou `{valor, fonte, prova}` com a fonte que mostra o total. |
| `Dnn: total.valor (N) é menor que o número de unidades listadas (M)` | Corrija o total ou a lista: toda unidade listada existe. |
| `Dnn: total.valor não pode ser 0` | O catálogo diz que o jogo sempre tem essa unidade; reveja o inventário. |
| `Dnn: componente sem entrada: C` ou `componente desconhecido: C` | Use exatamente as chaves de componente do catálogo; o componente sem fonte entra com `fontes: {}`. |
| `Dnn: campo desconhecido: X` | Retire X: a entrada não leva grau, valor nem recomendação. |
| `Dnn: fora_do_contexto ...` | Use `fora_do_contexto` só em D22 com `sala_de_aula: false`, com `razao`; nos outros casos, preencha o indicador. |
| `avaliacao: arquivo do vygolint 0.4.0 ...` | O arquivo é do modelo de graus e níveis. Gere o esqueleto de novo e refaça a avaliação por indicadores. |
| `avaliacao: ...` | Corrija o cabeçalho (passo 1). |
| qualquer outra mensagem `Dnn: …` | Corrija o campo que a mensagem nomeia na entrada de `avaliacao.yaml`; ela diz a unidade, o componente ou a parte. |

5. Nunca edite `relatorio.md`, `relatorio.html` nem `resultado.yaml`: eles são gerados. Toda correção vai em `avaliacao.yaml`; depois rode o script de novo, que regrava os três.
6. Depois de validar, o script confere o lugar citado em cada prova e imprime um aviso por problema (linhas `aviso ...`, com a contagem no fim da linha `OK`). Avisos não impedem o relatório, mas cada um aponta uma prova que o leitor não vai conseguir conferir. Corrija `avaliacao.yaml` e rode de novo até não sobrar aviso:

| Aviso | O que fazer |
|---|---|
| `aviso Dnn: a entrada ainda contém PREENCHER` | Preencha o indicador, ou escreva a `observacao` que diz por que nenhum item foi observado. |
| `aviso avaliacao: avaliador ainda contém PREENCHER` | Escreva o harness e o modelo no cabeçalho. |
| `aviso avaliacao: arquivo citado não encontrado: X (N provas: ...)` | Corrija o caminho nas provas (relativo ao diretório de trabalho). Se a fonte de fato não está nesta máquina, declare-a em `contexto.fontes_externas` e diga isso ao usuário na entrega. |
| `aviso avaliacao: artefato de F não encontrado: X` | Corrija o caminho em `contexto.artefatos.F`; enquanto um artefato da fonte não é achado, o script não confere o escopo dela. |
| `aviso avaliacao: arquivo citado fora dos artefatos de F: X (N provas: ...)` | A prova cita um arquivo que não foi declarado como fonte F. Se o arquivo é fonte legítima, acrescente-o (ou a pasta dele) a `contexto.artefatos.F`; se não é, troque a prova. |
| `aviso avaliacao: vídeo do escopo sem registro_video nem prova: X` | Aplique `vygolint-video` a X e use o registro nos indicadores; ou tire X do escopo declarando arquivos em vez da pasta. |
| `aviso avaliacao: documento do escopo sem prova nem menção no inventario.md: X` | Leia X e acrescente a linha dele à tabela de documentação do `inventario.md`, com a classificação. |
| `aviso avaliacao: documento do escopo sem classificação no inventario.md: X` | A linha de X existe mas a `Classificação` está vazia ou `PREENCHER`: leia X e classifique. |
| `aviso avaliacao: documento citado como prova mas classificado "não conta" no inventario.md: X (N provas: ...)` | Ou a classificação está errada (corrija o inventário), ou as provas citam material que não é GDD nem documento equivalente (troque as provas e refaça os indicadores que as citam). |
| `aviso inventario: ainda contém PREENCHER (N ocorrências)` | Termine o `inventario.md`: troque cada `PREENCHER` ou apague a tabela vazia e escreva "Nenhum observado". |
| `... prova N: linha L não existe: X tem M linhas` | Releia o arquivo e cite a linha certa. |
| `... prova N: lugar deve ter a forma arquivo:linha` | Reescreva a prova de código como `arquivo:linha — trecho`. |
| `... prova N: lugar deve citar página ou seção` | Reescreva a prova de documentação como `documento p. N — trecho` ou `documento, seção X — trecho`. |
| `... prova N: lugar deve citar o instante em hh:mm:ss` | Reescreva a prova de vídeo como `arquivo hh:mm:ss[-hh:mm:ss] — observação`. |
| `... prova N: instante T inválido` ou `fica depois do fim do vídeo` | Confira o instante no `registro_video.yaml` e corrija. |
| `... prova N: intervalo A-B termina antes de começar` | Inverta ou corrija o intervalo. |

7. Enquanto corrige, rode sem `--strict`: o relatório sai e você vê os avisos. Na entrega (Passo 5) a execução final é com `--strict`. A duração do vídeo só é conferida quando o `ffprobe` está instalado.

## Passo 5 — Revisão e entrega

Leia `<pasta>/relatorio.md` e confira:

- [ ] A cláusula do vygolint está na seção 1.
- [ ] `avaliacao.yaml` tem 40 entradas, uma por indicador do catálogo.
- [ ] A execução final foi `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_report.py" <pasta>/avaliacao.yaml --strict` e saiu `OK`: toda prova aponta um lugar verificável e o lugar existe, e nenhum `PREENCHER` sobrou. Se um aviso não tem correção possível (fonte que não está nesta máquina e já foi declarada em `fontes_externas`, vídeo do escopo que o usuário mandou ignorar), rode sem `--strict` para gerar os arquivos e liste ao usuário cada aviso restante com o motivo; não entregue aviso sem explicação.
- [ ] Todo indicador "sem evidência" tem `observacao` que diz qual fonte faltou, e todo `fora_do_contexto` tem `razao` que diz qual contexto não vale.
- [ ] A seção "Fontes em conflito" lista cada divergência entre fontes; a que opõe vídeo e documentação sem código traz a sua justificativa, que diz que as duas divergiram.
- [ ] A mesma unidade tem a mesma lista e o mesmo total em todos os indicadores que a contam, e ambos batem com `inventario.md`.
- [ ] Cada item de "O que mudar" traz ao menos uma via de recomendação (o script escolhe as vias pela evidência disponível; não recalcule), e cada item de "Para avaliar" diz o que falta ver.
- [ ] Nenhum texto seu (provas, observações, razões, justificativas, mensagem de entrega) rotula o jogo como sociointeracionista, behaviorista ou outro rótulo teórico.

Entregue ao usuário:

1. Os caminhos de `avaliacao.yaml`, `relatorio.md`, `relatorio.html` e `resultado.yaml` (e de `inventario.md` e dos registros de vídeo e de áudio). Indique o `relatorio.html` para quem vai ler o resultado (professor, equipe de desenvolvimento, coordenação) e o `relatorio.md` para anexar em issue ou versionar.
2. O perfil como o script o calculou: o índice e a cobertura de cada categoria, sempre os dois juntos. Não some nem tire média dos 12 índices, e não resuma o jogo em uma nota. Onde o perfil lista indicadores na coluna "Itens vistos, total desconhecido", diga que a cobertura 0 deles não quer dizer que nada foi visto.
3. Quantos indicadores foram calculados, quantos ficaram sem evidência, com denominador zero e fora do contexto, como na linha `OK` do script.
4. As seções "O que mudar" (o que as fontes mostram que o jogo não faz) e "Para avaliar" (o que as fontes não mostraram), remetendo ao relatório. Não apresente cobertura baixa como defeito do jogo: ela diz quanto foi visto.
5. Se algum vídeo tem som e não foi transcrito, diga isso e quais indicadores dependeram de áudio.
6. A cláusula, literal: "O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista."

### Reavaliação

Se o jogo já tem um `resultado.yaml` de avaliação anterior (outra pasta de saída, outra versão do jogo ou do catálogo), compare os dois depois de gerar o relatório:

```bash
"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_diff.py" <antes>/resultado.yaml <pasta>/resultado.yaml --out <pasta>/comparacao.md
```

O script lista, para cada categoria, o índice e a cobertura de antes e de depois, com a diferença em pontos percentuais, e cada indicador que mudou: os que subiram ou desceram de valor, os que mudaram de estado (calculado, sem evidência, denominador zero, fora do contexto) e os que mudaram só de cobertura. Na seção "Valor subiu com menos unidades", ele aponta o indicador cujo valor subiu enquanto o número de unidades contadas caiu: confira no inventário das duas avaliações se a unidade foi melhorada, removida ou só deixou de ser observada, e diga qual foi o caso ao entregar a comparação. Ele recusa o `resultado.yaml` da versão 0.4.0, que não tem a mesma medida. Entregue `comparacao.md` junto com o relatório e, para cada indicador que mudou, diga em uma linha o que mudou na evidência (fonte nova, leitura corrigida, versão do jogo); o diff mostra o quê, não o porquê. Não trate aumento de valor como melhora do jogo quando a mudança veio de fonte nova, de leitura corrigida ou de unidade que saiu da lista; e aumento de cobertura não é melhora do jogo, é mais jogo visto.
