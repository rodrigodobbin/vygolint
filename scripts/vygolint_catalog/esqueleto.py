"""Render the skeletons of an evaluation in the indicator model: avaliacao.yaml and inventario.md.

The skeleton of avaliacao.yaml is a valid evaluation (it passes avaliacao.validate_avaliacao):
every indicator starts with nothing observed and `observacao: "PREENCHER"`, or `fora_do_contexto`
when the guideline has `aplicabilidade` and the game is not used in a classroom. Above each entry,
comments taken from the catalog say what is counted and show a filled-in entry in the shape the
indicator asks for; the evaluator replaces the entry in place. Pure functions, no I/O.
"""

import json

from .avaliacao import (
    DESCONHECIDO, FONTES, PLACEHOLDER, TOTAL_SO_DA_DOCUMENTACAO, blocos_do_indicador, fontes_aceitas,
)
from .indicadores import blocos_de_calculo, unidades_do_indicador
from .render_indicadores import formula

MODELO = "Modelo de entrada preenchida"
_RAZAO_SALA = "o jogo não é aplicado em sala de aula no contexto declarado (sala_de_aula: false)"
_PROVA = {
    "codigo": "src/arquivo.ext:10 — trecho do código",
    "documentacao": "docs/gdd.pdf p. 3 — trecho do documento",
    "video": "gameplay.mp4 00:01:10 — o que a gravação mostra",
}
_JUSTIFICATIVA = "o que o vídeo mostra, o que o documento diz e a causa provável da divergência"
_MAX_LISTADOS = 30


def _q(texto):
    """Double-quoted YAML scalar (a JSON string is one)."""
    return json.dumps(str(texto), ensure_ascii=False)


def _lista(itens):
    return "[" + ", ".join(_q(i) for i in itens) + "]"


# --- YAML emitter: block style, with maps of scalars written inline ---


def _escalar(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if v == DESCONHECIDO or v in FONTES:
        return v
    return _q(v)


def _simples(v):
    return not isinstance(v, (dict, list)) or not v


def _em_linha(v):
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {_em_linha(x)}" for k, x in v.items()) + "}"
    if isinstance(v, list):
        return "[" + ", ".join(_em_linha(x) for x in v) + "]"
    return _escalar(v)


def _folha(v):
    """A map or list short enough to read on one line: only scalars, empty containers and lists of scalars."""
    if isinstance(v, dict):
        return all(_simples(x) or (isinstance(x, list) and all(_simples(i) for i in x)) for x in v.values())
    return all(_simples(i) for i in v)


def emitir(mapa):
    """Lines of a map in YAML, without base indentation."""
    linhas = []
    for chave, v in mapa.items():
        if _simples(v) or _folha(v):
            linhas.append(f"{chave}: {_em_linha(v)}")
        elif isinstance(v, dict):
            linhas.append(f"{chave}:")
            linhas += ["  " + linha for linha in emitir(v)]
        else:
            linhas.append(f"{chave}:")
            for item in v:
                corpo = emitir(item)
                linhas.append("  - " + corpo[0])
                linhas += ["    " + linha for linha in corpo[1:]]
    return linhas


# --- Entries ---


def _bloco_vazio(bloco, tipo):
    if tipo == "componentes":
        return {"componentes": {c["chave"]: {"fontes": {}} for c in bloco["componentes"]}}
    if tipo == "tempo":
        return {"tempo": {"total_do_jogo": DESCONHECIDO, "trechos": []}}
    return {"total": DESCONHECIDO, "unidades": []}


def entrada_vazia(ind, observacao=PLACEHOLDER):
    """Entry of an indicator with nothing observed, in the shape its catalog file declares."""
    blocos = blocos_do_indicador(ind)
    if ind["calculo"] == "media_de_partes":
        entrada = {"partes": {chave: _bloco_vazio(bloco, tipo) for chave, bloco, tipo in blocos}}
    else:
        entrada = _bloco_vazio(blocos[0][1], blocos[0][2])
    entrada["observacao"] = observacao
    return entrada


def _res(fonte, campo, valor):
    return {campo: valor, "provas": [_PROVA[fonte]]}


