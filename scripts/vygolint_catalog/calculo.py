"""Calculate indicators, coverage, category indices and the profile from a validated avaliacao.yaml.

Applies docs/regras.md, sections 2 to 8. Pure functions, no I/O. The input must have passed
avaliacao.validate_avaliacao; nothing here checks shapes again.

Each indicator comes out with:

    estado       calculado | sem_evidencia | denominador_zero | fora_do_contexto
    valor        observed items that meet ÷ observed items, 0 to 1 (0 when nothing was observed)
    cobertura    observed items ÷ existing items, 0 to 1 (0 when the total is unknown; 1 when a
                 source shows that the game has no unit at all: the whole denominator was seen)
    numerador, denominador, observados, existentes, total_desconhecido
    leitura      quadrant of section 8: faz | faz_no_que_vimos | nao_faz | quase_nao_vimos
"""

from .avaliacao import DESCONHECIDO, FONTES, blocos_do_indicador, fontes_aceitas, indicadores_por_id

CORTE = 0.5
_VIAS = ("documentacao", "design", "codigo")
_ORDEM_LEITURA = {"nao_faz": 0, "quase_nao_vimos": 1, "faz": 2, "faz_no_que_vimos": 3}


def pct(valor):
    """0.72 -> '72%'. Half rounds up."""
    return f"{int(valor * 100 + 0.5)}%"


def leitura(valor, cobertura):
    """Quadrant of docs/regras.md, section 8. 0.5 counts as high."""
    if valor >= CORTE:
        return "faz" if cobertura >= CORTE else "faz_no_que_vimos"
    return "nao_faz" if cobertura >= CORTE else "quase_nao_vimos"


def resolver(item, campo):
    """Result of an item from its sources: (True | False | None when not observed, conflict or None).

    Code decides against video and documentation. Video against documentation, with no code, is
    decided by the evaluator (`resultado_adotado`, with `justificativa_conflito`).
    """
    fontes = item.get("fontes") or {}
    valores = {f: fontes[f][campo] for f in FONTES if f in fontes}
    if not valores:
        return None, None
    if len(set(valores.values())) == 1:
        return next(iter(valores.values())), None
    if "codigo" in valores:
        adotado, por, justificativa = valores["codigo"], "codigo", None
    else:
        adotado, por, justificativa = item["resultado_adotado"], "justificativa", item["justificativa_conflito"]
    return adotado, {
        "campo": campo, "fontes": valores, "adotado": adotado, "decidido_por": por, "justificativa": justificativa,
    }


def _total(entrada, campo="valor"):
    total = entrada.get("total")
    return None if total == DESCONHECIDO or total is None else total[campo]


def _vazio(forma):
    return {
        "forma": forma, "estado": "sem_evidencia", "valor": 0.0, "cobertura": 0.0, "numerador": 0, "denominador": 0,
        "observados": 0, "existentes": None, "total_desconhecido": False, "itens": [], "nao_listados": 0,
        "conflitos": [], "motivo": None,
    }


def _fechar(r, numerador, denominador, observados, existentes):
    """Fill value and coverage of a block that has a known count of observed items."""
    r["numerador"], r["denominador"] = numerador, denominador
    r["observados"], r["existentes"] = observados, existentes
    if denominador:
        r["estado"] = "calculado"
        r["valor"] = numerador / denominador
    if existentes is None:
        r["total_desconhecido"] = True
    elif existentes:
        r["cobertura"] = min(1.0, observados / existentes)
    return r


def _zero(r, bloco):
    """A source shows the game has no unit: value 0, and coverage 1 because the whole denominator was seen."""
    r["estado"] = "denominador_zero"
    r["cobertura"] = 1.0
    r["existentes"] = 0
    r["motivo"] = bloco.get("denominador_zero")
    return r


def _calc_unidades(entrada, bloco):
    r = _vazio("unidades")
    existentes = _total(entrada)
    if existentes == 0:
        return _zero(r, bloco)
    atendem = observadas = 0
    for u in entrada.get("unidades") or []:
        res, conflito = resolver(u, "atende")
        if conflito:
            r["conflitos"].append(dict(conflito, item=u["nome"]))
        r["itens"].append({"nome": u["nome"], "observado": res is not None, "atende": res})
        if res is not None:
            observadas += 1
            atendem += 1 if res else 0
    if existentes is not None:
        r["nao_listados"] = existentes - len(r["itens"])
    return _fechar(r, atendem, observadas, observadas, existentes)


