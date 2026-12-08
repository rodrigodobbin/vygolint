"""avaliacao.yaml of the indicator model: shape and validation against the indicator catalog.

The evaluator records, per indicator, the items examined (units or components), the result of
each item per source used, with proofs, and the total of existing units. No value is recorded:
calculo.py counts and divides (docs/regras.md, sections 2 to 4 and 10).

Entry of an indicator, by the shape its catalog file declares:

    razao, forma unidades         total, unidades: [{nome, fontes: {<fonte>: {atende, provas}}}]
    razao, forma componentes      componentes: {<chave>: {fontes: {<fonte>: {presente, provas}}}}
    razao, forma tempo (D10)      tempo: {fora_dos_trechos | declarado, total_do_jogo, trechos}
    media_por_unidade com item    total, unidades: [{nome, total, itens: [{nome, fontes}]}]
    media_por_unidade com lista   total, unidades: [{nome, componentes, condicao}]
    media_de_partes               partes: {<chave>: bloco da forma da parte}
    fora do contexto              fora_do_contexto: true, razao

`total` is the text "desconhecido" or {valor, fonte, prova}. An item whose `fontes` is empty
exists and was not observed. When video and documentation disagree about an item and no code
decides, the item carries `justificativa_conflito` and `resultado_adotado`.
"""

import re

from .validate import _is_text, load_yaml

FONTES = ("codigo", "documentacao", "video")
PLACEHOLDER = "PREENCHER"
DESCONHECIDO = "desconhecido"
# Units whose list only the GDD or equivalent document defines: no other source shows their total, zero included.
TOTAL_SO_DA_DOCUMENTACAO = ("objetivo_de_aprendizagem",)
_DATA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_CONFLITO = ("justificativa_conflito", "resultado_adotado")


def load_avaliacao(path):
    return load_yaml(path)


def indicadores_por_id(catalog):
    return {d["id"]: d for d in catalog["diretrizes"]}


def fontes_aceitas(ind):
    """Sources the indicator accepts as evidence, in the fixed order."""
    return [f for f in FONTES if (ind.get("evidencia") or {}).get(f) is not None]


def tipo_do_bloco(bloco, calculo="razao"):
    """Shape of the entry a calculation block asks for.

    `unidades`, `componentes` or `tempo` for a ratio; `unidades_com_itens` or
    `unidades_com_componentes` for the mean, per unit, of an inner ratio.
    """
    if calculo == "media_por_unidade":
        return "unidades_com_itens" if "item" in bloco else "unidades_com_componentes"
    return bloco["forma"]


def blocos_do_indicador(ind):
    """[(part key or None, catalog block, shape)] of an indicator; one element unless it is a mean of parts."""
    if ind["calculo"] == "media_de_partes":
        return [(p["chave"], p, tipo_do_bloco(p)) for p in ind["partes"]]
    return [(None, ind, tipo_do_bloco(ind, ind["calculo"]))]


def _numero(valor):
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def _chaves(prefix, mapa, permitidas, errors):
    extras = [str(k) for k in mapa if k not in permitidas]
    if extras:
        errors.append(f"{prefix}: campo desconhecido: {', '.join(sorted(extras))}")


def _validate_cabecalho(av, errors):
    if not _is_text(av.get("jogo")):
        errors.append("avaliacao: jogo ausente ou vazio")
    ctx = av.get("contexto")
    if not isinstance(ctx, dict):
        errors.append("avaliacao: contexto deve ser mapa")
        return [], None
    if not isinstance(ctx.get("sala_de_aula"), bool):
        errors.append("avaliacao: contexto.sala_de_aula deve ser true ou false")
    fontes = ctx.get("fontes")
    if not isinstance(fontes, list) or not fontes or any(f not in FONTES for f in fontes):
        errors.append(f"avaliacao: contexto.fontes deve ser lista não vazia dentro de {list(FONTES)} (recebido {fontes!r})")
        fontes = [f for f in fontes if f in FONTES] if isinstance(fontes, list) else []
    artefatos = ctx.get("artefatos")
    if not isinstance(artefatos, dict) or any(k not in FONTES for k in artefatos):
        errors.append("avaliacao: contexto.artefatos deve ser mapa fonte -> lista de caminhos")
    else:
        for fonte, valor in artefatos.items():
            if not isinstance(valor, list) or not all(_is_text(v) for v in valor):
                errors.append(f"avaliacao: contexto.artefatos.{fonte} deve ser lista de caminhos (arquivo ou pasta)")
    externas = ctx.get("fontes_externas")
    if externas is not None:
        if not isinstance(externas, dict) or any(k not in FONTES for k in externas):
            errors.append("avaliacao: contexto.fontes_externas deve ser mapa fonte -> lista de textos")
        else:
            for fonte, valor in externas.items():
                if not isinstance(valor, list) or not valor or not all(_is_text(v) for v in valor):
                    errors.append(f"avaliacao: contexto.fontes_externas.{fonte} deve ser lista não vazia de textos")
    if not _is_text(av.get("avaliador")):
        errors.append("avaliacao: avaliador ausente ou vazio")
    if not _DATA_RE.fullmatch(str(av.get("data", ""))):
        errors.append("avaliacao: data deve ter o formato AAAA-MM-DD")
    return fontes, ctx.get("sala_de_aula")