def _exemplos(usaveis, campo, video_decide_ausencia=True):
    """Example items, most useful first: one that meets, one that does not, one with sources in conflict."""
    exemplos = [{"fontes": {usaveis[0]: _res(usaveis[0], campo, True)}}]
    nega = [f for f in usaveis if video_decide_ausencia or f != "video"]
    if nega:
        exemplos.append({"fontes": {nega[0]: _res(nega[0], campo, False)}})
    if "documentacao" in usaveis and "video" in usaveis:
        exemplos.append({
            "fontes": {"documentacao": _res("documentacao", campo, False), "video": _res("video", campo, True)},
            "justificativa_conflito": _JUSTIFICATIVA,
            "resultado_adotado": False,
        })
    return exemplos


def _total(valor, fonte, campo="valor"):
    return {campo: valor, "fonte": fonte, "prova": _PROVA[fonte]}


def _total_do_modelo(bloco, n, usaveis, fontes_ctx):
    """Total of the example: from a source that can show it, or unknown when the context has none."""
    if bloco.get("unidade") in TOTAL_SO_DA_DOCUMENTACAO:
        return _total(n, "documentacao") if "documentacao" in fontes_ctx else DESCONHECIDO
    return _total(n, usaveis[0])


def _nome_unidade(bloco, glossario):
    chave = bloco.get("unidade")
    return glossario[chave]["termo"] if chave in glossario else "unidade"


def _modelo_componentes(lista, usaveis, video_decide_ausencia):
    exemplos = _exemplos(usaveis, "presente", video_decide_ausencia)
    return {c["chave"]: exemplos[i] if i < len(exemplos) else {"fontes": {}} for i, c in enumerate(lista)}


def _modelo_bloco(bloco, tipo, usaveis, fontes_ctx, glossario):
    if tipo == "componentes":
        return {"componentes": _modelo_componentes(bloco["componentes"], usaveis, bloco.get("video_decide_ausencia", False))}
    if tipo == "tempo":
        tempo = {}
        if "video" in usaveis:
            tempo["fora_dos_trechos"] = {"segundos": 540, "prova": _PROVA["video"]}
        elif "documentacao" in usaveis:
            tempo["declarado"] = {"segundos": 600, "prova": _PROVA["documentacao"]}
        if "documentacao" in fontes_ctx:
            tempo["total_do_jogo"] = _total(3600, "documentacao", "segundos")
        else:
            tempo["total_do_jogo"] = DESCONHECIDO
        tempo["trechos"] = [
            {"nome": "trecho passivo 1", "fontes": {f: {"segundos": 95, "provas": [_PROVA[f]]} for f in usaveis}},
            {"nome": "trecho passivo 2", "fontes": {}},
        ]
        return {"tempo": tempo}
    termo = _nome_unidade(bloco, glossario)
    if tipo == "unidades":
        unidades = [dict({"nome": f"{termo} {i}"}, **ex) for i, ex in enumerate(_exemplos(usaveis, "atende"), start=1)]
        unidades.append({"nome": f"{termo} {len(unidades) + 1}", "fontes": {}})
    elif tipo == "unidades_com_itens":
        item = glossario[bloco["item"]]["termo"] if bloco.get("item") in glossario else "item"
        itens = [dict({"nome": f"{item} {i}"}, **ex) for i, ex in enumerate(_exemplos(usaveis, "atende"), start=1)]
        itens.append({"nome": f"{item} {len(itens) + 1}", "fontes": {}})
        unidades = [
            {"nome": f"{termo} 1", "total": _total(len(itens), usaveis[0]), "itens": itens},
            {"nome": f"{termo} 2", "total": DESCONHECIDO, "itens": []},
        ]
    else:
        primeira = {"nome": f"{termo} 1", "componentes": {}}
        exemplos = _exemplos(usaveis, "presente")
        for i, c in enumerate(bloco["componentes"]):
            primeira["componentes"][c["chave"]] = exemplos[i] if i < len(exemplos) else exemplos[1]
        if "condicao" in bloco:
            primeira["condicao"] = {"fontes": {usaveis[0]: _res(usaveis[0], "atende", True)}}
        unidades = [primeira, {"nome": f"{termo} 2"}]
    return {"total": _total_do_modelo(bloco, len(unidades), usaveis, fontes_ctx), "unidades": unidades}


def modelo_de_entrada(d, fontes_ctx, glossario):
    """Example of a filled-in entry for the indicator, or None when no source of the context applies.

    Uses only sources the indicator accepts and the context has, so the example validates as it is.
    """
    ind = d["indicador"]
    usaveis = [f for f in fontes_aceitas(ind) if f in fontes_ctx]
    if not usaveis:
        return None
    blocos = blocos_do_indicador(ind)
    if ind["calculo"] == "media_de_partes":
        return {"partes": {chave: _modelo_bloco(b, tipo, usaveis, fontes_ctx, glossario) for chave, b, tipo in blocos}}
    return _modelo_bloco(blocos[0][1], blocos[0][2], usaveis, fontes_ctx, glossario)


