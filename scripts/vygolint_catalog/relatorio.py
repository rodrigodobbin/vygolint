"""Render the report of the indicator model: relatorio.md and resultado.yaml (docs/regras.md, sections 9 and 10).

The numbers come from calculo.calcular; the texts of procedures, recommendations and
zero-denominator reasons come from the catalog. Nothing here grades or invents text.
"""

from pathlib import Path

import yaml

from .avaliacao import DESCONHECIDO, FONTES, blocos_do_indicador, indicadores_por_id, load_avaliacao, validate_avaliacao
from .calculo import FRASE_DENOMINADOR_ZERO, calcular, descrever_cobertura, descrever_contagem, pct
from .render_indicadores import CLAUSULA

RODAPE = (
    "Gerado pelo vygolint (https://github.com/rodrigodobbin/vygolint), de Rodrigo Dobbin Fellows. "
    "Indicadores, definições e recomendações são do vygolint; o texto das diretrizes é de Carvalho (2020)."
)
GENERATED = "<!-- ARQUIVO GERADO por scripts/vygolint_report.py a partir de avaliacao.yaml. Não edite à mão. -->"
NOME_FONTE = {"codigo": "Código", "documentacao": "Documentação", "video": "Vídeo"}
NOME_VIA = {"documentacao": "Documentação", "design": "Design", "codigo": "Código"}
LEITURA = {
    "faz": "o jogo faz",
    "faz_no_que_vimos": "faz no que vimos: confirmar com mais fontes",
    "nao_faz": "o jogo não faz: é o que mudar",
    "quase_nao_vimos": "quase não vimos: falta fonte, não necessariamente recurso",
}
DECIDIDO_POR = {
    "codigo": "vale o código",
    "justificativa": "justificativa do avaliador",
    "desempate_de_duracao": "desempate de duração de D10 (código, depois documentação, depois vídeo)",
}
_RESULTADO = {
    "atende": {True: "atende", False: "não atende"},
    "presente": {True: "presente", False: "ausente"},
}


def rotulo_leitura(r):
    """Reading of an indicator or part: the quadrant, or the label that replaces it."""
    if r["estado"] == "fora_do_contexto":
        return "fora do contexto"
    if r["estado"] == "denominador_zero":
        return f"denominador zero: {LEITURA['nao_faz']}"
    if r["estado"] == "sem_evidencia":
        return "sem evidência"
    return LEITURA[r["leitura"]]


def _titulo(r):
    return f"{r['id']} — {r['nome']}"


def _medida(r):
    """'50% (1 de 2), cobertura 20% (2 de 10)' of an indicator or part."""
    if r["estado"] == "fora_do_contexto":
        return "fora do contexto"
    return f"{pct(r['valor'])} ({descrever_contagem(r)}), cobertura {descrever_cobertura(r)}"


def _valor_de_fonte(campo, valor):
    if campo == "segundos":
        return f"{valor:g} s"
    return _RESULTADO[campo][valor]


NOTA_VISTOS_SEM_TOTAL = (
    "Nos indicadores da coluna «Itens vistos, total desconhecido», as fontes mostraram itens e nenhuma mostrou "
    "quantos existem. A cobertura deles conta 0 (docs/regras.md, 3.2); isso não quer dizer que nada foi visto."
)


def _perfil(res):
    linhas = [
        "## 2. Perfil",
        "",
        "Os 12 índices de categoria, cada um com a sua cobertura. Não há índice geral do jogo nem nível. "
        "Valor e cobertura são lidos juntos, com corte em 50% (docs/regras.md, seção 8).",
        "",
        "| Categoria | Índice | Cobertura | Indicadores | Itens vistos, total desconhecido | Leitura |",
        "|---|---|---|---|---|---|",
    ]
    for c in res["categorias"].values():
        if c["indice"] is None:
            linhas.append(f"| {c['nome']} | — | — | 0 | — | nenhum indicador no contexto |")
        else:
            linhas.append(
                f"| {c['nome']} | {pct(c['indice'])} | {pct(c['cobertura'])} | {c['calculados']} | "
                f"{', '.join(c['vistos_sem_total']) or '—'} | {LEITURA[c['leitura']]} |"
            )
    linhas.append("")
    if any(c["vistos_sem_total"] for c in res["categorias"].values()):
        linhas += [NOTA_VISTOS_SEM_TOTAL, ""]
    return linhas