class _Ctx:
    """What the validation of one indicator needs to know about the evaluation."""

    def __init__(self, ind, fontes_ctx, errors):
        self.aceitas = fontes_aceitas(ind)
        self.fontes_ctx = fontes_ctx
        self.errors = errors

    def erro(self, prefix, msg):
        self.errors.append(f"{prefix}: {msg}")


def _validate_fonte(prefix, nome, dados, ctx, campo, tipo_ok, descricao):
    """Check one source of an item. Returns True when its value can be used."""
    if nome not in FONTES:
        ctx.erro(prefix, f"fonte desconhecida: {nome}")
        return False
    if nome not in ctx.aceitas:
        ctx.erro(prefix, f"fonte {nome} não existe na evidencia do indicador")
        return False
    if nome not in ctx.fontes_ctx:
        ctx.erro(prefix, f"fonte {nome} não está em contexto.fontes")
        return False
    if not isinstance(dados, dict):
        ctx.erro(prefix, f"fonte {nome} deve ser mapa")
        return False
    _chaves(f"{prefix}: fonte {nome}", dados, (campo, "provas", "observacao"), ctx.errors)
    ok = True
    if not tipo_ok(dados.get(campo)):
        ctx.erro(prefix, f"fonte {nome}: {campo} deve ser {descricao} (recebido {dados.get(campo)!r})")
        ok = False
    provas = dados.get("provas")
    if not isinstance(provas, list) or not provas or not all(_is_text(p) for p in provas):
        ctx.erro(prefix, f"fonte {nome} precisa de provas (lista não vazia de textos)")
        ok = False
    if dados.get("observacao") is not None and not _is_text(dados["observacao"]):
        ctx.erro(prefix, f"fonte {nome}: observacao deve ser texto não vazio")
    return ok


def _validate_observacao(prefix, item, ctx):
    """`observacao` of an item is optional free text: why it was not observed, or what helps to read its proofs."""
    if "observacao" in item and not _is_text(item["observacao"]):
        ctx.erro(prefix, "observacao deve ser texto não vazio")


def _validate_item(prefix, item, ctx, campo, video_decide_ausencia=True):
    """Check the sources of an item (unit, component, condition). Returns {source: bool} of the valid ones."""
    _validate_observacao(prefix, item, ctx)
    fontes = item.get("fontes")
    if fontes is None:
        fontes = {}
    if not isinstance(fontes, dict):
        ctx.erro(prefix, "fontes deve ser mapa fonte -> resultado")
        return {}
    valores = {}
    for nome, dados in fontes.items():
        if not _validate_fonte(prefix, nome, dados, ctx, campo, lambda v: isinstance(v, bool), "true ou false"):
            continue
        if nome == "video" and dados[campo] is False and not video_decide_ausencia:
            ctx.erro(
                prefix,
                "o vídeo sozinho não decide a ausência de um componente; registre a ausência por código ou "
                "documentação, ou deixe o componente sem a fonte vídeo",
            )
            continue
        valores[nome] = dados[campo]
    em_conflito = len(set(valores.values())) > 1 and "codigo" not in valores
    if em_conflito:
        if not _is_text(item.get("justificativa_conflito")):
            ctx.erro(prefix, "vídeo e documentação divergem e não há código que decida; escreva justificativa_conflito")
        if not isinstance(item.get("resultado_adotado"), bool):
            ctx.erro(prefix, "vídeo e documentação divergem; declare resultado_adotado (true ou false)")
    else:
        presentes = [c for c in _CONFLITO if item.get(c) is not None]
        if presentes and len(valores) == len(fontes):
            ctx.erro(
                prefix,
                f"{' e '.join(presentes)} só {'valem' if len(presentes) > 1 else 'vale'} quando vídeo e documentação "
                "divergem sem código que decida",
            )
    return valores