def _comentarios(d, glossario):
    """Comment lines that say what the indicator counts, all taken from the catalog."""
    ind = d["indicador"]
    linhas = [f"{d['id']} — {ind['nome']}", f"O que mede: {ind['enunciado']}"]
    if ind["calculo"] == "media_de_partes":
        linhas.append(f"Cálculo: média de {len(ind['partes'])} razões")
        for p in ind["partes"]:
            linhas.append(f"  parte {p['chave']} ({p['nome']}): {formula(p, glossario)}")
    else:
        linhas.append(f"Cálculo: {formula(ind, glossario, ind['calculo'])}")
    unidades = [glossario[k]["termo"] for k in unidades_do_indicador(ind) if k in glossario]
    if unidades:
        linhas.append(f"Unidade{'s' if len(unidades) > 1 else ''}: {', '.join(unidades)} (catalog/definicoes.yaml)")
    for chave, bloco, _ in blocos_do_indicador(ind):
        prefixo = f"parte {chave}: " if chave else ""
        for c in bloco.get("componentes") or []:
            linhas.append(f"{prefixo}componente {c['chave']}: {c['texto']}")
        if bloco.get("video_decide_ausencia"):
            linhas.append(
                f"{prefixo}neste indicador o vídeo pode registrar `presente: false`, nas condições da evidência de vídeo "
                "do catálogo; fora delas, deixe o componente com `fontes: {}`"
            )
        if bloco.get("condicao"):
            linhas.append(f"{prefixo}condição: {bloco['condicao']}")
        if bloco.get("denominador_zero"):
            linhas.append(f"{prefixo}denominador zero (total.valor 0, com prova): {bloco['denominador_zero']}")
        if bloco.get("forma") == "tempo":
            linhas.append(
                f"{prefixo}total_do_jogo: \"{DESCONHECIDO}\", ou {{segundos, fonte, prova}} quando uma fonte mostra a duração "
                "do jogo inteiro; fora_dos_trechos e declarado levam `prova` (um texto), e cada fonte de um trecho, `provas` (lista)"
            )
    return linhas


