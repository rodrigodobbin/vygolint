"""Render the catalog as Markdown (docs/catalogo.md) and as a LaTeX table (docs/catalogo.tex). Pure functions, no I/O."""

import re

GENERATED_MD = "<!-- ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão. -->"
GENERATED_TEX = "% ARQUIVO GERADO por scripts/build_catalog.py. Não edite à mão."

CLAUSULA = (
    "O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, "
    "derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista."
)

# Wording of Quadro 1 in Jannuzzi (2005, p. 140), by ficha field.
PROPRIEDADES = {
    "relevancia": "Relevância para a agenda política",
    "validade": "Validade de representação do conceito",
    "confiabilidade": "Confiabilidade da medida",
    "cobertura_populacional": "Cobertura populacional",
    "sensibilidade": "Sensibilidade às ações previstas",
    "especificidade": "Especificidade ao programa",
    "transparencia_metodologica": "Transparência metodológica na sua construção",
    "comunicabilidade": "Comunicabilidade ao público",
    "factibilidade": "Factibilidade operacional para sua obtenção",
    "periodicidade": "Periodicidade na sua atualização",
    "desagregabilidade": "Desagregabilidade populacional e territorial",
    "comparabilidade": "Comparabilidade da série histórica",
}

_FONTES = (("codigo", "Código"), ("documentacao", "Documentação"), ("video", "Vídeo"))
_VIAS = (("documentacao", "Documentação"), ("design", "Design"), ("codigo", "Código"))


def _nome_categoria(chave, categorias):
    return next(c["nome"] for c in categorias["categorias"] if c["chave"] == chave)


def _termo(chave, glossario):
    return glossario[chave]["termo"] if chave in glossario else chave


def formula(bloco, glossario, calculo="razao"):
    """One-line formula of an indicator or of one of its parts."""
    if calculo == "media_por_unidade":
        unidade = _termo(bloco["unidade"], glossario)
        if "componentes" in bloco:
            razao = f"componentes presentes ÷ {len(bloco['componentes'])}"
            if "condicao" in bloco:
                razao = f"({razao}) × (1 se a condição é satisfeita, 0 se não)"
            return f"média, por {unidade}, de {razao}"
        return f"média, por {unidade}, de ({bloco['numerador']} ÷ {bloco['denominador']})"
    if bloco["forma"] == "componentes":
        return f"componentes presentes ÷ componentes decididos, em uma lista de {len(bloco['componentes'])}"
    return f"{bloco['numerador']} ÷ {bloco['denominador']}"


def _linhas_do_bloco(bloco, glossario, calculo, recuo=""):
    linhas = []
    if "componentes" in bloco:
        linhas += [f"{recuo}- componente `{c['chave']}`: {c['texto']}" for c in bloco["componentes"]]
    if "condicao" in bloco:
        linhas.append(f"{recuo}- condição: {bloco['condicao']}")
    if "justificativa_da_forma" in bloco:
        linhas.append(f"{recuo}- por que componentes: {bloco['justificativa_da_forma']}")
    if bloco.get("video_decide_ausencia"):
        linhas.append(f"{recuo}- o vídeo pode decidir a ausência de um componente, nas condições da evidência de vídeo")
    if "denominador_zero" in bloco:
        motivo = bloco["denominador_zero"] or "não ocorre (todo jogo tem ao menos uma missão)"
        linhas.append(f"{recuo}- denominador zero: {motivo}")
    return linhas


def _calculo(ind, glossario):
    if ind["calculo"] == "media_de_partes":
        linhas = [f"**Cálculo.** Média de {len(ind['partes'])} razões:", ""]
        for parte in ind["partes"]:
            linhas.append(f"- **{parte['nome']}** (`{parte['chave']}`): {formula(parte, glossario)}")
            linhas += _linhas_do_bloco(parte, glossario, "razao", recuo="  ")
        return linhas + [""]
    linhas = [f"**Cálculo.** {formula(ind, glossario, ind['calculo'])}", ""]
    detalhes = _linhas_do_bloco(ind, glossario, ind["calculo"])
    return linhas + (detalhes + [""] if detalhes else [])


