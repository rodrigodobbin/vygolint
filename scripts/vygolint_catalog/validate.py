"""Shared pieces of catalog validation: YAML loading, the glossary document and the glossary lint of an indicator."""

import re
from pathlib import Path

import yaml


def load_yaml(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


_INLINE_RE = re.compile(r"Defini(ções|ção):")


def _usa_gatilho(gatilho, corpus):
    """True when the trigger occurs at the start of a word ("erro" in "erros", not in "interrompido")."""
    return re.search(r"(?<!\w)" + re.escape(gatilho.lower()), corpus) is not None


def _definicao_repetida_re(e):
    """Regex for a repeated glossary definition: "<termo|gatilho> (é|são) <texto>"."""
    termo = re.sub(r"\s*\([^)]*\)\s*$", "", e["termo"]).strip()
    nomes = [termo] + list(e["gatilhos"])
    alternativas = "|".join(re.escape(n) for n in nomes if n)
    texto = r"\s+".join(re.escape(parte) for parte in e["texto"].split())
    return re.compile(rf"(?:{alternativas})\s+(?:é|são)\s+{texto}", re.IGNORECASE)


def validate_definicoes_do_indicador(ind, prefix, glossario, errors, campos, permitidas):
    """Check the `definicoes` block of an indicator against the glossary triggers.

    `campos` is [(field, text)] of every text the lint covers; `permitidas` are the keys the block may have.
    """
    defs = ind.get("definicoes", {})
    if defs is None:
        defs = {}
    if not isinstance(defs, dict):
        errors.append(f"{prefix}: definicoes deve ser mapa")
        return
    permitidas = set(permitidas)
    extras = set(defs) - permitidas
    if extras:
        errors.append(f"{prefix}: definicoes com chaves desconhecidas: {sorted(extras)}")
    chaves = defs.get("glossario") or []
    if not isinstance(chaves, list) or not all(isinstance(k, str) for k in chaves):
        errors.append(f"{prefix}: definicoes.glossario deve ser lista de chaves")
        chaves = []
    for k in chaves:
        if k not in glossario:
            errors.append(f"{prefix}: definicoes.glossario cita chave inexistente: {k}")
    if len(set(chaves)) != len(chaves):
        errors.append(f"{prefix}: definicoes.glossario com chave repetida")
    locais = defs.get("locais") or {}
    if not isinstance(locais, dict) or not all(_is_text(k) and _is_text(v) for k, v in locais.items()):
        errors.append(f"{prefix}: definicoes.locais deve ser mapa termo -> texto não vazio")
        locais = {}
    comuns = defs.get("termos_comuns") or {}
    if not isinstance(comuns, dict) or not all(_is_text(k) and _is_text(v) for k, v in comuns.items()):
        errors.append(f"{prefix}: definicoes.termos_comuns deve ser mapa gatilho -> justificativa não vazia")
        comuns = {}
    comuns = {k.lower(): v for k, v in comuns.items()}
    gatilho_para_chave = {g.lower(): e["chave"] for e in glossario.values() for g in e["gatilhos"]}
    for g in comuns:
        if g not in gatilho_para_chave:
            errors.append(f"{prefix}: definicoes.termos_comuns cita gatilho desconhecido: {g!r}")
        elif gatilho_para_chave[g] in chaves:
            errors.append(
                f"{prefix}: definicoes.termos_comuns lista {g!r} mas glossario também lista {gatilho_para_chave[g]}"
            )
    repetidas = {e["chave"]: _definicao_repetida_re(e) for e in glossario.values()}
    for campo, texto in campos:
        if _INLINE_RE.search(texto):
            errors.append(f"{prefix}: {campo} contém definição inline ('Definição:'/'Definições:'); use o campo definicoes")
        for e in glossario.values():
            if repetidas[e["chave"]].search(texto):
                errors.append(f"{prefix}: {campo} repete o texto do glossário de {e['chave']}; use definicoes.glossario")
    corpus_proprio = " ".join(t for _, t in campos).lower()
    corpus_base = corpus_proprio + " " + " ".join(locais.values()).lower()
    for e in glossario.values():
        # A key's own text never counts as use of its own trigger; other listed keys' texts do (cascade).
        corpus = corpus_base + " " + " ".join(
            glossario[k]["texto"].lower() for k in chaves if k in glossario and k != e["chave"]
        )
        usados = [g for g in e["gatilhos"] if _usa_gatilho(g, corpus)]
        listado = e["chave"] in chaves
        comum = any(g.lower() in comuns for g in e["gatilhos"])
        if usados and not listado and not comum:
            errors.append(
                f"{prefix}: texto usa \"{usados[0]}\" mas definicoes.glossario não lista \"{e['chave']}\""
            )
        if listado and not usados:
            errors.append(f"{prefix}: definicoes.glossario lista \"{e['chave']}\" mas nenhum gatilho aparece no texto")
    for g in comuns:
        # A trigger used only inside a local definition may also be declared common-sense.
        if not _usa_gatilho(g, corpus_base):
            errors.append(f"{prefix}: definicoes.termos_comuns lista {g!r} mas o termo não aparece no texto")


_CHAVE_RE = re.compile(r"^[a-z][a-z0-9_]*$")


_CAMPOS_TERMO = {"chave", "termo", "gatilhos", "ancora", "texto", "unidade", "exemplos", "contraexemplos"}


def _lista_de_textos(valor):
    return isinstance(valor, list) and bool(valor) and all(_is_text(v) for v in valor)


def _validate_vocabulario(vocabulario, errors):
    if not isinstance(vocabulario, list) or not vocabulario:
        errors.append("definicoes.yaml: vocabulario deve ser lista não vazia")
        return
    vistos = set()
    for i, e in enumerate(vocabulario):
        prefix = f"definicoes.yaml/vocabulario[{i}]"
        if not isinstance(e, dict) or set(e) != {"termo", "texto"}:
            errors.append(f"{prefix}: entrada deve ser mapa com termo e texto")
            continue
        for campo in ("termo", "texto"):
            if not _is_text(e[campo]):
                errors.append(f"{prefix}: {campo} vazio")
        if _is_text(e["termo"]):
            if e["termo"].lower() in vistos:
                errors.append(f"{prefix}: termo duplicado: {e['termo']}")
            vistos.add(e["termo"].lower())


def validate_definicoes(doc):
    """Return a list of error strings for the glossary document (catalog/definicoes.yaml)."""
    errors = []
    if not isinstance(doc, dict) or not isinstance(doc.get("termos"), list):
        return ["definicoes.yaml: documento deve ser mapa com lista `termos`"]
    extras = set(doc) - {"termos", "vocabulario"}
    if extras:
        errors.append(f"definicoes.yaml: chaves desconhecidas: {sorted(extras)}")
    if "vocabulario" in doc:
        _validate_vocabulario(doc["vocabulario"], errors)
    chaves = set()
    gatilhos = {}
    for i, e in enumerate(doc["termos"]):
        prefix = f"definicoes.yaml/{e.get('chave') if isinstance(e, dict) else i}"
        if not isinstance(e, dict):
            errors.append(f"{prefix}: entrada deve ser mapa")
            continue
        for campo in ("chave", "termo", "gatilhos", "ancora", "texto"):
            if campo not in e:
                errors.append(f"{prefix}: campo obrigatório ausente: {campo}")
        extras = set(e) - _CAMPOS_TERMO
        if extras:
            errors.append(f"{prefix}: campos desconhecidos: {sorted(extras)}")
        chave = e.get("chave")
        if not isinstance(chave, str) or not _CHAVE_RE.fullmatch(chave):
            errors.append(f"{prefix}: chave fora do padrão [a-z][a-z0-9_]*")
        elif chave in chaves:
            errors.append(f"{prefix}: chave duplicada: {chave}")
        else:
            chaves.add(chave)
        for campo in ("termo", "ancora", "texto"):
            if campo in e and not _is_text(e[campo]):
                errors.append(f"{prefix}: {campo} vazio")
        gs = e.get("gatilhos")
        if "gatilhos" in e and (not isinstance(gs, list) or not gs or not all(_is_text(g) for g in gs)):
            errors.append(f"{prefix}: gatilhos deve ser lista não vazia de textos")
        elif isinstance(gs, list):
            for g in gs:
                if g.lower() in gatilhos:
                    errors.append(f"{prefix}: gatilho {g!r} já usado por {gatilhos[g.lower()]}")
                gatilhos[g.lower()] = chave
        if "unidade" in e and not isinstance(e["unidade"], bool):
            errors.append(f"{prefix}: unidade deve ser true ou false")
        for campo in ("exemplos", "contraexemplos"):
            if campo in e and not _lista_de_textos(e[campo]):
                errors.append(f"{prefix}: {campo} deve ser lista não vazia de textos")
        if ("exemplos" in e) != ("contraexemplos" in e):
            errors.append(f"{prefix}: exemplos e contraexemplos vêm juntos")
        if e.get("unidade") is True and not ("exemplos" in e and "contraexemplos" in e):
            errors.append(f"{prefix}: termo que serve de unidade exige exemplos e contraexemplos")
    return errors


def load_definicoes(path):
    """Load catalog/definicoes.yaml and return {chave: entrada}. Assumes validate_definicoes passed."""
    doc = load_yaml(path)
    return {e["chave"]: e for e in doc["termos"]}