def _resolver_componentes(valor, lista, conflitos, rotulo=""):
    itens = []
    for c in lista:
        res, conflito = resolver((valor or {}).get(c["chave"]) or {}, "presente")
        if conflito:
            conflitos.append(dict(conflito, item=f"{rotulo}componente {c['chave']}"))
        itens.append({"nome": c["chave"], "texto": c["texto"], "observado": res is not None, "atende": res})
    return itens


def _calc_componentes(entrada, bloco):
    r = _vazio("componentes")
    r["itens"] = _resolver_componentes(entrada.get("componentes"), bloco["componentes"], r["conflitos"])
    decididos = [i for i in r["itens"] if i["observado"]]
    presentes = sum(1 for i in decididos if i["atende"])
    return _fechar(r, presentes, len(decididos), len(decididos), len(r["itens"]))


def _calc_unidades_com_itens(entrada, bloco):
    """Mean, per unit, of (items that meet ÷ items observed). Coverage counts items, over all units."""
    r = _vazio("media_por_unidade")
    r["cobertura_por"] = "itens"
    existentes = _total(entrada)
    if existentes == 0:
        return _zero(r, bloco)
    unidades = entrada.get("unidades") or []
    soma, vistas, itens_vistos, itens_existentes = 0.0, 0, 0, 0
    total_conhecido = existentes is not None and existentes == len(unidades)
    for u in unidades:
        atendem = observados = 0
        detalhe = []
        for it in u.get("itens") or []:
            res, conflito = resolver(it, "atende")
            if conflito:
                r["conflitos"].append(dict(conflito, item=f"{u['nome']} › {it['nome']}"))
            detalhe.append({"nome": it["nome"], "observado": res is not None, "atende": res})
            if res is not None:
                observados += 1
                atendem += 1 if res else 0
        do_ponto = _total(u)
        if do_ponto is None:
            total_conhecido = False
        else:
            itens_existentes += do_ponto
        itens_vistos += observados
        valor = atendem / observados if observados else None
        if observados:
            vistas += 1
            soma += valor
        r["itens"].append({
            "nome": u["nome"], "observado": bool(observados), "valor": valor, "numerador": atendem,
            "denominador": observados, "existentes": do_ponto, "itens": detalhe,
        })
    if existentes is not None:
        r["nao_listados"] = existentes - len(unidades)
    return _fechar(r, soma, vistas, itens_vistos, itens_existentes if total_conhecido else None)


def _calc_unidades_com_componentes(entrada, bloco):
    """Mean, per unit, of (components present ÷ components of the list), times the condition when there is one."""
    r = _vazio("media_por_unidade")
    existentes = _total(entrada)
    if existentes == 0:
        return _zero(r, bloco)
    lista = bloco["componentes"]
    soma, vistas = 0.0, 0
    for u in entrada.get("unidades") or []:
        rotulo = f"{u['nome']} › "
        comps = _resolver_componentes(u.get("componentes"), lista, r["conflitos"], rotulo)
        condicao = None
        if "condicao" in bloco:
            condicao, conflito = resolver(u.get("condicao") or {}, "atende")
            if conflito:
                r["conflitos"].append(dict(conflito, item=f"{rotulo}condição"))
        observada = all(c["observado"] for c in comps) and ("condicao" not in bloco or condicao is not None)
        valor = None
        presentes = sum(1 for c in comps if c["atende"])
        if observada:
            valor = presentes / len(lista) * (1 if condicao is not False else 0)
            vistas += 1
            soma += valor
        r["itens"].append({
            "nome": u["nome"], "observado": observada, "valor": valor, "numerador": presentes,
            "denominador": len(lista), "condicao": condicao, "itens": comps,
        })
    if existentes is not None:
        r["nao_listados"] = existentes - len(r["itens"])
    return _fechar(r, soma, vistas, vistas, existentes)


_DESEMPATE = ("codigo", "documentacao", "video")


