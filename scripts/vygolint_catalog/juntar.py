"""Merge per-part indicator entries into an avaliacao.yaml of the indicator model.

When the indicators are examined in parts (one subagent per category, or one sitting per guideline),
each part is a YAML file mapping indicator id -> entry. This module reads the parts, checks them
against the catalog and writes each entry in place of the block under its id in avaliacao.yaml,
keeping the header and the comments the skeleton wrote. Pure functions; the CLI is
scripts/vygolint_juntar.py.
"""

import re

import yaml

_ID = re.compile(r"^  (D\d\d):\s*$")


def ids_por_categoria(catalog):
    por = {}
    for d in sorted(catalog["diretrizes"], key=lambda d: d["id"]):
        por.setdefault(d["categoria"], []).append(d["id"])
    return por


def ler_partes(partes, catalog):
    """`partes` maps a part name to its YAML text. Returns (entries by id, errors, notes).

    Errors make the merge unsafe (invalid YAML, unknown id, the same id in two parts, an entry that
    is not a map). Notes are worth reading but do not block: a part wrapped in `indicadores:`, and a
    part named after a category that misses indicators of that category or brings indicators of another.
    """
    entradas, origem, erros, notas = {}, {}, [], []
    categorias = ids_por_categoria(catalog)
    conhecidos = {d["id"] for d in catalog["diretrizes"]}
    for nome in sorted(partes):
        try:
            doc = yaml.safe_load(partes[nome])
        except yaml.YAMLError as exc:
            erros.append(f"{nome}: YAML inválido: {str(exc).splitlines()[0]}")
            continue
        if isinstance(doc, dict) and set(doc) == {"indicadores"} and isinstance(doc["indicadores"], dict):
            notas.append(f"{nome}: entradas vieram dentro de `indicadores:`; usei o conteúdo")
            doc = doc["indicadores"]
        if not isinstance(doc, dict):
            erros.append(f"{nome}: o topo deve ser um mapa id -> entrada")
            continue
        for iid, entrada in doc.items():
            if iid not in conhecidos:
                erros.append(f"{nome}: {iid}: indicador inexistente no catálogo")
            elif not isinstance(entrada, dict):
                erros.append(f"{nome}: {iid}: entrada deve ser mapa")
            elif iid in origem:
                erros.append(f"{nome}: {iid}: já veio em {origem[iid]}")
            else:
                entradas[iid] = entrada
                origem[iid] = nome
        if nome in categorias:
            faltam = [i for i in categorias[nome] if i not in doc]
            alheios = [i for i in doc if i in conhecidos and i not in categorias[nome]]
            if faltam:
                notas.append(f"{nome}: faltam indicadores da categoria: {', '.join(faltam)}")
            if alheios:
                notas.append(f"{nome}: traz indicadores de outra categoria: {', '.join(alheios)}")
    return entradas, erros, notas


def injetar(texto, entradas):
    """Replace, in the text of avaliacao.yaml, the block under each id by its entry. Returns (text, ids not found)."""
    linhas = texto.split("\n")
    saida, usados, i = [], set(), 0
    while i < len(linhas):
        m = _ID.match(linhas[i])
        if not m or m.group(1) not in entradas:
            saida.append(linhas[i])
            i += 1
            continue
        iid = m.group(1)
        saida.append(linhas[i])
        i += 1
        while i < len(linhas) and (linhas[i].startswith("    ") or (linhas[i].strip() == "" and i + 1 < len(linhas) and linhas[i + 1].startswith("    "))):
            i += 1
        bloco = yaml.safe_dump(entradas[iid], allow_unicode=True, sort_keys=False, width=10000, default_flow_style=False)
        saida += ["    " + linha for linha in bloco.rstrip("\n").split("\n")]
        usados.add(iid)
    return "\n".join(saida), sorted(set(entradas) - usados)
