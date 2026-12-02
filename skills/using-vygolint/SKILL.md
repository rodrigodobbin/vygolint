---
name: using-vygolint
description: Use when a session starts with the vygolint plugin installed - explains what vygolint evaluates, which skill to use for evaluating a game, filling in one indicator or turning gameplay video into evidence, and where the catalog and rules live
---

# Usando o vygolint

O vygolint mede um jogo educacional digital com 40 indicadores próprios, um para cada uma das 40 diretrizes de Carvalho (2020) para jogos sociointeracionistas. Cada indicador tem um valor de 0 a 100% e uma cobertura (quanto do jogo as fontes mostraram); o resultado é um perfil de 12 índices, um por categoria, sem nota única nem nível. Entradas: código, documentação (GDD ou documento equivalente) e vídeos de gameplay.

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

## Raiz do plugin

`${VYGOLINT_ROOT}` é a pasta que contém `skills/`, `catalog/` e `scripts/`.

Descubra a raiz nesta ordem; se um passo não der caminho, use o seguinte:

1. A linha `VYGOLINT_ROOT=…` injetada no início da sessão.
2. Em Claude Code, `${CLAUDE_PLUGIN_ROOT}`, se não estiver vazia.
3. A pasta pai de `skills/` do SKILL.md que você carregou.

Depois:

1. Confirme com `ls "${VYGOLINT_ROOT}/catalog/D01.yaml"`.
2. Em todo comando, substitua `${VYGOLINT_ROOT}` pelo caminho absoluto da raiz (ou prefixe o comando com `VYGOLINT_ROOT=/caminho/absoluto`); o shell não guarda variáveis entre comandos.

## Interpretador e ferramentas

O início da sessão injeta, junto com `VYGOLINT_ROOT`, três linhas:

- `VYGOLINT_PYTHON=/caminho/python`: o interpretador que tem PyYAML. Use-o no lugar de `python3` em todo comando dos scripts (substitua `${VYGOLINT_PYTHON}` pelo caminho, como faz com `${VYGOLINT_ROOT}`). Se a linha vier vazia, ela diz o que pedir ao usuário; não instale nada por conta própria.
- `VYGOLINT_FFMPEG`: ffmpeg e ffprobe presentes ou não (decide a seção 6 de `vygolint-video`).
- `VYGOLINT_TRANSCRITOR`: reconhecedor de fala presente ou não (decide a seção 7 de `vygolint-video`).

Sem essas linhas (harness sem hook), teste você mesmo: `python3 -c "import yaml"`, `command -v ffmpeg ffprobe`, `command -v whisper whisper-cli mlx_whisper`.

## Qual skill usar

| Pedido | Skill |
|---|---|
| "avalie este jogo", "relatório de aderência", "quanto o jogo segue as diretrizes" | `vygolint-avaliar` |
| preencher um indicador isolado (ex.: "quanto vale D17 neste jogo?") | `vygolint-indicador` |
| há vídeo de gameplay bruto para usar como evidência | `vygolint-video` (chamada por `vygolint-avaliar`) |

## Onde está cada coisa

- Catálogo: `${VYGOLINT_ROOT}/catalog/D01.yaml` … `D40.yaml`; glossário em `${VYGOLINT_ROOT}/catalog/definicoes.yaml`; categorias em `${VYGOLINT_ROOT}/catalog/categorias.yaml`; versão legível em `${VYGOLINT_ROOT}/docs/catalogo.md`.
- Regras de cálculo, cobertura, índice, leitura e relatório: `${VYGOLINT_ROOT}/docs/regras.md`.
- Esqueleto da avaliação: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_scaffold.py" --help` (cabeçalho e as 40 entradas de `avaliacao.yaml`, mais `inventario.md`).
- Áudio de um vídeo: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_audio.py" <vídeo> --out <pasta>` (trechos com som; chamado por `vygolint-video`).
- Relatório: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_report.py" <pasta>/avaliacao.yaml` ; valida, confere o lugar das provas e gera os relatórios (`--strict` na entrega; `--status` para ver quantos indicadores faltam e qual é o próximo).
- Comparação entre duas avaliações: `"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_diff.py" <antes>/resultado.yaml <depois>/resultado.yaml` (diferença de valor e de cobertura por indicador e por categoria).

## Regras fixas

1. O agente conta unidades e registra, para cada uma, se atende e a prova; nunca calcula valor, índice ou cobertura: isso é do script.
2. Toda prova aponta um lugar: `arquivo:linha`, `documento p. N` ou `vídeo hh:mm:ss`.
3. Não existe "não se aplica" por falta de recurso; só `fora_do_contexto` por aplicabilidade (D22, sala de aula), com razão. Falta de evidência reduz a cobertura e pede `observacao`; não vira `false`.
4. Valor e cobertura andam juntos, e o relatório nunca rotula o jogo; repita a cláusula acima ao entregar.