def render_esqueleto(catalog, jogo, sala_de_aula, fontes, artefatos, avaliador, data, externas=None, arquivos=None):
    """`artefatos` maps source -> files or folders; `externas` maps source -> texts for sources that
    are not on this machine; `arquivos` maps source -> labels of the files the folders put in scope,
    printed as comments under the source so the evaluator sees what must be accounted for."""
    fontes = [f for f in FONTES if f in fontes]
    externas = externas or {}
    arquivos = arquivos or {}
    glossario = catalog["glossario"]
    linhas = [
        "# Esqueleto gerado por scripts/vygolint_scaffold.py. Edite este arquivo: troque cada",
        "# entrada pelos itens que você examinou (skill vygolint-indicador). Você não registra valor: o script",
        "# conta e divide.",
        "#   - Unidade: nome, e por fonte usada `atende` (true ou false) e `provas`. Componente: `presente` e `provas`.",
        "#   - `fontes: {}` é o item que existe e nenhuma fonte mostrou: ele reduz a cobertura, e não o valor. Na unidade",
        "#     que traz `componentes` (D40), a que não foi observada fica só com o `nome`. Em qualquer item,",
        "#     `observacao` (opcional) diz por que ele não foi observado ou o que ajuda a ler as provas.",
        f"#   - `total` é \"{DESCONHECIDO}\" ou {{valor, fonte, prova}}: quantas unidades existem e a fonte que o mostra.",
        "#   - Vídeo e documentação divergem sobre um item, sem código que decida: escreva `justificativa_conflito`",
        "#     e `resultado_adotado` (true ou false) no item.",
        f"#   - `observacao: \"{PLACEHOLDER}\"` marca a entrada ainda não examinada. Quando nenhum item foi observado,",
        "#     a observacao diz qual fonte faltou ou o que as fontes não mostraram.",
        "# Depois rode scripts/vygolint_report.py neste arquivo.",
        f"jogo: {_q(jogo)}",
        "contexto:",
        f"  sala_de_aula: {'true' if sala_de_aula else 'false'}",
        "  fontes: [" + ", ".join(fontes) + "]",
        "  # artefatos: arquivos ou pastas; uma pasta põe no escopo todos os arquivos dentro dela.",
    ]
    com_artefato = [f for f in fontes if artefatos.get(f)]
    linhas.append("  artefatos:" if com_artefato else "  artefatos: {}")
    for f in com_artefato:
        linhas.append(f"    {f}: {_lista(artefatos[f])}")
        listados = list(arquivos.get(f) or [])
        for rotulo in listados[:_MAX_LISTADOS]:
            linhas.append(f"    #   {rotulo}")
        if len(listados) > _MAX_LISTADOS:
            linhas.append(f"    #   … e mais {len(listados) - _MAX_LISTADOS}")
    com_externa = [f for f in fontes if externas.get(f)]
    if com_externa:
        linhas.append("  # fontes_externas: fontes usadas que não estão nesta máquina (não entram no escopo do lint).")
        linhas.append("  fontes_externas:")
        for f in com_externa:
            linhas.append(f"    {f}: {_lista(externas[f])}")
    linhas += [f"avaliador: {_q(avaliador)}", f"data: {_q(data)}", "indicadores:"]
    for d in catalog["diretrizes"]:
        ind = d["indicador"]
        aceitas = fontes_aceitas(ind)
        no_contexto = [f for f in aceitas if f in fontes]
        linhas += [f"  # {c}" for c in _comentarios(d, glossario)]
        if d.get("aplicabilidade") and not sala_de_aula:
            linhas.append(f"  # aplicabilidade: {d['aplicabilidade']}")
            entrada = {"fora_do_contexto": True, "razao": _RAZAO_SALA}
        elif no_contexto:
            linhas.append("  # Fontes deste contexto que o indicador aceita: " + ", ".join(no_contexto))
            linhas.append(f"  # {MODELO} (troque a entrada abaixo por uma nesta forma):")
            modelo = modelo_de_entrada(d, fontes, glossario)
            linhas += ["  #     " + linha for linha in emitir(modelo)]
            entrada = entrada_vazia(ind)
        else:
            linhas.append("  # Nenhuma fonte deste contexto é aceita pelo indicador")
            if any(b.get("denominador_zero") for _, b, _ in blocos_do_indicador(ind)):
                linhas += [
                    "  # O total pode vir de qualquer fonte do contexto. Se uma delas prova que o jogo não tem nenhuma",
                    f"  # unidade, troque a entrada por: total: {{valor: 0, fonte: {fontes[0]}, prova: \"...\"}} e unidades: [].",
                ]
            entrada = entrada_vazia(
                ind, f"o indicador só aceita {', '.join(aceitas)} como fonte e o contexto só tem {', '.join(fontes)}"
            )
        linhas.append(f"  {d['id']}:")
        linhas += ["    " + linha for linha in emitir(entrada)]
    return "\n".join(linhas) + "\n"


_CLASSES = "`documento equivalente` (GDD, roteiro, guia do professor, plano de aula, mapa de nível ou especificação), `não conta` (material de divulgação ou de loja, ou sem conteúdo do jogo) ou `não abriu`"


def unidades_do_catalogo(catalog):
    """{glossary key: [indicator ids]} for every term used as unit or counted item, in glossary order."""
    usos = {}
    for d in catalog["diretrizes"]:
        for chave in unidades_do_indicador(d["indicador"]):
            usos.setdefault(chave, []).append(d["id"])
    return {k: usos[k] for k in catalog["glossario"] if k in usos}


def _denominadores_diferentes(catalog, chave, ids):
    """{denominator text: [ids]} of the indicators whose denominator restricts the unit, so their total is not the table's."""
    textos = {}
    for d in catalog["diretrizes"]:
        if d["id"] not in ids:
            continue
        for bloco in blocos_de_calculo(d["indicador"]):
            if bloco.get("unidade") == chave and bloco.get("forma") == "unidades" and isinstance(bloco.get("denominador"), str):
                if d["indicador"]["calculo"] != "media_por_unidade":
                    textos.setdefault(bloco["denominador"], []).append(d["id"])
    # A restriction is written after a comma ("desafios, sem contar o primeiro"); plain rewordings are not flagged.
    return {t: v for t, v in textos.items() if "," in t}