def _linha_indicador(rotulo, nome, r):
    if r["estado"] == "fora_do_contexto":
        return f"| {rotulo} | {nome} | — | — | — | fora do contexto |"
    return (
        f"| {rotulo} | {nome} | {pct(r['valor'])} | {descrever_contagem(r)} | {descrever_cobertura(r)} "
        f"| {rotulo_leitura(r)} |"
    )


def _por_categoria(res):
    linhas = ["## 3. Indicadores por categoria", ""]
    for c in res["categorias"].values():
        if c["indice"] is None:
            linhas.append(f"### {c['nome']}")
        else:
            linhas.append(f"### {c['nome']} — índice {pct(c['indice'])}, cobertura {pct(c['cobertura'])}")
        linhas += ["", "| ID | Indicador | Valor | Contagem | Cobertura | Leitura |", "|---|---|---|---|---|---|"]
        notas = []
        for iid in c["indicadores"]:
            r = res["indicadores"][iid]
            linhas.append(_linha_indicador(iid, r["nome"], r))
            for p in r["partes"]:
                linhas.append(_linha_indicador("", f"↳ {p['nome']}", p))
            for bloco in r["partes"] or [r]:
                if bloco["estado"] == "denominador_zero" and bloco["motivo"]:
                    de = f"{iid}, {bloco['nome']}" if r["partes"] else iid
                    notas.append(f"- {de}: denominador zero. {bloco['motivo']}.")
        linhas.append("")
        if notas:
            linhas += notas + [""]
    return linhas


def _o_que_mudar(res, por_id):
    linhas = [
        "## 4. O que mudar",
        "",
        "Indicadores com valor abaixo de 100% e alguma evidência, começando pelos de valor baixo e cobertura alta. "
        "Entra aqui o indicador de denominador zero: as fontes mostram que o jogo não tem o que ele conta. "
        "As recomendações são as do catálogo.",
        "",
    ]
    if not res["o_que_mudar"]:
        return linhas + ["Nenhum indicador com evidência ficou abaixo de 100%.", ""]
    for m in res["o_que_mudar"]:
        r = res["indicadores"][m["id"]]
        linhas += [
            f"#### {_titulo(r)} — {_medida(r)}",
            "",
            f"**O que mede.** {por_id[m['id']]['indicador']['enunciado']}",
            "",
            f"- Leitura: {rotulo_leitura(r)}",
        ]
        if m["nao_atendem"]:
            linhas.append("- Não atendem:")
            linhas += [f"  - {t}" for t in m["nao_atendem"]]
        if m["denominador_zero"]:
            partes = [n for n in m["denominador_zero"] if n and r["partes"]]
            onde = f" (parte{'s' if len(partes) > 1 else ''}: {', '.join(partes)})" if partes else ""
            linhas.append(f"- Denominador zero{onde}: {FRASE_DENOMINADOR_ZERO}")
        linhas += [f"- {NOME_VIA[v]}: {t}" for v, t in m["vias"]]
        linhas.append("")
    return linhas