def _calc_tempo(entrada, bloco):
    """D10: active time ÷ total time of the evaluated parts; coverage is that total ÷ the game's total time."""
    r = _vazio("tempo")
    tempo = entrada.get("tempo") or {}
    passivo = 0.0
    for t in tempo.get("trechos") or []:
        fontes = t.get("fontes") or {}
        medidas = {f: fontes[f]["segundos"] for f in _DESEMPATE if f in fontes}
        adotada = next(iter(medidas), None)
        segundos = medidas.get(adotada)
        if len(medidas) > 1 and max(medidas.values()) - min(medidas.values()) >= 1:
            r["conflitos"].append({
                "campo": "segundos", "fontes": medidas, "adotado": segundos, "decidido_por": "desempate_de_duracao",
                "justificativa": None, "item": f"trecho {t['nome']}",
            })
        r["itens"].append({
            "nome": t["nome"], "observado": segundos is not None, "atende": False if segundos is not None else None,
            "segundos": segundos, "fonte": adotada,
        })
        passivo += segundos or 0
    do_jogo = _total({"total": tempo.get("total_do_jogo")}, "segundos")
    if tempo.get("fora_dos_trechos") is not None:
        ativo = float(tempo["fora_dos_trechos"]["segundos"])
        total = ativo + passivo
    elif tempo.get("declarado") is not None:
        total = float(tempo["declarado"]["segundos"])
        ativo = max(0.0, total - passivo)
    else:
        r["existentes"] = do_jogo
        r["total_desconhecido"] = do_jogo is None
        return r
    return _fechar(r, ativo, total, total, do_jogo)


_CALC = {
    "unidades": _calc_unidades,
    "componentes": _calc_componentes,
    "tempo": _calc_tempo,
    "unidades_com_itens": _calc_unidades_com_itens,
    "unidades_com_componentes": _calc_unidades_com_componentes,
}


def calcular_indicador(d, entrada):
    """Result of one indicator from its catalog file `d` and its entry in avaliacao.yaml."""
    ind = d["indicador"]
    base = {"id": d["id"], "nome": ind["nome"], "categoria": d["categoria"], "calculo": ind["calculo"]}
    if entrada.get("fora_do_contexto"):
        return dict(
            base, estado="fora_do_contexto", valor=None, cobertura=None, leitura=None, razao=entrada["razao"],
            conflitos=[], partes=[], itens=[], observacao=None,
        )
    blocos = blocos_do_indicador(ind)
    if ind["calculo"] != "media_de_partes":
        _, bloco, tipo = blocos[0]
        r = dict(base, **_CALC[tipo](entrada, bloco), partes=[])
    else:
        partes = []
        for chave, bloco, tipo in blocos:
            p = _CALC[tipo](entrada["partes"][chave], bloco)
            partes.append(dict(p, chave=chave, nome=bloco["nome"], leitura=leitura(p["valor"], p["cobertura"])))
        estados = {p["estado"] for p in partes}
        estado = next(iter(estados)) if len(estados) == 1 else "calculado"
        r = dict(
            base, forma="partes", estado=estado,
            valor=sum(p["valor"] for p in partes) / len(partes),
            cobertura=sum(p["cobertura"] for p in partes) / len(partes),
            numerador=sum(p["valor"] for p in partes), denominador=len(partes),
            observados=None, existentes=None,
            total_desconhecido=any(p["total_desconhecido"] for p in partes),
            itens=[], nao_listados=0, motivo=None, partes=partes,
            conflitos=[dict(c, parte=p["nome"]) for p in partes for c in p["conflitos"]],
        )
    r["observacao"] = entrada.get("observacao")
    r["leitura"] = leitura(r["valor"], r["cobertura"])
    for c in r["conflitos"]:
        c.setdefault("parte", None)
        c["indicador"] = d["id"]
    return r


def vias_para(fontes_ctx, recomendacao):
    """Recommendation vias for the evidence available (docs/regras.md, section 9, item 4)."""
    if "codigo" in fontes_ctx:
        escolhidas = ["codigo"]
    else:
        escolhidas = ["design"]
        if "documentacao" in fontes_ctx:
            escolhidas.insert(0, "documentacao")
        if "video" in fontes_ctx:
            escolhidas.append("codigo")
    uteis = [v for v in _VIAS if v in escolhidas and recomendacao.get(v)]
    if not uteis:
        uteis = [v for v in _VIAS if recomendacao.get(v)]
    return [(v, recomendacao[v]) for v in uteis]