def _validate_total(prefix, total, ctx, campo="valor", minimo=0, numero=False):
    """Check a total. Returns the number, None when unknown, or False when invalid."""
    if total == DESCONHECIDO:
        return None
    if not isinstance(total, dict):
        ctx.erro(prefix, f"total deve ser \"{DESCONHECIDO}\" ou mapa {{{campo}, fonte, prova}}")
        return False
    _chaves(f"{prefix}: total", total, (campo, "fonte", "prova"), ctx.errors)
    ok = True
    valor = total.get(campo)
    inteiro = isinstance(valor, int) and not isinstance(valor, bool)
    if (not _numero(valor) if numero else not inteiro) or valor < minimo:
        tipo = "número" if numero else "inteiro"
        ctx.erro(prefix, f"total.{campo} deve ser {tipo} maior ou igual a {minimo} (recebido {valor!r})")
        ok = False
    fonte = total.get("fonte")
    if fonte not in FONTES:
        ctx.erro(prefix, f"total.fonte deve ser uma de {list(FONTES)} (recebido {fonte!r})")
        ok = False
    elif fonte not in ctx.fontes_ctx:
        ctx.erro(prefix, f"total.fonte {fonte} não está em contexto.fontes")
        ok = False
    if not _is_text(total.get("prova")):
        ctx.erro(prefix, "total.prova ausente ou vazia")
        ok = False
    return valor if ok else False


def _lista_nomeada(prefix, valor, nome_da_lista, ctx):
    """Items of a list of maps with unique `nome`. Invalid elements are reported and dropped."""
    if valor is None:
        return []
    if not isinstance(valor, list):
        ctx.erro(prefix, f"{nome_da_lista} deve ser lista")
        return []
    itens, vistos = [], set()
    for i, item in enumerate(valor, start=1):
        if not isinstance(item, dict) or not _is_text(item.get("nome")):
            ctx.erro(prefix, f"{nome_da_lista}[{i}] deve ser mapa com nome")
            continue
        if item["nome"] in vistos:
            ctx.erro(prefix, f"{nome_da_lista}: nome repetido: {item['nome']!r}")
            continue
        vistos.add(item["nome"])
        itens.append(item)
    return itens


def _validate_componentes(prefix, valor, lista, ctx, video_decide_ausencia):
    """Check a map of components against the catalog list. Returns {key: {source: bool}}."""
    chaves = [c["chave"] for c in lista]
    if not isinstance(valor, dict):
        ctx.erro(prefix, f"componentes deve ser mapa com as chaves {', '.join(chaves)}")
        return {}
    for k in valor:
        if k not in chaves:
            ctx.erro(prefix, f"componente desconhecido: {k}")
    decididos = {}
    for chave in chaves:
        if chave not in valor:
            ctx.erro(prefix, f"componente sem entrada: {chave}")
            continue
        comp = valor[chave]
        if not isinstance(comp, dict):
            ctx.erro(prefix, f"componente {chave} deve ser mapa com fontes")
            continue
        p = f"{prefix}: componente {chave}"
        _chaves(p, comp, ("fontes", "observacao") + _CONFLITO, ctx.errors)
        decididos[chave] = _validate_item(p, comp, ctx, "presente", video_decide_ausencia)
    return decididos