def linhas_do_caso(bloco):
    """Texts of one block of "Para avaliar" (docs/regras.md, section 8)."""
    prefixo = f"{bloco['parte']}: " if bloco["parte"] else ""
    caso = bloco["caso"]
    if caso == "cobertura_zero":
        linhas = [f"{prefixo}Nenhum item observado: o valor 0% vem da falta de evidência, e não do jogo."]
    elif caso == "total_desconhecido" and bloco["contado"] == "tempo":
        linhas = [f"{prefixo}Tempo total do jogo desconhecido: nenhuma fonte usada mostra a duração do jogo inteiro."]
    elif caso == "total_desconhecido":
        linhas = [
            f"{prefixo}{bloco['vistos']:g} {bloco['contado']} com resultado, total desconhecido: entregar código ou "
            f"documentação para contar {'os' if bloco['contado'] == 'itens' else 'as'} {bloco['contado']}."
        ]
    else:
        linhas = [f"{prefixo}Cobertura parcial: parte dos itens não foi vista."]
    if bloco["nao_vistos"]:
        linhas.append(f"{prefixo}Não vistos: {'; '.join(bloco['nao_vistos'])}.")
    if bloco["nao_listados"]:
        linhas.append(f"{prefixo}Existentes e não listados na avaliação: {bloco['nao_listados']}.")
    return linhas


def _para_avaliar(res):
    linhas = [
        "## 5. Para avaliar",
        "",
        "Indicadores com cobertura abaixo de 100%: o que falta para avaliá-los. O que cada fonte precisa mostrar é o "
        "procedimento do catálogo.",
        "",
    ]
    if not res["para_avaliar"]:
        return linhas + ["Todos os indicadores têm cobertura de 100%.", ""]
    for a in res["para_avaliar"]:
        r = res["indicadores"][a["id"]]
        linhas += [f"#### {_titulo(r)} — {_medida(r)}", ""]
        for bloco in a["blocos"]:
            linhas += [f"- {t}" for t in linhas_do_caso(bloco)]
        if r["observacao"]:
            linhas.append(f"- Observação do avaliador: {r['observacao']}")
        if a["fontes_que_faltam"]:
            for f in a["fontes_que_faltam"]:
                linhas.append(f"- Fonte que falta: {NOME_FONTE[f['fonte']].lower()}. O que ela precisa mostrar: {f['procedimento']}")
        else:
            linhas.append(
                "- As fontes que o indicador aceita já foram usadas; falta o que elas não mostraram (outra gravação, "
                "outra sessão ou documento mais completo)."
            )
        linhas.append("")
    return linhas


def descrever_conflito(c):
    """One conflict between sources as text: what each source says, what was adopted and who decided."""
    campo = c["campo"]
    partes = [
        f"{NOME_FONTE[f].lower()}: {_valor_de_fonte(campo, c['fontes'][f])}" for f in FONTES if f in c["fontes"]
    ]
    adotado = _valor_de_fonte(campo, c["adotado"])
    onde = f"{c['parte']}, " if c["parte"] else ""
    texto = f"{c['indicador']}, {onde}{c['item']}: {'; '.join(partes)}. Adotado: {adotado} ({DECIDIDO_POR[c['decidido_por']]})."
    if c["justificativa"]:
        texto += f" Justificativa: {c['justificativa']}"
    return texto


def _conflitos(res):
    linhas = [
        "## 6. Fontes em conflito",
        "",
        "Itens em que duas fontes deram resultados diferentes. Código vale contra vídeo e documentação; entre vídeo e documentação, vale o resultado que o avaliador adotou "
        "e justificou.",
        "",
    ]
    if not res["conflitos"]:
        return linhas + ["Nenhuma divergência entre as fontes usadas.", ""]
    return linhas + [f"- {descrever_conflito(c)}" for c in res["conflitos"]] + [""]


def descrever_aviso(a):
    alvos = " e ".join(a["grupo"])
    verbo = "valem" if len(a["grupo"]) > 1 else "vale"
    return (
        f"{a['id']} tem valor {pct(a['valor'])} e {alvos} {verbo} 0%: o primeiro pressupõe valor maior que 0 em "
        "ao menos um dos outros. Confira as contagens; o aviso não muda valor."
    )


def _avisos(res):
    linhas = ["## 7. Avisos de consistência e indicadores fora do contexto", ""]
    if not res["avisos"] and not res["fora_do_contexto"]:
        return linhas + ["Nenhum aviso e nenhum indicador fora do contexto.", ""]
    linhas += [f"- Aviso: {descrever_aviso(a)}" for a in res["avisos"]]
    for iid in res["fora_do_contexto"]:
        r = res["indicadores"][iid]
        linhas.append(f"- {_titulo(r)}: fora do contexto, não calculado e fora do índice da categoria. Razão: {r['razao']}")
    return linhas + [""]


