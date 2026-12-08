"""Shared fixtures for the tests. Every function returns a fresh copy, except the cached catalog."""

from pathlib import Path

import yaml

from vygolint_catalog.avaliacao import TOTAL_SO_DA_DOCUMENTACAO

REPO = Path(__file__).resolve().parent.parent


def schema_valido():
    return yaml.safe_load((REPO / "catalog" / "schema.yaml").read_text(encoding="utf-8"))


def categorias_validas():
    return yaml.safe_load((REPO / "catalog" / "categorias.yaml").read_text(encoding="utf-8"))


def glossario_valido():
    return yaml.safe_load((REPO / "catalog" / "definicoes.yaml").read_text(encoding="utf-8"))


# Artefato of each source (a folder for code, one file for the others); the proofs below cite files inside them.
_ARTEFATO = {"codigo": "src", "documentacao": "docs/gdd.md", "video": "gameplay/sessao1.mp4"}


def _prova(fonte, cid):
    """Proof text in the format docs/regras.md (section 10) asks for each source."""
    if fonte == "codigo":
        return f"src/{cid.lower().replace('.', '_')}.py:1 — trecho que satisfaz {cid}"
    if fonte == "documentacao":
        return f"docs/gdd.md p. 1 — trecho que satisfaz {cid}"
    return f"gameplay/sessao1.mp4 00:00:00 — observação que satisfaz {cid}"


_CATALOGO_DE_INDICADORES = []


def catalogo_de_indicadores():
    """The real catalog. Loaded once and shared: treat it as read-only."""
    from vygolint_catalog.indicadores import load_indicadores

    if not _CATALOGO_DE_INDICADORES:
        cat, errors = load_indicadores(REPO / "catalog")
        assert not errors, errors
        _CATALOGO_DE_INDICADORES.append(cat)
    return _CATALOGO_DE_INDICADORES[0]


def fontes_do_item(ind, fontes, campo="atende", valor=True, rotulo="item"):
    """`fontes` map of an item: the same result in every source the indicator accepts and the context has."""
    return {
        f: {campo: valor, "provas": [_prova(f, rotulo)]}
        for f in fontes if ind["evidencia"].get(f) is not None
    }


def total_de(valor, fontes, rotulo="total"):
    return {"valor": valor, "fonte": fontes[0], "prova": _prova(fontes[0], rotulo)}


def total_do_bloco(valor, bloco, fontes, rotulo="total"):
    """Total of a block of units: learning objectives are only counted by the documentation, or stay unknown."""
    if bloco.get("unidade") in TOTAL_SO_DA_DOCUMENTACAO:
        return total_de(valor, ["documentacao"], rotulo) if "documentacao" in fontes else "desconhecido"
    return total_de(valor, fontes, rotulo)


def _bloco_cheio(iid, ind, bloco, tipo, fontes):
    """Entry of one calculation block with two units (or every component), all observed and all meeting."""
    if tipo == "componentes":
        return {"componentes": {
            c["chave"]: {"fontes": fontes_do_item(ind, fontes, "presente", rotulo=iid)} for c in bloco["componentes"]
        }}
    if tipo == "tempo":
        base = (
            {"fora_dos_trechos": {"segundos": 540, "prova": _prova("video", iid)}} if "video" in fontes
            else {"declarado": {"segundos": 600, "prova": _prova("documentacao", iid)}} if "documentacao" in fontes
            else {}
        )
        trecho = {
            f: {"segundos": 60, "provas": [_prova(f, iid)]} for f in fontes if ind["evidencia"].get(f) is not None
        }
        return {"tempo": dict(base, total_do_jogo="desconhecido", trechos=[{"nome": "Cena de abertura", "fontes": trecho}])}
    unidades = []
    for n in (1, 2):
        u = {"nome": f"Unidade {n}"}
        if tipo == "unidades":
            u["fontes"] = fontes_do_item(ind, fontes, rotulo=iid)
        elif tipo == "unidades_com_itens":
            u["total"] = total_de(1, fontes, iid)
            u["itens"] = [{"nome": "Item 1", "fontes": fontes_do_item(ind, fontes, rotulo=iid)}]
        else:
            u["componentes"] = {
                c["chave"]: {"fontes": fontes_do_item(ind, fontes, "presente", rotulo=iid)} for c in bloco["componentes"]
            }
            if "condicao" in bloco:
                u["condicao"] = {"fontes": fontes_do_item(ind, fontes, rotulo=iid)}
        unidades.append(u)
    return {"total": total_do_bloco(2, bloco, fontes, iid), "unidades": unidades}


def _bloco_vazio(bloco, tipo):
    if tipo == "componentes":
        return {"componentes": {c["chave"]: {"fontes": {}} for c in bloco["componentes"]}}
    if tipo == "tempo":
        return {"tempo": {"total_do_jogo": "desconhecido", "trechos": []}}
    return {"total": "desconhecido", "unidades": []}


def entrada_de_indicador(d, fontes, cheia=True):
    """Entry of an indicator: everything observed and meeting, or nothing observed when no source applies."""
    from vygolint_catalog.avaliacao import blocos_do_indicador

    ind = d["indicador"]
    usaveis = [f for f in fontes if ind["evidencia"].get(f) is not None]
    cheia = cheia and bool(usaveis)
    blocos = blocos_do_indicador(ind)

    def bloco_de(bloco, tipo):
        return _bloco_cheio(d["id"], ind, bloco, tipo, list(fontes)) if cheia else _bloco_vazio(bloco, tipo)

    if ind["calculo"] == "media_de_partes":
        entrada = {"partes": {chave: bloco_de(bloco, tipo) for chave, bloco, tipo in blocos}}
    else:
        entrada = bloco_de(blocos[0][1], blocos[0][2])
    if not cheia:
        entrada["observacao"] = f"nenhuma fonte disponível mostra {d['id']}"
    return entrada


def avaliacao_de_indicadores(fontes=("codigo", "documentacao", "video"), sala=True):
    """Valid evaluation: every indicator at 100% wherever a source of the context applies."""
    cat = catalogo_de_indicadores()
    fontes = list(fontes)
    indicadores = {}
    for d in cat["diretrizes"]:
        if d["aplicabilidade"] is not None and not sala:
            indicadores[d["id"]] = {"fora_do_contexto": True, "razao": "o jogo não é aplicado em sala de aula"}
        else:
            indicadores[d["id"]] = entrada_de_indicador(d, fontes)
    return {
        "jogo": "Jogo de teste",
        "contexto": {
            "sala_de_aula": sala,
            "fontes": fontes,
            "artefatos": {f: [_ARTEFATO[f]] for f in fontes},
        },
        "avaliador": "teste",
        "data": "2026-12-02",
        "indicadores": indicadores,
    }