def _validate_unidades(prefix, entrada, bloco, tipo, ctx):
    total = _validate_total(prefix, entrada.get("total"), ctx) if "total" in entrada else False
    if "total" not in entrada:
        ctx.erro(prefix, f"total ausente (use \"{DESCONHECIDO}\" quando nenhuma fonte mostra o total)")
    unidades = _lista_nomeada(prefix, entrada.get("unidades"), "unidades", ctx)
    declarado = entrada.get("total")
    if (
        bloco.get("unidade") in TOTAL_SO_DA_DOCUMENTACAO
        and isinstance(declarado, dict)
        and declarado.get("fonte") in FONTES
        and declarado["fonte"] != "documentacao"
    ):
        ctx.erro(
            prefix,
            f"total.fonte deve ser documentacao (recebido {declarado['fonte']}): só a lista do GDD ou documento "
            "equivalente define os objetivos de aprendizagem, e nenhuma outra fonte mostra quantos são nem que não há "
            f"nenhum; sem essa lista entre as fontes, use total: \"{DESCONHECIDO}\"",
        )
    if total is not None and total is not False:
        if total < len(unidades):
            ctx.erro(prefix, f"total.valor ({total}) é menor que o número de unidades listadas ({len(unidades)})")
        if total == 0 and bloco.get("denominador_zero") is None:
            ctx.erro(prefix, "total.valor não pode ser 0: o catálogo diz que o jogo sempre tem ao menos uma unidade")
    for u in unidades:
        p = f"{prefix}: unidade {u['nome']!r}"
        if tipo == "unidades":
            _chaves(p, u, ("nome", "fontes", "observacao") + _CONFLITO, ctx.errors)
            _validate_item(p, u, ctx, "atende")
        elif tipo == "unidades_com_itens":
            _chaves(p, u, ("nome", "total", "itens", "observacao"), ctx.errors)
            _validate_observacao(p, u, ctx)
            itens = _lista_nomeada(p, u.get("itens"), "itens", ctx)
            if "total" not in u:
                ctx.erro(p, f"total ausente (itens existentes na unidade, ou \"{DESCONHECIDO}\")")
            else:
                t = _validate_total(p, u["total"], ctx, minimo=1)
                if t is not None and t is not False and t < len(itens):
                    ctx.erro(p, f"total.valor ({t}) é menor que o número de itens listados ({len(itens)})")
            for it in itens:
                pi = f"{p}: item {it['nome']!r}"
                _chaves(pi, it, ("nome", "fontes", "observacao") + _CONFLITO, ctx.errors)
                _validate_item(pi, it, ctx, "atende")
        else:
            permitidas = ("nome", "componentes", "observacao") + (("condicao",) if "condicao" in bloco else ())
            _chaves(p, u, permitidas, ctx.errors)
            _validate_observacao(p, u, ctx)
            if u.get("componentes") is None and u.get("condicao") is None:
                continue
            decididos = _validate_componentes(p, u.get("componentes"), bloco["componentes"], ctx, True)
            partes = {k: bool(v) for k, v in decididos.items()}
            if "condicao" in bloco:
                cond = u.get("condicao")
                if cond is None:
                    cond = {}
                if not isinstance(cond, dict):
                    ctx.erro(p, "condicao deve ser mapa com fontes")
                else:
                    _chaves(f"{p}: condicao", cond, ("fontes", "observacao") + _CONFLITO, ctx.errors)
                    partes["condicao"] = bool(_validate_item(f"{p}: condicao", cond, ctx, "atende"))
            sem = [k for k, tem in partes.items() if not tem]
            if sem and len(sem) < len(partes):
                ctx.erro(
                    p,
                    f"sem fonte: {', '.join(sem)}; a unidade só é observada com tudo decidido: decida o que falta "
                    "ou retire as fontes da unidade",
                )