def _fontes_md(item, campo, recuo):
    linhas = [f"{recuo}- Observação do avaliador: {item['observacao']}"] if item.get("observacao") else []
    fontes = item.get("fontes") or {}
    for f in FONTES:
        dados = fontes.get(f)
        if not dados:
            continue
        linhas.append(f"{recuo}- {NOME_FONTE[f]} ({_valor_de_fonte(campo, dados[campo])}):")
        linhas += [f"{recuo}  - {p}" for p in dados["provas"]]
        if dados.get("observacao"):
            linhas.append(f"{recuo}  - Observação: {dados['observacao']}")
    if item.get("justificativa_conflito"):
        adotado = _RESULTADO[campo][item["resultado_adotado"]]
        linhas.append(f"{recuo}- Conflito entre vídeo e documentação: adotado \"{adotado}\". {item['justificativa_conflito']}")
    return linhas


def _total_md(total, recuo, rotulo="Total", campo="valor"):
    if total == DESCONHECIDO or total is None:
        return [f"{recuo}- {rotulo}: desconhecido"]
    unidade = " s" if campo == "segundos" else ""
    return [f"{recuo}- {rotulo}: {total[campo]:g}{unidade} ({NOME_FONTE[total['fonte']].lower()}): {total['prova']}"]


def _estado_item(i, campo="atende"):
    if not i["observado"]:
        return "não observado"
    if i.get("valor") is not None:
        return pct(i["valor"])
    return _RESULTADO[campo][i["atende"]]


def _provas_do_bloco(entrada, tipo, r, recuo=""):
    """Proof lines of one calculation block, from its entry in avaliacao.yaml and its calculated result."""
    linhas = []
    if tipo == "tempo":
        tempo = entrada["tempo"]
        if tempo.get("fora_dos_trechos"):
            b = tempo["fora_dos_trechos"]
            linhas.append(f"{recuo}- Tempo gravado fora dos trechos passivos: {b['segundos']:g} s (vídeo): {b['prova']}")
        if tempo.get("declarado"):
            b = tempo["declarado"]
            linhas.append(f"{recuo}- Duração declarada das partes descritas: {b['segundos']:g} s (documentação): {b['prova']}")
        linhas += _total_md(tempo.get("total_do_jogo"), recuo, "Tempo total do jogo", "segundos")
        for t, i in zip(tempo.get("trechos") or [], r["itens"]):
            estado = f"{i['segundos']:g} s" if i["observado"] else "comprimento não determinado"
            linhas.append(f"{recuo}- Trecho passivo {t['nome']}: {estado}")
            linhas += _fontes_md(t, "segundos", recuo + "  ")
        return linhas
    if tipo == "componentes":
        for i in r["itens"]:
            comp = entrada["componentes"][i["nome"]]
            linhas.append(f"{recuo}- Componente `{i['nome']}` ({i['texto']}): {_estado_item(i, 'presente').replace('observado', 'decidido')}")
            linhas += _fontes_md(comp, "presente", recuo + "  ")
        return linhas
    linhas += _total_md(entrada.get("total"), recuo)
    for u, i in zip(entrada.get("unidades") or [], r["itens"]):
        linhas.append(f"{recuo}- {u['nome']}: {_estado_item(i).replace('observado', 'observada')}")
        if tipo == "unidades":
            linhas += _fontes_md(u, "atende", recuo + "  ")
        elif tipo == "unidades_com_itens":
            if u.get("observacao"):
                linhas.append(f"{recuo}  - Observação do avaliador: {u['observacao']}")
            linhas += _total_md(u.get("total"), recuo + "  ", "Itens existentes")
            for it, s in zip(u.get("itens") or [], i["itens"]):
                linhas.append(f"{recuo}  - {it['nome']}: {_estado_item(s)}")
                linhas += _fontes_md(it, "atende", recuo + "    ")
        else:
            if u.get("observacao"):
                linhas.append(f"{recuo}  - Observação do avaliador: {u['observacao']}")
            for s in i["itens"]:
                comp = (u.get("componentes") or {}).get(s["nome"]) or {}
                linhas.append(f"{recuo}  - Componente `{s['nome']}`: {_estado_item(s, 'presente').replace('observado', 'decidido')}")
                linhas += _fontes_md(comp, "presente", recuo + "    ")
            if u.get("condicao") is not None and (u["condicao"].get("fontes") or {}):
                linhas.append(f"{recuo}  - Condição: {'satisfeita' if i['condicao'] else 'não satisfeita'}")
                linhas += _fontes_md(u["condicao"], "atende", recuo + "    ")
    return linhas