def hms(segundos):
    """Seconds as hh:mm:ss."""
    s = int(segundos + 0.5)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def descrever_contagem(r):
    """Numerator and denominator of an indicator or part, as the report prints them beside the percentage."""
    if r["estado"] == "denominador_zero":
        return "denominador zero"
    if r["estado"] == "sem_evidencia":
        return "nenhum item observado"
    if r["forma"] == "partes":
        return f"média de {r['denominador']} partes"
    if r["forma"] == "tempo":
        return f"{hms(r['numerador'])} de {hms(r['denominador'])}"
    if r["forma"] == "media_por_unidade":
        n = r["denominador"]
        return f"média de {n} unidade{'s' if n != 1 else ''}"
    return f"{r['numerador']} de {r['denominador']}"


def descrever_cobertura(r):
    """Coverage of an indicator or part with its count: '30% (3 de 10)' or the unknown-total note."""
    if r["estado"] == "denominador_zero":
        return f"{pct(r['cobertura'])} (nenhuma unidade existe)"
    if r["forma"] == "partes":
        return f"{pct(r['cobertura'])} (média das partes)"
    if r["forma"] == "tempo":
        if r["total_desconhecido"]:
            vistos = f"{hms(r['observados'])} vistos, " if r["observados"] else ""
            return f"{pct(r['cobertura'])} ({vistos}total do jogo desconhecido)"
        return f"{pct(r['cobertura'])} ({hms(r['observados'])} de {hms(r['existentes'])})"
    if r["total_desconhecido"]:
        n = r["observados"]
        if not n:
            return f"{pct(r['cobertura'])} (total desconhecido)"
        return f"{pct(r['cobertura'])} ({n} {_nome_item(r, n)} vist{_genero(r)}{'s' if n != 1 else ''}, total desconhecido)"
    return f"{pct(r['cobertura'])} ({r['observados']} de {r['existentes']})"


def _nome_item(r, n):
    if r["forma"] == "componentes":
        return "componente" if n == 1 else "componentes"
    if r.get("cobertura_por") == "itens":
        return "item" if n == 1 else "itens"
    return "unidade" if n == 1 else "unidades"


def _genero(r):
    return "a" if _nome_item(r, 1) == "unidade" else "o"


def itens_que_nao_atendem(r):
    """Observed items that keep the value below 1, as texts, to put the recommendation in context."""
    if r["estado"] == "denominador_zero":
        return [f"Denominador zero. {r['motivo']}"]
    if r["forma"] == "partes":
        return [f"{p['nome']}: {t}" for p in r["partes"] for t in itens_que_nao_atendem(p)]
    if r["forma"] == "tempo":
        trechos = sorted((i for i in r["itens"] if i["observado"]), key=lambda i: -i["segundos"])
        return [f"{i['nome']} (trecho passivo de {hms(i['segundos'])})" for i in trechos]
    out = []
    for i in r["itens"]:
        if not i["observado"]:
            continue
        if r["forma"] == "media_por_unidade":
            if i["valor"] < 1:
                faltam = [s["nome"] for s in i["itens"] if s["observado"] and not s["atende"]]
                extra = "; condição não satisfeita" if i.get("condicao") is False else ""
                out.append(f"{i['nome']} ({pct(i['valor'])}; não atendem: {', '.join(faltam) or 'nenhum'}{extra})")
        elif not i["atende"]:
            out.append(f"{i['nome']}: {i['texto']}" if r["forma"] == "componentes" else i["nome"])
    return out


def _caso(r):
    """What is missing to evaluate an indicator block (docs/regras.md, section 8), or None when coverage is 1."""
    contado = "tempo" if r["forma"] == "tempo" else _nome_item(r, 2)
    if r["cobertura"] >= 1:
        return None
    nao_vistos = [i["nome"] for i in r["itens"] if not i["observado"]]
    if r["forma"] == "media_por_unidade":
        for i in r["itens"]:
            nao_vistos += [f"{i['nome']} › {s['nome']}" for s in i.get("itens") or [] if i["observado"] and not s["observado"]]
    if r["estado"] == "sem_evidencia":
        caso = "cobertura_zero"
    elif r["total_desconhecido"]:
        caso = "total_desconhecido"
    else:
        caso = "parcial"
    return {
        "caso": caso, "nao_vistos": nao_vistos, "nao_listados": r.get("nao_listados") or 0,
        "vistos": r["observados"] or 0, "contado": contado,
    }


