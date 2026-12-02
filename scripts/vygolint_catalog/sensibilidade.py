"""Sensitivity analysis of the profile: recalculate the category indices under alternative rules.

docs/regras.md fixes three choices that are not the only reasonable ones (spec 2026-11-30, 4.7 and 8.2,
step 7). This module recalculates the profile of one evaluation with each alternative, so that the
report of a pilot can say how much the profile depends on the choice:

- `sem_evidencia_fora`: the indicator with no observed item leaves the mean of its category, instead
  of counting 0;
- `geometrica`: the category index is the geometric mean of its indicators, instead of the arithmetic
  mean (one indicator at 0 takes the index to 0);
- weight: the profile gives the same weight to each category, whatever its number of indicators. The
  alternative gives the same weight to each indicator. vygolint publishes no general index; the two
  means of the whole game are calculated here only to measure this choice.

Pure functions over the result of calculo.calcular.
"""

import math

from .calculo import CORTE, pct

REGRAS = ("base", "sem_evidencia_fora", "geometrica")
NOMES = {
    "base": "Regra do vygolint: média aritmética; indicador sem evidência vale 0",
    "sem_evidencia_fora": "Indicador sem evidência fora da média",
    "geometrica": "Média geométrica",
}


def _aritmetica(valores):
    return sum(valores) / len(valores) if valores else None


def _geometrica(valores):
    if not valores:
        return None
    if any(v <= 0 for v in valores):
        return 0.0
    return math.exp(sum(math.log(v) for v in valores) / len(valores))


def _valores(res, ids, sem_evidencia=True):
    """Values of the indicators that enter the mean. Out-of-context indicators never enter."""
    out = []
    for iid in ids:
        r = res["indicadores"][iid]
        if r["estado"] == "fora_do_contexto":
            continue
        if not sem_evidencia and r["estado"] == "sem_evidencia":
            continue
        out.append(r["valor"])
    return out


def analisar(res):
    """Return {"categorias": {chave: {nome, n, sem_evidencia, base, sem_evidencia_fora, geometrica}}, "geral": {...}}.

    Every index is a number from 0 to 1, or None when no indicator enters the mean.
    """
    categorias = {}
    for chave, c in res["categorias"].items():
        ids = c["indicadores"]
        todos = _valores(res, ids)
        categorias[chave] = {
            "nome": c["nome"],
            "n": len(todos),
            "sem_evidencia": sum(1 for i in ids if res["indicadores"][i]["estado"] == "sem_evidencia"),
            "base": _aritmetica(todos),
            "sem_evidencia_fora": _aritmetica(_valores(res, ids, sem_evidencia=False)),
            "geometrica": _geometrica(todos),
        }
    todos_os_ids = [i for c in res["categorias"].values() for i in c["indicadores"]]
    indices = [c["base"] for c in categorias.values() if c["base"] is not None]
    return {
        "categorias": categorias,
        "geral": {
            "peso_por_categoria": _aritmetica(indices),
            "peso_por_indicador": _aritmetica(_valores(res, todos_os_ids)),
            "categorias": len(indices),
            "indicadores": len(_valores(res, todos_os_ids)),
        },
    }


def _lado(indice):
    return None if indice is None else indice >= CORTE


def resumo(analise, regra):
    """How far the alternative moves the profile: largest change, mean absolute change, categories that cross the cutoff."""
    diferencas, cruzam, sem_indice = [], [], []
    for chave, c in analise["categorias"].items():
        if c["base"] is None:
            continue
        if c[regra] is None:
            sem_indice.append(chave)
            continue
        diferencas.append((abs(c[regra] - c["base"]), chave))
        if _lado(c[regra]) != _lado(c["base"]):
            cruzam.append(chave)
    return {
        "maior": max(diferencas)[0] if diferencas else 0.0,
        "categoria_da_maior": max(diferencas)[1] if diferencas else None,
        "media": sum(d for d, _ in diferencas) / len(diferencas) if diferencas else 0.0,
        "mudam": sum(1 for d, _ in diferencas if d > 1e-9),
        "cruzam_o_corte": cruzam,
        "ficam_sem_indice": sem_indice,
    }


def _p(valor):
    return "—" if valor is None else pct(valor)


def _pp(valor, base):
    if valor is None or base is None:
        return "—"
    d = round((valor - base) * 100)
    return "0 p.p." if d == 0 else f"{'+' if d > 0 else '−'}{abs(d)} p.p."


def render_sensibilidade(analise, jogo):
    cats = analise["categorias"]
    linhas = [
        f"# Análise de sensibilidade — {jogo}",
        "",
        "O perfil recalculado com regras alternativas às de `docs/regras.md`. Os índices abaixo não substituem "
        "os do relatório: servem para dizer quanto o perfil depende de cada escolha.",
        "",
        "| Categoria | Indicadores | Sem evidência | Regra do vygolint | Sem evidência fora da média | Diferença | Média geométrica | Diferença |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for c in cats.values():
        linhas.append(
            f"| {c['nome']} | {c['n']} | {c['sem_evidencia']} | {_p(c['base'])} | {_p(c['sem_evidencia_fora'])} | "
            f"{_pp(c['sem_evidencia_fora'], c['base'])} | {_p(c['geometrica'])} | {_pp(c['geometrica'], c['base'])} |"
        )
    linhas += ["", "## Quanto o perfil muda", ""]
    for regra in REGRAS[1:]:
        r = resumo(analise, regra)
        texto = (
            f"- **{NOMES[regra]}.** {r['mudam']} de {len(cats)} categorias mudam de índice; a maior diferença é de "
            f"{round(r['maior'] * 100)} p.p."
        )
        if r["categoria_da_maior"] and r["maior"] > 1e-9:
            texto += f" ({cats[r['categoria_da_maior']]['nome']})"
        texto += f", e a média das diferenças é de {round(r['media'] * 100)} p.p."
        if r["cruzam_o_corte"]:
            texto += " Cruzam o corte de 50%: " + ", ".join(cats[k]["nome"] for k in r["cruzam_o_corte"]) + "."
        else:
            texto += " Nenhuma categoria cruza o corte de 50%."
        if r["ficam_sem_indice"]:
            texto += (
                " Ficam sem índice, por não terem nenhum indicador com evidência: "
                + ", ".join(cats[k]["nome"] for k in r["ficam_sem_indice"]) + "."
            )
        linhas.append(texto)
    g = analise["geral"]
    linhas += [
        f"- **Peso igual por indicador, em vez de por categoria.** O perfil não muda, porque não tem índice geral. "
        f"Só para medir a escolha: a média dos {g['categorias']} índices de categoria é {_p(g['peso_por_categoria'])}, e a "
        f"média dos {g['indicadores']} indicadores é {_p(g['peso_por_indicador'])} "
        f"({_pp(g['peso_por_indicador'], g['peso_por_categoria'])}). Nenhum dos dois números é resultado do vygolint.",
        "",
        "## Como ler",
        "",
        "- Tirar da média o indicador sem evidência só pode subir o índice: a regra do vygolint conta 0 para o que não "
        "foi visto, e a cobertura ao lado diz que foi por falta de evidência.",
        "- A média geométrica só pode baixar o índice, e o leva a 0 quando um indicador da categoria vale 0. Ela não "
        "compensa um indicador baixo com um alto.",
        "- Na categoria de um só indicador as três regras dão o mesmo número, salvo quando o indicador está sem "
        "evidência: aí a segunda regra a deixa sem índice.",
    ]
    return "\n".join(linhas) + "\n"