def _provas(res, av, por_id):
    linhas = ["## 8. Provas por indicador", ""]
    for iid, r in res["indicadores"].items():
        entrada = av["indicadores"][iid]
        linhas.append(f"### {_titulo(r)} — {_medida(r)}")
        if r["estado"] == "fora_do_contexto":
            linhas += [f"- Razão: {r['razao']}", ""]
            continue
        if r["observacao"]:
            linhas.append(f"- Observação: {r['observacao']}")
        blocos = blocos_do_indicador(por_id[iid]["indicador"])
        if r["partes"]:
            for (chave, _, tipo), p in zip(blocos, r["partes"]):
                linhas.append(f"- {p['nome']} — {_medida(p)}")
                linhas += _provas_do_bloco(entrada["partes"][chave], tipo, p, "  ")
        else:
            linhas += _provas_do_bloco(entrada, blocos[0][2], r)
        linhas.append("")
    return linhas


def render_relatorio(res, av, catalog):
    ctx = av["contexto"]
    por_id = indicadores_por_id(catalog)
    fontes = ", ".join(NOME_FONTE[f].lower() for f in ctx["fontes"])
    linhas = [
        GENERATED,
        f"# Relatório vygolint — {av['jogo']}",
        "",
        f"- Data: {av['data']}",
        f"- Avaliador: {av['avaliador']}",
        f"- Aplicado em sala de aula: {'sim' if ctx['sala_de_aula'] else 'não'}",
        f"- Fontes de evidência: {fontes}",
        "",
        "## 1. Cláusula",
        "",
        f"> {CLAUSULA}",
        "",
    ]
    linhas += _perfil(res)
    linhas += _por_categoria(res)
    linhas += _o_que_mudar(res, por_id)
    linhas += _para_avaliar(res)
    linhas += _conflitos(res)
    linhas += _avisos(res)
    linhas += _provas(res, av, por_id)
    while linhas and linhas[-1] == "":
        linhas.pop()
    linhas += ["", "---", "", RODAPE]
    return "\n".join(linhas).rstrip() + "\n"


def _n(valor):
    """Number as it is written to resultado.yaml: 0 to 1 with four decimals; counts stay integers."""
    return round(valor, 4) if isinstance(valor, float) else valor


_CAMPOS_RESULTADO = ("estado", "valor", "cobertura", "numerador", "denominador", "observados", "existentes", "total_desconhecido")


def _resultado_do_bloco(r):
    return {c: _n(r[c]) for c in _CAMPOS_RESULTADO}


