"""Load and validate the catalog (catalog/D*.yaml), the indicators of docs/regras.md.

One file per guideline, one indicator per file (map `indicador`).
"""

import re
from pathlib import Path

import yaml

from .validate import _is_text, load_yaml, validate_definicoes, validate_definicoes_do_indicador

_CHAVE_RE = re.compile(r"^[a-z][a-z0-9_]*$")

# Calculation fields required for a plain ratio, by shape of the denominator.
_RAZAO = {
    "unidades": ("unidade", "numerador", "denominador", "denominador_zero"),
    "componentes": ("componentes", "justificativa_da_forma"),
    "tempo": ("numerador", "denominador"),
}
_TEXTOS_DE_CALCULO = ("numerador", "denominador", "denominador_zero", "justificativa_da_forma", "condicao")


def _check_componentes(valor, prefix, errors):
    if not isinstance(valor, list) or len(valor) < 2:
        errors.append(f"{prefix}: componentes deve ser lista de dois ou mais itens")
        return
    chaves = set()
    for i, comp in enumerate(valor):
        if not isinstance(comp, dict) or set(comp) != {"chave", "texto"}:
            errors.append(f"{prefix}: componentes[{i}] deve ser mapa com chave e texto")
            continue
        if not isinstance(comp["chave"], str) or not _CHAVE_RE.fullmatch(comp["chave"]):
            errors.append(f"{prefix}: componentes[{i}].chave fora do padrão [a-z][a-z0-9_]*")
        elif comp["chave"] in chaves:
            errors.append(f"{prefix}: componentes com chave repetida: {comp['chave']}")
        else:
            chaves.add(comp["chave"])
        if not _is_text(comp["texto"]):
            errors.append(f"{prefix}: componentes[{i}].texto vazio")


def _check_campos(bloco, prefix, exigidos, campos_de_calculo, errors):
    """Required calculation fields are present and well formed; every other calculation field is absent."""
    for campo in exigidos:
        if campo not in bloco:
            errors.append(f"{prefix}: campo de cálculo ausente: {campo}")
    for campo in campos_de_calculo:
        if campo in bloco and campo not in exigidos:
            errors.append(f"{prefix}: campo de cálculo não cabe aqui: {campo}")
    for campo in _TEXTOS_DE_CALCULO:
        if campo == "denominador_zero" and bloco.get(campo) is None:
            continue  # null: the game always has at least one unit (every game has one mission)
        if campo in exigidos and campo in bloco and not _is_text(bloco[campo]):
            errors.append(f"{prefix}: {campo} vazio")
    for campo in ("unidade", "item"):
        if campo in exigidos and campo in bloco and not isinstance(bloco[campo], str):
            errors.append(f"{prefix}: {campo} deve ser chave do glossário")
    if "componentes" in exigidos and "componentes" in bloco:
        _check_componentes(bloco["componentes"], prefix, errors)


def _check_razao(bloco, prefix, schema_ind, errors, extra=("forma",)):
    forma = bloco.get("forma")
    if forma not in schema_ind["formas"]:
        errors.append(f"{prefix}: forma inválida: {forma!r}")
        return
    exigidos = extra + _RAZAO[forma]
    if forma == "componentes" and "video_decide_ausencia" in bloco:
        exigidos += ("video_decide_ausencia",)
        if bloco["video_decide_ausencia"] is not True:
            errors.append(f"{prefix}: video_decide_ausencia só aceita true (sem o campo, o vídeo só registra presença)")
    _check_campos(bloco, prefix, exigidos, schema_ind["campos_de_calculo"], errors)


def _check_calculo(ind, prefix, schema_ind, errors):
    calculo = ind.get("calculo")
    campos = schema_ind["campos_de_calculo"]
    if calculo not in schema_ind["calculos"]:
        errors.append(f"{prefix}: calculo inválido: {calculo!r}")
        return
    if calculo == "razao":
        _check_razao(ind, prefix, schema_ind, errors)
    elif calculo == "media_por_unidade":
        if ind.get("forma") != "unidades":
            errors.append(f"{prefix}: media_por_unidade exige forma unidades")
        exigidos = ("forma", "unidade", "denominador_zero")
        if "componentes" in ind:
            exigidos += ("componentes",)
        else:
            exigidos += ("item", "numerador", "denominador")
        if "condicao" in ind:
            exigidos += ("condicao",)
        _check_campos(ind, prefix, exigidos, campos, errors)
    else:
        _check_campos(ind, prefix, ("partes",), campos, errors)
        partes = ind.get("partes")
        if not isinstance(partes, list) or len(partes) < 2:
            errors.append(f"{prefix}: partes deve ser lista de duas ou mais razões")
            return
        chaves = set()
        for i, parte in enumerate(partes):
            pp = f"{prefix}/partes[{i}]"
            if not isinstance(parte, dict):
                errors.append(f"{pp}: parte deve ser mapa")
                continue
            chave = parte.get("chave")
            if not isinstance(chave, str) or not _CHAVE_RE.fullmatch(chave):
                errors.append(f"{pp}: chave fora do padrão [a-z][a-z0-9_]*")
            elif chave in chaves:
                errors.append(f"{pp}: chave repetida: {chave}")
            else:
                chaves.add(chave)
            if not _is_text(parte.get("nome")):
                errors.append(f"{pp}: nome vazio")
            extras = set(parte) - set(campos) - {"chave", "nome"}
            if extras:
                errors.append(f"{pp}: campos desconhecidos: {sorted(extras)}")
            _check_razao(parte, pp, schema_ind, errors)


