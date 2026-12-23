# Changelog

Formato de [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/); versões seguem [SemVer](https://semver.org/lang/pt-BR/). A versão vale para o catálogo, os scripts, as skills e os manifestos de todos os harnesses (`tests/test_manifests.py` falha se divergirem).

## [Não lançado]

## [0.6.1] — 2026-12-23

Revisão do texto das fichas e da forma de declarar duas propriedades. Fórmulas, procedimentos, sinais e regras não mudam: `avaliacao.yaml` e `resultado.yaml` escritos na 0.6.0 continuam válidos, e os valores são comparáveis com os da 0.6.0.

### Alterado

- **Fichas de D17, D18, D33 e D40** (campos `relevancia` e `validade`) e descrição da categoria Mediação. O texto deixa de dizer que o jogo faz o papel do outro mais experiente, de tratar a zona de desenvolvimento iminente como propriedade da tarefa ou como algo que se observa no jogo, e de usar o behaviorismo como contraponto. A mediação de que Vigotski trata é a de pessoas; a mensagem, a resposta ao erro e o ajuste do desafio são descritos como apoio do próprio jogo. D18 cita Wood, Bruner e Ross (1976) e Puntambekar e Hübscher (2005) para o conceito de andaime, e D33 cita Chaiklin (2011). Fórmulas, procedimentos e sinais não mudam, e as avaliações escritas na 0.6.0 continuam válidas.
- **Ficha com dez propriedades por indicador.** `periodicidade` e `comparabilidade`, que tinham o mesmo texto nos 40 arquivos, saem de `catalog/D*.yaml` e passam a ser declaradas uma vez, em `catalog/schema.yaml` (`ficha.do_metodo`). `docs/catalogo.md` ganha a seção "Propriedades do método", e `docs/regras.md` (seção 6) reproduz as duas e diz como o vygolint usa o Quadro 1 de Jannuzzi (2005). **O arquivo de indicador com as duas propriedades na ficha é recusado pelo build.** `avaliacao.yaml` e `resultado.yaml` não mudam.
- **Zona de desenvolvimento iminente.** As fichas de D13, D16, D20, D21, D22, D27, D33 e D35 (campo `validade`) passam a usar "iminente" no lugar de "proximal", a tradução de Prestes (2010) adotada por Carvalho (2020), fonte das diretrizes. O conceito é o mesmo. Fórmulas, procedimentos e sinais não mudam, e as avaliações escritas na 0.6.0 continuam válidas.

## [0.6.0] — 2026-12-08

Decisões do autor depois da 0.5.0 sobre pontos que ela deixou abertos. **Duas mudanças tornam inválidas avaliações escritas na 0.5.0**: a entrada de D19 em `avaliacao.yaml` muda de formato, e o total de objetivos de aprendizagem só é aceito com a documentação como fonte. O valor de D13 e de D19 não é comparável com o da 0.5.0.

### Alterado

- **Informação coletável.** O glossário diz o que conta uma vez: cada informação distinta conta uma vez; informações de conteúdo diferente contam em separado, ainda que sejam do mesmo tipo, e as cópias de uma mesma informação contam como uma. Vale para D11 e D36.
- **Total de objetivos de aprendizagem.** O script recusa, em D02, D23, D25 e D31, o total (zero ou não) cuja fonte não é a documentação: só a lista do GDD ou documento equivalente define os objetivos. Sem essa lista entre as fontes, o total é `desconhecido`. A avaliação que provava o total zero desses indicadores com vídeo ou código deixa de ser aceita.
- **D13.** Conta a missão em que dois ou mais jogadores podem atuar, como diz a diretriz ("permite"), e não só a que exige a ação de cada um; a exigência continua medida em D27.
- **D19.** Passa a medir as funções psicológicas superiores no jogo inteiro: funções exigidas por ao menos um desafio ÷ funções decididas, na forma de componentes, no lugar da média por desafio. **A entrada de D19 em `avaliacao.yaml` muda** de `total` e `unidades` para `componentes`. Sem lista de objetivos de aprendizagem, só o componente formação de conceitos fica por decidir. A função é exigida por um desafio quando ele contém um elemento que atende ao teste do componente; não se pede prova de que o desafio não possa ser concluído sem a operação.
- As fichas de D08, D09, D10, D27 e D32 deixam de citar o catálogo 0.4.0, que foi descontinuado.

### Adicionado

- Campo `video_decide_ausencia` no catálogo, para o indicador de componentes em que o vídeo pode decidir que um componente está ausente. Só D19 o usa: o vídeo que mostra todos os desafios do início à conclusão decide que nenhum exige a função.
- `vygolint_diff.py`: seção "Valor subiu com menos unidades", que aponta o indicador cujo valor subiu enquanto o número de unidades contadas caiu.
- Terceira execução do piloto na Corrida Antártica, com D13 e D19 refeitos no catálogo desta versão: D13 segue em 0% com cobertura de 100%; D19 passa de sem evidência a 75%, com cobertura de 80% (`docs/experimentos/2026-12-02-piloto-indicadores.md`, seção 9).

## [0.5.0] — 2026-12-02

Modelo de indicadores, índices e cobertura no lugar do modelo de graus e níveis. **Incompatível com a 0.4.0**: o catálogo, o formato de `avaliacao.yaml` e de `resultado.yaml`, os relatórios e as skills mudaram, e os arquivos da 0.4.0 não são lidos.

### Alterado

- **Catálogo.** Cada diretriz tem um indicador (40 no total, ids `D01` a `D40`), no lugar dos 43 critérios com nível. O indicador declara a fórmula (razão sobre unidades, sobre componentes de uma lista fixa ou sobre tempo; média por unidade; média de partes), a unidade contada, a cobertura, o caso de denominador zero, as evidências por fonte (`procedimento` e `sinais`), as recomendações por via e uma ficha com as 12 propriedades do Quadro 1 de Jannuzzi (2005).
- **Regras.** `docs/regras.md` substitui `docs/conformidade.md`: valor = itens observados que atendem ÷ itens observados; cobertura = itens observados ÷ itens existentes; índice da categoria = média dos indicadores; o resultado é um perfil de 12 índices, sem nota única. A falta de evidência reduz a cobertura, e não o valor.
- **`avaliacao.yaml`.** O avaliador registra, por indicador, as unidades ou os componentes, se cada um atende e a prova, por fonte; não registra grau nem valor. Chave `indicadores` no lugar de `criterios`.
- **Fontes em conflito.** Código decide contra vídeo e contra documentação; vídeo contra documentação, sem código, exige `justificativa_conflito` e `resultado_adotado` no item. Todo conflito é relatado.
- **Relatórios.** `relatorio.md` e `relatorio.html` trazem o perfil (com radar dos 12 índices e da cobertura no HTML), os indicadores por categoria, "O que mudar", "Para avaliar", "Fontes em conflito", avisos de consistência e as provas. `resultado.yaml` guarda numerador, denominador, valor e cobertura de cada indicador e o índice de cada categoria.
- **Scripts.** `vygolint_scaffold.py` gera uma entrada por indicador, com o modelo de preenchimento em comentário, e um `inventario.md` com uma tabela por unidade contada. `vygolint_diff.py` compara por diferença de valor, de índice e de cobertura.
- **Glossário.** `catalog/definicoes.yaml` ganhou o vocabulário do método e os termos que servem de unidade (ponto de feedback, mensagem de feedback, resposta a erro, transição, ponto de seleção e outros), cada um com o que conta e o que não conta.
- **Skills.** `vygolint-criterio` passa a `vygolint-indicador`. `vygolint-avaliar` conta unidades a partir do inventário; `vygolint-video` registra as unidades contáveis e os tempos de D10 (comprimento integral de cada trecho passivo e tempo gravado fora deles).
- **Cláusula.** "O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista." "Conformidade" passa a "aderência", e "critério", a "indicador".
- Descrição dos manifestos, `README.md`, `NOTICE` e `CITATION.cff` apresentam o vygolint pelos 40 indicadores.

### Adicionado

- `scripts/vygolint_sensibilidade.py`: recalcula o perfil com regras alternativas (indicador sem evidência fora da média, média geométrica, peso por indicador).
- `docs/experimentos/2026-12-02-piloto-indicadores.md`: piloto do modelo na Corrida Antártica, só com vídeo.
- O perfil lista, por categoria, os indicadores com itens vistos e total desconhecido; o indicador de denominador zero traz uma frase fixa antes da recomendação; cada item de `avaliacao.yaml` aceita `observacao` própria.
- Decisões de contagem depois do piloto: ponto e mensagem de feedback, objeto interativo, total mostrado pela gravação inteira (`docs/regras.md`, 3.1) e sinais de D03, D05, D10, D17, D19, D28, D29, D30, D32 e D34.
- Segunda execução do piloto, com os 40 indicadores refeitos do esqueleto vazio: mesmo resultado nos 40 (relato do piloto, seção 8).
- `inventario.md` tem, em cada tabela de unidade, uma coluna de nome curto, repetido no campo `nome` das entradas, e outra para a descrição ou o texto literal; a tabela avisa quando o denominador de um indicador restringe a unidade (D33, D34).
- O esqueleto mostra como registrar o total zero provado no indicador sem fonte aceita no contexto (D33) e a forma de `total_do_jogo` e das provas de D10; o total de exemplo de objetivo de aprendizagem não vem de vídeo.
- D39: só sinaliza o detalhe o marcador, o destaque ou o texto ou fala que cita o elemento e diz onde ele está ou qual valor ler. D30: o que o jogo exibe no início da primeira missão conta como documento equivalente. D04 e D11: sinais de vídeo para a avaliação sem GDD nem código.
- `vygolint-indicador` cobre o total desconhecido com unidades conhecidas e não observadas, a unidade não observada de D19 e quando a `observacao` da entrada é opcional.

### Removido

- Níveis A, AA e AAA, graus (atendido, parcial, não atendido, não avaliado), bloqueios e a regra que derivava o nível; com eles, a referência ao modelo de conformidade das WCAG.
- `docs/conformidade.md` e os módulos e testes do modelo de graus e níveis.
- Leitura de `avaliacao.yaml` e de `resultado.yaml` da 0.4.0: os scripts os recusam com mensagem própria.

## [0.4.0] — 2026-11-10

Autoria, licenças e fontes declaradas; a cláusula passa a nomear os critérios do vygolint. Primeira versão com licença.

### Adicionado

- `LICENSE` (Apache-2.0, código), `LICENSE-CONTENT.md` (CC BY 4.0, catálogo e docs), `NOTICE` (autoria, texto das diretrizes de Carvalho (2020) fora das licenças, modelo de níveis das WCAG, adaptadores do superpowers sob MIT) e `CITATION.cff`.
- README: seções "Autoria e fontes", "Como citar" e "Licença".
- Rodapé de autoria em `relatorio.md` e `relatorio.html`; linha de autoria dos critérios em `docs/catalogo.md`.

### Alterado

- Cláusula: "O resultado de uma avaliação vygolint expressa conformidade com os critérios do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista." (antes: "conformidade com as diretrizes de Carvalho (2020)"). Vale para relatórios, skills, `docs/conformidade.md` e `vygolint_diff.py`, que agora lê a cláusula de `report.py`.
- Descrição dos manifestos apresenta o vygolint pelos 43 critérios e níveis A, AA e AAA; a fonte das diretrizes fica na descrição longa. Palavra-chave `wcag` removida; campo `license` acrescentado.
- Cabeçalho do `relatorio.html`: "Relatório vygolint".

## [0.3.0] — 2026-11-09

Fluxo de avaliação completo e conferível: esqueleto, inventário, vídeo com áudio, lint de provas, relatório HTML, retomada, comparação entre avaliações.

### Adicionado

- `relatorio.html` gerado junto com `relatorio.md` e `resultado.yaml`: página navegável sem servidor, com abas Resumo, Para o professor, Para quem desenvolve, Para a equipe e Todos os critérios, filtros por grau, nível e categoria e a tabela de fontes a entregar para decidir os critérios não avaliados (#4).
- `scripts/vygolint_scaffold.py`: esqueleto de `avaliacao.yaml` (cabeçalho e as 43 entradas com comentário por critério, `PREENCHER` onde falta julgar) e de `inventario.md` (seções fixas e uma linha por arquivo de documentação e de vídeo do escopo) (#5, #7).
- Lint de provas em `vygolint_report.py`: confere que cada prova aponta um lugar que existe (`arquivo:linha` dentro do arquivo, `documento p. N`, `vídeo hh:mm:ss` dentro da duração, medida com `ffprobe` quando há), que o arquivo citado está nos artefatos da fonte e que o escopo declarado foi coberto (vídeo com registro ou prova; documento com prova ou classificado em `inventario.md`; prova não cita documento classificado "não conta"). Avisos não mudam grau; `--strict` os trata como erro (#5, #7).
- Artefatos como pastas em `contexto.artefatos`: uma pasta põe no escopo tudo o que está dentro dela. `contexto.fontes_externas` para fonte usada que não está na máquina (#5).
- `scripts/vygolint_audio.py`: mede a faixa de áudio do vídeo (`volumedetect`, `silencedetect`) e gera `registro_audio_<nome>.yaml` com os trechos com som; com a transcrição de um reconhecedor de fala (`openai-whisper`, `whisper.cpp`), as falas ajustadas aos trechos com som (#8).
- `scripts/vygolint_juntar.py` e a seção "Passo 3 em partes, com subagentes" de `vygolint-avaliar`: critérios graduados em partes (um `.yaml` por categoria ou por subagente) gravados no esqueleto com conferência de ids; experimento registrado em `docs/experimentos/2026-11-06-subagente-por-categoria.md` (#9).
- `scripts/vygolint_diff.py`: compara dois `resultado.yaml` (nível, contagem por grau, critérios que mudaram de grau classificados como melhora, piora, passou/deixou de ser avaliado, entrou/saiu do contexto; notas alteradas, graus sobrescritos pelo script e ids presentes em um só arquivo à parte) (#11).
- `vygolint_report.py --status`: quantos critérios estão preenchidos, por categoria, os `PREENCHER` que sobraram e o próximo critério a graduar; não valida nem gera nada (#12).
- Hook de início de sessão injeta `VYGOLINT_PYTHON` (interpretador com PyYAML: `python3`, `.venv` do plugin, `python`), `VYGOLINT_FFMPEG` e `VYGOLINT_TRANSCRITOR`; as skills usam `"${VYGOLINT_PYTHON}"` em todo comando e não instalam nada por conta própria (#10).

### Alterado

- `vygolint-video`: folhas de contato (um quadro por segundo, mosaico 4x5) lidas como imagem em vez de quadros soltos; cortes de cena listados com `select='gt(scene,0.4)',showinfo` sem `-vsync` (rejeitado pelo ffmpeg 9); passo de áudio com `som: nao|inicia|continua` e `fala` por evento; seção de transcrição; variante para vídeo longo mantida (#6, #8).
- `vygolint-criterio`: evidência de áudio (`som`/`fala`) e regra de fronteira: sem evidência o grau é `nao_avaliado`, salvo quando o próprio critério diz o grau para a falta de evidência; cobertura total da gravação e desempate não são exceções (#8, #9).
- `vygolint-avaliar`: começa pelo esqueleto; inventário a partir do esqueleto; tabela de avisos com a correção de cada um; retomada por `--status`; a execução final da entrega é com `--strict`, e aviso sem correção possível é explicado ao usuário junto com o relatório (#5, #7, #12).
- `docs/conformidade.md` §6 descreve todos os arquivos e scripts da avaliação.

## [0.2.0] — 2026-11-04

- Skills portáveis `using-vygolint`, `vygolint-avaliar`, `vygolint-criterio` e `vygolint-video`.
- `scripts/vygolint_report.py`: valida `avaliacao.yaml` contra o catálogo, aplica dependências e aplicabilidade, calcula nível e escreve `relatorio.md` e `resultado.yaml`.
- Campo `recomendacao` por critério (vias documentação, design e código) no catálogo.
- Manifestos por harness: Claude Code, Codex, Cursor, Kimi, OpenCode, Pi, Antigravity, Gemini CLI, Factory Droid, GitHub Copilot CLI (#3).

## [0.1.0] — 2026-11-03

Sem tag; corresponde ao commit `98b78bb`.

- Catálogo: 40 diretrizes de Carvalho (2020) em 43 critérios com nível A, AA ou AAA derivado de essencialidade e viabilidade; glossário `definicoes.yaml`; 12 categorias; validação cruzada e `docs/catalogo.md` e `docs/catalogo.tex` gerados por `scripts/build_catalog.py`.

[0.6.1]: https://github.com/rodrigodobbin/vygolint/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/rodrigodobbin/vygolint/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/rodrigodobbin/vygolint/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/rodrigodobbin/vygolint/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/rodrigodobbin/vygolint/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/rodrigodobbin/vygolint/compare/98b78bb...v0.2.0
[0.1.0]: https://github.com/rodrigodobbin/vygolint/commits/98b78bb