def render_resultado(res, av):
    """resultado.yaml: numbers from 0 to 1 per indicator and per category, conflicts and consistency warnings."""
    indicadores = {}
    for iid, r in res["indicadores"].items():
        if r["estado"] == "fora_do_contexto":
            indicadores[iid] = {"categoria": r["categoria"], "estado": r["estado"], "razao": r["razao"]}
            continue
        doc = {"categoria": r["categoria"], **_resultado_do_bloco(r), "leitura": r["leitura"]}
        if r["partes"]:
            doc["partes"] = {p["chave"]: _resultado_do_bloco(p) for p in r["partes"]}
        por_justificativa = [
            (f"{c['parte']}: " if c["parte"] else "") + c["item"]
            for c in r["conflitos"] if c["decidido_por"] == "justificativa"
        ]
        if por_justificativa:
            doc["decididos_por_justificativa"] = por_justificativa
        indicadores[iid] = doc
    doc = {
        "jogo": av["jogo"],
        "data": str(av["data"]),
        "avaliador": av["avaliador"],
        "modelo": "indicadores",
        "indicadores": indicadores,
        "categorias": {
            chave: {
                "nome": c["nome"], "indice": _n(c["indice"]), "cobertura": _n(c["cobertura"]),
                "indicadores": c["calculados"], "com_itens_vistos_e_total_desconhecido": len(c["vistos_sem_total"]),
            }
            for chave, c in res["categorias"].items()
        },
        "conflitos": [
            {
                "indicador": c["indicador"], "parte": c["parte"], "item": c["item"], "campo": c["campo"],
                "fontes": dict(c["fontes"]),
                "adotado": c["adotado"], "decidido_por": c["decidido_por"], "justificativa": c["justificativa"],
            }
            for c in res["conflitos"]
        ],
        "avisos_de_consistencia": [{"indicador": a["id"], "depende_de": list(a["grupo"])} for a in res["avisos"]],
    }
    return yaml.safe_dump(doc, allow_unicode=True, sort_keys=False)


def resumo_do_perfil(res):
    """One line for the command line: how many indicators were calculated and how many have no evidence."""
    estados = [r["estado"] for r in res["indicadores"].values()]
    partes = [f"{estados.count('calculado')} indicadores calculados"]
    for estado, rotulo in (
        ("sem_evidencia", "sem evidência"), ("denominador_zero", "com denominador zero"),
        ("fora_do_contexto", "fora do contexto"),
    ):
        if estados.count(estado):
            partes.append(f"{estados.count(estado)} {rotulo}")
    return ", ".join(partes)


def build_relatorio(avaliacao_path, catalog_dir, out_dir, strict=False, warnings=None, bases=None, resultado=None):
    """Return errors; on success writes relatorio.md, relatorio.html and resultado.yaml into out_dir.

    Proof lint findings (lint.py) are appended to `warnings` when a list is given. They do not block
    the report unless `strict` is true, in which case they are returned as errors and nothing is
    written. `bases` are the folders cited paths are tried against (default: the folder of the
    evaluation, its parent and the current directory). `resultado`, when a dict is given, receives
    the calculated result under the key "res".
    """
    from .indicadores import load_indicadores
    from .lint import lint_avaliacao
    from .relatorio_html import render_relatorio_html

    avaliacao_path = Path(avaliacao_path)
    out_dir = Path(out_dir)
    catalog, errors = load_indicadores(catalog_dir)
    if errors:
        return errors
    try:
        av = load_avaliacao(avaliacao_path)
    except OSError as exc:
        return [f"{avaliacao_path.name}: não foi possível ler o arquivo: {exc}"]
    except (yaml.YAMLError, ValueError) as exc:
        return [f"{avaliacao_path.name}: YAML inválido: {exc}"]
    errors = validate_avaliacao(av, catalog)
    if errors:
        return errors
    if bases is None:
        pasta = avaliacao_path.resolve().parent
        bases = list(dict.fromkeys([pasta, pasta.parent, Path.cwd()]))
    avisos = lint_avaliacao(av, bases, pasta=avaliacao_path.resolve().parent)
    if warnings is not None:
        warnings.extend(avisos)
    if strict and avisos:
        return avisos
    res = calcular(av, catalog)
    if resultado is not None:
        resultado["res"] = res
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "relatorio.md").write_text(render_relatorio(res, av, catalog), encoding="utf-8")
    (out_dir / "relatorio.html").write_text(render_relatorio_html(res, av, catalog), encoding="utf-8")
    (out_dir / "resultado.yaml").write_text(render_resultado(res, av), encoding="utf-8")
    return []
