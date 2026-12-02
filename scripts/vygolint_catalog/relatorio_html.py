"""Render the HTML report of the indicator model (relatorio.html) from the calculated result.

The page is a static template (relatorio_aderencia_template.html) with one JSON blob injected at
the `/*__DATA__*/` marker. Everything the page shows comes from that JSON: values, coverage and
indices from `calculo.calcular`, already formatted here (the page does no arithmetic); procedures
and recommendations from the catalog; proofs from avaliacao.yaml. Pure function, no I/O besides
reading the template next to this file. Sections follow docs/regras.md, section 9.
"""

import json
from pathlib import Path

from .avaliacao import DESCONHECIDO, FONTES, blocos_do_indicador, indicadores_por_id
from .calculo import FRASE_DENOMINADOR_ZERO, descrever_cobertura, descrever_contagem, hms, itens_que_nao_atendem, pct
from .render_indicadores import CLAUSULA, formula, resumo_do_calculo

_TEMPLATE = Path(__file__).with_name("relatorio_aderencia_template.html")
_MARKER = "/*__DATA__*/"

# Quadrant of docs/regras.md, section 8: short label and what it means.
LEITURAS = {
    "faz": ("o jogo faz", "valor alto e cobertura alta: as fontes mostram a maior parte dos itens"),
    "faz_no_que_vimos": ("faz no que vimos", "valor alto e cobertura baixa: confirmar com mais fontes"),
    "nao_faz": ("o jogo não faz", "valor baixo e cobertura alta: é o que mudar"),
    "quase_nao_vimos": ("quase não vimos", "valor baixo e cobertura baixa: falta fonte, não necessariamente recurso"),
}


def _resultado(campo, valor):
    """Result of one source for an item, as text."""
    if campo == "segundos":
        return hms(valor)
    if campo == "presente":
        return "presente" if valor else "ausente"
    return "atende" if valor else "não atende"


def _resumo(r):
    """What the page prints for an indicator or for one of its parts. Percentages are formatted here."""
    return {
        "estado": r["estado"],
        "valor": r["valor"],
        "cobertura": r["cobertura"],
        "valor_pct": pct(r["valor"]),
        "cobertura_pct": pct(r["cobertura"]),
        "contagem": descrever_contagem(r),
        "cobertura_texto": descrever_cobertura(r),
        "total_desconhecido": bool(r["total_desconhecido"]),
        "motivo": r.get("motivo"),
        "leitura": r.get("leitura"),
    }


def _total(total, campo="valor"):
    if total is None:
        return None
    if total == DESCONHECIDO:
        return {"texto": "desconhecido", "fonte": None, "prova": None}
    valor = total[campo]
    return {"texto": hms(valor) if campo == "segundos" else str(valor), "fonte": total["fonte"], "prova": total["prova"]}


def _no(rotulo, item, campo, texto=None):
    """One item of the proofs tree: its result per source, with proofs, and the conflict decision when there is one."""
    item = item or {}
    fontes = item.get("fontes") or {}
    adotado = item.get("resultado_adotado")
    return {
        "rotulo": rotulo,
        "texto": texto,
        "observacao": item.get("observacao"),
        "fontes": [
            {
                "fonte": f,
                "resultado": _resultado(campo, fontes[f][campo]),
                "provas": list(fontes[f].get("provas") or []),
                "observacao": fontes[f].get("observacao"),
            }
            for f in FONTES if f in fontes
        ],
        "justificativa_conflito": item.get("justificativa_conflito"),
        "resultado_adotado": _resultado(campo, adotado) if isinstance(adotado, bool) else None,
        "total": None,
        "filhos": [],
    }


def _componentes(valor, lista):
    return [_no(c["chave"], (valor or {}).get(c["chave"]), "presente", c["texto"]) for c in lista]


def _provas_do_bloco(entrada, bloco, tipo):
    """Proofs of one calculation block, in the shape of its entry (avaliacao.py)."""
    out = {"total": None, "rotulo_total": "Total de unidades existentes", "bases": [], "itens": []}
    if tipo == "componentes":
        out["itens"] = _componentes(entrada.get("componentes"), bloco["componentes"])
        return out
    if tipo == "tempo":
        tempo = entrada.get("tempo") or {}
        rotulos = (
            ("fora_dos_trechos", "video", "Tempo gravado fora dos trechos passivos"),
            ("declarado", "documentacao", "Duração de jogo declarada para as partes descritas"),
        )
        for campo, fonte, rotulo in rotulos:
            base = tempo.get(campo)
            if base is not None:
                out["bases"].append({"rotulo": rotulo, "texto": hms(base["segundos"]), "fonte": fonte, "prova": base["prova"]})
        out["rotulo_total"] = "Tempo total do jogo"
        out["total"] = _total(tempo.get("total_do_jogo"), "segundos")
        out["itens"] = [_no(t["nome"], t, "segundos") for t in tempo.get("trechos") or []]
        return out
    out["total"] = _total(entrada.get("total"))
    for u in entrada.get("unidades") or []:
        if tipo == "unidades":
            no = _no(u["nome"], u, "atende")
        elif tipo == "unidades_com_itens":
            no = _no(u["nome"], {"observacao": u.get("observacao")}, "atende")
            no["total"] = _total(u.get("total"))
            no["filhos"] = [_no(it["nome"], it, "atende") for it in u.get("itens") or []]
        else:
            no = _no(u["nome"], {"observacao": u.get("observacao")}, "atende")
            if u.get("componentes") is not None or u.get("condicao") is not None:
                no["filhos"] = _componentes(u.get("componentes"), bloco["componentes"])
                if "condicao" in bloco:
                    no["filhos"].append(_no("condição", u.get("condicao"), "atende", bloco["condicao"]))
        out["itens"].append(no)
    return out


