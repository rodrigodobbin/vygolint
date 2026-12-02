"""Progress of an avaliacao.yaml of the indicator model: which indicators still carry the skeleton placeholder."""

from .avaliacao import PLACEHOLDER
from .juntar import ids_por_categoria

_CABECALHO = ("jogo", "avaliador", "data")


def _tem_placeholder(valor):
    if isinstance(valor, str):
        return PLACEHOLDER in valor
    if isinstance(valor, dict):
        return any(_tem_placeholder(k) or _tem_placeholder(v) for k, v in valor.items())
    if isinstance(valor, list):
        return any(_tem_placeholder(v) for v in valor)
    return False


def _pendente(entrada):
    """An indicator is pending when it has no entry, its entry is not a map, or some text in it still says PREENCHER."""
    return not isinstance(entrada, dict) or _tem_placeholder(entrada)


def status_avaliacao(av, catalog, inventario=None):
    """Return counts of filled and pending indicators, per category, the next pending id and leftover placeholders.

    `av` is the parsed avaliacao.yaml (it does not need to validate); `inventario` is the text of inventario.md
    when it exists. Nothing here counts or calculates: it only looks for the skeleton placeholder.
    """
    entradas = av.get("indicadores") if isinstance(av, dict) else None
    entradas = entradas if isinstance(entradas, dict) else {}
    categoria_de = {d["id"]: d["categoria"] for d in catalog["diretrizes"]}
    preenchidos, pendentes, sem_entrada = [], [], []
    resumo = {}
    for categoria, ids in ids_por_categoria(catalog).items():
        feitos = 0
        for iid in ids:
            if iid not in entradas:
                sem_entrada.append(iid)
            if _pendente(entradas.get(iid)):
                pendentes.append(iid)
            else:
                preenchidos.append(iid)
                feitos += 1
        resumo[categoria] = {"preenchidos": feitos, "total": len(ids), "pendentes": [i for i in ids if i in pendentes]}
    pendentes.sort()
    proximo = pendentes[0] if pendentes else None
    cabecalho = [
        campo for campo in _CABECALHO
        if isinstance(av, dict) and isinstance(av.get(campo), str) and PLACEHOLDER in av[campo]
    ]
    return {
        "total": len(categoria_de),
        "preenchidos": len(preenchidos),
        "pendentes": len(pendentes),
        "ids_preenchidos": sorted(preenchidos),
        "ids_pendentes": pendentes,
        "sem_entrada": sorted(sem_entrada),
        "proximo": proximo,
        "proximo_categoria": categoria_de[proximo] if proximo else None,
        "por_categoria": resumo,
        "cabecalho_pendente": cabecalho,
        "inventario_pendente": inventario.count(PLACEHOLDER) if isinstance(inventario, str) else None,
    }


def render_status(s):
    linhas = [f"Status: {s['preenchidos']} de {s['total']} indicadores preenchidos; {s['pendentes']} pendente(s)."]
    for categoria, r in s["por_categoria"].items():
        resto = f" (faltam {', '.join(r['pendentes'])})" if r["pendentes"] else ""
        linhas.append(f"  {categoria}: {r['preenchidos']}/{r['total']}{resto}")
    if s["sem_entrada"]:
        linhas.append(f"Sem entrada em avaliacao.yaml: {', '.join(s['sem_entrada'])}")
    if s["cabecalho_pendente"]:
        linhas.append(f"Cabeçalho ainda com {PLACEHOLDER}: {', '.join(s['cabecalho_pendente'])}")
    if s["inventario_pendente"]:
        linhas.append(f"inventario.md: {s['inventario_pendente']} {PLACEHOLDER}")
    if s["proximo"]:
        linhas.append(f"Próximo: {s['proximo']} ({s['proximo_categoria']})")
    else:
        linhas.append("Próximo: nenhum indicador pendente; rode o relatório.")
    return "\n".join(linhas) + "\n"