def resumo_do_calculo(ind, glossario):
    """Short formula for the summary table."""
    if ind["calculo"] == "media_de_partes":
        return f"média de {len(ind['partes'])} razões"
    return formula(ind, glossario, ind["calculo"])


def _definicoes(ind, glossario):
    defs = ind.get("definicoes") or {}
    itens = [f"- *{glossario[k]['termo']}*: {glossario[k]['texto']}" for k in defs.get("glossario") or []]
    itens += [f"- *{termo}*: {texto}" for termo, texto in (defs.get("locais") or {}).items()]
    itens += [f"- *{termo}* (sentido corrente): {just}" for termo, just in (defs.get("termos_comuns") or {}).items()]
    return ["**Definições.**", ""] + itens + [""] if itens else []


def _indicador(d, categorias, glossario):
    ind = d["indicador"]
    linhas = [
        f"### {d['id']} — {ind['nome']}",
        "",
        f"- Diretriz: {d['diretriz']} ({d['fonte']})",
        f"- Categoria: {_nome_categoria(d['categoria'], categorias)}",
        f"- Modalidade: {d['modalidade']}",
        f"- Aplicabilidade: {d['aplicabilidade'] or '—'}",
        "",
        f"**O que mede.** {ind['enunciado']}",
        "",
    ]
    linhas += _calculo(ind, glossario)
    linhas += [f"**Cobertura.** {ind['cobertura']}", ""]
    linhas += _definicoes(ind, glossario)
    linhas.append("**Evidência.**")
    linhas.append("")
    for chave, nome in _FONTES:
        fonte = ind["evidencia"][chave]
        if fonte is None:
            linhas.append(f"- {nome}: não é fonte deste indicador")
        else:
            linhas.append(f"- {nome}: {fonte['procedimento']}")
            linhas += [f"  - {s}" for s in fonte["sinais"]]
    linhas += ["", "**Recomendação** (apresentada quando o valor é menor que 100%).", ""]
    for chave, nome in _VIAS:
        linhas.append(f"- {nome}: {ind['recomendacao'][chave] or 'não se aplica'}")
    dep = ind["depende_de"]
    if dep:
        grupos = "; ".join(" ou ".join(g) for g in dep)
        linhas += ["", f"**Aviso de consistência.** Valor maior que 0 pressupõe valor maior que 0 em: {grupos}."]
    linhas += ["", "**Ficha.**", "", "| Propriedade | Avaliação |", "|---|---|"]
    linhas += [f"| {PROPRIEDADES[nome]} | {texto} |" for nome, texto in ind["ficha"].items()]
    return linhas + [""]


def _secao_vocabulario(vocabulario):
    if not vocabulario:
        return []
    linhas = [
        "## Vocabulário",
        "",
        "Termos do método, com o mesmo texto de `docs/regras.md` (seção 1).",
        "",
        "| Termo | Definição |",
        "|---|---|",
    ]
    linhas += [f"| {e['termo']} | {e['texto']} |" for e in vocabulario]
    return linhas + [""]


def _secao_glossario(glossario):
    if not glossario:
        return []
    linhas = [
        "## Glossário",
        "",
        "Definições compartilhadas, referenciadas pelos indicadores em `definicoes.glossario`. "
        "O termo que serve de unidade traz o que conta e o que não conta.",
        "",
    ]
    for e in glossario.values():
        linhas.append(f"- **{e['termo']}** (âncora {e['ancora']}; gatilhos: {', '.join(e['gatilhos'])}): {e['texto']}")
        for rotulo, campo in (("Conta", "exemplos"), ("Não conta", "contraexemplos")):
            if e.get(campo):
                linhas.append(f"  - {rotulo}:")
                linhas += [f"    - {item}" for item in e[campo]]
    return linhas + [""]