def _provas(ind, entrada):
    if entrada.get("fora_do_contexto"):
        return []
    blocos = []
    for chave, bloco, tipo in blocos_do_indicador(ind):
        parte = entrada["partes"][chave] if chave is not None else entrada
        blocos.append(dict(_provas_do_bloco(parte, bloco, tipo), parte=bloco["nome"] if chave is not None else None))
    return blocos


def _conflito(c):
    campo = c["campo"]
    return {
        "indicador": c["indicador"],
        "parte": c.get("parte"),
        "item": c["item"],
        "fontes": [{"fonte": f, "resultado": _resultado(campo, c["fontes"][f])} for f in FONTES if f in c["fontes"]],
        "adotado": _resultado(campo, c["adotado"]),
        "decidido_por": c["decidido_por"],
        "justificativa": c.get("justificativa"),
    }


def _para_avaliar(p, r):
    """Block "Para avaliar" with the coverage text of each block (the indicator's, or the part's)."""
    por_parte = {parte["nome"]: parte for parte in r["partes"]}
    blocos = [dict(b, cobertura_texto=descrever_cobertura(por_parte.get(b["parte"], r))) for b in p["blocos"]]
    return {"id": p["id"], "fontes_que_faltam": [dict(f) for f in p["fontes_que_faltam"]], "blocos": blocos}


def build_data(res, av, catalog):
    """Assemble the JSON the page renders. Keys are stable; the template reads only these."""
    ctx = av["contexto"]
    por_id = indicadores_por_id(catalog)
    glossario = catalog["glossario"]
    descricao = {c["chave"]: c["descricao"] for c in catalog["categorias"]["categorias"]}
    categorias = []
    for chave, c in res["categorias"].items():
        categorias.append({
            "chave": chave,
            "nome": c["nome"],
            "descricao": descricao.get(chave),
            "indice": c["indice"],
            "cobertura": c["cobertura"],
            "indice_pct": pct(c["indice"]) if c["indice"] is not None else None,
            "cobertura_pct": pct(c["cobertura"]) if c["cobertura"] is not None else None,
            "leitura": c["leitura"],
            "indicadores": list(c["indicadores"]),
            "calculados": c["calculados"],
            "vistos_sem_total": list(c["vistos_sem_total"]),
        })
    indicadores = []
    for iid, r in res["indicadores"].items():
        d = por_id[iid]
        ind = d["indicador"]
        item = {
            "id": iid,
            "nome": r["nome"],
            "categoria": r["categoria"],
            "diretriz_texto": d["diretriz"],
            "modalidade": d["modalidade"],
            "enunciado": ind["enunciado"],
            "calculo": resumo_do_calculo(ind, glossario),
            "estado": r["estado"],
            "observacao": r.get("observacao"),
            "razao": r.get("razao"),
            "partes": [],
            "nao_atendem": [],
            "provas": _provas(ind, av["indicadores"][iid]),
        }
        if r["estado"] == "fora_do_contexto":
            item.update(valor=None, cobertura=None, leitura=None, aplicabilidade=d.get("aplicabilidade"))
        else:
            item.update(_resumo(r))
            formulas = {p["chave"]: formula(p, glossario) for p in ind.get("partes") or []}
            item["partes"] = [dict(_resumo(p), chave=p["chave"], nome=p["nome"], calculo=formulas[p["chave"]]) for p in r["partes"]]
            if r["estado"] == "calculado":
                item["nao_atendem"] = itens_que_nao_atendem(r)
        indicadores.append(item)
    return {
        "clausula": CLAUSULA,
        "jogo": av["jogo"],
        "data": str(av["data"]),
        "avaliador": av["avaliador"],
        "sala_de_aula": bool(ctx["sala_de_aula"]),
        "fontes": list(ctx["fontes"]),
        "artefatos": {f: list(v) for f, v in (ctx.get("artefatos") or {}).items()},
        "fontes_externas": {f: list(v) for f, v in (ctx.get("fontes_externas") or {}).items()},
        "leituras": {k: {"rotulo": v[0], "texto": v[1]} for k, v in LEITURAS.items()},
        "categorias": categorias,
        "indicadores": indicadores,
        "o_que_mudar": [
            {
                "id": m["id"], "vias": [{"via": v, "texto": t} for v, t in m["vias"]], "nao_atendem": list(m["nao_atendem"]),
                "denominador_zero": FRASE_DENOMINADOR_ZERO if m["denominador_zero"] else None,
            }
            for m in res["o_que_mudar"]
        ],
        "para_avaliar": [_para_avaliar(p, res["indicadores"][p["id"]]) for p in res["para_avaliar"]],
        "conflitos": [_conflito(c) for c in res["conflitos"]],
        "avisos": [{"id": a["id"], "valor_pct": pct(a["valor"]), "grupo": list(a["grupo"])} for a in res["avisos"]],
        "fora_do_contexto": [
            {"id": i, "razao": res["indicadores"][i].get("razao"), "aplicabilidade": por_id[i].get("aplicabilidade")}
            for i in res["fora_do_contexto"]
        ],
    }


def render_relatorio_html(res, av, catalog):
    template = _TEMPLATE.read_text(encoding="utf-8")
    if _MARKER not in template:
        raise RuntimeError(f"{_TEMPLATE.name}: marcador {_MARKER} ausente")
    # Inside <script>, "</" could close the element and "<!--" could open a comment state: both are escaped.
    blob = json.dumps(build_data(res, av, catalog), ensure_ascii=False).replace("</", "<\\/").replace("<!--", "\\u003c!--")
    return template.replace(_MARKER, blob, 1)