def blocos_de_calculo(ind):
    """The indicator itself, or its parts when it is a mean of parts."""
    if ind.get("calculo") == "media_de_partes" and isinstance(ind.get("partes"), list):
        return [p for p in ind["partes"] if isinstance(p, dict)]
    return [ind]


def unidades_do_indicador(ind):
    """Glossary keys used as unit or as counted item, in order, without repetition."""
    chaves = []
    for bloco in blocos_de_calculo(ind):
        for campo in ("unidade", "item"):
            valor = bloco.get(campo)
            if isinstance(valor, str) and valor not in chaves:
                chaves.append(valor)
    return chaves


def textos_do_indicador(ind):
    """[(campo, texto)] for every text field the glossary lint covers (the ficha is commentary and is left out)."""
    out = []
    for campo in ("enunciado", "cobertura"):
        if _is_text(ind.get(campo)):
            out.append((campo, ind[campo]))
    for i, bloco in enumerate(blocos_de_calculo(ind)):
        rotulo = "" if bloco is ind else f"partes[{i}]."
        if bloco is not ind and _is_text(bloco.get("nome")):
            out.append((f"{rotulo}nome", bloco["nome"]))
        for campo in _TEXTOS_DE_CALCULO:
            if _is_text(bloco.get(campo)):
                out.append((f"{rotulo}{campo}", bloco[campo]))
        if isinstance(bloco.get("componentes"), list):
            for j, comp in enumerate(bloco["componentes"]):
                if isinstance(comp, dict) and _is_text(comp.get("texto")):
                    out.append((f"{rotulo}componentes[{j}]", comp["texto"]))
    ev = ind.get("evidencia") if isinstance(ind.get("evidencia"), dict) else {}
    for nome in ("codigo", "documentacao", "video"):
        fonte = ev.get(nome)
        if isinstance(fonte, dict):
            if _is_text(fonte.get("procedimento")):
                out.append((f"{nome}.procedimento", fonte["procedimento"]))
            if isinstance(fonte.get("sinais"), list):
                out += [(f"{nome}.sinais[{i}]", s) for i, s in enumerate(fonte["sinais"]) if _is_text(s)]
    rec = ind.get("recomendacao") if isinstance(ind.get("recomendacao"), dict) else {}
    for via in ("documentacao", "design", "codigo"):
        if _is_text(rec.get(via)):
            out.append((f"recomendacao.{via}", rec[via]))
    return out


def _check_evidencia(ind, prefix, schema_ind, errors):
    ev = ind.get("evidencia")
    if not isinstance(ev, dict):
        errors.append(f"{prefix}: evidencia deve ser mapa")
        return
    presentes = 0
    for nome in schema_ind["fontes_evidencia"]:
        if nome not in ev:
            errors.append(f"{prefix}: evidencia.{nome} ausente (use null se não se aplica)")
            continue
        fonte = ev[nome]
        if fonte is None:
            continue
        if not isinstance(fonte, dict) or set(fonte) != {"procedimento", "sinais"}:
            errors.append(f"{prefix}: evidencia.{nome} deve ser null ou mapa com procedimento e sinais")
            continue
        presentes += 1
        if not _is_text(fonte["procedimento"]):
            errors.append(f"{prefix}: evidencia.{nome}.procedimento vazio")
        sinais = fonte["sinais"]
        if not isinstance(sinais, list) or not sinais or not all(_is_text(s) for s in sinais):
            errors.append(f"{prefix}: evidencia.{nome}.sinais deve ser lista não vazia de textos")
    extras = set(ev) - set(schema_ind["fontes_evidencia"])
    if extras:
        errors.append(f"{prefix}: evidencia com chaves desconhecidas: {sorted(extras)}")
    if presentes == 0:
        errors.append(f"{prefix}: evidencia precisa de ao menos uma fonte não nula")