def _secao_metodo(ficha_metodo):
    if not ficha_metodo:
        return []
    linhas = [
        "## Propriedades do método",
        "",
        "Duas das 12 propriedades do Quadro 1 de Jannuzzi (2005, p. 140) têm a mesma avaliação para todo "
        "indicador, porque decorrem do método, e não de cada indicador. Elas são declaradas aqui, uma vez, "
        "e não entram na ficha de cada indicador.",
        "",
        "| Propriedade | Avaliação |",
        "|---|---|",
    ]
    linhas += [f"| {PROPRIEDADES[nome]} | {texto} |" for nome, texto in ficha_metodo.items()]
    return linhas + [""]


def render_markdown(diretrizes, categorias, glossario, vocabulario=None, ficha_metodo=None):
    linhas = [
        GENERATED_MD,
        "# Catálogo vygolint — indicadores",
        "",
        "Indicadores, definições, evidências, recomendações e fichas: Rodrigo Dobbin Fellows (vygolint).",
        "",
        "Fonte das diretrizes: CARVALHO, Diego Marques. *Diretrizes para o desenvolvimento de jogos "
        "educacionais digitais embasados na teoria sociointeracionista de Lev Semionovich Vigotski*. "
        "Dissertação (Mestrado), UFABC, 2020. Quadro 3.",
        "",
        "> " + CLAUSULA,
        "",
        "> " + categorias["ressalva"].strip().replace("\n", " "),
        "",
        "Regras de cálculo, cobertura e leitura: `docs/regras.md`. A ficha de cada indicador traz a avaliação "
        "dele em dez das 12 propriedades do Quadro 1 de Jannuzzi (2005, p. 140); as outras duas valem para o "
        "método e estão na seção Propriedades do método.",
        "",
    ]
    linhas += _secao_metodo(ficha_metodo)
    linhas += _secao_vocabulario(vocabulario)
    linhas += _secao_glossario(glossario)
    linhas += ["## Resumo", "", "| ID | Categoria | Indicador | Cálculo |", "|---|---|---|---|"]
    for d in diretrizes:
        ind = d["indicador"]
        linhas.append(
            f"| {d['id']} | {_nome_categoria(d['categoria'], categorias)} | {ind['nome']} | "
            f"{resumo_do_calculo(ind, glossario)} |"
        )
    linhas += ["", "## Indicadores", ""]
    for d in diretrizes:
        linhas += _indicador(d, categorias, glossario)
    return "\n".join(linhas).rstrip("\n") + "\n"


_LATEX_MAP = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}
_LATEX_RE = re.compile("|".join(re.escape(k) for k in _LATEX_MAP))


def escape_latex(text):
    """Single-pass escape so replacements never re-escape each other."""
    return _LATEX_RE.sub(lambda m: _LATEX_MAP[m.group()], text)


def render_latex(diretrizes, categorias):
    """Summary table for the thesis: one row per guideline, with the name of its indicator."""
    cab = r"\textbf{ID} & \textbf{Categoria} & \textbf{Diretriz} & \textbf{Indicador} \\"
    linhas = [
        GENERATED_TEX,
        r"\begin{longtable}{p{1.1cm}p{2.6cm}p{6.2cm}p{3.6cm}}",
        r"\caption{Diretrizes de Carvalho (2020) e indicadores do vygolint}"
        r"\label{tab:catalogo_vygolint}\\",
        r"\hline",
        cab,
        r"\hline",
        r"\endfirsthead",
        r"\hline",
        cab,
        r"\hline",
        r"\endhead",
        r"\hline",
        r"\endfoot",
    ]
    for d in diretrizes:
        linhas.append(
            f"{d['id']} & {escape_latex(_nome_categoria(d['categoria'], categorias))} & "
            f"{escape_latex(d['diretriz'])} & {escape_latex(d['indicador']['nome'])} \\\\"
        )
    linhas.append(r"\end{longtable}")
    return "\n".join(linhas) + "\n"