def _validate_tempo(prefix, entrada, ctx):
    tempo = entrada.get("tempo")
    if not isinstance(tempo, dict):
        ctx.erro(prefix, "tempo deve ser mapa (fora_dos_trechos ou declarado, total_do_jogo, trechos)")
        return
    _chaves(f"{prefix}: tempo", tempo, ("fora_dos_trechos", "declarado", "total_do_jogo", "trechos"), ctx.errors)
    bases = (("fora_dos_trechos", "video", 0), ("declarado", "documentacao", 1))
    for campo, fonte, minimo in bases:
        base = tempo.get(campo)
        if base is None:
            continue
        p = f"{prefix}: tempo.{campo}"
        if not isinstance(base, dict):
            ctx.erro(p, "deve ser mapa {segundos, prova}")
            continue
        _chaves(p, base, ("segundos", "prova"), ctx.errors)
        if not _numero(base.get("segundos")) or base["segundos"] < minimo:
            ctx.erro(p, f"segundos deve ser número maior ou igual a {minimo}")
        if not _is_text(base.get("prova")):
            ctx.erro(p, "prova ausente ou vazia")
        if fonte not in ctx.fontes_ctx:
            ctx.erro(p, f"é medida de {fonte}, que não está em contexto.fontes")
    if tempo.get("fora_dos_trechos") is not None and tempo.get("declarado") is not None:
        ctx.erro(
            f"{prefix}: tempo",
            "com vídeo, o tempo total vem de fora_dos_trechos; retire declarado (ele só vale sem vídeo)",
        )
    if "total_do_jogo" not in tempo:
        ctx.erro(f"{prefix}: tempo", f"total_do_jogo ausente (use \"{DESCONHECIDO}\" quando nenhuma fonte mostra o total)")
    else:
        _validate_total(f"{prefix}: tempo.total_do_jogo", tempo["total_do_jogo"], ctx, campo="segundos", minimo=1, numero=True)
    for t in _lista_nomeada(f"{prefix}: tempo", tempo.get("trechos"), "trechos", ctx):
        p = f"{prefix}: trecho {t['nome']!r}"
        _chaves(p, t, ("nome", "fontes", "observacao"), ctx.errors)
        _validate_observacao(p, t, ctx)
        fontes = t.get("fontes")
        if fontes is None:
            continue
        if not isinstance(fontes, dict):
            ctx.erro(p, "fontes deve ser mapa fonte -> {segundos, provas}")
            continue
        for nome, dados in fontes.items():
            _validate_fonte(p, nome, dados, ctx, "segundos", lambda v: _numero(v) and v >= 0, "número de segundos, 0 ou mais")


def _validate_bloco(prefix, entrada, bloco, tipo, ctx, extras=()):
    if tipo == "componentes":
        _chaves(prefix, entrada, ("componentes",) + extras, ctx.errors)
        _validate_componentes(
            prefix, entrada.get("componentes"), bloco["componentes"], ctx, bloco.get("video_decide_ausencia", False)
        )
    elif tipo == "tempo":
        _chaves(prefix, entrada, ("tempo",) + extras, ctx.errors)
        _validate_tempo(prefix, entrada, ctx)
    else:
        _chaves(prefix, entrada, ("total", "unidades") + extras, ctx.errors)
        _validate_unidades(prefix, entrada, bloco, tipo, ctx)


def tem_observacao_de_fonte(valor):
    """True when some item under `valor` has a source, or D10 has a time base: something was observed."""
    if isinstance(valor, dict):
        if isinstance(valor.get("fontes"), dict) and valor["fontes"]:
            return True
        if valor.get("fora_dos_trechos") is not None or valor.get("declarado") is not None:
            return True
        return any(tem_observacao_de_fonte(v) for v in valor.values())
    if isinstance(valor, list):
        return any(tem_observacao_de_fonte(v) for v in valor)
    return False


def _declara_total_zero(valor):
    if isinstance(valor, dict):
        total = valor.get("total")
        if isinstance(total, dict) and total.get("valor") == 0:
            return True
        return any(_declara_total_zero(v) for v in valor.values())
    if isinstance(valor, list):
        return any(_declara_total_zero(v) for v in valor)
    return False