def _check_recomendacao(ind, prefix, schema_ind, errors):
    rec = ind.get("recomendacao")
    vias = schema_ind["recomendacao"]["vias"]
    if not isinstance(rec, dict) or set(rec) != set(vias):
        errors.append(f"{prefix}: recomendacao deve ser mapa com as vias {vias} (use null na via que não se aplica)")
        return
    for via in vias:
        if rec[via] is not None and not _is_text(rec[via]):
            errors.append(f"{prefix}: recomendacao.{via} deve ser texto não vazio ou null")
    if all(rec[via] is None for via in vias):
        errors.append(f"{prefix}: recomendacao precisa de ao menos uma via não nula")


def _check_ficha(ind, prefix, schema_ind, errors):
    ficha = ind.get("ficha")
    propriedades = schema_ind["ficha"]["propriedades"]
    if not isinstance(ficha, dict):
        errors.append(f"{prefix}: ficha deve ser mapa")
        return
    if list(ficha) != propriedades:
        errors.append(f"{prefix}: ficha deve ter as {len(propriedades)} propriedades, nesta ordem: {', '.join(propriedades)}")
    for nome in propriedades:
        if nome in ficha and not _is_text(ficha[nome]):
            errors.append(f"{prefix}: ficha.{nome} vazio")


def validate_indicador(d, schema, categorias, glossario):
    """Return a list of error strings for one guideline file of the indicator catalog."""
    ds, si = schema["diretriz"], schema["indicador"]
    if not isinstance(d, dict):
        return ["?: diretriz deve ser mapa"]
    did = d.get("id")
    prefix = did if isinstance(did, str) else "?"
    errors = []
    for campo in ds["obrigatorios"]:
        if campo not in d:
            errors.append(f"{prefix}: campo obrigatório ausente: {campo}")
    extras = set(d) - set(ds["obrigatorios"])
    if extras:
        errors.append(f"{prefix}: campos desconhecidos: {sorted(extras)}")
    if "id" in d and (not isinstance(did, str) or not re.fullmatch(ds["id_padrao"], did)):
        errors.append(f"{prefix}: id de diretriz fora do padrão Dnn")
    chaves = {c["chave"] for c in categorias["categorias"]}
    if "categoria" in d and not (isinstance(d["categoria"], str) and d["categoria"] in chaves):
        errors.append(f"{prefix}: categoria desconhecida: {d['categoria']!r}")
    for campo in ("diretriz", "fonte"):
        if campo in d and not _is_text(d[campo]):
            errors.append(f"{prefix}: {campo} vazio")
    if "modalidade" in d and d["modalidade"] not in ds["modalidade"]:
        errors.append(f"{prefix}: modalidade inválida: {d['modalidade']!r}")
    if "aplicabilidade" in d and d["aplicabilidade"] is not None and not _is_text(d["aplicabilidade"]):
        errors.append(f"{prefix}: aplicabilidade deve ser null ou texto não vazio")
    ind = d.get("indicador")
    if "indicador" not in d:
        return errors
    if not isinstance(ind, dict):
        return errors + [f"{prefix}: indicador deve ser mapa"]
    for campo in si["obrigatorios"]:
        if campo not in ind:
            errors.append(f"{prefix}: campo obrigatório ausente: indicador.{campo}")
    extras = set(ind) - set(si["obrigatorios"]) - set(si["campos_de_calculo"])
    if extras:
        errors.append(f"{prefix}: indicador com campos desconhecidos: {sorted(extras)}")
    for campo in ("nome", "enunciado", "cobertura"):
        if campo in ind and not _is_text(ind[campo]):
            errors.append(f"{prefix}: indicador.{campo} vazio")
    if "calculo" in ind:
        _check_calculo(ind, prefix, si, errors)
    if "evidencia" in ind:
        _check_evidencia(ind, prefix, si, errors)
    if "recomendacao" in ind:
        _check_recomendacao(ind, prefix, si, errors)
    if "ficha" in ind:
        _check_ficha(ind, prefix, si, errors)
    dep = ind.get("depende_de")
    if "depende_de" in ind and not (
        isinstance(dep, list) and all(isinstance(g, list) and g and all(isinstance(i, str) for i in g) for g in dep)
    ):
        errors.append(f"{prefix}: depende_de deve ser lista de grupos (lista de listas de ids de diretriz)")
    if "definicoes" in ind:
        validate_definicoes_do_indicador(
            ind, prefix, glossario, errors, campos=textos_do_indicador(ind), permitidas=si["definicoes"]["chaves"],
        )
        defs = ind["definicoes"] if isinstance(ind["definicoes"], dict) else {}
        listadas = defs.get("glossario") or []
        for chave in unidades_do_indicador(ind):
            if chave not in glossario:
                errors.append(f"{prefix}: unidade ou item fora do glossário: {chave}")
            elif not glossario[chave].get("unidade"):
                errors.append(f"{prefix}: {chave} não está marcado como unidade no glossário")
            elif chave not in listadas:
                errors.append(f"{prefix}: definicoes.glossario não lista a unidade {chave}")
    return errors


