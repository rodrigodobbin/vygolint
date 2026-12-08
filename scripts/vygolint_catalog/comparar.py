"""Compare two resultado.yaml files of the indicator model (the output of vygolint_report.py).

The comparison is by difference: value and coverage of each indicator, index and coverage of each
category, and the change of state of an indicator (in or out of context, with or without evidence,
zero denominator). It does not say why a number changed; that is up to the evaluator
(docs/regras.md, section 10). It does point out the indicator whose value went up while the units
counted went down, because removing a unit that does not meet raises the value without the game
having improved. Pure functions; the CLI is scripts/vygolint_diff.py.
"""

from .calculo import pct
from .render_indicadores import CLAUSULA

ESTADOS = {
    "calculado": "calculado",
    "sem_evidencia": "sem evidência",
    "denominador_zero": "denominador zero",
    "fora_do_contexto": "fora do contexto",
}

MUDANCAS_DE_ESTADO = {
    "entrou_no_contexto": "entrou no contexto",
    "saiu_do_contexto": "saiu do contexto",
    "passou_a_ter_evidencia": "passou a ter evidência",
    "deixou_de_ter_evidencia": "deixou de ter evidência",
    "passou_a_denominador_zero": "passou a denominador zero",
    "deixou_o_denominador_zero": "deixou o denominador zero",
    "mudou_de_estado": "mudou de estado",
}

NOTA = (
    "A comparação mostra a diferença de valor e de cobertura de cada indicador e de cada índice. "
    "Ela não diz por que um número mudou; isso cabe ao avaliador."
)


def classificar_estado(antes, depois):
    """Name the change between two states of an indicator; None when they are equal."""
    if antes == depois:
        return None
    if depois == "fora_do_contexto":
        return "saiu_do_contexto"
    if antes == "fora_do_contexto":
        return "entrou_no_contexto"
    if depois == "denominador_zero":
        return "passou_a_denominador_zero"
    if antes == "denominador_zero":
        return "deixou_o_denominador_zero"
    if antes == "sem_evidencia" and depois == "calculado":
        return "passou_a_ter_evidencia"
    if antes == "calculado" and depois == "sem_evidencia":
        return "deixou_de_ter_evidencia"
    return "mudou_de_estado"


def _numero(valor):
    return valor if isinstance(valor, (int, float)) and not isinstance(valor, bool) else None


def _delta(antes, depois):
    """Difference `depois - antes`, 0 to 1 scale, rounded to 4 places; None when either side has no number."""
    if antes is None or depois is None:
        return None
    return round(depois - antes, 4)


NOTA_MENOS_UNIDADES = (
    "Nestes indicadores o valor subiu e o número de unidades contadas caiu. Remover do jogo uma unidade que não "
    "atende sobe o valor sem que o jogo tenha melhorado. Confira, no inventário das duas avaliações, se a unidade "
    "foi melhorada, foi removida ou só deixou de ser observada."
)
_CONTAGENS = (("existentes", "existentes"), ("observados", "observadas"))


def menos_unidades(antes, depois):
    """Blocks of one indicator (itself, or its parts) whose value went up while the units counted went down.

    The total of existing units decides when both files bring it; the units observed are compared only
    when the total is unknown on either side.
    """
    blocos = [(None, antes, depois)]
    partes_antes, partes_depois = antes.get("partes") or {}, depois.get("partes") or {}
    blocos += [(chave, partes_antes[chave] or {}, partes_depois[chave] or {}) for chave in partes_depois if chave in partes_antes]
    achados = []
    for parte, a, d in blocos:
        va, vd = _numero(a.get("valor")), _numero(d.get("valor"))
        if va is None or vd is None or vd <= va:
            continue
        for campo, rotulo in _CONTAGENS:
            na, nd = _numero(a.get(campo)), _numero(d.get(campo))
            if na is None or nd is None:
                continue
            if nd < na:
                achados.append({"parte": parte, "contagem": rotulo, "valor": (va, vd), "unidades": (na, nd)})
            break
    return achados


def _tipo(delta_valor, delta_cobertura, mudanca):
    """Kind of change of one indicator; None when nothing changed."""
    if delta_valor:
        return "subiu" if delta_valor > 0 else "desceu"
    if delta_cobertura:
        return "so_cobertura"
    return "so_estado" if mudanca else None