def render_inventario(catalog, jogo, fontes, artefatos, externas=None, arquivos=None):
    """Skeleton of inventario.md: one table per unit that serves as denominator, and one row per file in scope.

    `arquivos` maps source -> labels of the video and document files in scope (see lint.arquivos_do_escopo).
    The lint reads the Classificação column of the documentation table.
    """
    fontes = [f for f in FONTES if f in fontes]
    externas = externas or {}
    arquivos = arquivos or {}
    glossario = catalog["glossario"]
    p = PLACEHOLDER
    linhas = [
        f"# Inventário — {jogo}",
        "",
        # The comment must not contain the placeholder itself: the lint counts every occurrence in the file.
        "<!-- Esqueleto gerado por scripts/vygolint_scaffold.py. Troque cada célula marcada para preencher.",
        "Há uma tabela por unidade que serve de denominador de algum indicador. Onde o jogo não tem a unidade, apague a",
        "tabela e escreva \"Nenhum observado\" e o que mostra isso. Cada item diz onde aparece: arquivo:linha, documento p. N",
        "ou vídeo hh:mm:ss. Aplique a definição impressa antes de contar: ela diz o que conta e o que conta uma vez. O total",
        "de cada tabela é o `total` dos indicadores que usam a unidade. A segunda coluna é o nome curto do item: é ele que",
        "se repete, igual, no campo `nome` das entradas de avaliacao.yaml. O texto literal e a descrição vão na terceira. -->",
        "",
    ]
    for chave, ids in unidades_do_catalogo(catalog).items():
        termo = glossario[chave]["termo"]
        titulo = termo[:1].upper() + termo[1:]
        linhas += [
            f"## {titulo}",
            "",
            f"Definição: {' '.join(str(glossario[chave]['texto']).split())}",
            "",
            f"Denominador de: {', '.join(ids)}.",
            "",
        ]
        for texto, quais in _denominadores_diferentes(catalog, chave, ids).items():
            linhas += [
                f"Atenção: em {' e '.join(quais)} o denominador é «{texto}». O `total` deles é contado por essa regra, "
                "e não é o número de linhas desta tabela.",
                "",
            ]
        linhas += [
            f"| # | {titulo} | Descrição ou texto literal | Onde aparece |",
            "|---|---|---|---|",
            f"| 1 | {p} | {p} | {p} |",
            "",
        ]
    linhas += ["## Fontes lidas", ""]
    if "documentacao" in fontes:
        linhas += [
            "### Documentação",
            "",
            "Uma linha por documento do escopo. Estar no escopo não faz do arquivo evidência: leia cada um e classifique como",
            _CLASSES + ". Só documento equivalente é citado em prova.",
            "",
            "| Arquivo | Classificação | Motivo ou conteúdo |",
            "|---|---|---|",
        ]
        docs = list(arquivos.get("documentacao") or [])
        linhas += [f"| `{d}` | {p} | |" for d in docs]
        if not docs:
            pastas = ", ".join(f"`{a}`" for a in artefatos.get("documentacao") or []) or "(sem artefato local)"
            linhas.append(f"| _nenhum documento encontrado em {pastas}_ | | |")
        linhas.append("")
    if "video" in fontes:
        linhas += [
            "### Vídeo",
            "",
            "Uma linha por vídeo do escopo, com o registro gerado pela skill vygolint-video.",
            "",
            "| Arquivo | Registro |",
            "|---|---|",
        ]
        videos = list(arquivos.get("video") or [])
        linhas += [f"| `{v}` | {p} |" for v in videos]
        if not videos:
            pastas = ", ".join(f"`{a}`" for a in artefatos.get("video") or []) or "(sem artefato local)"
            linhas.append(f"| _nenhum arquivo de vídeo encontrado em {pastas}_ | |")
        linhas.append("")
    if "codigo" in fontes:
        linhas += ["### Código", "", "Por pasta ou arquivo declarado: módulos, cenas, telas, manipuladores de entrada e de rede, persistência e textos exibidos ao jogador que você leu.", ""]
        linhas += [f"- `{a}`: {p}" for a in artefatos.get("codigo") or []] or ["- (sem artefato local)"]
        linhas.append("")
    com_externa = [f for f in fontes if externas.get(f)]
    if com_externa:
        linhas += ["### Fontes externas", "", "Fontes usadas que não estão nesta máquina; diga o que foi consultado em cada uma.", ""]
        for f in com_externa:
            linhas += [f"- {f}: {texto} — {p}" for texto in externas[f]]
        linhas.append("")
    linhas += ["## Fontes que não foi possível abrir", "", f"{p} (ou \"Nenhuma\")", ""]
    return "\n".join(linhas)