def validate_conjunto(diretrizes, schema):
    """Cross-file checks over structurally valid files."""
    errors = []
    ids = [d["id"] for d in diretrizes]
    for did in sorted({i for i in ids if ids.count(i) > 1}):
        errors.append(f"{did}: id de diretriz duplicado")
    conhecidos = set(ids)
    grafo = {}
    for d in diretrizes:
        alvos = [a for grupo in d["indicador"]["depende_de"] for a in grupo]
        for alvo in alvos:
            if alvo == d["id"]:
                errors.append(f"{d['id']}: depende_de aponta para si mesmo")
            elif alvo not in conhecidos:
                errors.append(f"{d['id']}: depende_de aponta para diretriz inexistente: {alvo}")
        grafo[d["id"]] = [a for a in alvos if a != d["id"] and a in conhecidos]
    estado = {}

    def visitar(no, pilha):
        estado[no] = 1
        pilha.append(no)
        for alvo in grafo[no]:
            if estado.get(alvo) == 1:
                errors.append(f"{alvo}: depende_de com ciclo: {' -> '.join(pilha[pilha.index(alvo):] + [alvo])}")
            elif alvo not in estado:
                visitar(alvo, pilha)
        pilha.pop()
        estado[no] = 2

    for no in grafo:
        if no not in estado:
            visitar(no, [])
    ficha = schema["indicador"]["ficha"]
    do_metodo = ficha.get("do_metodo")
    if not isinstance(do_metodo, dict) or not do_metodo:
        errors.append("schema.yaml: ficha.do_metodo deve ser mapa com as propriedades que valem para o método")
        return errors
    for nome, texto in do_metodo.items():
        if nome in ficha["propriedades"]:
            errors.append(f"schema.yaml: ficha.do_metodo.{nome} também está em ficha.propriedades")
        if not _is_text(texto):
            errors.append(f"schema.yaml: ficha.do_metodo.{nome} vazio")
    return errors


def load_indicadores(catalog_dir):
    """Return (catalog, errors). catalog is None when errors is non-empty.

    catalog = {"schema", "categorias", "glossario", "vocabulario", "diretrizes" (sorted by id)}
    """
    catalog_dir = Path(catalog_dir)
    for nome in ("schema.yaml", "categorias.yaml", "definicoes.yaml"):
        if not (catalog_dir / nome).exists():
            return None, [f"{nome}: arquivo ausente"]
    schema = load_yaml(catalog_dir / "schema.yaml")
    categorias = load_yaml(catalog_dir / "categorias.yaml")
    try:
        doc = load_yaml(catalog_dir / "definicoes.yaml")
    except yaml.YAMLError as exc:
        return None, [f"definicoes.yaml: YAML inválido: {exc}"]
    errors = validate_definicoes(doc)
    if errors:
        return None, errors
    glossario = {e["chave"]: e for e in doc["termos"]}
    diretrizes = []
    for path in sorted(catalog_dir.glob("D*.yaml")):
        try:
            d = load_yaml(path)
        except yaml.YAMLError as exc:
            errors.append(f"{path.name}: YAML inválido: {exc}")
            continue
        errs = validate_indicador(d, schema, categorias, glossario)
        errs = [path.name + e[1:] if e.startswith("?:") else e for e in errs]
        if not errs and path.name != f"{d['id']}.yaml":
            errs.append(f"{path.name}: nome do arquivo não corresponde ao id {d['id']}")
        errors.extend(errs)
        if not errs:
            diretrizes.append(d)
    if errors:
        return None, errors
    errors = validate_conjunto(diretrizes, schema)
    if errors:
        return None, errors
    diretrizes.sort(key=lambda d: d["id"])
    return {
        "schema": schema,
        "categorias": categorias,
        "glossario": glossario,
        "vocabulario": doc.get("vocabulario") or [],
        "diretrizes": diretrizes,
    }, []