def validate_avaliacao(av, catalog):
    """Return a list of error strings; empty means the evaluation can be calculated."""
    errors = []
    if not isinstance(av, dict):
        return ["avaliacao: documento deve ser mapa"]
    if "criterios" in av and "indicadores" not in av:
        return [
            "avaliacao: arquivo do vygolint 0.4.0 (chave `criterios`, com graus e níveis), que esta versão não lê; "
            "gere o esqueleto com vygolint_scaffold.py e refaça a avaliação por indicadores"
        ]
    fontes_ctx, sala = _validate_cabecalho(av, errors)
    entradas = av.get("indicadores")
    if not isinstance(entradas, dict):
        errors.append("avaliacao: indicadores deve ser mapa id -> entrada")
        return errors
    por_id = indicadores_por_id(catalog)
    for iid in entradas:
        if iid not in por_id:
            errors.append(f"{iid}: indicador inexistente no catálogo")
    for iid, d in por_id.items():
        if iid not in entradas:
            errors.append(f"{iid}: indicador sem entrada")
            continue
        entrada, ind = entradas[iid], d["indicador"]
        if not isinstance(entrada, dict):
            errors.append(f"{iid}: entrada deve ser mapa")
            continue
        aplicavel = d.get("aplicabilidade") is None or sala is True
        if entrada.get("fora_do_contexto") is not None:
            _chaves(iid, entrada, ("fora_do_contexto", "razao"), errors)
            if entrada["fora_do_contexto"] is not True:
                errors.append(f"{iid}: fora_do_contexto deve ser true (ou o campo não aparece)")
            elif d.get("aplicabilidade") is None:
                errors.append(f"{iid}: fora_do_contexto só vale para diretriz com aplicabilidade")
            elif sala is True:
                errors.append(f"{iid}: fora_do_contexto incompatível com contexto.sala_de_aula true")
            if not _is_text(entrada.get("razao")):
                errors.append(f"{iid}: razao obrigatória para fora_do_contexto")
            continue
        if not aplicavel:
            errors.append(
                f"{iid}: a aplicabilidade não é satisfeita ({d['aplicabilidade']}); use fora_do_contexto: true com razao"
            )
            continue
        ctx = _Ctx(ind, fontes_ctx, errors)
        if ind["calculo"] == "media_de_partes":
            _chaves(iid, entrada, ("partes", "observacao"), errors)
            partes = entrada.get("partes")
            chaves = [p["chave"] for p in ind["partes"]]
            if not isinstance(partes, dict):
                errors.append(f"{iid}: partes deve ser mapa com as chaves {', '.join(chaves)}")
                continue
            for k in partes:
                if k not in chaves:
                    errors.append(f"{iid}: parte desconhecida: {k}")
            for chave, bloco, tipo in blocos_do_indicador(ind):
                if not isinstance(partes.get(chave), dict):
                    errors.append(f"{iid}: parte sem entrada: {chave}")
                    continue
                _validate_bloco(f"{iid}: parte {chave}", partes[chave], bloco, tipo, ctx)
        else:
            _, bloco, tipo = blocos_do_indicador(ind)[0]
            _validate_bloco(iid, entrada, bloco, tipo, ctx, extras=("observacao",))
        obs = entrada.get("observacao")
        if obs is not None and not _is_text(obs):
            errors.append(f"{iid}: observacao deve ser texto não vazio")
        elif obs is None and not tem_observacao_de_fonte(entrada) and not _declara_total_zero(entrada):
            errors.append(
                f"{iid}: nenhum item observado; escreva em observacao qual fonte faltou ou o que as fontes não mostraram"
            )
    return errors


def provas_da_avaliacao(av):
    """Yield (indicator id, source, proof text) for every proof in the evaluation, in file order.

    Covers the proofs of the items (`fontes.<fonte>.provas`), of the totals (`total.prova`, with the
    source named in `total.fonte`) and of the time bases of D10 (video for `fora_dos_trechos`,
    documentation for `declarado`). Shapes that do not validate are skipped, not reported.
    """
    entradas = av.get("indicadores") if isinstance(av, dict) else None
    if not isinstance(entradas, dict):
        return
    implicita = {"fora_dos_trechos": "video", "declarado": "documentacao"}

    def andar(valor, fonte=None):
        if isinstance(valor, list):
            for v in valor:
                yield from andar(v)
            return
        if not isinstance(valor, dict):
            return
        prova = valor.get("prova")
        origem = valor.get("fonte") if valor.get("fonte") in FONTES else fonte
        if isinstance(prova, str) and prova.strip() and origem in FONTES:
            yield origem, prova
        fontes = valor.get("fontes")
        if isinstance(fontes, dict):
            for nome in FONTES:
                dados = fontes.get(nome)
                provas = dados.get("provas") if isinstance(dados, dict) else None
                for p in provas if isinstance(provas, list) else ():
                    if isinstance(p, str) and p.strip():
                        yield nome, p
        for chave, v in valor.items():
            if chave != "fontes":
                yield from andar(v, implicita.get(chave))

    for iid in sorted(entradas, key=str):
        for fonte, prova in andar(entradas[iid]):
            yield str(iid), fonte, prova