def comparar(antes, depois):
    """Return a dict describing what changed from `antes` to `depois` (both parsed resultado.yaml)."""
    ia = antes.get("indicadores") or {}
    idp = depois.get("indicadores") or {}
    ca = antes.get("categorias") or {}
    cd = depois.get("categorias") or {}
    ordem_categorias = list(cd) + [k for k in ca if k not in cd]

    categorias = []
    for chave in ordem_categorias:
        a, d = ca.get(chave) or {}, cd.get(chave) or {}
        indice = (_numero(a.get("indice")), _numero(d.get("indice")))
        cobertura = (_numero(a.get("cobertura")), _numero(d.get("cobertura")))
        categorias.append({
            "chave": chave,
            "nome": d.get("nome") or a.get("nome") or chave,
            "indice": indice,
            "cobertura": cobertura,
            "delta_indice": _delta(*indice),
            "delta_cobertura": _delta(*cobertura),
            "indicadores": (a.get("indicadores"), d.get("indicadores")),
        })

    def posicao(categoria):
        return ordem_categorias.index(categoria) if categoria in ordem_categorias else len(ordem_categorias)

    mudancas = []
    for iid in sorted(set(ia) & set(idp)):
        a, d = ia[iid] or {}, idp[iid] or {}
        estado = (a.get("estado"), d.get("estado"))
        valor = (_numero(a.get("valor")), _numero(d.get("valor")))
        cobertura = (_numero(a.get("cobertura")), _numero(d.get("cobertura")))
        delta_valor, delta_cobertura = _delta(*valor), _delta(*cobertura)
        mudanca = classificar_estado(*estado)
        tipo = _tipo(delta_valor, delta_cobertura, mudanca)
        if tipo is None:
            continue
        mudancas.append({
            "id": iid,
            "categoria": d.get("categoria") or a.get("categoria"),
            "tipo": tipo,
            "estado": estado,
            "mudanca_de_estado": mudanca,
            "valor": valor,
            "cobertura": cobertura,
            "delta_valor": delta_valor,
            "delta_cobertura": delta_cobertura,
            "menos_unidades": menos_unidades(a, d),
        })
    mudancas.sort(key=lambda m: (posicao(m["categoria"]), m["id"]))

    avisos = []
    if antes.get("jogo") != depois.get("jogo"):
        avisos.append(f"os arquivos avaliam jogos diferentes: {antes.get('jogo')!r} e {depois.get('jogo')!r}")
    return {
        "jogo": (antes.get("jogo"), depois.get("jogo")),
        "data": (antes.get("data"), depois.get("data")),
        "avaliador": (antes.get("avaliador"), depois.get("avaliador")),
        "categorias": categorias,
        "mudancas": mudancas,
        "conflitos": (len(antes.get("conflitos") or []), len(depois.get("conflitos") or [])),
        "so_antes": sorted(set(ia) - set(idp)),
        "so_depois": sorted(set(idp) - set(ia)),
        "avisos": avisos,
    }


def _plural(n, singular, plural):
    return f"{n} {singular if n == 1 else plural}"


def resumo(d):
    """One line with how many indicators went up, went down, changed only in coverage and changed state."""
    por_tipo = {}
    for m in d["mudancas"]:
        por_tipo[m["tipo"]] = por_tipo.get(m["tipo"], 0) + 1
    de_estado = sum(1 for m in d["mudancas"] if m["mudanca_de_estado"])
    partes = []
    if por_tipo.get("subiu"):
        partes.append(_plural(por_tipo["subiu"], "indicador subiu", "indicadores subiram"))
    if por_tipo.get("desceu"):
        partes.append(_plural(por_tipo["desceu"], "indicador desceu", "indicadores desceram"))
    if por_tipo.get("so_cobertura"):
        partes.append(_plural(por_tipo["so_cobertura"], "mudou só de cobertura", "mudaram só de cobertura"))
    if de_estado:
        partes.append(_plural(de_estado, "mudou de estado", "mudaram de estado"))
    return ", ".join(partes) if partes else "nenhum indicador mudou"


def pontos(delta):
    """Difference on the 0 to 1 scale as percentage points: '+12 p.p.', '−5 p.p.', '0 p.p.', or '—' without numbers."""
    if delta is None:
        return "—"
    p = round(delta * 100, 2)
    if p == 0:
        return "0 p.p."
    modulo = abs(p)
    if abs(modulo - round(modulo)) < 0.05 and round(modulo) >= 1:
        texto = str(int(round(modulo)))
    elif modulo >= 0.05:
        texto = f"{modulo:.1f}".replace(".", ",")
    else:
        texto = f"{modulo:.2f}".replace(".", ",")
    return f"{'+' if p > 0 else '−'}{texto} p.p."


def _pct(valor):
    return "—" if valor is None else pct(valor)


