# vygolint

Ferramenta que mede a aderência de jogos educacionais digitais a diretrizes
sociointeracionistas: um catálogo de 40 indicadores, um por diretriz, e um plugin
para agentes de código que avalia um jogo a partir do código, da documentação e de
vídeos de gameplay e gera o relatório. Cada indicador tem um valor de 0 a 100% e
uma cobertura, que diz quanto do jogo as fontes mostraram; o resultado é um perfil
de 12 índices, um por categoria, sem nota única.

Criado e mantido por Rodrigo Dobbin Fellows. Os indicadores operacionalizam as 40
diretrizes sociointeracionistas de Carvalho (2020); ver
[Autoria e fontes](#autoria-e-fontes).

## O que há aqui

| Caminho | Conteúdo |
|---|---|
| `catalog/D01.yaml` … `D40.yaml` | uma diretriz por arquivo: texto literal e o indicador dela, com fórmula, unidade, cobertura, evidências por fonte, recomendações por via (documentação, design, código) e ficha de propriedades |
| `catalog/schema.yaml` | esquema validado pelo build |
| `catalog/definicoes.yaml` | vocabulário do método e glossário: definições compartilhadas pelos indicadores, com o que conta e o que não conta em cada unidade |
| `catalog/categorias.yaml` | 12 categorias e a ressalva de Carvalho (2020) sobre elas |
| `docs/catalogo.md` | catálogo completo, gerado |
| `docs/catalogo.tex` | tabela resumo para LaTeX, gerada |
| `docs/regras.md` | regras de cálculo do indicador, cobertura, índice por categoria, perfil e relatório; a seção 10 descreve cada arquivo e script da avaliação |
| `docs/experimentos/` | experimentos com o fluxo: o piloto do modelo de indicadores (2026-12-02) e, da versão 0.2.0, os critérios graduados por subagentes |
| `CHANGELOG.md` | o que mudou em cada versão |
| `LICENSE`, `LICENSE-CONTENT.md`, `NOTICE`, `CITATION.cff` | licenças (código e conteúdo), material de terceiros e como citar |
| `scripts/build_catalog.py` | valida o catálogo e regenera os docs |
| `scripts/vygolint_scaffold.py` | gera o esqueleto de `avaliacao.yaml`: cabeçalho (artefatos como arquivos ou pastas; uma pasta põe no escopo tudo o que está dentro) e uma entrada por indicador do catálogo, com o modelo de preenchimento em comentário; gera também o de `inventario.md`, com uma tabela por unidade contada e uma linha por arquivo do escopo |
| `scripts/vygolint_report.py` | valida `avaliacao.yaml`, confere o lugar citado em cada prova e a cobertura do escopo declarado (avisos; `--strict` os trata como erro e é a execução final da entrega) calcula valor, cobertura, índices e perfil e gera `relatorio.md`, `relatorio.html` (página navegável, com o radar dos 12 índices) e `resultado.yaml`; `--status` só diz quantos indicadores estão preenchidos e qual é o próximo |
| `scripts/vygolint_juntar.py` | grava em `avaliacao.yaml` as entradas preenchidas em partes (um `.yaml` por categoria ou por subagente), conferindo os ids contra o catálogo |
| `scripts/vygolint_diff.py` | compara dois `resultado.yaml` (antes e depois): diferença de índice e de cobertura por categoria e cada indicador que mudou de valor, de estado ou só de cobertura |
| `scripts/vygolint_sensibilidade.py` | recalcula o perfil de um `avaliacao.yaml` com regras alternativas (indicador sem evidência fora da média, média geométrica, peso por indicador), para dizer quanto o perfil depende de cada escolha; não muda o relatório |
| `scripts/vygolint_audio.py` | mede a faixa de áudio de um vídeo e gera `registro_audio_<nome>.yaml`: trechos com som e, com a transcrição de um reconhecedor de fala, as falas |
| `skills/` | quatro skills portáveis: `using-vygolint`, `vygolint-avaliar`, `vygolint-indicador`, `vygolint-video` |
| `docs/exemplo/` | avaliação de exemplo e relatório gerado |
| `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.kimi-plugin/`, `.opencode/`, `.pi/`, `.agents/`, `gemini-extension.json` | manifestos por harness |

## Instalação

A instalação varia por harness; se você usa mais de um, instale o vygolint em cada um. Todas as formas abaixo partem deste repositório.

### Claude Code

- Registre o marketplace:

  ```bash
  /plugin marketplace add rodrigodobbin/vygolint
  ```

- Instale o plugin:

  ```bash
  /plugin install vygolint@vygolint
  ```

### Antigravity

```bash
agy plugin install https://github.com/rodrigodobbin/vygolint
```

### Codex CLI e Codex App

Adicione este repositório como marketplace de plugins do Codex e instale `vygolint` pelo gerenciador de plugins (`/plugins` no CLI; Plugins na barra lateral do app).

### Cursor

O manifesto está em `.cursor-plugin/plugin.json`. O Cursor instala plugins pelo seu marketplace (`/add-plugin`), que ainda não lista o vygolint; instale a partir de uma cópia local deste repositório, conforme a documentação de plugins do Cursor.

### Gemini CLI

```bash
gemini extensions install https://github.com/rodrigodobbin/vygolint
```

### Factory Droid

```bash
droid plugin marketplace add https://github.com/rodrigodobbin/vygolint
droid plugin install vygolint@vygolint
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add rodrigodobbin/vygolint
copilot plugin install vygolint@vygolint
```

### Kimi Code

```text
/plugins install https://github.com/rodrigodobbin/vygolint
```

### OpenCode

Diga ao OpenCode:

```text
Fetch and follow instructions from https://raw.githubusercontent.com/rodrigodobbin/vygolint/refs/heads/main/.opencode/INSTALL.md
```

### Pi

```bash
pi install git:github.com/rodrigodobbin/vygolint
```

Para desenvolvimento local: `pi -e /caminho/para/vygolint`.

## Como avaliar um jogo

1. Instale o vygolint no seu agente (seção anterior).
2. Abra o agente na pasta do jogo.
3. Peça: "Avalie este jogo com o vygolint", informando onde estão o código, a documentação e os vídeos de gameplay e se o jogo é aplicado em sala de aula.
4. Receba, em `vygolint-out/`:
   - `avaliacao.yaml`: o que o agente contou, indicador a indicador: as unidades ou os componentes, se cada um atende e as provas (lugar em arquivo, página ou instante do vídeo);
   - `inventario.md`: as unidades que os indicadores contam (missões, desafios, cenários jogáveis, objetivos de aprendizagem, pontos de feedback e as demais) e a classificação de cada documento lido;
   - `registro_video_<nome>.yaml` e `registro_audio_<nome>.yaml`: eventos com instante e trechos com som (e falas, quando há reconhecedor) de cada vídeo;
   - `relatorio.md`, `relatorio.html` e `resultado.yaml`, gerados por `scripts/vygolint_report.py`. O `relatorio.html` abre em qualquer navegador e traz o radar dos 12 índices com a cobertura, os indicadores por categoria, o que mudar, o que falta avaliar, as fontes em conflito e as provas; o `relatorio.md` serve para anexar em issue ou versionar; o `resultado.yaml` alimenta `scripts/vygolint_diff.py` para comparar com outra avaliação (versão anterior do jogo, ou avaliação humana).

O fluxo que a skill segue, com o script de cada passo:

| Passo | O que acontece | Script |
|---|---|---|
| 1. Contexto | nome, sala de aula, fontes e artefatos (arquivos ou pastas); esqueleto de `avaliacao.yaml` e de `inventario.md` | `vygolint_scaffold.py` |
| 2. Inventário | leitura das fontes; vídeo vira registro de eventos e de áudio; lista das unidades que os indicadores contam | `vygolint_audio.py` (+ ffmpeg) |
| 3. Indicadores | por indicador, as unidades ou os componentes, se cada um atende e as provas, gravados no esqueleto; opcionalmente em partes por subagente | `vygolint_juntar.py`; `vygolint_report.py --status` para retomar |
| 4. Relatório | validação, cálculo de valor, cobertura e índices, lint de provas e do escopo, relatórios | `vygolint_report.py` |
| 5. Entrega | execução final com `--strict`, comparação com avaliação anterior se houver | `vygolint_report.py --strict`; `vygolint_diff.py` |

As skills exigem Python 3 com PyYAML disponível ao agente (para os scripts); o hook de início de sessão procura um interpretador que importe `yaml` (`python3`, depois `.venv` do plugin, depois `python`) e injeta o caminho como `VYGOLINT_PYTHON`, junto com a presença de ffmpeg e de um reconhecedor de fala; ffmpeg é opcional (extração de quadros e medição do áudio do vídeo); um reconhecedor de fala como o `openai-whisper` é opcional (transcrição das falas).

## Como funciona o cálculo

Cada diretriz tem um indicador, com valor de 0 a 1 (itens observados que atendem ÷
itens observados) e cobertura (itens observados ÷ itens existentes). O índice de
cada uma das 12 categorias é a média dos seus indicadores, e o perfil é o conjunto
dos 12 índices; não há nota única nem nível. As regras estão em `docs/regras.md`.
O resultado de uma avaliação mede a aderência do jogo aos indicadores do vygolint,
não um rótulo de "jogo sociointeracionista".

## Autoria e fontes

O vygolint foi criado e é mantido por **Rodrigo Dobbin Fellows**. São do vygolint:

- os 40 indicadores, seus enunciados e fórmulas, e a ficha de cada um;
- o glossário de definições e os procedimentos e sinais de evidência por fonte (código, documentação, vídeo);
- as dependências entre indicadores e as recomendações por via (documentação, design, código);
- as regras de cálculo, cobertura e leitura (`docs/regras.md`), os scripts, as skills e os relatórios.

O que vem de outros trabalhos:

- **Diretrizes.** O texto das 40 diretrizes (campo `diretriz` de cada `catalog/Dnn.yaml`, com a fonte em `fonte`), as 12 categorias e a ressalva sobre elas são de: CARVALHO, Diego Marques. *Diretrizes para o desenvolvimento de jogos educacionais digitais embasados na teoria sociointeracionista de Lev Semionovich Vigotski*. Dissertação (Mestrado em Ciência da Computação), UFABC, 2020. O vygolint não altera esse texto; ele operacionaliza cada diretriz em um indicador.
- **Adaptadores de harness.** A estrutura de manifestos e hooks foi adaptada do [superpowers](https://github.com/obra/superpowers) (MIT).

Detalhes e avisos de licença de terceiros em `NOTICE`.

### Como citar

> FELLOWS, Rodrigo Dobbin. **vygolint**: indicadores de aderência de jogos educacionais digitais a diretrizes sociointeracionistas. Versão 0.6.0. 2026. Disponível em: <https://github.com/rodrigodobbin/vygolint>.

`CITATION.cff` traz os mesmos dados em formato legível por máquina (o GitHub mostra "Cite this repository"). Quem usar o texto das diretrizes cita também Carvalho (2020).

## Licença

- Código (`scripts/`, `hooks/`, `skills/`, `tests/`, manifestos): [Apache License 2.0](LICENSE).
- Conteúdo (`catalog/`, `docs/`): [CC BY 4.0](LICENSE-CONTENT.md). O texto das diretrizes de Carvalho (2020) fica fora dessa licença.

## Desenvolvimento

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=scripts python3 -m unittest discover -s tests -v
python3 scripts/build_catalog.py
```

`docs/catalogo.md` e `docs/catalogo.tex` nunca são editados à mão. O CI falha se
estiverem desatualizados. O build valida cada indicador contra `catalog/schema.yaml`
(forma do cálculo, ficha completa, três vias de recomendação com ao menos uma não nula)
e aplica o lint de `definicoes` (gatilho sem chave, chave sem gatilho, definição repetida).

## Documentos de projeto

- Spec do modelo de indicadores, índices e cobertura (versão 0.5.0): `docs/superpowers/specs/2026-11-30-indices-cobertura-adequacao.md`

Da versão 0.4.0 e anteriores (modelo de graus e níveis, removido):

- Spec: `docs/superpowers/specs/2026-11-03-catalogo-conformidade-design.md`
- Plano: `docs/superpowers/plans/2026-11-03-catalogo-conformidade.md`
- Divergências de definições: `docs/superpowers/specs/2026-11-03-definicoes-divergencias.md`
- Plano do glossário: `docs/superpowers/plans/2026-11-03-definicoes-glossario.md`
- Spec do campo `recomendacao`: `docs/superpowers/specs/2026-11-04-recomendacao-design.md`
- Plano do campo `recomendacao`: `docs/superpowers/plans/2026-11-04-recomendacao.md`
- Spec da etapa 2 (skills, relatório, manifestos): `docs/superpowers/specs/2026-11-04-skills-design.md`
- Plano da etapa 2: `docs/superpowers/plans/2026-11-04-skills.md`