def para_avaliar(r, ind, fontes_ctx):
    """Block "Para avaliar" of an indicator, or None when its coverage is 1 or it is out of context."""
    if r["estado"] == "fora_do_contexto":
        return None
    blocos = []
    for p in r["partes"] or [r]:
        caso = _caso(p)
        if caso:
            blocos.append(dict(caso, parte=p.get("nome") if r["partes"] else None))
    if not blocos:
        return None
    faltam = [
        {"fonte": f, "procedimento": ind["evidencia"][f]["procedimento"]}
        for f in fontes_aceitas(ind) if f not in fontes_ctx
    ]
    return {"id": r["id"], "fontes_que_faltam": faltam, "blocos": blocos}


FRASE_DENOMINADOR_ZERO = (
    "O jogo não tem nenhuma unidade do que este indicador conta. A recomendação do catálogo, abaixo, só se "
    "aplica depois que o jogo tiver ao menos uma."
)


def _visto_sem_total(r):
    """True when items of the indicator were observed and its total is unknown: coverage counts 0 with something seen."""
    return any(b.get("total_desconhecido") and (b.get("observados") or 0) > 0 for b in (r["partes"] or [r]))


def calcular(av, catalog):
    """Apply docs/regras.md to a validated evaluation. Returns the result dict the renderers use."""
    fontes_ctx = list(av["contexto"]["fontes"])
    por_id = indicadores_por_id(catalog)
    indicadores = {iid: calcular_indicador(d, av["indicadores"][iid]) for iid, d in por_id.items()}
    categorias = {}
    for c in catalog["categorias"]["categorias"]:
        ids = [i for i, r in indicadores.items() if r["categoria"] == c["chave"]]
        ativos = [indicadores[i] for i in ids if indicadores[i]["estado"] != "fora_do_contexto"]
        indice = sum(r["valor"] for r in ativos) / len(ativos) if ativos else None
        cobertura = sum(r["cobertura"] for r in ativos) / len(ativos) if ativos else None
        categorias[c["chave"]] = {
            "nome": c["nome"], "indice": indice, "cobertura": cobertura, "indicadores": ids,
            "calculados": len(ativos), "leitura": leitura(indice, cobertura) if ativos else None,
            "vistos_sem_total": [i for i in ids if indicadores[i]["estado"] != "fora_do_contexto" and _visto_sem_total(indicadores[i])],
        }
    avisos = []
    for iid, d in por_id.items():
        r = indicadores[iid]
        if r["estado"] == "fora_do_contexto" or not r["valor"] > 0:
            continue
        for grupo in d["indicador"]["depende_de"]:
            if all(indicadores[a]["estado"] != "fora_do_contexto" and indicadores[a]["valor"] == 0 for a in grupo):
                avisos.append({"id": iid, "valor": r["valor"], "grupo": list(grupo)})
    mudar = []
    for iid, r in indicadores.items():
        if r["estado"] in ("calculado", "denominador_zero") and r["valor"] < 1 - 1e-9:
            mudar.append({
                "id": iid,
                "vias": vias_para(fontes_ctx, por_id[iid]["indicador"]["recomendacao"]),
                "nao_atendem": itens_que_nao_atendem(r),
                "denominador_zero": [b.get("nome") for b in (r["partes"] or [r]) if b["estado"] == "denominador_zero"],
            })
    mudar.sort(key=lambda m: (_ORDEM_LEITURA[indicadores[m["id"]]["leitura"]], indicadores[m["id"]]["valor"], m["id"]))
    avaliar = [p for p in (para_avaliar(indicadores[i], por_id[i]["indicador"], fontes_ctx) for i in indicadores) if p]
    return {
        "indicadores": indicadores,
        "categorias": categorias,
        "o_que_mudar": mudar,
        "para_avaliar": avaliar,
        "conflitos": [c for r in indicadores.values() for c in r["conflitos"]],
        "avisos": avisos,
        "fora_do_contexto": [i for i, r in indicadores.items() if r["estado"] == "fora_do_contexto"],
    }