def _par(par, fmt=_pct):
    a, b = (fmt(v) for v in par)
    return f"{a} → {b}" if a != b else a


def _seta(par):
    a, b = par
    return f"{a} → {b}" if a != b else f"{a}"


def _estado(e):
    return ESTADOS.get(e, str(e))


def _nomes_das_categorias(d):
    return {c["chave"]: c["nome"] for c in d["categorias"]}


def render_diff(d):
    nomes = _nomes_das_categorias(d)
    linhas = ["# Comparação de resultados vygolint", ""]
    linhas.append(f"- Jogo: {_seta(d['jogo'])}")
    linhas.append(f"- Data: {_seta(d['data'])}")
    linhas.append(f"- Avaliador: {_seta(d['avaliador'])}")
    linhas.append(f"- Fontes em conflito: {_seta(d['conflitos'])}")
    linhas.append(f"- Resumo: {resumo(d)}")
    linhas.append("")
    for a in d["avisos"]:
        linhas.append(f"> Aviso: {a}")
        linhas.append("")
    linhas += [NOTA, ""]

    linhas += ["## Perfil", ""]
    if d["categorias"]:
        linhas.append("| Categoria | Índice | Diferença | Cobertura | Diferença |")
        linhas.append("|---|---|---|---|---|")
        for c in d["categorias"]:
            linhas.append(
                f"| {c['nome']} | {_par(c['indice'])} | {pontos(c['delta_indice'])} "
                f"| {_par(c['cobertura'])} | {pontos(c['delta_cobertura'])} |"
            )
    else:
        linhas.append("Os arquivos não trazem índices de categoria.")
    linhas.append("")

    de_valor = [m for m in d["mudancas"] if m["tipo"] != "so_cobertura"]
    so_cobertura = [m for m in d["mudancas"] if m["tipo"] == "so_cobertura"]
    linhas += ["## Indicadores que mudaram de valor ou de estado", ""]
    if not de_valor:
        linhas += ["Nenhum indicador mudou de valor nem de estado.", ""]
    else:
        linhas.append("| Indicador | Categoria | Valor | Diferença | Cobertura | Diferença | Estado |")
        linhas.append("|---|---|---|---|---|---|---|")
        for m in de_valor:
            estado = ""
            if m["mudanca_de_estado"]:
                estado = (
                    f"{_estado(m['estado'][0])} → {_estado(m['estado'][1])} "
                    f"({MUDANCAS_DE_ESTADO[m['mudanca_de_estado']]})"
                )
            linhas.append(
                f"| {m['id']} | {nomes.get(m['categoria'], m['categoria'] or '')} | {_par(m['valor'])} "
                f"| {pontos(m['delta_valor'])} | {_par(m['cobertura'])} | {pontos(m['delta_cobertura'])} | {estado} |"
            )
        linhas.append("")

    linhas += ["## Indicadores que mudaram só de cobertura", ""]
    if not so_cobertura:
        linhas += ["Nenhum indicador mudou só de cobertura.", ""]
    else:
        linhas.append("| Indicador | Categoria | Valor | Cobertura | Diferença |")
        linhas.append("|---|---|---|---|---|")
        for m in so_cobertura:
            linhas.append(
                f"| {m['id']} | {nomes.get(m['categoria'], m['categoria'] or '')} | {_par(m['valor'])} "
                f"| {_par(m['cobertura'])} | {pontos(m['delta_cobertura'])} |"
            )
        linhas.append("")

    com_menos = [(m, u) for m in d["mudancas"] for u in m.get("menos_unidades") or []]
    if com_menos:
        linhas += ["## Valor subiu com menos unidades", "", NOTA_MENOS_UNIDADES, ""]
        linhas.append("| Indicador | Parte | Valor | Unidades | Contagem |")
        linhas.append("|---|---|---|---|---|")
        for m, u in com_menos:
            linhas.append(
                f"| {m['id']} | {u['parte'] or ''} | {_par(u['valor'])} | {_seta(u['unidades'])} | {u['contagem']} |"
            )
        linhas.append("")

    if d["so_antes"] or d["so_depois"]:
        linhas += ["## Indicadores presentes em um só arquivo", ""]
        if d["so_antes"]:
            linhas.append(f"- Só antes: {', '.join(d['so_antes'])}")
        if d["so_depois"]:
            linhas.append(f"- Só depois: {', '.join(d['so_depois'])}")
        linhas.append("")
    linhas.append(f"> {CLAUSULA}")
    return "\n".join(linhas) + "\n"
